"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out.
Input: "N M Q", then M directed edges "u v w" (w >= 0), then Q queries
"s t". For each query, the exact minimum total weight of a directed path
from s to t, or -1 when t is unreachable from s.

Method: group queries by source and run one binary-heap Dijkstra per
distinct source, stopping as soon as every target asked from that source
has been settled. Distances are exact Python integers (path totals can
pass 2**53). When Q is large, repeated query pairs are deduplicated
first, so a case of many repeats costs one search per distinct pair.
"""

from heapq import heappop, heappush
from os import listdir

INF = 1 << 62


def search(adj, dist, mark, s, targets):
    """Dijkstra from s; fills dist for targets, returns touched nodes."""
    remaining = 0
    for t in targets:
        if not mark[t]:
            mark[t] = 1
            remaining += 1
    dist[s] = 0
    touched = [s]
    heap = [(0, s)]
    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        if mark[u]:
            mark[u] = 0
            remaining -= 1
            if remaining == 0:
                break
        for v, w in adj[u]:
            nd = d + w
            dv = dist[v]
            if nd < dv:
                if dv == INF:
                    touched.append(v)
                dist[v] = nd
                heappush(heap, (nd, v))
    return touched


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    it = iter(nums[3:3 + 3 * m])
    for u, v, w in zip(it, it, it):
        adj[u].append((v, w))

    dist = [INF] * n
    mark = bytearray(n)
    qnums = nums[3 + 3 * m:3 + 3 * m + 2 * q]

    if q > 20000:
        it = iter(qnums)
        pairs = list(zip(it, it))
        groups = {}
        for s, t in dict.fromkeys(pairs):
            g = groups.get(s)
            if g is None:
                groups[s] = [t]
            else:
                g.append(t)
        cache = {}
        for s, targets in groups.items():
            touched = search(adj, dist, mark, s, targets)
            for t in targets:
                dv = dist[t]
                cache[(s, t)] = str(dv) if dv < INF else "-1"
                mark[t] = 0
            for u in touched:
                dist[u] = INF
        return "\n".join(cache[p] for p in pairs) + "\n"

    groups = {}
    it = iter(qnums)
    idx = 0
    for s, t in zip(it, it):
        g = groups.get(s)
        if g is None:
            groups[s] = [(t, idx)]
        else:
            g.append((t, idx))
        idx += 1

    ans = [0] * q
    for s, queries in groups.items():
        touched = search(adj, dist, mark, s, [t for t, _ in queries])
        for t, i in queries:
            dv = dist[t]
            ans[i] = dv if dv < INF else -1
            mark[t] = 0
        for u in touched:
            dist[u] = INF
    return "\n".join(map(str, ans)) + "\n"


def main():
    try:
        names = [x for x in listdir("/input") if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = solve(data)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(out)
    else:
        # Local fallback only: grading always mounts /input/<id>.in.
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
