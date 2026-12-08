"""Part 1 support-function shells; practice implementations may be reused."""

from math import isfinite


def tags_for(resource):
    """Return distinct tags; missing or None tags mean an empty set."""
    tags = resource.get("tags")
    if tags is None:
        return set()
    return set(tags)


def validate_weights(weights):
    """Reject nonnumeric, Boolean, negative or nonfinite weights with ValueError."""
    for value in weights.values():
        if type(value) not in (int, float):
            raise ValueError("weights must be finite nonnegative numbers")
        if not isfinite(value) or value < 0:
            raise ValueError("weights must be finite nonnegative numbers")


def require_limit(k):
    """Require a nonnegative integer limit, excluding Booleans; otherwise raise ValueError."""
    if type(k) is not int or k < 0:
        raise ValueError("k must be a nonnegative integer")


def validate_route_request(graph, start, goal, blocked):
    """Reject unknown endpoints, blocked names or adjacency references with ValueError."""
    if start not in graph or goal not in graph:
        raise ValueError("start and goal must be declared graph nodes")
    for node in blocked:
        if node not in graph:
            raise ValueError(f"blocked node must be declared: {node}")
    for neighbors in graph.values():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError(f"unknown graph reference: {neighbor}")
