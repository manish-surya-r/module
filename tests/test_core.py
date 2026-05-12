from graphkit import DirectedGraph, Graph, Tree, WeightedGraph


def test_graph_adds_undirected_edges() -> None:
    graph = Graph[str]()
    graph.add_edge("A", "B")

    assert graph.has_edge("A", "B")
    assert graph.has_edge("B", "A")
    assert graph.order() == 2
    assert graph.size() == 1


def test_directed_graph_tracks_direction() -> None:
    graph = DirectedGraph[str]([("A", "B")])

    assert graph.has_edge("A", "B")
    assert not graph.has_edge("B", "A")
    assert graph.in_degree("B") == 1


def test_weighted_graph_stores_weights() -> None:
    graph = WeightedGraph[str]()
    graph.add_edge("A", "B", 2.5)

    assert graph.weight("A", "B") == 2.5
    assert graph.weight("B", "A") == 2.5


def test_tree_rejects_cycles() -> None:
    tree = Tree[str]([("A", "B"), ("B", "C")])

    assert tree.validate()
    try:
        tree.add_edge("C", "A")
    except ValueError:
        pass
    else:
        raise AssertionError("Tree accepted a cycle")
