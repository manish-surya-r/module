"""Validation helpers."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


def ensure_node_exists(graph: Graph[T], node: T) -> None:
    """Raise ``KeyError`` if ``node`` is absent from ``graph``."""
    if node not in graph:
        raise KeyError(node)
