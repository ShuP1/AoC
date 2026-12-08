import sys
from math import isqrt

SEED, S, L = [l.strip().split(': ')[1] for l in sys.stdin]
S, L = int(S), int(L)
N = len(SEED)

def solve(start):
    out = ''
    for i in range(start, start + L):
        while i > N:
            s = (isqrt(8 * max(1, i - N) - 7) + 1) // 2
            i = N - i + s * (s + 3) // 2
        out += SEED[i - 1]
    return out

print(solve(S))
print(solve(S + 100000000000000))
