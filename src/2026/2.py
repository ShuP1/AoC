import sys
from collections import Counter

B = sys.stdin.readline().strip()
C = "roygbv"
M = len(C)

p1 = 0
for ch in B:
    p1 += 1
    while C[p1 % M] != ch:
        p1 += 1
print(p1)

p2 = 0
remain = Counter(B)
for _ in B:
    for d in range(M, 0, -1):
        c = C[(p2 + d) % M]
        if remain[c]:
            remain[c] -= 1
            p2 += d
            break
print(p2)
