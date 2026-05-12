"""Depth-first search."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


def dfs(graph: Graph[T], start: T) -> list[T]:
    """Return nodes visited by iterative depth-first search from ``start``."""
    if start not in graph:
        raise KeyError(start)
    visited: set[T] = set()
    order: list[T] = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        stack.extend(
            neighbor for neighbor in graph.neighbors(node) if neighbor not in visited
        )
    return order
