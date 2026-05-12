"""Adjacency-list representation helpers."""

from __future__ import annotations

from collections.abc import Hashable, Mapping, Set
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


def to_adjacency_dict(graph: Graph[T]) -> dict[T, set[T]]:
    """Convert a graph to an adjacency dictionary copy."""
    return {node: graph.neighbors(node) for node in graph.nodes}


def from_adjacency_dict(adjacency: Mapping[T, Set[T]]) -> Graph[T]:
    """Build an undirected graph from an adjacency dictionary."""
    graph: Graph[T] = Graph()
    for node, neighbors in adjacency.items():
        graph.add_node(node)
        for neighbor in neighbors:
            graph.add_edge(node, neighbor)
    return graph
