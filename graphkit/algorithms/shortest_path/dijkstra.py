"""Dijkstra shortest paths."""

from __future__ import annotations

import heapq
from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.weighted import WeightedGraph

T = TypeVar("T", bound=Hashable)


def dijkstra(graph: WeightedGraph[T], source: T) -> dict[T, float]:
    """Return shortest distances from ``source`` for non-negative weights."""
    if source not in graph:
        raise KeyError(source)
    for _, _, weight in graph.weighted_edges:
        if weight < 0:
            raise ValueError("Dijkstra requires non-negative edge weights")
    distances = {node: float("inf") for node in graph.nodes}
    distances[source] = 0.0
    counter = 0
    heap: list[tuple[float, int, T]] = [(0.0, counter, source)]
    while heap:
        current_distance, _, node = heapq.heappop(heap)
        if current_distance > distances[node]:
            continue
        for neighbor in graph.neighbors(node):
            distance = current_distance + graph.weight(node, neighbor)
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                counter += 1
                heapq.heappush(heap, (distance, counter, neighbor))
    return distances
