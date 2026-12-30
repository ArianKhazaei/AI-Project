from collections import Counter

from .schema import GraphSchema, GraphSchemaError
from .topology import topological_sort
from .shapes import infer_shapes, ShapeInferenceError, _validate_node_params


class GraphValidationError(ValueError):
    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__("; ".join(self.errors))


def validate_graph(raw_graph, input_shape=None):
    errors = []

    try:
        graph = (
            raw_graph
            if isinstance(raw_graph, GraphSchema)
            else GraphSchema.from_dict(raw_graph)
        )
    except (GraphSchemaError, TypeError, ValueError) as exc:
        raise GraphValidationError([str(exc)]) from exc

    node_ids = [node.id for node in graph.nodes]
    edge_ids = [edge.id for edge in graph.edges]

    for node_id, count in Counter(node_ids).items():
        if count > 1:
            errors.append(f"شناسه Node تکراری است: {node_id}")

    for edge_id, count in Counter(edge_ids).items():
        if count > 1:
            errors.append(f"شناسه Edge تکراری است: {edge_id}")

    if errors:
        raise GraphValidationError(errors)

    known = set(node_ids)
    seen_pairs = set()

    for edge in graph.edges:
        if edge.source not in known:
            errors.append(f"مبدأ Edge وجود ندارد: {edge.id}")
        if edge.target not in known:
            errors.append(f"مقصد Edge وجود ندارد: {edge.id}")
        if edge.source == edge.target:
            errors.append(f"Self-edge مجاز نیست: {edge.id}")

        pair = (edge.source, edge.target)
        if pair in seen_pairs:
            errors.append(
                f"اتصال تکراری است: {edge.source} -> {edge.target}"
            )
        seen_pairs.add(pair)

    if errors:
        raise GraphValidationError(errors)

    try:
        order = topological_sort(graph)
    except ValueError as exc:
        raise GraphValidationError([str(exc)]) from exc

    incoming = {node_id: 0 for node_id in node_ids}
    outgoing = {node_id: 0 for node_id in node_ids}

    for edge in graph.edges:
        incoming[edge.target] += 1
        outgoing[edge.source] += 1

    for node in graph.nodes:
        try:
            _validate_node_params(node)
        except (ShapeInferenceError, ValueError, TypeError) as exc:
            errors.append(str(exc))

        if node.kind == "add" and incoming[node.id] < 2:
            errors.append(f"Add باید حداقل دو ورودی داشته باشد: {node.id}")

        if incoming[node.id] > 1 and node.kind != "add":
            errors.append(
                f"چند ورودی فقط برای Add مجاز است: {node.id}"
            )

    shape_result = None

    if input_shape is not None:
        try:
            shape_result = infer_shapes(graph, input_shape)
        except (ShapeInferenceError, ValueError, TypeError) as exc:
            errors.append(str(exc))
    elif any(
        incoming[node.id] == 0 and "input_shape" not in node.params
        for node in graph.nodes
    ):
        # اعتبارسنجی ساختاری بدون ورودی Shape مجاز است.
        # Shape inference در این حالت اجرا نمی‌شود.
        pass

    errors = list(dict.fromkeys(errors))
    if errors:
        raise GraphValidationError(errors)

    return {
        "valid": True,
        "node_count": len(graph.nodes),
        "edge_count": len(graph.edges),
        "execution_order": order,
        "input_nodes": [key for key in node_ids if incoming[key] == 0],
        "output_nodes": [key for key in node_ids if outgoing[key] == 0],
        "isolated_nodes": [
            key for key in node_ids
            if incoming[key] == 0 and outgoing[key] == 0
        ],
        "shapes": shape_result,
    }

