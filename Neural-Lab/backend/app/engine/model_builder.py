import torch
from torch import nn


def _build_activation(name):
    activations = {
        "relu": nn.ReLU,
        "sigmoid": nn.Sigmoid,
        "tanh": nn.Tanh,
        "gelu": nn.GELU,
        "leaky_relu": nn.LeakyReLU,
        "softmax": lambda: nn.Softmax(dim=-1),
        "none": nn.Identity,
    }

    if name not in activations:
        raise ValueError(f"Unsupported activation: {name}")

    return activations[name]()


def _validate_config(config):
    if not isinstance(config, dict):
        raise ValueError("Network configuration must be an object")

    if config.get("architecture") != "MLP":
        raise ValueError("MLP Model Builder only supports MLP architecture")

    if config.get("task") not in ("classification", "regression", "unsupervised"):
        raise ValueError("Unsupported network task")

    elements = config.get("layers")

    if not isinstance(elements, list) or not elements:
        raise ValueError("Network elements must be a non-empty list")

    if any(not isinstance(item, dict) for item in elements):
        raise ValueError("Every network element must be an object")

    ids = [item.get("id") for item in elements]

    if any(not isinstance(item, str) or not item.strip() for item in ids):
        raise ValueError("Every network element must have a valid ID")

    if len(set(ids)) != len(ids):
        raise ValueError("Network element IDs must be unique")

    if elements[0].get("kind") != "layer" or elements[0].get("type") != "input":
        raise ValueError("First network element must be the Input layer")

    if elements[-1].get("kind") != "layer" or elements[-1].get("type") != "output":
        raise ValueError("Last network element must be the Output layer")

    layers = [item for item in elements if item.get("kind") == "layer"]

    if sum(item.get("type") == "input" for item in layers) != 1:
        raise ValueError("Network must contain exactly one Input layer")

    if sum(item.get("type") == "output" for item in layers) != 1:
        raise ValueError("Network must contain exactly one Output layer")

    for layer in layers:
        if layer.get("type") not in ("input", "hidden", "output"):
            raise ValueError("Unsupported layer type")

        neurons = layer.get("neurons")
        if (
            not isinstance(neurons, int)
            or isinstance(neurons, bool)
            or not 1 <= neurons <= 4096
        ):
            raise ValueError("Invalid neuron count")

    for element in elements:
        kind = element.get("kind")

        if kind == "activation":
            _build_activation(element.get("activation"))

        elif kind == "operation":
            raise ValueError(
                "MLP does not support operation nodes; "
                "use dataset preprocessing instead"
            )

        elif kind != "layer":
            raise ValueError(f"Unsupported network element kind: {kind}")


def build_mlp(config):
    _validate_config(config)

    modules = []
    previous_neurons = None

    for element in config["layers"]:
        kind = element["kind"]

        if kind == "layer":
            layer_type = element["type"]

            if layer_type == "input":
                previous_neurons = element["neurons"]
                continue

            modules.append(nn.Linear(previous_neurons, element["neurons"]))
            previous_neurons = element["neurons"]

        elif kind == "activation":
            modules.append(_build_activation(element["activation"]))

    model = nn.Sequential(*modules)

    input_neurons = config["layers"][0]["neurons"]
    output_neurons = config["layers"][-1]["neurons"]

    try:
        with torch.no_grad():
            output = model(torch.zeros(2, input_neurons))

        expected_shape = (2, output_neurons)

        if tuple(output.shape) != expected_shape:
            raise ValueError(
                f"MLP output shape must be {expected_shape}; "
                f"received {tuple(output.shape)}"
            )

    except (RuntimeError, ValueError) as exc:
        raise ValueError(f"Invalid network configuration: {exc}") from exc

    return model


def build_model(config):
    return build_mlp(config)
