"""Generic two-level search for sets of type (m,n) in a cyclic plane PG(2,q) (Singer difference set D in
Z_N) invariant under the subgroup H of order h:  K = preimage of S subset Z_{N/h}.
Level 1: project to Z_M (M | N/h, fibres of size f = N/(h M)); n_k in {0..f}; the line conditions modulo
p determine n from its free coordinates (requires f < p).  Level 2: lift each class with CP-SAT.
usage: gen_proj.py Dfile p h M size m n"""
import sys, pickle, itertools, json, time, numpy as np
from ortools.sat.python import cp_model
Dfile, p, h, M, size, mm, nn = sys.argv[1], *map(int, sys.argv[2:8])
D = pickle.load(open(Dfile, "rb")); N = max(D) + 1
N = (len(D) - 1) ** 2 + len(D)
Q1 = N // h; f = Q1 // M; assert N % h == 0 and Q1 % M == 0 and f < p
s_orbits = size // h; assert size % h == 0
vals1 = [mm, nn]
projvals = sorted({a * mm + (f - a) * nn for a in range(f + 1)})   # sum over f line orbits
res = projvals[0] % p; assert all(v % p == res for v in projvals)
A = np.zeros((M, M), dtype=np.int64)
for u in range(M):
    for d in D: A[u, (d + u) % M] += 1
# multipliers of D (mod Q1) and induced maps mod M
def mults(n):
    Dn = sorted(d % n for d in D); out = []
    for m in range(1, n):
        if np.gcd(m, n) != 1: continue
        mD = sorted((m * d) % n for d in D)
        if any(sorted((d + t) % n for d in Dn) == mD for t in range(n)): out.append(m)
    return out
MQ1 = mults(Q1); MM = sorted({m % M for m in MQ1})
# RREF of A n = res (mod p)
Aug = np.concatenate([A % p, np.full((M, 1), res)], axis=1); r = 0; piv = []
for c in range(M):
    i0 = next((i for i in range(r, M) if Aug[i, c] % p), None)
    if i0 is None: continue
    Aug[[r, i0]] = Aug[[i0, r]]; Aug[r] = (Aug[r] * pow(int(Aug[r, c]), p - 2, p)) % p
    for i in range(M):
        if i != r and Aug[i, c]: Aug[i] = (Aug[i] - Aug[i, c] * Aug[r]) % p
    piv.append(c); r += 1
assert not (Aug[r:, M] % p).any(), "no solutions mod p"
free = [c for c in range(M) if c not in piv]
print(json.dumps(dict(N=N, h=h, Q1=Q1, M=M, f=f, rank=r, free=len(free), mult_Q1=MQ1, mult_M=MM, projvals=projvals)), flush=True)
const = Aug[:r, M]; coef = (-Aug[:r][:, free]) % p
nf = len(free); split = min(nf, 9)
inner = np.array(list(itertools.product(range(f + 1), repeat=split)), dtype=np.int64)
found = []
for outer in itertools.product(range(f + 1), repeat=nf - split):
    F = np.concatenate([np.tile(np.array(outer, dtype=np.int64), (len(inner), 1)), inner], axis=1) if nf > split else inner
    P = (const[None, :] + F @ coef.T) % p
    ok = (P <= f).all(axis=1)
    if not ok.any(): continue
    F, P = F[ok], P[ok]
    V = np.zeros((len(F), M), dtype=np.int64); V[:, free] = F; V[:, piv] = P
    V = V[V.sum(1) == s_orbits]
    if not len(V): continue
    L = V @ A.T
    good = np.isin(L, projvals).all(axis=1)
    found.extend(map(tuple, V[good]))
def img(v, m, t):
    w = [0] * M
    for k in range(M): w[(m * k + t) % M] = v[k]
    return tuple(w)
reps = sorted({min(img(v, m, t) for m in MM for t in range(M)) for v in found})
print(json.dumps(dict(level1_solutions=len(found), classes=len(reps))), flush=True)
dom = cp_model.Domain.FromValues(vals1)
stats = {}; sols = []
for idx, nv in enumerate(reps):
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in range(Q1)]
    for k in range(M): md.Add(sum(x[k + j * M] for j in range(f)) == nv[k])
    for u in range(Q1): md.AddLinearExpressionInDomain(sum(x[(d + u) % Q1] for d in D), dom)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 120; sv.parameters.num_workers = 1
    st = sv.StatusName(sv.Solve(md)); stats[st] = stats.get(st, 0) + 1
    if st in ("OPTIMAL", "FEASIBLE"):
        S = [j for j in range(Q1) if sv.Value(x[j])]; Kset = {a for a in range(N) if a % Q1 in S}
        cnt = sorted({sum((d + t) % N in Kset for d in D) for t in range(N)})
        sols.append((idx, S, cnt))
print(json.dumps(dict(lift_status=stats, found=[(i, c) for i, _, c in sols])), flush=True)
