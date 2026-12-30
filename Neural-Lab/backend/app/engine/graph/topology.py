from collections import deque
from .schema import GraphSchema


def build_adjacency(graph: GraphSchema):
    node_ids = {node.id for node in graph.nodes}
    adjacency = {node_id: [] for node_id in node_ids}
    indegree = {node_id: 0 for node_id in node_ids}

    for edge in graph.edges:
        adjacency[edge.source].append(edge.target)
        indegree[edge.target] += 1

    return adjacency, indegree


def topological_sort(graph: GraphSchema) -> list[str]:
    adjacency, indegree = build_adjacency(graph)
    queue = deque(
        node_id for node_id in indegree if indegree[node_id] == 0
    )
    result = []

    while queue:
        current = queue.popleft()
        result.append(current)

        for target in adjacency[current]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)

    if len(result) != len(indegree):
        raise ValueError("چرخه در گراف شناسایی شد.")

    return result


def detect_cycle(graph: GraphSchema) -> bool:
    try:
        topological_sort(graph)
        return False
    except ValueError:
        return True
