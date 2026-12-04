import sys

B = [{x for x, c in enumerate(l.strip()) if c == '#'} for l in sys.stdin]
X = max(max(row) for row in B) + 1

p1, p2 = 0, 0
for y, row in enumerate(B):
    for x in row:
        for size in range(1, min(len(B) - y, X)):
            btm = B[y + size]
            rx = x + size
            if rx in row and x in btm and rx in btm:
                p1 += 1
                
            for rot in range(0, size):
                if x + size - rot in B[y + rot] and x + size - 2 * rot in btm and x - rot in B[y + size - rot]:
                    p2 += 1
print(p1)
print(p2)
