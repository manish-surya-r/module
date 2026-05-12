"""Undirected graph data structure."""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Iterator
from typing import Generic, TypeVar

T = TypeVar("T", bound=Hashable)


class Graph(Generic[T]):
    """A mutable undirected graph backed by adjacency sets.

    Nodes may be any hashable Python object. Edges are undirected by default;
    adding ``(u, v)`` also makes ``v`` adjacent to ``u``.
    """

    directed: bool = False

    def __init__(self, edges: Iterable[tuple[T, T]] | None = None) -> None:
        """Create a graph and optionally populate it with edges."""
        self._adjacency: dict[T, set[T]] = {}
        if edges:
            for u, v in edges:
                self.add_edge(u, v)

    def add_node(self, node: T) -> None:
        """Add ``node`` if it does not already exist."""
        self._adjacency.setdefault(node, set())

    def add_edge(self, u: T, v: T) -> None:
        """Add an undirected edge between ``u`` and ``v``."""
        self.add_node(u)
        self.add_node(v)
        self._adjacency[u].add(v)
        self._adjacency[v].add(u)

    def remove_node(self, node: T) -> None:
        """Remove ``node`` and all incident edges.

        Raises:
            KeyError: If ``node`` is not present.
        """
        if node not in self._adjacency:
            raise KeyError(node)
        for neighbor in tuple(self._adjacency[node]):
            self._adjacency[neighbor].discard(node)
        del self._adjacency[node]

    def remove_edge(self, u: T, v: T) -> None:
        """Remove an edge between ``u`` and ``v``.

        Raises:
            KeyError: If either endpoint or the edge is absent.
        """
        if not self.has_edge(u, v):
            raise KeyError((u, v))
        self._adjacency[u].remove(v)
        self._adjacency[v].remove(u)

    def has_node(self, node: T) -> bool:
        """Return ``True`` if ``node`` is in the graph."""
        return node in self._adjacency

    def has_edge(self, u: T, v: T) -> bool:
        """Return ``True`` if an edge exists between ``u`` and ``v``."""
        return u in self._adjacency and v in self._adjacency[u]

    def neighbors(self, node: T) -> set[T]:
        """Return a copy of the neighbors for ``node``.

        Raises:
            KeyError: If ``node`` is not present.
        """
        return set(self._adjacency[node])

    @property
    def nodes(self) -> set[T]:
        """Return a copy of all nodes."""
        return set(self._adjacency)

    @property
    def edges(self) -> set[tuple[T, T]]:
        """Return all unique undirected edges."""
        result: set[tuple[T, T]] = set()
        seen: set[frozenset[T]] = set()
        for u, neighbors in self._adjacency.items():
            for v in neighbors:
                marker = frozenset((u, v))
                if marker not in seen:
                    seen.add(marker)
                    result.add((u, v))
        return result

    def degree(self, node: T) -> int:
        """Return the degree of ``node``."""
        return len(self._adjacency[node])

    def order(self) -> int:
        """Return the number of nodes."""
        return len(self._adjacency)

    def size(self) -> int:
        """Return the number of edges."""
        return len(self.edges)

    def is_connected(self) -> bool:
        """Return ``True`` if every node is reachable from every other node."""
        if not self._adjacency:
            return True
        start = next(iter(self._adjacency))
        visited = {start}
        queue: deque[T] = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in self._adjacency[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return len(visited) == len(self._adjacency)

    def copy(self) -> Graph[T]:
        """Return a shallow copy of this graph."""
        clone = self.__class__()
        for node in self.nodes:
            clone.add_node(node)
        for u, v in self.edges:
            clone.add_edge(u, v)
        return clone

    def __contains__(self, node: object) -> bool:
        return node in self._adjacency

    def __iter__(self) -> Iterator[T]:
        return iter(self._adjacency)

    def __len__(self) -> int:
        return self.order()

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(nodes={self.order()}, edges={self.size()})"
