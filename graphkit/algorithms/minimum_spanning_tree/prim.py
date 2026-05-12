"""Prim minimum spanning tree."""

from __future__ import annotations

import heapq
from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.weighted import WeightedGraph

T = TypeVar("T", bound=Hashable)


def prim(graph: WeightedGraph[T], start: T | None = None) -> WeightedGraph[T]:
    """Return a minimum spanning tree for a connected weighted graph."""
    if graph.directed:
        raise ValueError("minimum spanning tree algorithms require undirected graphs")
    if graph.order() == 0:
        return WeightedGraph()
    start = next(iter(graph.nodes)) if start is None else start
    if start not in graph:
        raise KeyError(start)
    mst: WeightedGraph[T] = WeightedGraph()
    for node in graph.nodes:
        mst.add_node(node)
    visited = {start}
    counter = 0
    heap: list[tuple[float, int, T, T]] = []
    for neighbor in graph.neighbors(start):
        counter += 1
        heap.append((graph.weight(start, neighbor), counter, start, neighbor))
    heapq.heapify(heap)
    while heap and len(visited) < graph.order():
        weight, _, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst.add_edge(u, v, weight)
        for neighbor in graph.neighbors(v):
            if neighbor not in visited:
                counter += 1
                heapq.heappush(heap, (graph.weight(v, neighbor), counter, v, neighbor))
    if len(visited) != graph.order():
        raise ValueError("Prim requires a connected graph")
    return mst
