"""Breadth-first search."""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


def bfs(graph: Graph[T], start: T) -> list[T]:
    """Return nodes visited by breadth-first search from ``start``."""
    if start not in graph:
        raise KeyError(start)
    visited = {start}
    order: list[T] = []
    queue: deque[T] = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order
