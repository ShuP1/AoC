import sys
from functools import reduce
from itertools import product

B = [x[1:-1] for x in sys.stdin.readline().split()]
B.append('')

def apply(value, ins):
    if ins == '':
        return value
    if ins.isdigit():
        if value == 0:
            return int(ins)
        return int(str(value) + ins)
    if ins.startswith('*'):
        return value * int(ins[1:])
    if ins.startswith('/'):
        return value // int(ins[1:])
    if '->' in ins:
        a, b = ins.split('->')
        return int(str(value).replace(a, b))
    if ins == 'oct':
        return int(oct(value)[2:])
    if ins == 'bksp':
        s = str(value)
        if len(s) == 1:
            return 0
        return int(s[:-1])
    return value

print(sum({reduce(apply, cmb, 0) for cmb in product(B, repeat=3)}))

seen = {0}
q = [0]
while q:
    v = q.pop()
    for ins in B:
        nv = apply(v, ins)
        if  nv <= 9999 and nv not in seen:
            seen.add(nv)
            q.append(nv)

print(sum(seen))
