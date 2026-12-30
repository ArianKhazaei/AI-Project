from dataclasses import dataclass, field
from typing import Any


SUPPORTED_KINDS = {
    "input",
    "dense", "conv", "pool", "flatten", "dropout",
    "batchnorm", "add", "activation"
}


class GraphSchemaError(ValueError):
    pass


@dataclass(frozen=True)
class GraphNode:
    id: str
    kind: str
    params: dict[str, Any] = field(default_factory=dict)
    label: str = ""

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "GraphNode":
        if not isinstance(raw, dict):
            raise GraphSchemaError("Node باید یک object باشد.")

        node_id = raw.get("id")
        data = raw.get("data", {})
        if not isinstance(data, dict):
            raise GraphSchemaError(f"داده Node نامعتبر است: {node_id}")

        kind = data.get("kind", raw.get("kind"))
        params = data.get("params", raw.get("params", {}))
        label = data.get("label", raw.get("label", ""))

        if not isinstance(node_id, str) or not node_id.strip():
            raise GraphSchemaError("شناسه Node باید رشته غیرخالی باشد.")
        if not isinstance(kind, str) or kind not in SUPPORTED_KINDS:
            raise GraphSchemaError(f"نوع Node پشتیبانی نمی‌شود: {kind}")
        if not isinstance(params, dict):
            raise GraphSchemaError(f"پارامترهای Node باید object باشند: {node_id}")
        if not isinstance(label, str):
            raise GraphSchemaError(f"عنوان Node نامعتبر است: {node_id}")

        return cls(node_id, kind, dict(params), label)


@dataclass(frozen=True)
class GraphEdge:
    id: str
    source: str
    target: str

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "GraphEdge":
        if not isinstance(raw, dict):
            raise GraphSchemaError("Edge باید یک object باشد.")

        edge_id = raw.get("id")
        source = raw.get("source")
        target = raw.get("target")

        for name, value in (("id", edge_id), ("source", source), ("target", target)):
            if not isinstance(value, str) or not value.strip():
                raise GraphSchemaError(f"فیلد {name} در Edge نامعتبر است.")

        return cls(edge_id, source, target)


@dataclass(frozen=True)
class GraphSchema:
    nodes: tuple[GraphNode, ...]
    edges: tuple[GraphEdge, ...]

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "GraphSchema":
        if not isinstance(raw, dict):
            raise GraphSchemaError("ساختار معماری باید object باشد.")

        raw_nodes = raw.get("nodes")
        raw_edges = raw.get("edges")

        if not isinstance(raw_nodes, list) or not isinstance(raw_edges, list):
            raise GraphSchemaError("فیلدهای nodes و edges باید آرایه باشند.")

        return cls(
            tuple(GraphNode.from_dict(item) for item in raw_nodes),
            tuple(GraphEdge.from_dict(item) for item in raw_edges),
        )
