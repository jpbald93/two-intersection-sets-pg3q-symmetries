"""Order 5, type Q+1+1: g = diag(Q1,1,1); fixed line l = {(0,0,a,b)}, invariant line m = {(x0,x1,0,0)}.
Lemma: m is a 5-secant (S cap m = one g-orbit, WLOG o1), and for P in l the plane <m,P> meets S in a
26-set if P in S and a 35-set otherwise.  The ten planes <m,P> cover all points and meet pairwise in m.
Every line meeting m lies in one of them; lines skew to m meet each plane once.
Method: options for a plane section = g-invariant planar (2,5)-sets with S cap m = o1 (brute force over
the 2^17 unions of g-orbits); CP-SAT chooses one option per plane, subject to the lines skew to m."""
import sys, time, pickle, itertools
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, "/home/claude/tis")
from cases import P3, P2, perm
from classes import reps
from pg9 import orbits, normalise, MUL
from biaxial import subset_reps, line_pts

R = reps()
A, fr = R["5 (Q+1+1)"]
g = perm(A)
Q1 = [[A[0][0], A[0][1]], [A[1][0], A[1][1]]]
# planar model: coordinates (y0,y1,y2), g2 = diag(Q1, 1)
A2 = [[Q1[0][0], Q1[0][1], 0], [Q1[1][0], Q1[1][1], 0], [0, 0, 1]]
g2 = P2.perm_from_matrix(A2)
orbs2, lab2 = orbits(91, [g2])
m2 = [k for k, p in enumerate(P2.pts) if p[2] == 0]
P2pt = P2.pid[(0, 0, 1)]
o1_2 = set(); x = P2.pid[(1, 0, 0)]
for _ in range(5):
    o1_2.add(x); x = g2[x]
assert len(orbs2) == 19 and len(o1_2) == 5


def options(status):
    K = 26 if status else 35
    free = [j for j, o in enumerate(orbs2) if not (set(o) & set(m2)) and P2pt not in o]
    base = np.zeros(91, dtype=np.int64)
    base[list(o1_2)] = 1
    if status: base[P2pt] = 1
    inc = P2.inc.astype(np.int64)
    out = []
    for mask in range(1 << len(free)):
        chi = base.copy()
        for i, j in enumerate(free):
            if mask >> i & 1: chi[orbs2[j]] = 1
        if chi.sum() != K: continue
        v = chi @ inc
        if np.all((v == 2) | (v == 5)):
            out.append(np.nonzero(chi)[0].tolist())
    return out


def to3(k2, Pcoord):
    y = P2.pts[k2]; a, b = Pcoord
    return P3.pid[normalise((y[0], y[1], MUL[y[2]][a], MUL[y[2]][b]))]


if __name__ == "__main__":
    tl = float(sys.argv[1]) if len(sys.argv) > 1 else 1800
    opts = {s: options(s) for s in (0, 1)}
    print(f"options: P in S (26-planes): {len(opts[1])}; P not in S (35-planes): {len(opts[0])}", flush=True)
    orbs3, lab3 = orbits(820, [g])
    mpts = [k for k, p in enumerate(P3.pts) if p[2] == 0 and p[3] == 0]
    mset = set(mpts)
    o1 = {to3(k, (1, 0)) for k in o1_2}           # same points for every plane (y2 = 0)
    for a in (2, 5):
        for T in subset_reps(a):
            Tset = set(T)
            mdl = cp_model.CpModel()
            Y = {}
            x_of = {}                                   # point -> linear expr
            for i, Pc in enumerate(line_pts):
                st = int(i in Tset)
                ys = [mdl.NewBoolVar("") for _ in opts[st]]
                mdl.AddExactlyOne(ys)
                Y[i] = ys
                contrib = {}
                for j, S2 in enumerate(opts[st]):
                    for k in S2:
                        p = to3(k, Pc)
                        if p in mset: continue
                        contrib.setdefault(p, []).append(ys[j])
                # every point of the plane outside m
                for k in range(91):
                    p = to3(k, Pc)
                    if p in mset: continue
                    x_of[p] = sum(contrib.get(p, []))
            for p in mpts:
                x_of[p] = int(p in o1)
            nlin = 0; seen = set()
            for L in P3.lines:
                if set(L) & mset: continue                 # meets m: inside a plane <m,P>
                key = tuple(sorted(lab3[p] for p in L))
                if key in seen: continue
                seen.add(key); nlin += 1
                b = mdl.NewBoolVar(""); mdl.Add(sum(x_of[p] for p in L) == 2 + 3 * b)
            sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
            t0 = time.time(); st = sv.Solve(mdl)
            print(f"order 5 (Q+1+1): |S cap l|={a} T={T}: {sv.StatusName(st)} ({time.time()-t0:.1f}s, {nlin} skew-line orbits)", flush=True)
            if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                S = [p for p in range(820) if (p in mset and p in o1) or (p not in mset and sv.Value(x_of[p]) if not isinstance(x_of[p], int) else False)]
                pickle.dump(S, open("/home/claude/tis/SOLUTION_5a.pkl", "wb"))
