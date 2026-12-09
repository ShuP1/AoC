import sys

U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
STRS = {
    "|": {U, D},
    "-": {L, R},
    "F": {D, R},
    "7": {D, L},
    "L": {U, R},
    "J": {U, L},
}
REVS = {frozenset(v): k for k, v in STRS.items()}
COSTS = {
    "|":  2,
    "-":  3,
    "F":  5,
    "7":  7,
    "L": 11,
    "J": 13,
}

B = {(y, x): v for y, row in enumerate(sys.stdin)
        for x, v in enumerate(row.strip()) if v != "#"}

NBRS = {(y, x): [q for dy, dx in [U, D, L, R] if (q := (y + dy, x + dx)) in B] for y, x in B}

edge = lambda p, q: (min(p, q), max(p, q))
EDGES = {edge(p, q) for p in B for q in NBRS[p]}

def solve(queue, edges, jumps, part2=False):
    cycle_size = 0
    while queue:
        e, v = queue.pop()
        if edges.get(e) is not None:
            continue

        p, q = e
        if v:
            a, b = jumps.get(p, p), jumps.get(q, q)
            if a != q:
                jumps[a], jumps[b] = b, a
                if part2 and edge(a, b) != e and edge(a, b) in EDGES and cycle_size + 2 != len(B):
                    queue.append((edge(a, b), False))

        edges[e] = v
        cycle_size = cycle_size + v
        for p in e:
            candidates = [edge(p, q) for q in NBRS[p]]
            used = sum(edges.get(e) is True for e in candidates)
            available = [e for e in candidates if edges.get(e) is None]
            if available and used == 2:
                queue.extend((e, False) for e in available)
            elif available and used + len(available) == 2:
                queue.extend((e, True) for e in available)

    return edges, cycle_size, jumps

def cost(edges):
    return sum((1 + y + 1000*x) * COSTS[REVS[frozenset({(qr - y, qc - x) for qr, qc in NBRS[y, x] if edges[edge((y, x), (qr, qc))]})]]
               for y, x in {(y, x) for y, x in B if all(edge((y, x), q) in edges for q in NBRS[y, x])})

known = []
for (y, x), v in B.items():
    if v in STRS:
        known.extend((edge((y, x), (ny, nx)), (ny - y, nx - x) in STRS[v])
                      for ny, nx in NBRS[y, x])
    elif len(NBRS[y, x]) == 2:
        known.extend((edge((y, x), q), True) for q in NBRS[y, x])

edges, cycle_size, jumps = solve(known, {}, {})
print(cost(edges))

print(cost(solve([(edge(p, q), False) for p, q in jumps.items()
    if edge(p, q) in EDGES and edge(p, q) not in edges and cycle_size + 1 != len(B)
], edges, jumps, True)[0]))
