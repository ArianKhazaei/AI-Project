import math

DEFAULT_TRAINING_CONFIG = {
    "epochs": 50,
    "batch_size": 32,
    "learning_rate": 0.001,
    "optimizer": "adam",
    "loss": "auto",
    "weight_decay": 0.0,
    "momentum": 0.9,
    "gradient_clip": None,
    "seed": 42,
}

OPTIMIZERS = ("adam", "adamw", "sgd", "rmsprop")


def normalize_training_config(config=None, task="classification"):
    if task not in ("classification", "regression", "unsupervised"):
        raise ValueError(f"Unsupported task: {task}")

    if config is None:
        config = {}
    if not isinstance(config, dict):
        raise ValueError("Training configuration must be an object")

    result = {**DEFAULT_TRAINING_CONFIG, **config}

    for key in ("epochs", "batch_size", "seed"):
        value = result[key]
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError(f"{key} must be an integer")
        if value < (0 if key == "seed" else 1):
            raise ValueError(f"Invalid {key}")

    for key in ("learning_rate", "weight_decay", "momentum"):
        value = result[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{key} must be numeric")
        if not math.isfinite(value):
            raise ValueError(f"{key} must be finite")

    if result["learning_rate"] <= 0:
        raise ValueError("learning_rate must be greater than zero")
    if result["weight_decay"] < 0:
        raise ValueError("weight_decay cannot be negative")
    if not 0 <= result["momentum"] < 1:
        raise ValueError("momentum must be in [0, 1)")

    clip = result["gradient_clip"]
    if clip is not None:
        if (
            isinstance(clip, bool)
            or not isinstance(clip, (int, float))
            or not math.isfinite(clip)
            or clip <= 0
        ):
            raise ValueError("gradient_clip must be a positive finite number or null")

    optimizer = str(result["optimizer"]).lower()
    if optimizer not in OPTIMIZERS:
        raise ValueError(f"Unsupported optimizer: {optimizer}")
    result["optimizer"] = optimizer

    loss = str(result["loss"]).lower()
    allowed_losses = {
        "classification": ("auto", "cross_entropy"),
        "regression": ("auto", "mse", "mae", "huber"),
        "unsupervised": ("auto", "mse", "mae", "huber"),
    }
    if loss not in allowed_losses[task]:
        raise ValueError(f"Loss '{loss}' is not supported for {task}")
    result["loss"] = loss

    return result
