"""Feasible parameters for a set K of type (m,n) w.r.t. lines in PG(3,q).
Counting: lines through a point P in K / not in K give constants t, t';
A + B = #lines, mA + nB = k*(q^2+q+1), m(m-1)A + n(n-1)B = k(k-1).
Plane sections must be sets of type (m,n) in PG(2,q) (or constant 0 / q+1)."""
from fractions import Fraction as F
import math, sys

q = int(sys.argv[1]) if len(sys.argv) > 1 else 9
v = q**3 + q**2 + q + 1
L = (q**2 + 1) * (q**2 + q + 1)
r = q**2 + q + 1  # lines through a point

def planar_sizes(m, n):
    # k^2 - k(n+m+q(n+m-1)) + mn(q^2+q+1) = 0  (Tallini Scafati 1966)
    b = n + m + q * (n + m - 1); c = m * n * (q*q + q + 1)
    D = b*b - 4*c
    if D < 0: return []
    s = math.isqrt(D)
    if s*s != D: return []
    return sorted({(b - s)//2, (b + s)//2} & {x for x in range(q*q+q+2) if (b - s) % 2 == 0 or True}) if (b - s) % 2 == 0 else []

out = []
for m in range(0, q + 1):
    for n in range(m + 1, q + 2):
        for k in range(1, v):
            if (k - 1 - (m - 1) * r) % (n - m) or (k - m * r) % (n - m):
                continue
            t = (k - 1 - (m - 1) * r) // (n - m)      # n-lines through P in K
            tp = (k - m * r) // (n - m)               # n-lines through P not in K
            if not (0 <= t <= r and 0 <= tp <= r):
                continue
            # global counts
            B = F(k * t, n) if n else None
            A = L - B
            if B.denominator != 1 or B <= 0 or A <= 0:
                continue
            if m * A + n * B != k * r: continue
            if m * (m - 1) * A + n * (n - 1) * B != k * (k - 1): continue
            if (v - k) * tp != (q + 1 - n) * B: continue
            out.append((m, n, k, t, tp, int(A), int(B), planar_sizes(m, n)))
for o in out:
    triv = ''
    m, n, k = o[:3]
    if (m, n) in [(1, q + 1), (0, q)]: triv = '  [trivial: plane / complement]'
    print('type (%d,%d) |K|=%d  t=%d t\'=%d  #m-lines=%d #n-lines=%d  planar section sizes=%s%s' % (*o, triv))
