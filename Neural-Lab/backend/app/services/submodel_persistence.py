import json
import re
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[3]
SUBMODELS_ROOT = PROJECT_ROOT / "submodel"
NAME_PATTERN = re.compile(r"^[\w.-]{1,80}$", re.UNICODE)


def normalize_submodel_name(name: str) -> str:
    if not isinstance(name, str):
        raise ValueError("Invalid SubModel name")

    name = name.strip()
    if name.lower().endswith(".json"):
        name = name[:-5]

    if (
        not name
        or name in {".", ".."}
        or not NAME_PATTERN.fullmatch(name)
        or Path(name).name != name
    ):
        raise ValueError("SubModel name must contain 1 to 80 valid characters")

    return name


def _validate_architecture(payload: dict[str, Any]) -> None:
    if payload.get("format") != "neural-lab-submodel":
        raise ValueError("Invalid SubModel format")
    if payload.get("version") != 1:
        raise ValueError("Unsupported SubModel version")

    nodes = payload.get("nodes")
    edges = payload.get("edges")

    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise ValueError("Nodes and edges must be arrays")

    node_ids = set()
    for node in nodes:
        if not isinstance(node, dict):
            raise ValueError("Invalid node")
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id:
            raise ValueError("Every node must have a valid ID")
        if node_id in node_ids:
            raise ValueError("Node IDs must be unique")
        if node.get("type") != "studioNode" or not isinstance(node.get("data"), dict):
            raise ValueError("Invalid node structure")
        node_ids.add(node_id)

    for edge in edges:
        if not isinstance(edge, dict):
            raise ValueError("Invalid edge")
        if edge.get("source") not in node_ids or edge.get("target") not in node_ids:
            raise ValueError("Edge references an unknown node")


def list_submodels() -> dict[str, list[dict[str, str]]]:
    SUBMODELS_ROOT.mkdir(parents=True, exist_ok=True)
    result = []

    for path in sorted(SUBMODELS_ROOT.glob("*.json")):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            _validate_architecture(payload)
            result.append({"name": path.stem})
        except (OSError, ValueError, TypeError):
            continue

    return {"submodels": result}


def load_submodel(name: str) -> dict[str, Any]:
    safe_name = normalize_submodel_name(name)
    path = SUBMODELS_ROOT / f"{safe_name}.json"

    if not path.is_file():
        raise FileNotFoundError("SubModel not found")

    payload = json.loads(path.read_text(encoding="utf-8"))
    _validate_architecture(payload)
    return payload


def save_submodel(
    name: str,
    nodes: list[dict[str, Any]],
    edges: list[dict[str, Any]],
    overwrite: bool = False,
    input_shape: list[int] | None = None,
    output_shape: list[int] | None = None,
) -> dict[str, Any]:
    safe_name = normalize_submodel_name(name)
    SUBMODELS_ROOT.mkdir(parents=True, exist_ok=True)
    path = SUBMODELS_ROOT / f"{safe_name}.json"

    payload: dict[str, Any] = {
        "format": "neural-lab-submodel",
        "version": 1,
        "name": safe_name,
        "nodes": nodes,
        "edges": edges,
    }

    if input_shape is not None:
        payload["input_shape"] = input_shape
    if output_shape is not None:
        payload["output_shape"] = output_shape

    _validate_architecture(payload)

    if path.exists() and not overwrite:
        raise FileExistsError("SubModel already exists. Confirm overwrite.")

    serialized = json.dumps(
        payload, ensure_ascii=False, indent=2, allow_nan=False
    )

    temporary = path.with_name(path.name + ".tmp")
    try:
        temporary.write_text(serialized, encoding="utf-8")
        if overwrite:
            temporary.replace(path)
        else:
            temporary.rename(path)
    finally:
        if temporary.exists():
            temporary.unlink()

    return {"name": safe_name, "file": path.name, "format": payload["format"]}