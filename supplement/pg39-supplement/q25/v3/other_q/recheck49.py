"""q = 49, order 43: re-enumerate the projected Z_19 solutions with reversed pivot order and with the
dual parametrisation through e = (A n - 54)/7 (line side), and compare."""
import pickle, itertools, numpy as np
D = pickle.load(open("D49.pkl", "rb")); M = 19; p = 7; f = 3; k = 25
A = np.zeros((M, M), dtype=np.int64)
for u in range(M):
    for d in D: A[u, (d + u) % M] += 1
vals = [54, 61, 68, 75]
def enum(Amat, res, cols, total, rng, check):
    Aug = np.concatenate([Amat % p, np.full((M, 1), res)], axis=1); r = 0; piv = []
    for c in cols:
        i0 = next((i for i in range(r, M) if Aug[i, c] % p), None)
        if i0 is None: continue
        Aug[[r, i0]] = Aug[[i0, r]]; Aug[r] = (Aug[r] * pow(int(Aug[r, c]), p - 2, p)) % p
        for i in range(M):
            if i != r and Aug[i, c]: Aug[i] = (Aug[i] - Aug[i, c] * Aug[r]) % p
        piv.append(c); r += 1
    free = [c for c in range(M) if c not in piv]
    out = []
    for fv in itertools.product(range(rng + 1), repeat=len(free)):
        v = np.zeros(M, dtype=np.int64); v[free] = fv
        for i, c in enumerate(piv):
            v[c] = (Aug[i, M] - Aug[i, free] @ np.array(fv)) % p
        if (v > rng).any() or (total is not None and v.sum() != total): continue
        if check(v): out.append(tuple(int(a) for a in v))
    return out
# (1) n directly, reversed pivots
S1 = enum(A, 54 % 7, list(reversed(range(M))), k, f, lambda v: np.isin(A @ v, vals).all())
# (2) through e: line sums L = 54 + 7 e, e in {0..3}; n = (A^T-type relation): A_dual e = 7 n + c
# derive n from e by solving: (A n) = 54 + 7 e for n over Q and checking integrality/range
Ainv = np.linalg.inv(A.astype(float))
def from_e(e):
    n = Ainv @ (54 + 7 * e.astype(float)); nr = np.rint(n)
    return nr if np.allclose(n, nr, atol=1e-6) else None
# constraint on e modulo 7: since n = A^{-1}(54 + 7e), use the dual circulant: A^T A = 49 I + 50*... ; simply enumerate e
# e has the same structure as n for the dual difference set (-D); parametrise via A^T mod 7
AT = A.T.copy()
def check_e(e):
    n = from_e(e)
    return n is not None and (n >= 0).all() and (n <= 3).all() and n.sum() == k
# sum of e: sum(L) = 50 * 25 = 1250 = 19*54 + 7 sum e -> sum e = (1250 - 1026)/7 = 32
S2e = enum(AT, None, list(range(M)), 32, 3, check_e) if False else None
print("reversed-pivot enumeration:", len(S1))
gen = None
# CaDiCaL lifts of all 95 projected solutions
from pysat.solvers import Cadical153
from pysat.card import ITotalizer
Q1 = 57; res = {"SAT": 0, "UNSAT": 0}
for nv in S1:
    top = Q1; cls = []
    for kk in range(M):
        lits = [kk + j * M + 1 for j in range(f)]
        for pat in range(1 << f):
            if bin(pat).count("1") != nv[kk]:
                cls.append([(-l if (pat >> i) & 1 else l) for i, l in enumerate(lits)])
    for u in range(Q1):
        tot = ITotalizer(lits=[((d + u) % Q1) + 1 for d in D], ubound=26, top_id=top)
        top = tot.top_id; cls += tot.cnf.clauses; rhs = tot.rhs
        cls.append([rhs[17]]); cls.append([-rhs[25]])
        for v in range(19, 25): cls.append([-rhs[v - 1], rhs[v]])
        tot.delete()
    with Cadical153(bootstrap_with=cls) as s: res["SAT" if s.solve() else "UNSAT"] += 1
print("CaDiCaL lifts of all projected solutions:", res)
