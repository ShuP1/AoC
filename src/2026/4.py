import sys

B = [l.strip() for l in sys.stdin]

def barcode(s):
    n = len(s)
    for cost in range(1, n + 1):
        pat = list(s[:cost])
        for i, c in enumerate(s):
            p = pat[i % cost]
            if c != '?' and c != p:
                if p == '?':
                    pat[i % cost] = c
                else:
                    break
        else:
            return cost

print(sum(map(barcode, B)))
print(barcode(''.join(B)))
