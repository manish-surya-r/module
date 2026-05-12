"""Tree data structure implemented as a constrained graph."""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


class Tree(Graph[T]):
    """A graph that remains connected and acyclic.

    Trees are not a separate primitive in GraphKit; they are graphs with the
    invariant ``edges = nodes - 1`` for non-empty connected components.
    """

    def __init__(self, edges: Iterable[tuple[T, T]] | None = None) -> None:
        super().__init__()
        if edges:
            for u, v in edges:
                self.add_edge(u, v)

    def add_edge(self, u: T, v: T) -> None:
        """Add an edge while preserving tree invariants.

        Raises:
            ValueError: If adding the edge would introduce a cycle or connect
                two already distinct tree components after construction.
        """
        if u == v:
            raise ValueError("self-loops are not valid tree edges")
        if u in self._adjacency and v in self._adjacency and self._path_exists(u, v):
            raise ValueError("adding this edge would create a cycle")
        if (
            self._adjacency
            and (u not in self._adjacency)
            and (v not in self._adjacency)
        ):
            raise ValueError("a Tree must remain connected")
        super().add_edge(u, v)

    def _path_exists(self, start: T, target: T) -> bool:
        visited: set[T] = set()
        stack = [start]
        while stack:
            node = stack.pop()
            if node == target:
                return True
            if node in visited:
                continue
            visited.add(node)
            stack.extend(self._adjacency[node] - visited)
        return False

    def validate(self) -> bool:
        """Return ``True`` if the graph is connected and acyclic."""
        return self.is_connected() and (
            self.order() == 0 or self.size() == self.order() - 1
        )

    @classmethod
    def from_graph(cls, graph: Graph[T]) -> Tree[T]:
        """Create a tree from an existing graph after validating invariants."""
        tree = cls()
        for node in graph.nodes:
            tree.add_node(node)
        for u, v in graph.edges:
            Graph.add_edge(tree, u, v)
        if not tree.validate():
            raise ValueError("graph is not a tree")
        return tree
