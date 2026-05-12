"""Weighted graph data structure."""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


class WeightedGraph(Graph[T]):
    """A mutable graph with numeric edge weights.

    The graph is undirected by default. Use ``directed=True`` to store only the
    edge direction supplied to :meth:`add_edge`.
    """

    def __init__(
        self,
        edges: Iterable[tuple[T, T, float]] | None = None,
        *,
        directed: bool = False,
    ) -> None:
        self.directed = directed
        self._adjacency: dict[T, set[T]] = {}
        self._weights: dict[tuple[T, T], float] = {}
        if edges:
            for u, v, weight in edges:
                self.add_edge(u, v, weight)

    def add_edge(self, u: T, v: T, weight: float = 1.0) -> None:
        """Add an edge with ``weight``."""
        self.add_node(u)
        self.add_node(v)
        self._adjacency[u].add(v)
        self._weights[(u, v)] = float(weight)
        if not self.directed:
            self._adjacency[v].add(u)
            self._weights[(v, u)] = float(weight)

    def remove_edge(self, u: T, v: T) -> None:
        """Remove edge ``u -> v`` and reverse edge for undirected graphs."""
        if self.directed:
            self._remove_directed_edge(u, v)
        else:
            super().remove_edge(u, v)
        self._weights.pop((u, v), None)
        if not self.directed:
            self._weights.pop((v, u), None)

    def _remove_directed_edge(self, u: T, v: T) -> None:
        if not self.has_edge(u, v):
            raise KeyError((u, v))
        self._adjacency[u].remove(v)

    def remove_node(self, node: T) -> None:
        """Remove ``node`` and all incident weighted edges."""
        if node not in self._adjacency:
            raise KeyError(node)
        affected = [edge for edge in self._weights if node in edge]
        if self.directed:
            del self._adjacency[node]
            for neighbors in self._adjacency.values():
                neighbors.discard(node)
        else:
            super().remove_node(node)
        for edge in affected:
            self._weights.pop(edge, None)

    def weight(self, u: T, v: T) -> float:
        """Return the weight of edge ``u -> v``."""
        return self._weights[(u, v)]

    @property
    def weighted_edges(self) -> set[tuple[T, T, float]]:
        """Return edges with weights.

        Undirected graphs include each edge once.
        """
        if self.directed:
            return {(u, v, weight) for (u, v), weight in self._weights.items()}
        result: set[tuple[T, T, float]] = set()
        seen: set[frozenset[T]] = set()
        for (u, v), weight in self._weights.items():
            marker = frozenset((u, v))
            if marker not in seen:
                seen.add(marker)
                result.add((u, v, weight))
        return result

    def copy(self) -> WeightedGraph[T]:
        """Return a shallow copy of this weighted graph."""
        clone: WeightedGraph[T] = WeightedGraph(directed=self.directed)
        for node in self.nodes:
            clone.add_node(node)
        for u, v, weight in self.weighted_edges:
            clone.add_edge(u, v, weight)
        return clone
