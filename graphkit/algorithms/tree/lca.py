"""Lowest common ancestor for rooted trees."""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.tree import Tree

T = TypeVar("T", bound=Hashable)


def lowest_common_ancestor(tree: Tree[T], root: T, left: T, right: T) -> T:
    """Return the lowest common ancestor of two nodes in a rooted tree."""
    for node in (root, left, right):
        if node not in tree:
            raise KeyError(node)
    parent: dict[T, T | None] = {root: None}
    queue: deque[T] = deque([root])
    while queue:
        node = queue.popleft()
        for neighbor in tree.neighbors(node):
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)
    ancestors: set[T] = set()
    current: T | None = left
    while current is not None:
        ancestors.add(current)
        current = parent[current]
    current = right
    while current not in ancestors:
        next_node = parent[current]
        if next_node is None:
            raise ValueError("nodes do not share an ancestor")
        current = next_node
    return current
