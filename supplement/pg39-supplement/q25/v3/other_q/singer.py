"""Singer difference set of PG(2,q), q = p^e: D = {i in Z_N : Tr_{F_{q^3}/F_q}(w^i) = 0}, N = q^2+q+1,
w a root of a primitive polynomial of degree 3e over F_p.  usage: singer.py p e out.pkl"""
import sys, itertools, pickle, random
from sympy import factorint
p, e, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
q = p ** e; n3 = 3 * e; N = q * q + q + 1; NN = p ** n3 - 1
def mulmod(a, b, f):
    n = len(f) - 1; r = [0] * (2 * n - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b): r[i + j] = (r[i + j] + ai * bj) % p
    for k in range(len(r) - 1, n - 1, -1):
        c = r[k]
        if c:
            for j in range(n + 1): r[k - n + j] = (r[k - n + j] - c * f[j]) % p
    return r[:n]
def powmod(a, k, f):
    res = [1] + [0] * (len(f) - 2); b = a[:]
    while k:
        if k & 1: res = mulmod(res, b, f)
        b = mulmod(b, b, f); k >>= 1
    return res
primes = list(factorint(NN)); one = [1] + [0] * (n3 - 1); x = [0, 1] + [0] * (n3 - 2)
rnd = random.Random(1)
while True:
    f = [rnd.randrange(p) for _ in range(n3)] + [1]
    if f[0] == 0: continue
    if powmod(x, NN, f) == one and all(powmod(x, NN // r, f) != one for r in primes): break
print("q =", q, "N =", N, "primitive polynomial", f, flush=True)
xq = powmod(x, q, f); xq2 = powmod(x, q * q, f)
# trace via Frobenius: y^q computed as polynomial composition is costly; use powmod directly
D = []; y = one[:]
for i in range(N):
    t = [(a + b + c) % p for a, b, c in zip(y, powmod(y, q, f), powmod(y, q * q, f))]
    if not any(t): D.append(i)
    y = mulmod(y, x, f)
assert len(D) == q + 1, len(D)
cnt = [0] * N
for a in D:
    for b in D:
        if a != b: cnt[(a - b) % N] += 1
assert all(c == 1 for c in cnt[1:]), "not a difference set"
print("|D| =", len(D), "planar difference set OK", flush=True)
pickle.dump(D, open(out, "wb"))
