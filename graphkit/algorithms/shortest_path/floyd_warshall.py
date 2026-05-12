"""Floyd-Warshall all-pairs shortest paths."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.weighted import WeightedGraph

T = TypeVar("T", bound=Hashable)


def floyd_warshall(graph: WeightedGraph[T]) -> dict[T, dict[T, float]]:
    """Return all-pairs shortest path distances."""
    nodes = list(graph.nodes)
    distances = {
        u: {v: (0.0 if u == v else float("inf")) for v in nodes} for u in nodes
    }
    for u, v, weight in graph.weighted_edges:
        distances[u][v] = min(distances[u][v], weight)
        if not graph.directed:
            distances[v][u] = min(distances[v][u], weight)
    for k in nodes:
        for i in nodes:
            for j in nodes:
                candidate = distances[i][k] + distances[k][j]
                if candidate < distances[i][j]:
                    distances[i][j] = candidate
    return distances
