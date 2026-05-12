# Algorithms

GraphKit groups algorithms by domain:

- `graphkit.algorithms.traversal`: BFS, DFS, and topological sort.
- `graphkit.algorithms.shortest_path`: Dijkstra, Bellman-Ford, and Floyd-Warshall.
- `graphkit.algorithms.connectivity`: connected and strongly connected components.
- `graphkit.algorithms.cycles`: cycle detection.
- `graphkit.algorithms.minimum_spanning_tree`: Kruskal and Prim.
- `graphkit.algorithms.tree`: tree diameter and lowest common ancestor.

Trees are implemented as constrained graphs. Use `Tree` when you want graph behavior
with connected and acyclic invariants.
