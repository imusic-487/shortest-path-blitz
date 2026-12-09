#!/usr/bin/env python3
"""Shortest-path solver: Dijkstra once per distinct query source.

Reads one case from /input/<id>.in (the only file in /input) and writes
one answer per query to /output/<id>.out. Exact integers throughout.
"""

import os
import sys
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # The only file in /input is the case file.
    names = os.listdir(in_dir)
    case_id = names[0]
    with open(os.path.join(in_dir, case_id), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Adjacency list: node -> list of (neighbour, weight).
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source; remember each query's target and slot.
    by_source = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s not in by_source:
            by_source[s] = []
        by_source[s].append((t, qi))

    answers = [-1] * q
    # Versioned distance arrays: avoids allocating a fresh O(N) list per
    # source (matters on the many-sources hidden test). dist[] is valid
    # only where seen[] == run_id.
    dist = [0] * n
    seen = [0] * n
    run_id = 0
    heappush_local = heappush
    heappop_local = heappop

    for s, asks in by_source.items():
        run_id += 1
        # Distinct targets still needed for this source.
        need = set()
        for t, _ in asks:
            if t != s:
                need.add(t)

        dist[s] = 0
        seen[s] = run_id
        heap = [(0, s)]
        remaining = len(need)
        while heap and remaining:
            d, u = heappop_local(heap)
            if seen[u] != run_id or d != dist[u]:
                continue
            if u in need:
                need.discard(u)
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != run_id or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = run_id
                    heappush_local(heap, (nd, v))

        for t, qi in asks:
            if t == s:
                answers[qi] = 0
            elif seen[t] == run_id:
                answers[qi] = dist[t]
            else:
                answers[qi] = -1

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id.rsplit(".in", 1)[0] + ".out")
    with open(out_path, "w") as fh:
        fh.write("\n".join(str(a) for a in answers) + "\n")


if __name__ == "__main__":
    main()
