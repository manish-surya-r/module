"""Strongly connected components."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.directed import DirectedGraph

T = TypeVar("T", bound=Hashable)


def strongly_connected_components(graph: DirectedGraph[T]) -> list[set[T]]:
    """Return strongly connected components using Kosaraju's algorithm."""
    visited: set[T] = set()
    order: list[T] = []

    def visit(node: T) -> None:
        visited.add(node)
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visit(neighbor)
        order.append(node)

    for node in graph.nodes:
        if node not in visited:
            visit(node)

    reversed_graph = graph.reverse()
    visited.clear()
    components: list[set[T]] = []

    def collect(node: T, component: set[T]) -> None:
        visited.add(node)
        component.add(node)
        for neighbor in reversed_graph.neighbors(node):
            if neighbor not in visited:
                collect(neighbor, component)

    for node in reversed(order):
        if node not in visited:
            component: set[T] = set()
            collect(node, component)
            components.append(component)
    return components
