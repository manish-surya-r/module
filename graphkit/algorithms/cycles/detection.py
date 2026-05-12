"""Cycle detection for directed and undirected graphs."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


def has_cycle(graph: Graph[T]) -> bool:
    """Return ``True`` if ``graph`` contains a cycle."""
    if graph.directed:
        return _has_directed_cycle(graph)
    return _has_undirected_cycle(graph)


def _has_undirected_cycle(graph: Graph[T]) -> bool:
    visited: set[T] = set()

    def visit(node: T, parent: T | None) -> bool:
        visited.add(node)
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                if visit(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    return any(visit(node, None) for node in graph.nodes if node not in visited)


def _has_directed_cycle(graph: Graph[T]) -> bool:
    visiting: set[T] = set()
    visited: set[T] = set()

    def visit(node: T) -> bool:
        visiting.add(node)
        for neighbor in graph.neighbors(node):
            if neighbor in visiting:
                return True
            if neighbor not in visited and visit(neighbor):
                return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(visit(node) for node in graph.nodes if node not in visited)
