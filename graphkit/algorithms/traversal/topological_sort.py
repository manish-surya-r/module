"""Topological sorting for directed acyclic graphs."""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.directed import DirectedGraph

T = TypeVar("T", bound=Hashable)


def topological_sort(graph: DirectedGraph[T]) -> list[T]:
    """Return a topological ordering of ``graph``.

    Raises:
        ValueError: If ``graph`` contains a directed cycle.
    """
    indegree = {node: 0 for node in graph.nodes}
    for _, v in graph.edges:
        indegree[v] += 1
    queue: deque[T] = deque(node for node, degree in indegree.items() if degree == 0)
    order: list[T] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.neighbors(node):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != graph.order():
        raise ValueError("graph contains a cycle")
    return order
