import json
import re
import shutil
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

import torch

from app.engine.model_builder import build_model
from app.services.dataset_detector import detect_format
from app.services.model_export import import_trained_model
from app.services.training_jobs import TRAINING_JOBS, _JOBS_LOCK

PROJECT_ROOT = Path(__file__).resolve().parents[3]
SAVES_ROOT = PROJECT_ROOT / "saves"
NAME_PATTERN = re.compile(r"^[\w.-]{1,80}$", re.UNICODE)


def _package(name):
    if not isinstance(name, str):
        raise ValueError("Invalid package name")
    name = name.strip()
    if name.lower().endswith(".ailab"):
        name = name[:-6]
    if not NAME_PATTERN.fullmatch(name):
        raise ValueError("Invalid package name")
    if name in (".", ".."):
        raise ValueError("Invalid package name")
    return SAVES_ROOT / f"{name}.ailab"


def _replace_section(section, overwrite):
    if section.exists() and not overwrite:
        raise FileExistsError("Section already exists. Confirm overwrite.")
    section.parent.mkdir(parents=True, exist_ok=True)
    temporary = section.with_name(section.name + ".tmp")
    shutil.rmtree(temporary, ignore_errors=True)
    temporary.mkdir(parents=True)
    return temporary


def _commit_section(temporary, section):
    backup = section.with_name(section.name + ".bak")
    shutil.rmtree(backup, ignore_errors=True)

    if section.exists():
        section.rename(backup)

    try:
        temporary.rename(section)
    except Exception:
        if backup.exists():
            backup.rename(section)
        raise
    else:
        shutil.rmtree(backup, ignore_errors=True)

def _write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


def _update_manifest(package, section):
    manifest_path = package / "manifest.json"
    now = datetime.now(timezone.utc).isoformat()

    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        manifest = {
            "format": "neural-lab-project",
            "version": 1,
            "created_at": now,
            "sections": {}
        }

    if manifest.get("format") != "neural-lab-project":
        raise ValueError("Invalid project manifest")

    manifest["updated_at"] = now
    manifest.setdefault("sections", {})[section] = True

    temporary = manifest_path.with_name("manifest.json.tmp")
    _write_json(temporary, manifest)
    temporary.replace(manifest_path)


def list_model_packages():
    SAVES_ROOT.mkdir(parents=True, exist_ok=True)
    packages = []

    for package in sorted(SAVES_ROOT.glob("*.ailab")):
        if not package.is_dir():
            continue

        manifest_path = package / "manifest.json"
        manifest = {}
        if manifest_path.is_file():
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                manifest = {}

        model_dir = package / "model"
        has_model = (
            (model_dir / "architecture.json").is_file()
            or (model_dir / "model.json").is_file()
            or (package / "model.json").is_file()
        )

        packages.append({
            "name": package.name[:-6],
            "sections": manifest.get("sections", {}),
            "has_model": has_model,
            "legacy": not model_dir.is_dir() and (package / "model.json").is_file()
        })

    return {"packages": packages}

def save_model_section(name, config, overwrite=False):
    if not isinstance(config, dict):
        raise ValueError("Invalid model configuration")

    is_graph = (
        config.get("format") == "ailab"
        and config.get("version") == 1
        and isinstance(config.get("nodes"), list)
        and isinstance(config.get("edges"), list)
    )

    if not is_graph:
        if config.get("architecture") != "MLP":
            raise ValueError("Unsupported model architecture")
        build_model(config)

    package = _package(name)
    section = package / "model"
    temporary = _replace_section(section, overwrite)

    try:
        if is_graph:
            payload = config
            filename = "architecture.json"
        else:
            payload = {
                "format": "neural-lab-config",
                "version": 1,
                "exported_at": datetime.now(timezone.utc).isoformat(),
                "config": config,
            }
            filename = "model.json"

        _write_json(temporary / filename, payload)

        if not is_graph:
            (temporary / "model.py").write_text(
                _python_source(config), encoding="utf-8"
            )
            _write_json(temporary / "model.ipynb", _notebook_source())

        _commit_section(temporary, section)
        _update_manifest(package, "model")

    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise

    return {
        "package": name,
        "section": "model",
        "format": "ailab-graph" if is_graph else "MLP",
        "files": [filename]
    }

def load_model_section(name):
    section = _package(name) / "model"
    graph_path = section / "architecture.json"
    config_path = section / "model.json"

    if graph_path.is_file():
        payload = json.loads(
            graph_path.read_text(encoding="utf-8")
        )

        if (
            payload.get("format") != "ailab"
            or payload.get("version") != 1
            or not isinstance(payload.get("nodes"), list)
            or not isinstance(payload.get("edges"), list)
        ):
            raise ValueError("Invalid architecture package")

        return payload

    if config_path.is_file():
        payload = json.loads(
            config_path.read_text(encoding="utf-8")
        )

        if (
            payload.get("format") != "neural-lab-config"
            or payload.get("version") != 1
        ):
            raise ValueError("Invalid model configuration")

        build_model(payload.get("config"))
        return payload

    # Backward compatibility: older .ailab folders stored model.json
    # directly in the package root.
    legacy_path = _package(name) / "model.json"
    if legacy_path.is_file():
        payload = json.loads(legacy_path.read_text(encoding="utf-8"))
        if isinstance(payload, dict) and payload.get("format") == "neural-lab-config":
            build_model(payload.get("config"))
            return payload
        if isinstance(payload, dict) and payload.get("architecture") == "MLP":
            build_model(payload)
            return {
                "format": "neural-lab-config",
                "version": 1,
                "config": payload,
                "legacy": True
            }

    raise FileNotFoundError("Model section not found")

def save_data_section(name, filename, content, selection, overwrite=False):
    if not content or len(content) > 100 * 1024 * 1024:
        raise ValueError("Dataset must be between 1 byte and 100 MB")
    filename = Path(filename).name
    detect_format(filename)
    if not isinstance(selection, dict):
        raise ValueError("Invalid dataset selection")

    section = _package(name) / "data"
    temporary = _replace_section(section, overwrite)
    try:
        (temporary / filename).write_bytes(content)
        metadata = {
            "filename": filename,
            "selection": selection,
            "saved_at": datetime.now(timezone.utc).isoformat(),
        }
        (temporary / "metadata.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        _commit_section(temporary, section)
        _update_manifest(section.parent, "data")
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise
    return {"package": name, "section": "data", "filename": filename}


def load_data_section(name):
    section = _package(name) / "data"
    metadata_path = section / "metadata.json"
    if not metadata_path.is_file():
        raise FileNotFoundError("Data section not found")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    filename = metadata.get("filename", "")
    path = section / Path(filename).name
    if not path.is_file():
        raise FileNotFoundError("Dataset file not found")
    return path, metadata


def save_weights_section(name, config, job_id, overwrite=False):
    if not job_id:
        raise ValueError("A completed training job is required")
    if not isinstance(config, dict):
        raise ValueError("Invalid model configuration")

    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is None:
            raise KeyError("Training job not found")
        if job.get("status") != "completed" or not job.get("result"):
            raise ValueError("Training job is not completed")

        result = job["result"]
        model = result.get("model")
        if model is None or not callable(getattr(model, "state_dict", None)):
            raise ValueError("Trained model weights are unavailable")

        trained_config = deepcopy(job.get("network") or {})
        requested_config = deepcopy(config)
        trained_config.pop("training", None)
        requested_config.pop("training", None)
        if trained_config != requested_config:
            raise ValueError("Training configuration does not match the completed job")

        state_dict = {
            key: value.detach().to(device="cpu").clone()
            for key, value in model.state_dict().items()
        }
        if not state_dict:
            raise ValueError("The trained model has no parameters to save")

        checkpoint = {
            "format_version": 1,
            "architecture": str(config.get("architecture", "MLP")),
            "task": config.get("task"),
            "model_config": deepcopy(config),
            "model_state_dict": state_dict,
            "training": {
                "history": deepcopy(job.get("history", [])),
                "epochs_completed": result.get("epochs_completed"),
                "samples_trained": result.get("samples_trained"),
                "validation_samples": result.get("validation_samples"),
                "loss": result.get("loss"),
                "device": result.get("device"),
                "config": deepcopy(result.get("config", {})),
            },
            "metadata": {
                "job_id": job_id,
                "saved_at": datetime.now(timezone.utc).isoformat(),
                "framework": "PyTorch",
                "weights_device": "cpu",
            },
        }

    section = _package(name) / "weights"
    # New projects create an empty weights directory; allow the first save
    # without treating that empty directory as an existing checkpoint.
    if section.is_dir() and not overwrite and any(section.iterdir()):
        raise FileExistsError("Weights already exist. Confirm overwrite.")
    temporary = _replace_section(section, overwrite=True)
    try:
        torch.save(checkpoint, temporary / "model.pt")
        _commit_section(temporary, section)
        _update_manifest(section.parent, "weights")
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise
    return {
        "package": name,
        "section": "weights",
        "file": "model.pt",
        "architecture": checkpoint["architecture"],
        "parameters": len(state_dict),
        "epochs_completed": checkpoint["training"]["epochs_completed"],
    }

def load_weights_section(name):
    path = _package(name) / "weights" / "model.pt"
    if not path.is_file():
        raise FileNotFoundError("Weights section not found")
    return import_trained_model(path.read_bytes())



def save_complete_package(name, config, job_id, overwrite=False):
    """Persist architecture, prepared tensors, trained weights and run metadata."""
    if not job_id:
        raise ValueError("A completed training job is required for a complete package")

    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is None:
            raise KeyError("Training job not found")
        if job.get("status") != "completed" or not isinstance(job.get("result"), dict):
            raise ValueError("Training job is not completed")
        result = job["result"]
        model = result.get("model")
        prepared_id = job.get("prepared_id")
        from app.services.dataset_preparer import PREPARED_DATASETS
        prepared = PREPARED_DATASETS.get(prepared_id)
        if model is None:
            raise ValueError("Trained model is unavailable")
        if prepared is None:
            raise ValueError("Prepared dataset is no longer available")
        state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
        dataset = {}
        for key, value in prepared.items():
            if isinstance(value, torch.Tensor):
                dataset[key] = value.detach().cpu().clone()
            elif key == "splits" and isinstance(value, dict):
                dataset[key] = {split: {k: (v.detach().cpu().clone() if isinstance(v, torch.Tensor) else deepcopy(v)) for k, v in part.items()} for split, part in value.items()}
            else:
                dataset[key] = deepcopy(value)
        training = {
            "job_id": job_id, "status": job.get("status"),
            "network": deepcopy(job.get("network")),
            "history": deepcopy(job.get("history", [])),
            "events": deepcopy(job.get("events", [])),
            "result": {k: deepcopy(v) for k, v in result.items() if k != "model"},
            "saved_at": datetime.now(timezone.utc).isoformat(),
            "resume_supported": False,
        }

    package = _package(name)
    package.mkdir(parents=True, exist_ok=True)
    existing = [package / section for section in ("model", "data", "weights", "training")]
    if not overwrite and any(path.exists() for path in existing):
        raise FileExistsError("Package sections already exist. Confirm overwrite.")

    # Stage all sections first; each section is committed only after serialization succeeds.
    staged = {}
    try:
        model_tmp = _replace_section(package / "model", overwrite)
        staged["model"] = model_tmp
        is_graph = config.get("format") == "ailab" and config.get("version") == 1
        if is_graph:
            _write_json(model_tmp / "architecture.json", config)
        else:
            _write_json(model_tmp / "model.json", {"format": "neural-lab-config", "version": 1, "config": config})

        data_tmp = _replace_section(package / "data", overwrite)
        staged["data"] = data_tmp
        torch.save(dataset, data_tmp / "prepared-tensors.pt")
        _write_json(data_tmp / "metadata.json", {"format_version": 1, "prepared_id": prepared_id, "filename": prepared.get("filename"), "task": prepared.get("task"), "preprocessing": prepared.get("preprocessing", []), "classes": prepared.get("classes"), "contains_prepared_tensors": True})

        weights_tmp = _replace_section(package / "weights", overwrite)
        staged["weights"] = weights_tmp
        torch.save({"format_version": 1, "model_config": config, "model_state_dict": state, "framework": "PyTorch"}, weights_tmp / "model.pt")

        training_tmp = _replace_section(package / "training", overwrite)
        staged["training"] = training_tmp
        _write_json(training_tmp / "metadata.json", training)

        for section in ("model", "data", "weights", "training"):
            _commit_section(staged[section], package / section)
        for section in ("model", "data", "weights", "training"):
            _update_manifest(package, section)
    except Exception:
        for temp in staged.values():
            shutil.rmtree(temp, ignore_errors=True)
        raise

    return {"package": name, "sections": ["model", "data", "weights", "training"], "job_id": job_id, "resume_supported": False}

def _python_source(config):
    config_json = json.dumps(config, ensure_ascii=False, indent=2)
    return '''"""Generated by Neural Lab. Requires PyTorch."""
import json
import torch
from torch import nn

MODEL_CONFIG = json.loads(r"""''' + config_json.replace('"""', r'\"\"\"') + '''""")

def build_model(config=None):
    config = config or MODEL_CONFIG
    activations = {
        "relu": nn.ReLU, "sigmoid": nn.Sigmoid, "tanh": nn.Tanh,
        "gelu": nn.GELU, "leaky_relu": nn.LeakyReLU,
        "softmax": lambda: nn.Softmax(dim=-1), "none": nn.Identity,
    }
    modules = []
    previous = None
    for element in config["layers"]:
        if element["kind"] == "layer":
            if element["type"] == "input":
                previous = element["neurons"]
            else:
                modules.append(nn.Linear(previous, element["neurons"]))
                previous = element["neurons"]
        elif element["kind"] == "activation":
            modules.append(activations[element["activation"]]())
    return nn.Sequential(*modules)

if __name__ == "__main__":
    print(build_model())
'''


def _notebook_source():
    return {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": ["# Neural Lab Model"]},
            {"cell_type": "code", "execution_count": None, "metadata": {},
             "outputs": [], "source": ["from model import build_model\n", "model = build_model()\n", "print(model)"]},
        ],
        "metadata": {"kernelspec": {
            "display_name": "Python 3", "language": "python", "name": "python3"
        }},
        "nbformat": 4,
        "nbformat_minor": 5,
    }

