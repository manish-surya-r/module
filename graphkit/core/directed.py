"""Directed graph data structure."""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


class DirectedGraph(Graph[T]):
    """A mutable directed graph backed by outgoing adjacency sets."""

    directed: bool = True

    def __init__(self, edges: Iterable[tuple[T, T]] | None = None) -> None:
        super().__init__(edges)

    def add_edge(self, u: T, v: T) -> None:
        """Add a directed edge from ``u`` to ``v``."""
        self.add_node(u)
        self.add_node(v)
        self._adjacency[u].add(v)

    def remove_edge(self, u: T, v: T) -> None:
        """Remove directed edge ``u -> v``."""
        if not self.has_edge(u, v):
            raise KeyError((u, v))
        self._adjacency[u].remove(v)

    @property
    def edges(self) -> set[tuple[T, T]]:
        """Return all directed edges."""
        return {(u, v) for u, neighbors in self._adjacency.items() for v in neighbors}

    def predecessors(self, node: T) -> set[T]:
        """Return nodes with edges pointing to ``node``."""
        if node not in self._adjacency:
            raise KeyError(node)
        return {u for u, neighbors in self._adjacency.items() if node in neighbors}

    def in_degree(self, node: T) -> int:
        """Return the number of incoming edges for ``node``."""
        return len(self.predecessors(node))

    def out_degree(self, node: T) -> int:
        """Return the number of outgoing edges from ``node``."""
        return self.degree(node)

    def reverse(self) -> DirectedGraph[T]:
        """Return a new graph with all edges reversed."""
        reversed_graph: DirectedGraph[T] = DirectedGraph()
        for node in self.nodes:
            reversed_graph.add_node(node)
        for u, v in self.edges:
            reversed_graph.add_edge(v, u)
        return reversed_graph
