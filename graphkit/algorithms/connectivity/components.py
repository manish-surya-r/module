"""Connected components."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


def connected_components(graph: Graph[T]) -> list[set[T]]:
    """Return connected components for an undirected graph."""
    unvisited = set(graph.nodes)
    components: list[set[T]] = []
    while unvisited:
        start = unvisited.pop()
        component = {start}
        stack = [start]
        while stack:
            node = stack.pop()
            for neighbor in graph.neighbors(node):
                if neighbor in unvisited:
                    unvisited.remove(neighbor)
                    component.add(neighbor)
                    stack.append(neighbor)
        components.append(component)
    return components
