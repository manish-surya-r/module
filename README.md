# GraphKit

GraphKit is a professional, typed Python package for graph data structures and
algorithms. It focuses entirely on graphs: trees are modeled as a special kind of
`Graph` that remains connected and acyclic rather than as a separate unrelated
structure.

## Features

- Core structures: `Graph`, `DirectedGraph`, `WeightedGraph`, and `Tree`.
- Traversal: BFS, DFS, topological sort.
- Shortest paths: Dijkstra, Bellman-Ford, Floyd-Warshall.
- Connectivity: connected components and strongly connected components.
- Cycle detection for directed and undirected graphs.
- Minimum spanning trees: Kruskal and Prim.
- Tree algorithms: lowest common ancestor and tree diameter.
- Type hints, docstrings, pytest tests, examples, and modern packaging.

## Installation

```bash
pip install graphkit
```

For local development:

```bash
pip install -e ".[dev]"
pytest
```

## Quick start

```python
from graphkit import Graph
from graphkit.algorithms.traversal import bfs

g = Graph()
g.add_edge("A", "B")

print(bfs(g, "A"))
```

## Weighted shortest paths

```python
from graphkit import WeightedGraph
from graphkit.algorithms.shortest_path import dijkstra

graph = WeightedGraph([("A", "B", 1), ("B", "C", 2)], directed=True)
print(dijkstra(graph, "A"))
```

## Project layout

```text
graphkit/
  core/
  algorithms/
  representations/
  utils/
  visualization/
tests/
examples/
docs/
```

## Publishing notes

The package uses `pyproject.toml` with Hatchling. Build distributions with:

```bash
python -m build
```

Then publish using Twine or your preferred trusted publishing workflow.
