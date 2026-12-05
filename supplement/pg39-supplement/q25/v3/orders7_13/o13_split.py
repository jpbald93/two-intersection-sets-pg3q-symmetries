"""Order 13 (Q+1+1) in PG(3,25), split by the section of sigma_{R1} (R1 in K) up to the group
<diag(C^2,1)> (C of order 624 commuting with Q), which preserves each plane sigma_R, fixes l0 pointwise
and preserves the chosen m0-orbit.  usage: o13_split.py CASE TL WORKERS [start end]"""
import sys, pickle, time, json
import numpy as np
sys.path.insert(0, "/home/claude/tis"); sys.path.insert(0, "/home/claude/tis/plan")
import o13_3d as M3
import pg25
from pg25 import mat_pow, block_diag
from ortools.sat.python import cp_model
P2, lab2, no2 = M3.P2, M3.lab2, M3.no2
c, C = pg25.primitive_companion(2, seed=1)
h = P2.perm_from_matrix(block_diag(mat_pow(C, 2), np.eye(1, dtype=np.int64)))
# action of h on planar orbits
horb = [None] * no2
for p in range(P2.N):
    o = int(lab2[p]); oo = int(lab2[h[p]])
    assert horb[o] in (None, oo); horb[o] = oo
R1 = M3.l0[0]
m0keep2 = [o for o in range(no2) if M3.o2to3[R1][o] == M3.m0keep][0]
sols248 = [frozenset(S) for S in M3.tabs["psym2_o13in_248.pkl"] if m0keep2 in S]
print("248-sections with the fixed m0-orbit:", len(sols248), flush=True)
seen = set(); reps = []
for S in sols248:
    if S in seen: continue
    orb = set(); T = S
    for _ in range(312):
        orb.add(T); T = frozenset(horb[o] for o in T)
    seen |= orb; reps.append((sorted(S), len(orb)))
print("orbit representatives", len(reps), "sizes", sorted(set(z for _, z in reps)), flush=True)

def run(case, idx, tl, workers):
    S = set(reps[idx][0])
    m = cp_model.CpModel(); X = [m.NewBoolVar("") for _ in range(M3.no3)]
    dom = cp_model.Domain.FromValues([8, 13])
    for r in M3.rows: m.AddLinearExpressionInDomain(sum(cc * X[j] for j, cc in r), dom)
    for o in M3.m0_3d: m.Add(X[o] == (1 if o == M3.m0keep else 0))
    for R in M3.l0:
        vars_ = [X[o] for o in M3.o2to3[R]]
        if R == R1:
            for o2 in range(no2): m.Add(vars_[o2] == (1 if o2 in S else 0))
            continue
        tup = []
        for name in M3.tabs:
            for T in M3.tabs[name]:
                Tset = set(T); t = [1 if o in Tset else 0 for o in range(no2)]
                if all(t[o2] == (1 if M3.o2to3[R][o2] == M3.m0keep else 0) for o2 in range(no2) if M3.o2to3[R][o2] in M3.m0_3d):
                    tup.append(t)
        m.AddAllowedAssignments(vars_, tup)
    k = 8 if case == "a" else 13
    m.Add(sum(X[int(M3.lab3[R])] for R in M3.l0) == k)
    for R in M3.l0[:3]: m.Add(X[int(M3.lab3[R])] == 1)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(m)
    out = dict(case=case, idx=idx, orbit=reps[idx][1], status=sv.StatusName(st), t=round(time.time() - t0, 1))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        Kp = [p for p in range(M3.P3.N) if sv.Value(X[M3.lab3[p]])]
        chi = np.zeros(M3.P3.N, int); chi[Kp] = 1
        out['line_values'] = sorted(set(chi[M3.P3.lines].sum(1).tolist())); out['size'] = len(Kp)
    print(json.dumps(out), flush=True)

if __name__ == "__main__":
    case, tl, w = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    a = int(sys.argv[4]) if len(sys.argv) > 4 else 0; b = int(sys.argv[5]) if len(sys.argv) > 5 else len(reps)
    for idx in range(a, min(b, len(reps))): run(case, idx, tl, w)
