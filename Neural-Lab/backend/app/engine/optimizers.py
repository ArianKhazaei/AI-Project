import torch


def build_optimizer(model, config):
    name = config["optimizer"]
    learning_rate = config["learning_rate"]
    weight_decay = config["weight_decay"]

    if name == "adam":
        return torch.optim.Adam(
            model.parameters(),
            lr=learning_rate,
            weight_decay=weight_decay,
        )

    if name == "adamw":
        return torch.optim.AdamW(
            model.parameters(),
            lr=learning_rate,
            weight_decay=weight_decay,
        )

    if name == "sgd":
        return torch.optim.SGD(
            model.parameters(),
            lr=learning_rate,
            momentum=config["momentum"],
            weight_decay=weight_decay,
        )

    if name == "rmsprop":
        return torch.optim.RMSprop(
            model.parameters(),
            lr=learning_rate,
            momentum=config["momentum"],
            weight_decay=weight_decay,
        )

    raise ValueError(f"Unsupported optimizer: {name}")
