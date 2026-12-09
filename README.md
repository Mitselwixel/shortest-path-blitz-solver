# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Mitselwixel/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Mitselwixel/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest paths on large sparse directed graphs with
non-negative integer weights, tuned for CPU time. Entry for the
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty on make.fun.

The program reads one case — `N M Q`, then `M` directed edges `u v w`,
then `Q` queries `s t` — and writes one line per query: the exact
minimum `s -> t` distance, or `-1` when `t` is unreachable. In the
grading harness the case is `$MAKEFUN_INPUT_DIR/<id>.in` and the answers
go to `$MAKEFUN_OUTPUT_DIR/<id>.out`; locally it falls back to
stdin/stdout. Python 3.13, standard library only, exact integer
arithmetic throughout (answers past 2^53 stay exact).

How it stays fast:

- one bulk read and C-speed integer parsing (`map` over `split`),
- adjacency built from strided slices in a single pass, edges stored as
  `(weight, head)` tuples ready for relaxation,
- queries grouped by source, so each distinct source costs at most one
  Dijkstra run however many targets it asks about,
- each search stops as soon as every target of its source is settled,
- duplicate targets, `s == t` queries, sources with no outgoing edge
  and the no-edges case are answered without any search.

## Run it

```sh
python3 main.py < case.in
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
