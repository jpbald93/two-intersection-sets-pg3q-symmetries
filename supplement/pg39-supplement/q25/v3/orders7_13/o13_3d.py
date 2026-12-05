"""PG(3,25), g = diag(Q,1,1), Q of order 13: g fixes the line l0 = {x0=x1=0} pointwise and the line
m0 = {x2=x3=0} setwise (no fixed points there).  Every point off m0 lies in exactly one plane
sigma_R = <m0, R>, R in l0, and g acts on sigma_R as the planar element diag(Q,1).  So a g-invariant
set of type (8,13) is determined by 26 planar g-invariant sections (tables from psym2.py) that agree on
m0, subject to the lines skew to m0.  Case |K cap l0| = 8 (|K| = 6573) or 13 (|K| = 6448).
WLOG (centraliser): K cap m0 = the m0-orbit containing (1:0:0:0); three fixed points of l0 in K."""
import sys, pickle, time, json, itertools
import numpy as np
sys.path.insert(0, "/home/claude/tis")
import pg25
from pg25 import orbits_of, mat_pow, block_diag, MUL, ADD, INV
from ortools.sat.python import cp_model
P3 = pickle.load(open("/home/claude/tis/P3_25.pkl", "rb"))
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
c, C = pg25.primitive_companion(2, seed=1); Q = mat_pow(C, 48)
g3 = P3.perm_from_matrix(block_diag(Q, np.eye(2, dtype=np.int64)))
g2 = P2.perm_from_matrix(block_diag(Q, np.eye(1, dtype=np.int64)))
lab3, no3 = orbits_of(P3.N, [g3]); lab2, no2 = orbits_of(P2.N, [g2])
print("3D orbits", no3, "planar orbits", no2, flush=True)
tabs = {}
for name in ("psym2_o13in_248.pkl", "psym2_o13out_273.pkl"):
    d = pickle.load(open(name, "rb")); assert np.array_equal(d['lab'], lab2)
    tabs[name] = d['sols']
l0 = [p for p in range(P3.N) if P3.pts[p][0] == 0 and P3.pts[p][1] == 0]
assert len(l0) == 26
def emb(R):
    a, b = P3.pts[R][2], P3.pts[R][3]
    V = np.array([[y0, y1, MUL[y2, a], MUL[y2, b]] for (y0, y1, y2) in P2.pts], dtype=np.int64)
    return P3.normalise_rows(V)
E = {R: emb(R) for R in l0}
# planar orbit -> 3D orbit, per plane
o2to3 = {}
for R in l0:
    mp = {}
    for p2 in range(P2.N):
        o2, o3 = int(lab2[p2]), int(lab3[E[R][p2]])
        assert mp.get(o2, o3) == o3; mp[o2] = o3
    o2to3[R] = [mp[o] for o in range(no2)]
m0_3d = sorted(set(lab3[[p for p in range(P3.N) if P3.pts[p][2] == 0 and P3.pts[p][3] == 0]].tolist()))
print("m0 orbits (3D)", m0_3d, flush=True)
# lines skew to m0: lines not inside any sigma_R and not m0
inplane = np.zeros(P3.nL, bool)
m0pts = set(p for p in range(P3.N) if P3.pts[p][2] == 0 and P3.pts[p][3] == 0)
for j, row in enumerate(P3.lines):
    if any(int(p) in m0pts for p in row): inplane[j] = True
skew = np.nonzero(~inplane)[0]
R2 = np.sort(lab3[P3.lines[skew]], axis=1); U = np.unique(R2, axis=0)
print("skew line orbits", len(U), flush=True)
rows = []
for row in U:
    cnt = np.bincount(row); idx = np.nonzero(cnt)[0]; rows.append([(int(j), int(cnt[j])) for j in idx])
e0 = P3.pid((1, 0, 0, 0)); m0keep = int(lab3[e0])

def run(case, tl, workers):
    m = cp_model.CpModel(); X = [m.NewBoolVar("") for _ in range(no3)]
    dom = cp_model.Domain.FromValues([8, 13])
    for r in rows: m.AddLinearExpressionInDomain(sum(cc * X[j] for j, cc in r), dom)
    for o in m0_3d: m.Add(X[o] == (1 if o == m0keep else 0))
    for R in l0:
        vars_ = [X[o] for o in o2to3[R]]
        tup = []
        for name in tabs:
            for S in tabs[name]:
                Sset = set(S); t = [1 if o in Sset else 0 for o in range(no2)]
                # agree with fixed m0 part
                if all(t[o2] == (1 if o2to3[R][o2] == m0keep else 0) for o2 in range(no2) if o2to3[R][o2] in m0_3d):
                    tup.append(t)
        m.AddAllowedAssignments(vars_, tup)
    k = 8 if case == "a" else 13
    m.Add(sum(X[int(lab3[R])] for R in l0) == k)
    for R in l0[:3]: m.Add(X[int(lab3[R])] == 1)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(m)
    out = dict(case=case, status=sv.StatusName(st), t=round(time.time() - t0, 1))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        Kp = [p for p in range(P3.N) if sv.Value(X[lab3[p]])]
        chi = np.zeros(P3.N, int); chi[Kp] = 1
        out['line_values'] = sorted(set(chi[P3.lines].sum(1).tolist())); out['size'] = len(Kp)
        pickle.dump(Kp, open(f"o13_3d_{case}_sol.pkl", "wb"))
    print(json.dumps(out), flush=True)

if __name__ == "__main__":
    for case in sys.argv[1].split(","):
        run(case, float(sys.argv[2]), int(sys.argv[3]))
