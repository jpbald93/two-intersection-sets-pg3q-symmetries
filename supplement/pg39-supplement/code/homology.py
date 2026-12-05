"""Involutory homology case, solved exactly as a finite CSP with table constraints.

g = diag(1,1,1,-1): axis pi = {x3 = 0} (fixed pointwise), centre C = (0,0,0,1).
Lemma: A := S cap pi is a planar (2,5)-set.  If C in S: |S| = 365 - 3|A|, for Q in A the line CQ
meets S in {C, Q}, for Q not in A in C and two of the four g-orbits {(Q,s),(Q,-s)} (s in F9*/+-1).
If C not in S: |S| = 182 + 3|A|, for Q in A the line CQ contains Q and two orbits, for Q not in A
exactly one orbit.  Every line not through C lies in exactly one
plane <C, t> (t a line of pi), so S is a (2,5)-set iff every plane <C,t> is good: a table
constraint on the choices v_Q (Q in t \\ A).  CP-SAT then decides the CSP.
usage: python3 homology.py [K ...]   (K = 26 and/or 35: classes of A from planar_classes.pkl)"""
import sys, time, pickle, itertools
import numpy as np
from ortools.sat.python import cp_model
from pg9 import normalise, NEG

P3 = pickle.load(open("/home/claude/tis/P3.pkl", "rb"))
P2 = pickle.load(open("/home/claude/tis/P2.pkl", "rb"))
pid, pts = P3.pid, P3.pts
C = pid[(0, 0, 0, 1)]
PI = [k for k, p in enumerate(pts) if p[3] == 0]
# pair classes of F9*: s ~ -s
PAIRS = []
for s in range(1, 9):
    if not any(s in pr for pr in PAIRS):
        PAIRS.append((s, NEG[s]))
pairclass = {s: i for i, pr in enumerate(PAIRS) for s in pr}
CHOICES = {k: list(itertools.combinations(range(4), k)) for k in (0, 1, 2)}
CH_IND = {k: np.array([[int(i in c) for i in range(4)] for c in CHOICES[k]], dtype=np.int8) for k in (0, 1, 2)}


def decompose(r):
    """point r not C: return (Q, s) with r = Q + s C (Q in pi), s in F9 (0 iff r in pi)."""
    p = pts[r]
    Q = pid[normalise(p[:3] + (0,))]
    # p normalised; Q coords = p[:3] (already normalised since p[:3] != 0 and first nonzero = 1)
    assert pts[Q][:3] == p[:3]
    return Q, p[3]


def run(A, K, cin, tl=600):
    """cin = 1: C in S (Q in A: nothing more on CQ; Q not in A: 2 orbits).
       cin = 0: C not in S (Q in A: 2 orbits; Q not in A: 1 orbit)."""
    Aset = set(A)
    korb = {Q: ((0 if Q in Aset else 2) if cin else (2 if Q in Aset else 1)) for Q in PI}
    free = [Q for Q in PI if korb[Q] > 0]
    var_of = {Q: i for i, Q in enumerate(free)}
    m = cp_model.CpModel()
    V = [m.NewIntVar(0, len(CHOICES[korb[Q]]) - 1, f"v{Q}") for Q in free]
    tables = []
    t0 = time.time()
    lines_of_pi = [L for L in P3.lines if all(p in set(PI) for p in L)]
    assert len(lines_of_pi) == 91
    PIset = set(PI)
    tot_rows = 0
    for t in lines_of_pi:
        tset = set(t)
        plane_pts = set(t) | {C}
        vars_t = [Q for Q in t if korb[Q] > 0]
        # all points of plane <C, t>
        for Q in t:
            plane_pts |= {r for r in P3.lines[P3.lid[tuple(sorted(P3._line_through(min(C, Q), max(C, Q))))]]}
        # lines inside the plane, not through C
        cand = set()
        for r in plane_pts:
            for j in P3.lines_on[r]:
                cand.add(j)
        in_lines = [j for j in cand if set(P3.lines[j]) <= plane_pts and C not in P3.lines[j]]
        assert len(in_lines) == 81, len(in_lines)
        shape = [len(CHOICES[korb[Q]]) for Q in vars_t]
        rows = np.indices(shape, dtype=np.int8).reshape(len(shape), -1).T.copy() if vars_t else np.zeros((1, 0), dtype=np.int8)
        vpos = {Q: i for i, Q in enumerate(vars_t)}
        for j in in_lines:
            base = 0; terms = []
            for r in P3.lines[j]:
                if r in PIset:
                    base += int(r in Aset)
                else:
                    Q, s = decompose(r)
                    if Q in vpos:
                        terms.append((vpos[Q], pairclass[s]))
            ssum = np.full(len(rows), base, dtype=np.int16)
            for (i, pc) in terms:
                ssum += CH_IND[korb[vars_t[i]]][rows[:, i], pc]
            keep = (ssum == 2) | (ssum == 5)
            rows = rows[keep]
            if len(rows) == 0:
                break
        tot_rows += len(rows)
        if len(rows) == 0:
            print(f"   plane <C,t> with |t cap A|={len(tset & Aset)} has NO valid completion -> infeasible", flush=True)
            return "INFEASIBLE(table)", time.time() - t0
        if vars_t:
            m.AddAllowedAssignments([V[var_of[Q]] for Q in vars_t], rows.tolist())
        tables.append(len(rows))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
    t1 = time.time(); st = sv.Solve(m)
    print(f"   tables built ({time.time()-t1+t1-t0:.1f}s): sizes min {min(tables)} max {max(tables)} total {tot_rows}; CP-SAT {sv.StatusName(st)} ({time.time()-t1:.1f}s)", flush=True)
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = ([C] if cin else []) + list(Aset)
        for Q in free:
            c = CHOICES[korb[Q]][sv.Value(V[var_of[Q]])]
            for pc in c:
                for s in PAIRS[pc]:
                    S.append(pid[pts[Q][:3] + (s,)])
        chi = np.zeros(820, dtype=int); chi[S] = 1
        vals = set((chi @ P3.inc).tolist())
        print("   SOLUTION |S| =", len(S), "line values", vals, flush=True)
        pickle.dump(S, open(f"/home/claude/tis/SOLUTION_homology_{K}.pkl", "wb"))
    return sv.StatusName(st), time.time() - t0


if __name__ == "__main__":
    planar = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))
    for K in map(int, sys.argv[1:] or ["26", "35"]):
        for i, S2 in enumerate(planar[K]):
            A = [pid[normalise(tuple(P2.pts[k]) + (0,))] for k in S2]
            for cin in (1, 0):
                print(f"homology, axis section = {K}-class #{i}, centre {'in' if cin else 'not in'} S:", flush=True)
                st, dt = run(A, K, cin)
                print(f"  -> {st} ({dt:.1f}s)", flush=True)
