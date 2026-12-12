import sys
from collections import deque
from heapq import heappop, heappush

B = [[s.splitlines() for s in b.split("\n\n")]
    for b in sys.stdin.read().strip().split("\n\n\n")]
N = len(B[0][1][0])
H = N // 2

R = {h[6]: {(y, x): v for y, row in enumerate(r) for x, v in enumerate(row)} for (h,), r, g in B}
G = {h[6]: {(y, x) for y, row in enumerate(g) for x, v in enumerate(row) if v == "."} for (h,), r, g in B}

MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]
EXITS = [(H + H * dy, H + H * dx) for dy, dx in MOVES]

def path(g, e):
    seen = {e: 0}
    q = deque([e])
    while q:
        p = q.popleft()
        for dy, dx in MOVES:
            n = (p[0] + dy, p[1] + dx)
            if n in g and n not in seen:
                seen[n] = seen[p] + 1
                q.append(n)
    return [seen.get(j, 0) for j in EXITS]

dists = {k: [path(g, e) for e in EXITS] for k, g in G.items()}

ENTRIES = [[(e, side)] for side, e in enumerate(EXITS)]
ENTRIES.append([((r, 0), 3) for r in range(N)])

def expand(r, srcs):
    dist = {}
    heap = [(0, p, side) for p, side in srcs]
    while heap:
        d, p, side = heappop(heap)
        y, x = p
        if (p, side) in dist:
            continue
        dist[(p, side)] = d
        for j, step in enumerate(dists[r[p]][side]):
            if step:
                heappush(heap, (d + step, p, j))
        dy, dx = MOVES[side]
        n = (y + dy, x + dx)
        if n in r:
            heappush(heap, (d + 1, n, (side + 2) % 4))
    return dist

for _ in range(8):
    dists = {k: [[dist.get(key, 0) for key in zip(EXITS, range(4))]
            for dist in (expand(r, srcs) for srcs in ENTRIES)]
            for k, r in R.items()}

dist = expand(R['T'], ENTRIES[-1])
print(max(dist.get(((y, N - 1), 1), 0) for y in range(N)))
