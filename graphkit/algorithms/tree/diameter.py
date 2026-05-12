"""Tree diameter."""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.tree import Tree

T = TypeVar("T", bound=Hashable)


def tree_diameter(tree: Tree[T]) -> tuple[int, list[T]]:
    """Return the tree diameter length and one longest path."""
    if tree.order() == 0:
        return 0, []
    start = next(iter(tree.nodes))
    farthest, _ = _farthest(tree, start)
    other, parents = _farthest(tree, farthest)
    path = _reconstruct_path(parents, other)
    return len(path) - 1, path


def _farthest(tree: Tree[T], start: T) -> tuple[T, dict[T, T | None]]:
    parents: dict[T, T | None] = {start: None}
    distances = {start: 0}
    queue: deque[T] = deque([start])
    farthest = start
    while queue:
        node = queue.popleft()
        if distances[node] > distances[farthest]:
            farthest = node
        for neighbor in tree.neighbors(node):
            if neighbor not in parents:
                parents[neighbor] = node
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)
    return farthest, parents


def _reconstruct_path(parents: dict[T, T | None], node: T) -> list[T]:
    path: list[T] = []
    current: T | None = node
    while current is not None:
        path.append(current)
        current = parents[current]
    path.reverse()
    return path
