import json
from copy import deepcopy
from uuid import uuid4

import torch

from app.services.model_persistence import _package, load_model_section
from app.services.dataset_preparer import PREPARED_DATASETS


def _read_json(path):
    if not path.is_file():
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"Invalid metadata file: {path.name}")
    return payload


def _load_prepared_tensors(path):
    try:
        payload = torch.load(path, map_location="cpu", weights_only=True)
    except Exception as exc:
        raise ValueError(f"Could not safely read prepared tensors: {exc}")

    if isinstance(payload, dict) and isinstance(payload.get("prepared"), dict):
        payload = payload["prepared"]
    elif isinstance(payload, dict) and isinstance(payload.get("dataset"), dict):
        payload = payload["dataset"]

    if not isinstance(payload, dict):
        raise ValueError("Invalid prepared dataset payload")

    x = payload.get("X")
    splits = payload.get("splits")
    if not isinstance(x, torch.Tensor) or x.ndim < 2:
        raise ValueError("Prepared dataset is missing its input tensor")
    if not isinstance(splits, dict) or not isinstance(splits.get("train"), dict):
        raise ValueError("Prepared dataset is missing its training split")

    for split_name, split in splits.items():
        if not isinstance(split, dict) or not isinstance(split.get("X"), torch.Tensor):
            raise ValueError(f"Invalid prepared split: {split_name}")
        y = split.get("y")
        if y is not None and not isinstance(y, torch.Tensor):
            raise ValueError(f"Invalid targets in prepared split: {split_name}")

    y = payload.get("y")
    if y is not None and not isinstance(y, torch.Tensor):
        raise ValueError("Invalid prepared target tensor")

    restored = deepcopy(payload)
    restored["X"] = x.contiguous()
    restored["y"] = y.contiguous() if y is not None else None
    restored["splits"] = {
        name: {
            **split,
            "X": split["X"].contiguous(),
            "y": split.get("y").contiguous() if split.get("y") is not None else None,
        }
        for name, split in splits.items()
    }
    restored["storage_device"] = "cpu"
    restored["device"] = "cuda" if torch.cuda.is_available() else "cpu"
    return restored


def load_complete_package(name):
    package = _package(name)
    if not package.is_dir() or package.is_symlink():
        raise FileNotFoundError("Package not found")

    manifest = _read_json(package / "manifest.json")
    if manifest and manifest.get("format") != "neural-lab-project":
        raise ValueError("Invalid project manifest")

    result = {
        "package": package.stem,
        "sections": manifest.get("sections", {}),
        "model": None,
        "data": None,
        "prepared_dataset": None,
        "weights_available": False,
        "training": None,
        "resume_supported": False,
    }

    try:
        result["model"] = load_model_section(name)
    except FileNotFoundError:
        pass

    data_dir = package / "data"
    data_metadata = _read_json(data_dir / "metadata.json") if data_dir.is_dir() else {}

    raw_filename = data_metadata.get("filename")
    if isinstance(raw_filename, str) and raw_filename:
        raw_path = data_dir / Path(raw_filename).name
        if raw_path.is_file():
            result["data"] = {
                "filename": raw_path.name,
                "selection": data_metadata.get("selection", {}),
                "available": True,
            }

    prepared_path = data_dir / "prepared-tensors.pt"
    if prepared_path.is_file():
        prepared = _load_prepared_tensors(prepared_path)
        prepared_id = str(uuid4())
        prepared["prepared_id"] = prepared_id
        PREPARED_DATASETS[prepared_id] = prepared

        x = prepared["X"]
        y = prepared.get("y")
        sample_shape = list(x.shape[1:])
        split_info = {
            split_name: {
                "samples": int(split.get("samples", split["X"].shape[0])),
                "input_shape": list(split["X"].shape),
                "target_shape": list(split["y"].shape) if split.get("y") is not None else None,
            }
            for split_name, split in prepared["splits"].items()
        }
        classes = prepared.get("classes")
        result["prepared_dataset"] = {
            "prepared_id": prepared_id,
            "name": prepared.get("filename") or raw_filename or package.stem,
            "task": prepared.get("task") or data_metadata.get("task", "classification"),
            "device": prepared["device"],
            "samples": int(x.shape[0]),
            "input_shape": list(x.shape),
            "sample_shape": sample_shape,
            "target_shape": list(y.shape) if y is not None else None,
            "input_dtype": str(x.dtype),
            "target_dtype": str(y.dtype) if y is not None else None,
            "input_neurons": int(x[0].numel()),
            "output_neurons": int(y.shape[-1]) if y is not None and y.ndim > 1 else int(classes or 1),
            "classes": int(classes) if isinstance(classes, int) else None,
            "has_target": y is not None,
            "preprocessing": prepared.get("preprocessing", data_metadata.get("preprocessing", {})),
            "splits": split_info,
            "split_config": prepared.get("split_config", {}),
        }
        result["data"] = {
            **(result["data"] or {}),
            "prepared_available": True,
        }

    weights_path = package / "weights" / "model.pt"
    result["weights_available"] = weights_path.is_file()

    training_path = package / "training" / "metadata.json"
    if training_path.is_file():
        training = _read_json(training_path)
        result["training"] = {
            "network": training.get("network"),
            "history": training.get("history", []),
            "events": training.get("events", []),
            "result": training.get("result"),
            "saved_at": training.get("saved_at"),
            "status": training.get("status"),
            "resume_supported": False,
        }

    if result["model"] is None and result["prepared_dataset"] is None and not result["weights_available"]:
        raise FileNotFoundError("Package contains no loadable sections")

    return result
