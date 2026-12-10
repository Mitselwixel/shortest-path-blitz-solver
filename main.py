"""Shortest Path Blitz solver.

Input:  N M Q, then M directed edges "u v w" (non-negative weights),
        then Q queries "s t".  Node labels may be 0- or 1-based.
Output: exact shortest distance per query, or -1 when unreachable.

Strategy: bidirectional Dijkstra per query when sources are (nearly)
all distinct; otherwise one Dijkstra per distinct source, early-stopped
once every target for that source has been settled.
"""
import os
import sys
from heapq import heappop, heappush

INF = 10 ** 30


def dijkstra(adj, size, source, targets):
    """Distances from source to each node in targets (early stop)."""
    dist = [INF] * size
    dist[source] = 0
    heap = [(0, source)]
    remaining = len(targets)
    found = {}
    if source in targets:
        found[source] = 0
        remaining -= 1
        if remaining == 0:
            return found
    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        if u in targets and u not in found:
            found[u] = d
            remaining -= 1
            if remaining == 0:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    return found


def bidirectional(adj, radj, size, s, t):
    """Exact s->t distance via bidirectional Dijkstra, or -1."""
    if s == t:
        return 0
    dist_f = [INF] * size
    dist_b = [INF] * size
    dist_f[s] = 0
    dist_b[t] = 0
    heap_f = [(0, s)]
    heap_b = [(0, t)]
    best = INF
    while heap_f and heap_b:
        # Drop stale heap tops so the termination bound uses live minima.
        while heap_f and heap_f[0][0] != dist_f[heap_f[0][1]]:
            heappop(heap_f)
        while heap_b and heap_b[0][0] != dist_b[heap_b[0][1]]:
            heappop(heap_b)
        if not heap_f or not heap_b:
            break
        if heap_f[0][0] + heap_b[0][0] >= best:
            break
        # Expand whichever frontier currently reaches less far.
        if heap_f[0][0] <= heap_b[0][0]:
            d, u = heappop(heap_f)
            if d != dist_f[u]:
                continue
            if d + dist_b[u] < best:
                best = d + dist_b[u]
            for v, w in adj[u]:
                nd = d + w
                if nd < dist_f[v]:
                    dist_f[v] = nd
                    heappush(heap_f, (nd, v))
                    if nd + dist_b[v] < best:
                        best = nd + dist_b[v]
        else:
            d, u = heappop(heap_b)
            if d != dist_b[u]:
                continue
            if d + dist_f[u] < best:
                best = d + dist_f[u]
            for v, w in radj[u]:
                nd = d + w
                if nd < dist_b[v]:
                    dist_b[v] = nd
                    heappush(heap_b, (nd, v))
                    if nd + dist_f[v] < best:
                        best = nd + dist_f[v]
    return -1 if best >= INF else best


def solve_bytes(raw):
    data = list(map(int, raw.split()))
    if len(data) < 3:
        return ""
    n, m, q = data[0], data[1], data[2]
    edges = data[3:3 + 3 * m]
    queries = data[3 + 3 * m:3 + 3 * m + 2 * q]
    # Labels may be 0- or 1-based: size covers either without relabelling.
    size = n + 1
    if edges:
        size = max(size, max(edges[0::3] + edges[1::3]) + 1)
    if queries:
        size = max(size, max(queries) + 1)
    by_source = {}
    for i in range(0, len(queries) - 1, 2):
        by_source.setdefault(queries[i], []).append(queries[i + 1])
    # Bidirectional per query when sources are (nearly) all distinct.
    use_bidir = q > 0 and len(by_source) * 2 >= q
    adj = [[] for _ in range(size)]
    radj = [[] for _ in range(size)] if use_bidir else None
    for i in range(0, len(edges) - 2, 3):
        u, v, w = edges[i], edges[i + 1], edges[i + 2]
        adj[u].append((v, w))
        if use_bidir:
            radj[v].append((u, w))
    answers = {}
    if use_bidir:
        for i in range(0, len(queries) - 1, 2):
            pair = (queries[i], queries[i + 1])
            if pair not in answers:
                answers[pair] = bidirectional(adj, radj, size, pair[0], pair[1])
    else:
        for source, targets in by_source.items():
            found = dijkstra(adj, size, source, set(targets))
            for target in targets:
                answers[(source, target)] = found.get(target, -1)
    return "\n".join(
        str(answers[(queries[i], queries[i + 1])])
        for i in range(0, len(queries) - 1, 2)
    )


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(names):
            with open(os.path.join(in_dir, name), "rb") as fh:
                text = solve_bytes(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(text + "\n" if text else text)
    else:
        text = solve_bytes(sys.stdin.buffer.read())
        if text:
            sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main()
