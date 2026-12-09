# Shortest Path Blitz

A fast exact shortest-path solver for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun.

![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)
![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/imusic-487/shortest-path-blitz/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/imusic-487/shortest-path-blitz/reward.svg)

## How it works

`main.py` (Python 3.13, standard library only) reads one case from `/input/<id>.in` and writes one answer per query to `/output/<id>.out`.

- Input: `N M Q`, then `M` directed edges `u v w`, then `Q` queries `s t`.
- Output: the exact minimum total weight from `s` to `t` per query, or `-1` if unreachable; `s == t` is `0`. Weights are exact integers (no floats), so totals past 2^53 stay exact.
- Dijkstra (binary heap) once per distinct query source, stopping as soon as that source's targets are all settled, with versioned distance arrays so no per-source O(N) allocation is needed.
