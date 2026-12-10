# Shortest Path Blitz

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![entry rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Mitselwixel/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![entry reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Mitselwixel/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

An entry for the [Shortest Path Blitz](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun.

Exact shortest paths on a directed graph with non-negative weights:
bidirectional Dijkstra per query when query sources are (nearly) all
distinct, otherwise one early-stopped Dijkstra per distinct source.
Node labels may be 0- or 1-based; unreachable targets answer `-1`.

## Run

```bash
python3 main.py
```

Reads every `*.in` file in `$MAKEFUN_INPUT_DIR` (default `/input`) and
writes the matching `*.out` file to `$MAKEFUN_OUTPUT_DIR` (default
`/output`). With no input files present it reads stdin and writes stdout.
Standard library only.
