import sys

B = [l.strip().split()[2:] for l in sys.stdin]

acc = 2026
for ins in B:
    if len(ins) > 3 and not (acc < int(ins[6]) if ins[5] == '<' else acc > int(ins[6])):
        continue
    if ins[0] == 'acc':
        acc = acc + int(ins[2])
    else:
        acc = int(ins[0]) - acc
print(acc)

res = [(2026,2026)]
for ins in reversed(B):
    cmp = cv = None
    a, _, b, *_ = ins
    if len(ins) > 3:
        _, _, _, _, _, cmp, cv = ins
        cv = int(cv)
    pos = a == 'acc'
    arg = int(b) if pos else int(a)
    cur = res
    res = []
    for f, t in cur:
        if cmp == '<':
            if f >= cv:
                res.append((f,t))
            elif t >= cv:
                res.append((cv,t))
        elif cmp == '>':
            if t <= cv:
                res.append((f,t))
            elif f <= cv:
                res.append((f,cv))

        if pos:
            f -= arg
            t -= arg
        else:
            f, t = arg-t, arg-f

        if cmp == '<':
            if t < cv:
                res.append((f,t))
            elif f < cv:
                res.append((f,cv-1))
        elif cmp == '>':
            if f > cv:
                res.append((f,t))
            elif t > cv:
                res.append((cv+1,t))
        else:
            res.append((f,t))

    res.sort()
    i = 1
    while i < len(res):
        f, t = res[i-1]
        nf, nt = res[i]
        if t + 1 >= nf:
            res[i-1] = (f, max(t, nt))
            res.pop(i)
        else:
            i += 1
print(sum(t-f+1 for f,t in res))
