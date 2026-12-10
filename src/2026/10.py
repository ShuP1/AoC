import sys
from collections import deque
from heapq import heappop, heappush
from math import prod

B = [ls.splitlines() for ls in sys.stdin.read().split('\n\n')]

def make_graph(b):
    cells = {(y,x) for y,row in enumerate(b)
             for x,cell in enumerate(row) if cell != '#'}
    moves = {(y,x): tuple((y+dy,x+dx) if (y+dy,x+dx) in cells else (y,x)
                           for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)))
                    for y,x in cells}
    dists = {(y,x): 0 for y,x in cells if b[y][x] == 'S'}
    q = deque(dists)
    while q:
        p = q.popleft()
        for n in moves[p]:
            if n not in dists:
                dists[n] = dists[p] + 1
                q.append(n)
    return moves, dists

G = [(make_graph(b), [(1,x) for x,b in enumerate(b[1]) if b == '@']) for b in B]
INF = float('inf')

def path_all(g, ss):
    moves, dists = g
    ss = frozenset(ss)
    idx = 0
    q = [(max(dists[p] for p in ss), 0, idx, ss)]
    best = {ss: 0}
    while q:
        _, d, _, ps = heappop(q)
        if d != best[ps]:
            continue
        if all(dists[p] == 0 for p in ps):
            return d
        for dir in range(4):
            nps = frozenset(moves[p][dir] for p in ps)
            if d + 1 < best.get(nps, INF):
                best[nps] = d + 1
                idx += 1
                heappush(q, (d + 1 + max(dists[p] for p in nps), d + 1, idx, nps))

print(prod(sum(path_all(g, [s]) for s in ss) for g, ss in G))
print(prod(path_all(g, ss) for g, ss in G))
