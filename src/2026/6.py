import sys
from collections import defaultdict
from math import isqrt
from itertools import permutations
from functools import reduce

B = defaultdict(list)
for l in sys.stdin:
    i, cs = l.strip().split("-")
    u = int(i)
    for v in map(int, cs.split(",")):
        B[u].append(v)
        B[v].append(u)

N = isqrt(len(B))
M = N - 1
DISTS = {}
for i, cs in B.items():
    if len(cs) != 2:
        continue
    dist = defaultdict(set)
    dist[0].add(i)
    seen = {i}
    q = [(i, 0)]
    for u, d in q:
        for v in B[u]:
            if v not in seen:
                dist[d + 1].add(v)
                q.append((v, d + 1))
                seen.add(v)
    DISTS[i] = dist

def set_unique(it):
    return next(iter(reduce(lambda x, y: x & y, it)))

print(set_unique(dist[M] for dist in DISTS.values()))

known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
target = 2026

for crns in permutations(DISTS.keys()):
    a,b,c,_ = crns
    if b not in DISTS[a][M] or c not in DISTS[a][M]:
        continue
    dists = [(DISTS[v], cy, cx) for v, (cy, cx) in zip(crns, [(0,0),(0,M),(M,0),(M,M)])]
    coord = {}
    for y in range(N):
        for x in range(N):
            i = set_unique(dist[abs(y - cy) + abs(x - cx)] for dist, cy, cx in dists)
            coord[i] = (y, x)

    off_y = {p[0] - coord[i][0] for i, p in known.items()}
    off_x = {p[1] - coord[i][1] for i, p in known.items()}
    if len(off_y) == 1 and len(off_x) == 1:
        y,x = coord[target]
        print(y + next(iter(off_y)), x + next(iter(off_x)), sep=',')
        break
