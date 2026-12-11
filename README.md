# makefun-mst-blitz-entry

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/pck-labs/makefun-mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/pck-labs/makefun-mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast Python program that computes the total weight of a minimum spanning
tree, for the
[Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty — fastest exact solver wins. It reads the graph from `/input/<id>.in`
and writes the MST total weight (or -1 when disconnected) to
`/output/<id>.out`.

Kruskal's algorithm: the whole input is split and converted with
`map(int, ...)` in C, edges are built as `(weight, u, v)` tuples so the
built-in sort orders them by weight, and an inline union-find with path
halving and union by size picks the tree edges, stopping as soon as
`n - 1` edges are taken. Weights and the total are arbitrary-precision
Python integers, so sums past 2^63 are written in full.
