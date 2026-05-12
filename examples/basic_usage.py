"""Basic GraphKit usage."""

from graphkit import Graph
from graphkit.algorithms.traversal import bfs


def main() -> None:
    graph = Graph[str]()
    graph.add_edge("A", "B")
    graph.add_edge("A", "C")

    print(bfs(graph, "A"))


if __name__ == "__main__":
    main()
