import torch
import torch.nn.functional as F
from torch import nn

from .schema import GraphSchema
from .validator import validate_graph, GraphValidationError


def _activation(name):
    normalized = str(name or "linear").strip().lower().replace("_", " ")
    normalized = " ".join(normalized.split())

    mapping = {
        "linear": nn.Identity,
        "none": nn.Identity,
        "relu": nn.ReLU,
        "leaky relu": nn.LeakyReLU,
        "sigmoid": nn.Sigmoid,
        "tanh": nn.Tanh,
        "softmax": lambda: nn.Softmax(dim=-1),
        "gelu": nn.GELU,
        "elu": nn.ELU,
    }
    if normalized not in mapping:
        raise ValueError(f"Unsupported activation: {name}")
    return mapping[normalized]()


class _DenseWithActivation(nn.Module):
    def __init__(self, in_features, out_features, use_bias=True, activation="linear"):
        super().__init__()
        self.linear = nn.Linear(
            in_features,
            out_features,
            bias=use_bias,
        )
        self.activation = _activation(activation)

    def forward(self, x):
        return self.activation(self.linear(x))


class _ConvNHWC(nn.Module):
    def __init__(self, in_channels, params):
        super().__init__()
        kernel = params.get("kernel_size", 3)
        stride = params.get("strides", 1)
        self.padding_mode = params.get("padding", "same")

        def pair(value):
            if isinstance(value, int):
                return (value, value)
            if isinstance(value, str):
                parts = value.lower().replace("×", "x").replace(" ", "").split("x")
                return (int(parts[0]), int(parts[1]))
            return tuple(value)

        self.kernel = pair(kernel)
        self.stride = pair(stride)
        self.conv = nn.Conv2d(
            in_channels,
            params["filters"],
            kernel_size=self.kernel,
            stride=self.stride,
            padding=0,
            bias=True,
        )
        self.activation = _activation(params.get("activation", "linear"))

    def forward(self, x):
        x = x.permute(0, 3, 1, 2)
        if self.padding_mode == "same":
            h, w = x.shape[-2:]
            kh, kw = self.kernel
            sh, sw = self.stride
            out_h = (h + sh - 1) // sh
            out_w = (w + sw - 1) // sw
            pad_h = max((out_h - 1) * sh + kh - h, 0)
            pad_w = max((out_w - 1) * sw + kw - w, 0)
            x = F.pad(
                x,
                (pad_w // 2, pad_w - pad_w // 2,
                 pad_h // 2, pad_h - pad_h // 2),
            )
        x = self.conv(x)
        x = x.permute(0, 2, 3, 1)
        return self.activation(x)


class _PoolNHWC(nn.Module):
    def __init__(self, params):
        super().__init__()

        def pair(value):
            if isinstance(value, int):
                return (value, value)
            if isinstance(value, str):
                parts = value.lower().replace("×", "x").replace(" ", "").split("x")
                return (int(parts[0]), int(parts[1]))
            return tuple(value)

        self.pool = pair(params.get("pool_size", 2))
        self.stride = pair(params.get("strides", params.get("pool_size", 2)))
        self.padding_mode = params.get("padding", "valid")

    def forward(self, x):
        x = x.permute(0, 3, 1, 2)
        if self.padding_mode == "same":
            h, w = x.shape[-2:]
            kh, kw = self.pool
            sh, sw = self.stride
            out_h = (h + sh - 1) // sh
            out_w = (w + sw - 1) // sw
            pad_h = max((out_h - 1) * sh + kh - h, 0)
            pad_w = max((out_w - 1) * sw + kw - w, 0)
            x = F.pad(
                x,
                (pad_w // 2, pad_w - pad_w // 2,
                 pad_h // 2, pad_h - pad_h // 2),
                value=float("-inf"),
            )
        x = F.max_pool2d(x, self.pool, self.stride)
        return x.permute(0, 2, 3, 1)


class _BatchNormNHWC(nn.Module):
    def __init__(self, features, params, rank):
        super().__init__()
        momentum = 1.0 - float(params.get("momentum", 0.99))
        epsilon = float(params.get("epsilon", 0.001))
        if rank == 1:
            self.norm = nn.BatchNorm1d(features, eps=epsilon, momentum=momentum)
            self.mode = "vector"
        elif rank == 3:
            self.norm = nn.BatchNorm2d(features, eps=epsilon, momentum=momentum)
            self.mode = "image"
        else:
            raise ValueError(
                "BatchNorm currently supports vector or HWC feature shapes."
            )

    def forward(self, x):
        if self.mode == "vector":
            return self.norm(x)
        return self.norm(x.permute(0, 3, 1, 2)).permute(0, 2, 3, 1)


class GraphCompiler(nn.Module):
    """Executable PyTorch model compiled from a validated Neural-Lab graph."""

    def __init__(self, graph, input_shape=None, device="auto"):
        super().__init__()

        self.graph = (
            graph if isinstance(graph, GraphSchema)
            else GraphSchema.from_dict(graph)
        )
        if not self.graph.nodes:
            raise ValueError("Cannot compile an empty graph.")

        validation = validate_graph(self.graph, input_shape=input_shape)
        shape_info = validation.get("shapes")
        if shape_info is None:
            shape_info = self._infer_shapes_from_node_inputs()

        self.execution_order = list(validation["execution_order"])
        self.input_nodes = list(validation["input_nodes"])
        self.output_nodes = list(validation["output_nodes"])
        self.input_shapes = dict(shape_info["input_shapes"])
        self.output_shapes = dict(shape_info["output_shapes"])

        self._nodes = {node.id: node for node in self.graph.nodes}
        self._incoming = {node.id: [] for node in self.graph.nodes}
        for edge in self.graph.edges:
            self._incoming[edge.target].append(edge.source)

        self._module_keys = {}
        modules = {}

        for index, node_id in enumerate(self.execution_order):
            node = self._nodes[node_id]
            key = f"node_{index}"
            self._module_keys[node_id] = key
            modules[key] = self._build_node_module(node)

        self.node_modules = nn.ModuleDict(modules)
        self.device_name = self._resolve_device(device)
        self.to(torch.device(self.device_name))

    def _infer_shapes_from_node_inputs(self):
        from .shapes import infer_shapes
        return infer_shapes(self.graph)

    @staticmethod
    def _resolve_device(device):
        if device == "auto":
            return "cuda" if torch.cuda.is_available() else "cpu"
        try:
            resolved = torch.device(device)
        except (TypeError, RuntimeError) as exc:
            raise ValueError(f"Invalid device: {device}") from exc

        if resolved.type == "cuda" and not torch.cuda.is_available():
            raise ValueError("CUDA was requested but is not available.")
        if resolved.type not in ("cpu", "cuda"):
            raise ValueError("Only CPU and CUDA devices are supported.")
        return str(resolved)

    def _build_node_module(self, node):
        params = node.params
        kind = node.kind
        shape = self.input_shapes[node.id]

        if kind == "input":
            return nn.Identity()
        if kind == "dense":
            return _DenseWithActivation(
                in_features=shape[-1],
                out_features=params["units"],
                use_bias=params.get("use_bias", True),
                activation=params.get("activation", "linear"),
            )

        if kind == "conv":
            return _ConvNHWC(shape[-1], params)

        if kind == "pool":
            return _PoolNHWC(params)

        if kind == "flatten":
            return nn.Flatten(start_dim=1)

        if kind == "dropout":
            return nn.Dropout(p=float(params.get("rate", 0.5)))

        if kind == "batchnorm":
            return _BatchNormNHWC(shape[-1], params, len(shape))

        if kind == "activation":
            return _activation(params.get("activation", params.get("function", "linear")))

        if kind == "add":
            return nn.Identity()

        raise ValueError(f"Unsupported graph node: {kind}")

    def _prepare_inputs(self, inputs):
        if len(self.input_nodes) == 1 and isinstance(inputs, torch.Tensor):
            supplied = {self.input_nodes[0]: inputs}
        elif isinstance(inputs, dict):
            supplied = inputs
        else:
            raise ValueError(
                "Provide a Tensor for one input node or a dict for multiple input nodes."
            )

        expected = set(self.input_nodes)
        received = set(supplied)
        if expected != received:
            raise ValueError(
                f"Input node keys mismatch. Expected {sorted(expected)}, "
                f"received {sorted(received)}."
            )

        result = {}
        expected_batch_size = None

        parameter = next(self.parameters(), None)
        model_dtype = (
            parameter.dtype
            if parameter is not None and parameter.is_floating_point()
            else torch.float32
        )

        for node_id in self.input_nodes:
            tensor = supplied[node_id]

            if not isinstance(tensor, torch.Tensor):
                raise ValueError(f"Input for {node_id} must be a torch.Tensor.")

            if tensor.ndim != len(self.input_shapes[node_id]) + 1:
                raise ValueError(
                    f"Input rank mismatch for node {node_id}: "
                    f"expected rank {len(self.input_shapes[node_id]) + 1} "
                    f"with sample shape {tuple(self.input_shapes[node_id])}, "
                    f"received rank {tensor.ndim} with tensor shape {tuple(tensor.shape)}."
                )

            if tuple(tensor.shape[1:]) != tuple(self.input_shapes[node_id]):
                raise ValueError(
                    f"Input shape mismatch for {node_id}: expected "
                    f"{self.input_shapes[node_id]}, received {tuple(tensor.shape[1:])}."
                )

            if tensor.shape[0] == 0:
                raise ValueError(f"Input batch for {node_id} must not be empty.")

            if expected_batch_size is None:
                expected_batch_size = tensor.shape[0]
            elif tensor.shape[0] != expected_batch_size:
                raise ValueError(
                    "All independent inputs must have the same batch size. "
                    f"Expected {expected_batch_size}, received {tensor.shape[0]} "
                    f"for node {node_id}."
                )

            if not tensor.is_floating_point():
                tensor = tensor.float()

            result[node_id] = tensor.to(
                device=self.device_name,
                dtype=model_dtype,
            )

        return result

    def forward(self, inputs):
        values = self._prepare_inputs(inputs)

        for node_id in self.execution_order:
            node = self._nodes[node_id]
            parents = self._incoming[node_id]

            if parents:
                if node.kind == "add":
                    value = values[parents[0]]
                    for parent in parents[1:]:
                        value = value + values[parent]
                else:
                    value = values[parents[0]]
            else:
                value = values[node_id]

            values[node_id] = self.node_modules[
                self._module_keys[node_id]
            ](value)

        if len(self.output_nodes) == 1:
            return values[self.output_nodes[0]]
        return {node_id: values[node_id] for node_id in self.output_nodes}


def compile_graph(graph, input_shape=None, device="auto"):
    """Validate and compile a graph into an executable PyTorch module."""
    return GraphCompiler(graph, input_shape=input_shape, device=device)
