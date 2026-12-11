# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/FH-6/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/FH-6/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## What it does

`main.py` (Python 3.13, standard library only) reads one undirected weighted
graph and writes the total weight of its minimum spanning tree — or `-1` if
the graph is disconnected, or `0` for a single-vertex graph.

- Input: the single file in `/input`, named `/input/<id>.in`. First line `n m`,
  then `m` lines `u v w` (0-based vertices, `0 <= w < 2^62`).
- Output: one line with the answer in `/output/<id>.out`.
- Exact integer arithmetic throughout (Python big ints); weights are never
  read as floats, so values up to `2^62 - 1` and totals past `2^63` stay exact.

## Algorithm

Kruskal's algorithm, tuned for speed:

- Fast input: the whole file is read as bytes and parsed with
  `map(int, data.split())`.
- Edges are `(weight, u, v)` tuples, sorted by weight.
- Union-find with iterative path halving and union by size, finds inlined in
  the main loop; the loop exits as soon as `n - 1` edges are taken.
- A graph with fewer than `n - 1` edges is answered `-1` without sorting.

## Verification

All 7 public examples pass byte-for-byte against the kit references
(`6`, `-1`, `7`, `0`, `13844065254536904701`, `-1`, and the practice test
`16852277187083699135348`). Timings on the build machine (Python 3.13.5):

- Practice test (17,600 vertices, 50,600 edges): ~0.07 s wall, startup included.
- Random connected graph (50,000 vertices, 100,000 edges): ~0.13 s wall.

## License

MIT — see [LICENSE](LICENSE).
