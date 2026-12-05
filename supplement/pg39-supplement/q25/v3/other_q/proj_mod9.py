"""q = 81 (s = 9), element of order r = 73: sets of type (32,41) w.r.t. lines in PG(3,81) and their
invariant plane sections (2993-sets of type (32,41) in PG(2,81) invariant under the Singer subgroup of
order 73).  Level 1 over Z_13 (fibres of 7): n in {0..7}^13, sum 41, A n in {224, 233, ..., 287}; all
line sums are 8 mod 9.  Solutions mod 9 via elimination over Z/9 (unit pivots), then over F_3.
usage: proj_mod9.py size m n   (control: 730 0 10? see below)"""
import sys, pickle, itertools, json, time, numpy as np
from ortools.sat.python import cp_model
size, mm, nn = map(int, sys.argv[1:4])
D = pickle.load(open("D81.pkl", "rb")); N = 6643; h = 73; Q1 = 91; M = 13; f = 7; s = 9
k = size // h; assert size % h == 0
vals = sorted({a * mm + (f - a) * nn for a in range(f + 1)}); res = vals[0] % s
assert all(v % s == res for v in vals)
A = np.zeros((M, M), dtype=np.int64)
for u in range(M):
    for d in D: A[u, (d + u) % M] += 1
# Stage 1: unit pivots mod 9
Aug = np.concatenate([A % 9, np.full((M, 1), res)], axis=1).astype(np.int64)
r = 0; piv = []
for c in range(M):
    i0 = next((i for i in range(r, M) if Aug[i, c] % 3), None)
    if i0 is None: continue
    Aug[[r, i0]] = Aug[[i0, r]]; inv = pow(int(Aug[r, c]), -1, 9); Aug[r] = (Aug[r] * inv) % 9
    for i in range(M):
        if i != r and Aug[i, c]: Aug[i] = (Aug[i] - Aug[i, c] * Aug[r]) % 9
    piv.append(c); r += 1
rest = Aug[r:]          # all coefficients divisible by 3
assert not (rest[:, :M] % 3).any()
assert not (rest[:, M] % 3).any(), "inconsistent mod 3"
B = (rest // 3) % 3     # F_3 system on the non-pivot columns (pivot columns are 0 there)
nonpiv = [c for c in range(M) if c not in piv]
# Stage 2: F_3 elimination on B restricted to nonpiv
Bm = B[:, nonpiv + [M]].copy(); r2 = 0; piv2 = []
for j in range(len(nonpiv)):
    i0 = next((i for i in range(r2, len(Bm)) if Bm[i, j] % 3), None)
    if i0 is None: continue
    Bm[[r2, i0]] = Bm[[i0, r2]]; Bm[r2] = (Bm[r2] * pow(int(Bm[r2, j]), -1, 3)) % 3
    for i in range(len(Bm)):
        if i != r2 and Bm[i, j]: Bm[i] = (Bm[i] - Bm[i, j] * Bm[r2]) % 3
    piv2.append(j); r2 += 1
assert not (Bm[r2:, -1] % 3).any(), "inconsistent F_3 stage"
free = [nonpiv[j] for j in range(len(nonpiv)) if j not in piv2]
semi = [nonpiv[j] for j in piv2]
print(json.dumps(dict(unit_pivots=len(piv), f3_pivots=len(semi), free=len(free))), flush=True)
found = []
t0 = time.time()
for fv in itertools.product(range(f + 1), repeat=len(free)):
    x = dict(zip(free, fv))
    # semi variables mod 3: Bm row i: semi_i + sum_j Bm[i, freej] x_j = rhs  (mod 3)
    sres = []
    for i, j in enumerate(piv2):
        v = int(Bm[i, -1])
        for jj, c in enumerate(nonpiv):
            if c in x: v -= int(Bm[i, jj]) * x[c]
        sres.append(v % 3)
    choices = [[v for v in range(f + 1) if v % 3 == sr] for sr in sres]
    for sv in itertools.product(*choices):
        y = dict(x); y.update(zip(semi, sv))
        n = [0] * M; ok = True
        for c, v in y.items(): n[c] = v
        for i, c in enumerate(piv):
            v = int(Aug[i, M]) - sum(int(Aug[i, cc]) * n[cc] for cc in nonpiv)
            v %= 9
            if v > f: ok = False; break
            n[c] = v
        if not ok or sum(n) != k: continue
        L = A @ np.array(n)
        if all(l in vals for l in L): found.append(tuple(n))
print(json.dumps(dict(level1=len(found), t=round(time.time() - t0, 1))), flush=True)
pickle.dump(found, open(f"lvl1_81_{size}.pkl", "wb"))
# lift
dom = cp_model.Domain.FromValues([mm, nn]); stats = {}; sols = []
for nv in found:
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in range(Q1)]
    for kk in range(M): md.Add(sum(x[kk + j * M] for j in range(f)) == nv[kk])
    for u in range(Q1): md.AddLinearExpressionInDomain(sum(x[(d + u) % Q1] for d in D), dom)
    sv_ = cp_model.CpSolver(); sv_.parameters.max_time_in_seconds = 300; sv_.parameters.num_workers = 1
    st = sv_.StatusName(sv_.Solve(md)); stats[st] = stats.get(st, 0) + 1
    if st in ("OPTIMAL", "FEASIBLE"):
        S = [j for j in range(Q1) if sv_.Value(x[j])]; Ks = {a for a in range(N) if a % Q1 in S}
        sols.append(sorted({sum((d + t) % N in Ks for d in D) for t in range(N)}))
print(json.dumps(dict(lift=stats, found_types=sols[:5])), flush=True)
