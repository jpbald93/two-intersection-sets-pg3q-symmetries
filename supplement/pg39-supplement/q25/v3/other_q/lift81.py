"""Reduce the q = 81 level-1 solutions modulo k -> m k + t (m in multipliers of D mod 13 induced from
mod 91, t in Z_13) and lift each class representative to Z_91 (CP-SAT)."""
import sys, pickle, json, time, numpy as np
from ortools.sat.python import cp_model
size, mm, nn, tl = map(int, sys.argv[1:5])
D = pickle.load(open("D81.pkl", "rb")); N = 6643; Q1 = 91; M = 13; f = 7
found = pickle.load(open(f"lvl1_81_{size}.pkl", "rb"))
def mults(n):
    Dn = sorted(d % n for d in D); out = []
    for m in range(1, n):
        if np.gcd(m, n) != 1: continue
        mD = sorted((m * d) % n for d in D)
        if any(sorted((d + t) % n for d in Dn) == mD for t in range(n)): out.append(m)
    return out
MQ = mults(Q1); MM = sorted({m % M for m in MQ})
def img(v, m, t):
    w = [0] * M
    for k in range(M): w[(m * k + t) % M] = v[k]
    return tuple(w)
reps = sorted({min(img(v, m, t) for m in MM for t in range(M)) for v in found})
print(json.dumps(dict(mult_Q1=MQ, mult_M=MM, level1=len(found), classes=len(reps))), flush=True)
dom = cp_model.Domain.FromValues([mm, nn])
for idx, nv in enumerate(reps):
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in range(Q1)]
    for kk in range(M): md.Add(sum(x[kk + j * M] for j in range(f)) == nv[kk])
    for u in range(Q1): md.AddLinearExpressionInDomain(sum(x[(d + u) % Q1] for d in D), dom)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
    t0 = time.time(); st = sv.StatusName(sv.Solve(md))
    out = dict(idx=idx, status=st, t=round(time.time() - t0, 2))
    if st in ("OPTIMAL", "FEASIBLE"):
        S = [j for j in range(Q1) if sv.Value(x[j])]; Ks = {a for a in range(N) if a % Q1 in S}
        out["types"] = sorted({sum((d + t) % N in Ks for d in D) for t in range(N)}); out["S"] = S
    print(json.dumps(out), flush=True)
