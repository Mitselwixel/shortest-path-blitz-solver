#!/usr/bin/env python3
"""Shortest Path Blitz: exact shortest paths, as fast as Python allows.

Grading harness (program/v1): reads the single case file
$MAKEFUN_INPUT_DIR/<id>.in (default /input) and writes one answer per
line to $MAKEFUN_OUTPUT_DIR/<id>.out (default /output).  With no input
file present it falls back to stdin -> stdout, which is how it is run
locally.  Input format either way:

    N M Q
    M lines: u v w   (directed edge u -> v, integer weight w >= 0)
    Q lines: s t     (query)

Each answer is the exact minimum s -> t distance, or -1 if t is
unreachable from s.  Weights and answers are Python ints throughout,
so totals past 2**53 stay exact.

Speed strategy for large sparse graphs under repeated timed runs:
  * one bulk read and C-speed integer parsing (map over split),
  * adjacency built from strided slices zipped in a single pass,
    edges stored as (weight, head) tuples ready for relaxation,
  * queries grouped by source, so each distinct source costs at most
    one Dijkstra run however many targets it asks about,
  * a search stops the moment every target of its source is settled,
  * duplicate targets, s == t queries, sources with no outgoing edge
    and the no-edges case are answered without any search at all.
Standard library only.
"""

import gc
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    """Return the answer text for one case given as raw bytes."""
    if not data:
        return ""
    nums = list(map(int, data.split()))
    if len(nums) < 3:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    edge_end = 3 + 3 * m
    sources = nums[edge_end:edge_end + 2 * q:2]
    targets = nums[edge_end + 1:edge_end + 2 * q:2]

    if m == 0:
        # No edges: only a query from a node to itself can succeed.
        return "".join(
            "0\n" if s == t else "-1\n" for s, t in zip(sources, targets)
        )

    answers = [-1] * q

    # Group query indices by source; answer s == t on the spot.
    groups = {}
    for idx, (s, t) in enumerate(zip(sources, targets)):
        if s == t:
            answers[idx] = 0
        else:
            bucket = groups.get(s)
            if bucket is None:
                groups[s] = [(t, idx)]
            else:
                bucket.append((t, idx))
    del sources, targets

    if groups:
        us = nums[3:edge_end:3]
        vs = nums[4:edge_end:3]
        ws = nums[5:edge_end:3]
        del nums
        adj = [[] for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            if u != v:  # a self-loop can never shorten a path (w >= 0)
                adj[u].append((w, v))
        del us, vs, ws

        pop = heappop
        push = heappush
        for s, bucket in groups.items():
            if not adj[s]:
                continue  # nowhere to go: every target stays -1
            dist = [INF] * n
            dist[s] = 0
            heap = [(0, s)]

            if len(bucket) == 1:
                target, only_idx = bucket[0]
                while heap:
                    d, u = pop(heap)
                    if d != dist[u]:
                        continue
                    if u == target:
                        answers[only_idx] = d
                        break
                    for w, v in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            push(heap, (nd, v))
                continue

            # Dedupe this source's targets.
            want = {}
            for t, idx in bucket:
                lst = want.get(t)
                if lst is None:
                    want[t] = [idx]
                else:
                    lst.append(idx)
            remaining = len(want)
            want_pop = want.pop

            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                hit = want_pop(u, None)
                if hit is not None:
                    for idx in hit:
                        answers[idx] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for w, v in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))

    return "\n".join(map(str, answers)) + ("\n" if q else "")


def main() -> None:
    gc.disable()  # the solver builds no reference cycles; skip GC pauses
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    in_name = None
    try:
        for name in os.listdir(input_dir):
            if name.endswith(".in"):
                in_name = name
                break
    except OSError:
        in_name = None

    if in_name is None:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return

    with open(os.path.join(input_dir, in_name), "rb") as fh:
        text = solve(fh.read())
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(output_dir, in_name[:-3] + ".out")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
