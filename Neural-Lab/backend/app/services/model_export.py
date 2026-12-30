from copy import deepcopy
from datetime import datetime, timezone
from io import BytesIO

import torch

from app.services.training_jobs import TRAINING_JOBS, _JOBS_LOCK
from app.services.dataset_preparer import PREPARED_DATASETS

FORMAT_VERSION = 1


def export_trained_model(job_id: str) -> BytesIO:
    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)

        if job is None:
            raise KeyError("Training job not found")
        if job["status"] != "completed" or not job.get("result"):
            raise ValueError("Only completed training jobs can be exported")

        result = job["result"]
        model = result.get("model")
        network = deepcopy(job.get("network"))

        if model is None or not isinstance(network, dict):
            raise ValueError("Trained model or configuration is unavailable")

        prepared = PREPARED_DATASETS.get(job["prepared_id"]) or {}

        checkpoint = {
            "format_version": FORMAT_VERSION,
            "architecture": network.get("architecture"),
            "task": network.get("task"),
            "model_config": network,
            "model_state_dict": {
                key: value.detach().cpu().clone()
                for key, value in model.state_dict().items()
            },
            "preprocessing": deepcopy(job.get("preprocessing", prepared.get("preprocessing", []))),
            "classes": deepcopy(job.get("classes", prepared.get("classes", []))),
            "training": deepcopy(result.get("config", {})),
            "metadata": {
                "job_id": job_id,
                "prepared_id": job["prepared_id"],
                "device": result.get("device"),
                "loss": result.get("loss"),
                "epochs_completed": result.get("epochs_completed"),
                "samples_trained": result.get("samples_trained"),
                "validation_samples": result.get("validation_samples"),
                "exported_at": datetime.now(timezone.utc).isoformat(),
                "framework": "PyTorch",
            },
        }

    buffer = BytesIO()
    torch.save(checkpoint, buffer)
    buffer.seek(0)
    return buffer


def load_model_checkpoint(content: bytes):
    try:
        checkpoint = torch.load(
            BytesIO(content),
            map_location="cpu",
            weights_only=True,
        )
    except Exception as exc:
        raise ValueError(f"Invalid or unsafe model file: {exc}")

    if not isinstance(checkpoint, dict):
        raise ValueError("Invalid checkpoint structure")

    required = {
        "format_version", "architecture", "task",
        "model_config", "model_state_dict",
    }
    if not required.issubset(checkpoint):
        raise ValueError("Model file is missing required fields")

    if checkpoint["format_version"] != FORMAT_VERSION:
        raise ValueError("Unsupported model file version")

    config = checkpoint["model_config"]
    if not isinstance(config, dict):
        raise ValueError("Invalid model configuration")

    if checkpoint["architecture"] != "MLP" or config.get("architecture") != "MLP":
        raise ValueError("Only MLP models can currently be imported")

    if checkpoint["task"] != config.get("task"):
        raise ValueError("Model task metadata mismatch")

    state = checkpoint["model_state_dict"]
    if not isinstance(state, dict) or not state:
        raise ValueError("Invalid model weights")

    if any(not isinstance(key, str) or not isinstance(value, torch.Tensor)
           for key, value in state.items()):
        raise ValueError("Invalid model weight entries")

    from app.engine.model_builder import build_model

    try:
        model = build_model(config)
        model.load_state_dict(state, strict=True)
        model.eval()
    except Exception as exc:
        raise ValueError(f"Model reconstruction failed: {exc}")

    return model, checkpoint


IMPORTED_MODELS = {}


def import_trained_model(content: bytes):
    model, checkpoint = load_model_checkpoint(content)

    from uuid import uuid4

    model_id = str(uuid4())
    IMPORTED_MODELS[model_id] = {
        "model": model,
        "config": deepcopy(checkpoint["model_config"]),
        "preprocessing": deepcopy(checkpoint.get("preprocessing", [])),
        "classes": deepcopy(checkpoint.get("classes", [])),
        "metadata": deepcopy(checkpoint.get("metadata", {})),
        "training": deepcopy(checkpoint.get("training", {})),
    }

    return {
        "model_id": model_id,
        "config": deepcopy(checkpoint["model_config"]),
        "architecture": checkpoint["architecture"],
        "task": checkpoint["task"],
        "classes": checkpoint.get("classes", []),
        "metadata": checkpoint.get("metadata", {}),
    }
