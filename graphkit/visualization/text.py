"""Text-based graph visualization outputs."""

from __future__ import annotations

from collections.abc import Hashable
from typing import TypeVar

from graphkit.core.graph import Graph

T = TypeVar("T", bound=Hashable)


def to_dot(graph: Graph[T], *, name: str = "G") -> str:
    """Return a Graphviz DOT representation of ``graph``."""
    connector = "->" if graph.directed else "--"
    kind = "digraph" if graph.directed else "graph"
    lines = [f"{kind} {name} {{"]
    for node in graph.nodes:
        lines.append(f'  "{node}";')
    for u, v in graph.edges:
        lines.append(f'  "{u}" {connector} "{v}";')
    lines.append("}")
    return "\n".join(lines)
