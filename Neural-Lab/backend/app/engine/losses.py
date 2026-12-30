from torch import nn


TASK_DEFAULT_LOSSES = {
    "classification": "cross_entropy",
    "regression": "mse",
    "unsupervised": "mse",
}

LOSS_FUNCTIONS = {
    "cross_entropy": nn.CrossEntropyLoss,
    "mse": nn.MSELoss,
    "mae": nn.L1Loss,
    "huber": nn.HuberLoss,
}


def resolve_loss_name(task, requested="auto"):
    if task not in TASK_DEFAULT_LOSSES:
        raise ValueError(f"Unsupported task: {task}")

    name = str(requested or "auto").lower()
    if name == "auto":
        return TASK_DEFAULT_LOSSES[task]

    allowed = {
        "classification": ("cross_entropy",),
        "regression": ("mse", "mae", "huber"),
        "unsupervised": ("mse", "mae", "huber"),
    }

    if name not in allowed[task]:
        raise ValueError(f"Loss '{name}' is not supported for {task}")

    return name


def build_loss(task, requested="auto"):
    name = resolve_loss_name(task, requested)
    return LOSS_FUNCTIONS[name](), name


def validate_loss_model_compatibility(model, task, loss_name):
    if task != "classification" or loss_name != "cross_entropy":
        return

    forbidden = (nn.Softmax, nn.LogSoftmax, nn.Sigmoid)

    if isinstance(model, nn.Sequential):
        if len(model) == 0:
            return
        final_module = model[-1]
    elif hasattr(model, "output_nodes") and hasattr(model, "node_modules"):
        output_nodes = list(model.output_nodes)
        if len(output_nodes) != 1:
            raise ValueError(
                "Classification training requires exactly one graph output"
            )
        node_id = output_nodes[0]
        module_key = model._module_keys[node_id]
        final_module = model.node_modules[module_key]
    else:
        return

    if any(isinstance(module, forbidden) for module in final_module.modules()):
        raise ValueError(
            "CrossEntropyLoss requires raw logits; remove the output activation"
        )
