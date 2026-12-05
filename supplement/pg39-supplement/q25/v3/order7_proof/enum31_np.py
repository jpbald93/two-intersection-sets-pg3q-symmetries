"""Independent (non-incremental, numpy) re-enumeration of the Z_31 solutions, using a different
pivot order (columns processed from 30 down to 0)."""
import pickle, sys, itertools, numpy as np
d = pickle.load(open("setup7.pkl", "rb")); D31 = d["D31"]
RES, TOTAL, LMIN, LMAX = 4, 39, 24, 39
p, n = 5, 31
A = np.zeros((n, n), dtype=np.int64)
for u in range(n):
    for dd in D31: A[u, (dd + u) % n] += 1
Aug = np.concatenate([A % p, np.full((n, 1), RES)], axis=1); r = 0; piv = []
for c in reversed(range(n)):
    i0 = next((i for i in range(r, n) if Aug[i, c] % p), None)
    if i0 is None: continue
    Aug[[r, i0]] = Aug[[i0, r]]; Aug[r] = (Aug[r] * pow(int(Aug[r, c]), p - 2, p)) % p
    for i in range(n):
        if i != r and Aug[i, c]: Aug[i] = (Aug[i] - Aug[i, c] * Aug[r]) % p
    piv.append(c); r += 1
free = [c for c in range(n) if c not in piv]
const = Aug[:r, n]; coef = (-Aug[:r][:, free]) % p          # pivots = const + coef @ free_vals (mod 5)
inner = np.array(list(itertools.product(range(4), repeat=10)), dtype=np.int64)   # last 10 free vars
found = []
for outer in itertools.product(range(4), repeat=len(free) - 10):
    F = np.concatenate([np.tile(np.array(outer, dtype=np.int64), (len(inner), 1)), inner], axis=1)
    P = (const[None, :] + F @ coef.T) % p
    ok = (P <= 3).all(axis=1)
    if not ok.any(): continue
    F, P = F[ok], P[ok]
    N = np.zeros((len(F), n), dtype=np.int64); N[:, free] = F; N[:, piv] = P
    N = N[N.sum(1) == TOTAL]
    if len(N) == 0: continue
    L = N @ A.T
    good = ((L >= LMIN) & (L <= LMAX) & ((L - LMIN) % 5 == 0)).all(axis=1)
    found.extend(map(tuple, N[good]))
print("rank", r, "solutions", len(found))
c_sols = {tuple(int(ch) for ch in l.strip()) for l in open("enum31_sols.txt")}
print("identical to C enumeration:", set(found) == c_sols)
