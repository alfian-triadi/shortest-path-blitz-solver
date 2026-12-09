# Shortest Path Blitz Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/alfian-triadi/shortest-path-blitz-solver/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/alfian-triadi/shortest-path-blitz-solver/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

`main.py` (Python 3.13, standard library only) reads one case from
`/input/<id>.in` — `N M Q`, then `M` directed edges `u v w` with
non-negative integer weights, then `Q` queries `s t` — and writes one
answer per query to `/output/<id>.out`: the exact minimum total weight
of a directed path from `s` to `t`, or `-1` when `t` is unreachable.

## Approach

- Queries are grouped by source, so each distinct source costs one
  binary-heap Dijkstra search instead of one search per query.
- Each search stops as soon as every target asked from that source has
  been settled, never exploring past the last needed target.
- Distances are exact Python integers, so path totals past 2^53 stay
  exact; zero-weight edges, parallel edges, self-loops and repeated
  queries are all handled.
- When `Q` is large, repeated query pairs are deduplicated before
  grouping, so a case built from a few repeated pairs stays cheap.
- Parsing is a single `map(int, data.split())` pass and the distance
  array is reset only at touched nodes, keeping per-source overhead
  proportional to the source's reach rather than to `N`.
