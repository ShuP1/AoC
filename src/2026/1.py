from math import prod
from collections import Counter
import sys

B = [int(l.strip()) for l in sys.stdin]
C = [k for k,_ in Counter(B).most_common()]

print(prod(C[:3]))
print(prod(C[-3:]))
