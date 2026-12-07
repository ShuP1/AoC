import sys

C = lambda s: complex(*map(int, s.split(',')))

def parse(line):
    match line:
        case a,_,_,c:     return {'':C(c), a:1}
        case a,_,c,_,b:   return {'':C(c), a:1, b:-1}
        case a,_,_,b,_,c: return {'':0,    a:2, b:-1, c:-1}

B = [parse(line.split()) for line in sys.stdin]
E = 1e-3

out = {}
for r in B:
    for p in r:
        if p and abs(r[p]) > E:
            break
    else:
        continue

    c = r[p]
    for k in r:
        r[k] /= c
    for o in B:
        if o is r:
            continue
        f = o.get(p, 0)
        if abs(f) > E:
            for k, v in r.items():
                o[k] = o.get(k, 0) - f * v
    out[p] = r

pick = lambda r: (int(out[r][''].real), int(out[r][''].imag))

print(*pick('SHOVEL'), sep=",")
print(*pick('X'), sep=",")
