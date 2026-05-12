"""Bellman-Ford shortest paths."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.weighted import WeightedGraph

T = TypeVar("T", bound=Hashable)


def bellman_ford(graph: WeightedGraph[T], source: T) -> dict[T, float]:
    """Return shortest distances from ``source`` and detect negative cycles."""
    if source not in graph:
        raise KeyError(source)
    distances = {node: float("inf") for node in graph.nodes}
    distances[source] = 0.0
    edges = list(graph.weighted_edges)
    if not graph.directed:
        edges = [(u, v, w) for u, v, w in edges] + [(v, u, w) for u, v, w in edges]
    for _ in range(max(graph.order() - 1, 0)):
        updated = False
        for u, v, weight in edges:
            if distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
                updated = True
        if not updated:
            break
    for u, v, weight in edges:
        if distances[u] + weight < distances[v]:
            raise ValueError("graph contains a negative-weight cycle")
    return distances
