import random

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from app.engine.model_builder import build_model
from app.engine.training_config import normalize_training_config
from app.engine.losses import build_loss, validate_loss_model_compatibility
from app.engine.optimizers import build_optimizer


def select_device():
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def _set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def _prepare_split(split, task, device, graph_mode=False):
    x = split["X"]
    y = split["y"]

    valid_rank = x.ndim >= 2 if isinstance(x, torch.Tensor) and graph_mode else (
        isinstance(x, torch.Tensor) and x.ndim == 2
    )
    if not valid_rank or x.shape[0] == 0:
        expected = "at least 2D" if graph_mode else "2D"
        raise ValueError(f"Training inputs must be a non-empty {expected} tensor")

    if task == "unsupervised":
        y = x
    elif y is None or not isinstance(y, torch.Tensor):
        raise ValueError("Target tensor is required for supervised training")

    x = x.to(device=device, dtype=torch.float32)
    if task == "classification":
        y = y.to(device=device, dtype=torch.long).reshape(-1)
    else:
        y = y.to(device=device, dtype=torch.float32)

    if x.shape[0] != y.shape[0]:
        raise ValueError("Input and target sample counts do not match")

    if not torch.isfinite(x).all() or not torch.isfinite(y).all():
        raise ValueError("Training data contains NaN or infinite values")

    return x, y


def _evaluate(model, loader, criterion, task, device):
    model.eval()
    total_loss = 0.0
    total_samples = 0
    correct = 0

    with torch.inference_mode():
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            predictions = model(x)
            loss = criterion(predictions, y)

            batch_size = x.shape[0]
            total_loss += loss.item() * batch_size
            total_samples += batch_size

            if task == "classification":
                correct += (predictions.argmax(dim=1) == y).sum().item()

    result = {"loss": total_loss / total_samples}
    if task == "classification":
        result["accuracy"] = correct / total_samples

    return result


def train_model(
    network,
    prepared_dataset,
    control=None,
    progress_callback=None,
):
    if not isinstance(network, dict):
        raise ValueError("Network configuration must be an object")
    if not isinstance(prepared_dataset, dict):
        raise ValueError("Prepared dataset must be an object")

    task = network.get("task")
    if task not in ("classification", "regression", "unsupervised"):
        raise ValueError("Unsupported network task")

    splits = prepared_dataset.get("splits")
    if not isinstance(splits, dict) or "train" not in splits:
        raise ValueError("Prepared dataset has no training split")

    config = normalize_training_config(network.get("training"), task)
    _set_seed(config["seed"])

    device = select_device()
    architecture = str(network.get("architecture", "MLP")).strip().lower()
    graph_mode = architecture in ("graph", "graphstudio") or isinstance(
        network.get("graph"), dict
    )

    if graph_mode:
        from app.engine.graph.compiler import compile_graph

        graph = network.get("graph")
        if not isinstance(graph, dict):
            raise ValueError("Graph architecture requires a graph object")
        sample_shape = prepared_dataset.get("sample_shape")
        if not isinstance(sample_shape, (list, tuple)) or not sample_shape:
            raise ValueError("Prepared dataset is missing its input sample shape")
        model = compile_graph(
            graph,
            input_shape=list(sample_shape),
            device=str(device),
        ).to(device)
    else:
        model = build_model(network).to(device)

    criterion, loss_name = build_loss(task, config["loss"])
    validate_loss_model_compatibility(model, task, loss_name)

    train_x, train_y = _prepare_split(
        splits["train"], task, device, graph_mode=graph_mode
    )
    train_loader = DataLoader(
        TensorDataset(train_x, train_y),
        batch_size=config["batch_size"],
        shuffle=True,
        drop_last=False,
    )

    validation_loader = None
    validation_split = splits.get("validation")

    if validation_split and validation_split.get("samples", 0) > 0:
        validation_x, validation_y = _prepare_split(
            validation_split, task, device, graph_mode=graph_mode
        )
        validation_loader = DataLoader(
            TensorDataset(validation_x, validation_y),
            batch_size=config["batch_size"],
            shuffle=False,
        )

    trainable_parameters = [
        parameter for parameter in model.parameters()
        if parameter.requires_grad
    ]
    optimizer = build_optimizer(model, config) if trainable_parameters else None
    history = []
    samples_seen = 0
    total_batches = len(train_loader)

    for epoch in range(config["epochs"]):
        model.train()
        total_loss = 0.0
        total_samples = 0
        correct = 0

        for batch_index, (x, y) in enumerate(train_loader, start=1):
            if control is not None:
                control.wait_if_paused()

            if optimizer is not None:
                optimizer.zero_grad(set_to_none=True)

            predictions = model(x)
            loss = criterion(predictions, y)

            if not torch.isfinite(loss):
                raise RuntimeError("Training loss became NaN or infinite")

            if optimizer is not None:
                loss.backward()

                if config["gradient_clip"] is not None:
                    nn.utils.clip_grad_norm_(
                        trainable_parameters, config["gradient_clip"]
                    )

                optimizer.step()

            batch_size = x.shape[0]
            samples_seen += batch_size
            total_loss += loss.item() * batch_size
            total_samples += batch_size

            if task == "classification":
                correct += (
                    predictions.detach().argmax(dim=1) == y
                ).sum().item()

            if progress_callback is not None:
                progress_callback({
                    "type": "batch",
                    "epoch": epoch + 1,
                    "batch": batch_index,
                    "total_batches": total_batches,
                    "batch_loss": loss.item(),
                    "samples_seen": samples_seen,
                    "total_samples": len(train_x) * config["epochs"],
                })

        epoch_result = {
            "epoch": epoch + 1,
            "train_loss": total_loss / total_samples,
        }

        if task == "classification":
            epoch_result["train_accuracy"] = correct / total_samples

        if validation_loader is not None:
            validation_result = _evaluate(
                model, validation_loader, criterion, task, device
            )
            epoch_result["validation_loss"] = validation_result["loss"]
            if task == "classification":
                epoch_result["validation_accuracy"] = (
                    validation_result["accuracy"]
                )

        history.append(epoch_result)

        if progress_callback is not None:
            progress_callback({
                "type": "epoch",
                **epoch_result,
                "completed_epochs": len(history),
                "total_epochs": config["epochs"],
            })

    return {
        "model": model,
        "optimizer": optimizer,
        "history": history,
        "device": str(device),
        "loss": loss_name,
        "config": config,
        "epochs_completed": len(history),
        "samples_trained": len(train_x),
        "validation_samples": (
            len(validation_split["X"])
            if validation_loader is not None else 0
        ),
    }
