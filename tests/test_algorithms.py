import pytest

from graphkit import DirectedGraph, Graph, Tree, WeightedGraph
from graphkit.algorithms.connectivity import (
    connected_components,
    strongly_connected_components,
)
from graphkit.algorithms.cycles import has_cycle
from graphkit.algorithms.minimum_spanning_tree import kruskal, prim
from graphkit.algorithms.shortest_path import bellman_ford, dijkstra, floyd_warshall
from graphkit.algorithms.traversal import bfs, dfs, topological_sort
from graphkit.algorithms.tree import lowest_common_ancestor, tree_diameter


def test_bfs_and_dfs_visit_reachable_nodes() -> None:
    graph = Graph[str]([("A", "B"), ("A", "C"), ("B", "D")])

    assert bfs(graph, "A")[0] == "A"
    assert set(bfs(graph, "A")) == {"A", "B", "C", "D"}
    assert set(dfs(graph, "A")) == {"A", "B", "C", "D"}


def test_shortest_path_algorithms() -> None:
    graph = WeightedGraph[str](
        [("A", "B", 1), ("B", "C", 2), ("A", "C", 5)], directed=True
    )

    assert dijkstra(graph, "A")["C"] == 3
    assert bellman_ford(graph, "A")["C"] == 3
    assert floyd_warshall(graph)["A"]["C"] == 3


def test_topological_sort_and_cycle_detection() -> None:
    dag = DirectedGraph[str]([("build", "test"), ("test", "release")])

    assert topological_sort(dag)[-1] == "release"
    assert not has_cycle(dag)

    cyclic = DirectedGraph[str]([("A", "B"), ("B", "A")])
    assert has_cycle(cyclic)
    with pytest.raises(ValueError):
        topological_sort(cyclic)


def test_connectivity_algorithms() -> None:
    graph = Graph[str]([("A", "B"), ("C", "D")])
    assert {frozenset(c) for c in connected_components(graph)} == {
        frozenset({"A", "B"}),
        frozenset({"C", "D"}),
    }

    directed = DirectedGraph[str]([("A", "B"), ("B", "A"), ("B", "C")])
    assert {frozenset(c) for c in strongly_connected_components(directed)} == {
        frozenset({"A", "B"}),
        frozenset({"C"}),
    }


def test_minimum_spanning_tree_algorithms() -> None:
    graph = WeightedGraph[str]([("A", "B", 1), ("B", "C", 2), ("A", "C", 4)])

    assert kruskal(graph).size() == 2
    assert prim(graph, "A").size() == 2
    assert sum(weight for _, _, weight in kruskal(graph).weighted_edges) == 3


def test_tree_algorithms() -> None:
    tree = Tree[str]([("A", "B"), ("A", "C"), ("B", "D"), ("B", "E")])

    assert lowest_common_ancestor(tree, "A", "D", "E") == "B"
    diameter_length, diameter_path = tree_diameter(tree)
    assert diameter_length == 3
    assert len(diameter_path) == 4
