"""Kruskal minimum spanning tree."""

from __future__ import annotations

from collections.abc import Hashable
from typing import Generic, TypeVar

from graphkit.core.weighted import WeightedGraph

T = TypeVar("T", bound=Hashable)


class _DisjointSet(Generic[T]):
    def __init__(self, nodes: set[T]) -> None:
        self.parent = {node: node for node in nodes}
        self.rank = {node: 0 for node in nodes}

    def find(self, node: T) -> T:
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, left: T, right: T) -> bool:
        root_left = self.find(left)
        root_right = self.find(right)
        if root_left == root_right:
            return False
        if self.rank[root_left] < self.rank[root_right]:
            root_left, root_right = root_right, root_left
        self.parent[root_right] = root_left
        if self.rank[root_left] == self.rank[root_right]:
            self.rank[root_left] += 1
        return True


def kruskal(graph: WeightedGraph[T]) -> WeightedGraph[T]:
    """Return a minimum spanning forest using Kruskal's algorithm."""
    if graph.directed:
        raise ValueError("minimum spanning tree algorithms require undirected graphs")
    mst: WeightedGraph[T] = WeightedGraph()
    for node in graph.nodes:
        mst.add_node(node)
    disjoint_set = _DisjointSet(graph.nodes)
    for u, v, weight in sorted(graph.weighted_edges, key=lambda edge: edge[2]):
        if disjoint_set.union(u, v):
            mst.add_edge(u, v, weight)
    return mst
