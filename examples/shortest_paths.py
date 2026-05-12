"""Shortest-path example."""

from graphkit import WeightedGraph
from graphkit.algorithms.shortest_path import dijkstra


def main() -> None:
    graph = WeightedGraph[str](
        [("A", "B", 4), ("A", "C", 1), ("C", "B", 2), ("B", "D", 1)],
        directed=True,
    )
    print(dijkstra(graph, "A"))


if __name__ == "__main__":
    main()
