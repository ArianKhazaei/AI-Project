from math import floor, isfinite
from .schema import GraphSchema
from .topology import topological_sort


class ShapeInferenceError(ValueError):
    pass


def _positive_int(value, name):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ShapeInferenceError(f"{name} باید عدد صحیح مثبت باشد.")
    return value


def _is_finite_number(value):
    try:
        return isfinite(value)
    except (OverflowError, TypeError):
        return False


def _positive_number(value, name):
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not _is_finite_number(value)
        or value <= 0
    ):
        raise ShapeInferenceError(f"{name} باید عدد مثبت و متناهی باشد.")
    return float(value)


def _pair(value, name):
    if isinstance(value, int) and not isinstance(value, bool):
        number = _positive_int(value, name)
        return number, number

    if isinstance(value, str):
        normalized = value.lower().replace("×", "x").replace(" ", "")
        parts = normalized.split("x")
        if len(parts) == 2 and all(part.isdigit() for part in parts):
            return (
                _positive_int(int(parts[0]), name),
                _positive_int(int(parts[1]), name),
            )

    if isinstance(value, (list, tuple)) and len(value) == 2:
        return (
            _positive_int(value[0], name),
            _positive_int(value[1], name),
        )

    raise ShapeInferenceError(f"مقدار {name} نامعتبر است: {value}")


def _conv_dimension(size, kernel, stride, padding):
    if padding == "same":
        return (size + stride - 1) // stride

    if padding == "valid":
        result = floor((size - kernel) / stride) + 1
        if result <= 0:
            raise ShapeInferenceError("ابعاد خروجی Conv/Pool نامعتبر است.")
        return result

    raise ShapeInferenceError(f"padding پشتیبانی نمی‌شود: {padding}")


def _normalize_activation(value):
    if not isinstance(value, str):
        raise ShapeInferenceError("Activation باید رشته باشد.")

    normalized = " ".join(value.strip().lower().replace("_", " ").split())
    aliases = {
        "relu": "relu",
        "leaky relu": "leaky relu",
        "linear": "linear",
        "sigmoid": "sigmoid",
        "tanh": "tanh",
        "softmax": "softmax",
        "gelu": "gelu",
        "elu": "elu",
    }

    if normalized not in aliases:
        raise ShapeInferenceError(f"Activation پشتیبانی نمی‌شود: {value}")

    return aliases[normalized]


def _validate_activation(params, required=False):
    value = params.get("activation")
    if value is None:
        if required:
            raise ShapeInferenceError("پارامتر activation الزامی است.")
        return
    _normalize_activation(value)


def _validate_node_params(node):
    params = node.params
    kind = node.kind

    if kind == "dense":
        _positive_int(params.get("units"), f"{node.id}.units")
        if "use_bias" in params and not isinstance(params["use_bias"], bool):
            raise ShapeInferenceError(f"{node.id}.use_bias باید boolean باشد.")
        _validate_activation(params)

    elif kind == "conv":
        _positive_int(params.get("filters"), f"{node.id}.filters")
        _pair(params.get("kernel_size", 3), f"{node.id}.kernel_size")
        _pair(params.get("strides", 1), f"{node.id}.strides")
        if params.get("padding", "same") not in ("same", "valid"):
            raise ShapeInferenceError(f"{node.id}.padding نامعتبر است.")
        _validate_activation(params)

    elif kind == "pool":
        _pair(params.get("pool_size", 2), f"{node.id}.pool_size")
        _pair(params.get("strides", params.get("pool_size", 2)), f"{node.id}.strides")
        if params.get("padding", "valid") not in ("same", "valid"):
            raise ShapeInferenceError(f"{node.id}.padding نامعتبر است.")

    elif kind == "dropout":
        rate = params.get("rate", 0.5)
        if (
            isinstance(rate, bool)
            or not isinstance(rate, (int, float))
            or not _is_finite_number(rate)
            or not 0 <= rate < 1
        ):
            raise ShapeInferenceError(f"{node.id}.rate باید بین صفر و یک باشد.")

    elif kind == "batchnorm":
        momentum = params.get("momentum", 0.99)
        epsilon = params.get("epsilon", 0.001)

        if (
            isinstance(momentum, bool)
            or not isinstance(momentum, (int, float))
            or not _is_finite_number(momentum)
            or not 0 < momentum <= 1
        ):
            raise ShapeInferenceError(f"{node.id}.momentum باید در بازه (0, 1] باشد.")

        _positive_number(epsilon, f"{node.id}.epsilon")

    elif kind == "activation":
        value = params.get("activation", params.get("function", "linear"))
        _normalize_activation(value)


def _normalize_shape(shape, name):
    if not isinstance(shape, (list, tuple)) or not shape:
        raise ShapeInferenceError(f"{name} باید آرایه غیرخالی باشد.")

    return tuple(_positive_int(dim, name) for dim in shape)


def infer_shapes(graph: GraphSchema, input_shape=None):
    global_shape = None
    if input_shape is not None:
        global_shape = _normalize_shape(input_shape, "input_shape")

    nodes = {node.id: node for node in graph.nodes}
    incoming = {node.id: [] for node in graph.nodes}

    for edge in graph.edges:
        if edge.source not in nodes or edge.target not in nodes:
            raise ShapeInferenceError(f"Edge نامعتبر است: {edge.id}")
        incoming[edge.target].append(edge.source)

    ordered = topological_sort(graph)
    outputs = {}
    input_shapes = {}

    for node_id in ordered:
        node = nodes[node_id]
        parents = incoming[node_id]

        if len(parents) > 1 and node.kind != "add":
            raise ShapeInferenceError(
                f"{node_id}: چند ورودی فقط برای Add پشتیبانی می‌شود."
            )

        if node.kind == "add" and len(parents) < 2:
            raise ShapeInferenceError(
                f"Add باید حداقل دو ورودی داشته باشد: {node_id}"
            )

        if parents:
            parent_shapes = [outputs[parent] for parent in parents]
            shape = parent_shapes[0]

            if node.kind == "add" and any(
                candidate != shape for candidate in parent_shapes[1:]
            ):
                raise ShapeInferenceError(
                    f"{node_id}: ابعاد ورودی‌های Add یکسان نیست."
                )
        else:
            explicit_shape = node.params.get("input_shape")
            if explicit_shape is not None:
                shape = _normalize_shape(explicit_shape, f"{node_id}.input_shape")
            elif global_shape is not None:
                shape = global_shape
            else:
                raise ShapeInferenceError(
                    f"برای ورودی مستقل {node_id} باید input_shape مشخص شود."
                )

        _validate_node_params(node)
        input_shapes[node_id] = tuple(shape)
        params = node.params

        if node.kind == "input":
            output_shape = tuple(shape)
        elif node.kind == "dense":
            units = params["units"]
            shape = tuple(shape[:-1]) + (units,)

        elif node.kind == "flatten":
            product = 1
            for dim in shape:
                product *= dim
            shape = (product,)

        elif node.kind == "conv":
            if len(shape) != 3:
                raise ShapeInferenceError(
                    f"Conv2D به ورودی HWC نیاز دارد: {node_id}"
                )

            filters = params["filters"]
            kernel = _pair(params.get("kernel_size", 3), "kernel_size")
            strides = _pair(params.get("strides", 1), "strides")
            padding = params.get("padding", "same")

            height = _conv_dimension(shape[0], kernel[0], strides[0], padding)
            width = _conv_dimension(shape[1], kernel[1], strides[1], padding)
            shape = (height, width, filters)

        elif node.kind == "pool":
            if len(shape) != 3:
                raise ShapeInferenceError(
                    f"Pooling به ورودی HWC نیاز دارد: {node_id}"
                )

            pool = _pair(params.get("pool_size", 2), "pool_size")
            strides = _pair(params.get("strides", params.get("pool_size", 2)), "strides")
            padding = params.get("padding", "valid")

            height = _conv_dimension(shape[0], pool[0], strides[0], padding)
            width = _conv_dimension(shape[1], pool[1], strides[1], padding)
            shape = (height, width, shape[2])

        elif node.kind == "add":
            pass

        elif node.kind in ("dropout", "batchnorm", "activation"):
            pass

        outputs[node_id] = tuple(shape)

    return {
        "input_shapes": input_shapes,
        "output_shapes": outputs,
        "execution_order": ordered,
    }

