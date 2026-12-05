"""Baer involution case as a CSP: S is determined by T = S cap B and, on each of the 130 extended
lines of B, a choice of k of its three sigma-pairs (k = 1,2,0,1 for |T cap l| = 0,1,2,3).
Constraints: every line of PG(3,9) is a 2- or 5-secant, plus (redundant, for propagation) a table
constraint for each of the 130 sigma-invariant planes (B-planes)."""
import sys, time, pickle, itertools
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, "/home/claude/tis")
from cases import P3, perm
exec(open("/home/claude/tis/baer_pre.py").read().split("P2 = pg(2)")[0])
Pb = pg(3); Lb = lines_of(Pb)
def dotb(u, v): return sum(a * b for a, b in zip(u, v)) % 3
PLb = [[i for i, p in enumerate(Pb) if dotb(u, p) == 0] for u in Pb]
sigma = perm([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], True)
B = [P3.pid[p] for p in Pb]; Bset = set(B); bidx = {b: i for i, b in enumerate(B)}
# extended B-lines in PG(3,9)
ext = []
for l in Lb:
    a, b = B[l[0]], B[l[1]]
    L = P3.lines[P3.lid[tuple(sorted(P3._line_through(min(a, b), max(a, b))))]]
    assert all(B[i] in L for i in l)
    nonB = [p for p in L if p not in Bset]
    pairs = []
    for p in nonB:
        q = sigma[p]; assert q != p and q in nonB
        pr = tuple(sorted((p, q)))
        if pr not in pairs: pairs.append(pr)
    assert len(pairs) == 3
    ext.append((l, L, pairs))
owner = {}
for j, (l, L, pairs) in enumerate(ext):
    for k, pr in enumerate(pairs):
        for p in pr: owner[p] = (j, k)
assert len(owner) == 780
KOF = {0: 1, 1: 2, 2: 0, 3: 1}


def run(size, T, tl=900):
    Ts = {B[i] for i in T}
    m = cp_model.CpModel()
    Y = {}; V = []; doms = []
    for j, (l, L, pairs) in enumerate(ext):
        t = sum(1 for i in l if i in set(T))
        k = KOF[t]
        dom = list(itertools.combinations(range(3), k)); doms.append(dom)
        v = m.NewIntVar(0, len(dom) - 1, ""); V.append(v)
        ys = [m.NewBoolVar("") for _ in range(3)]
        m.AddAllowedAssignments([v] + ys, [[c] + [int(i in dom[c]) for i in range(3)] for c in range(len(dom))])
        for i in range(3): Y[(j, i)] = ys[i]
    def xp(p):
        if p in Bset: return int(p in Ts)
        j, k = owner[p]; return Y[(j, k)]
    for L in P3.lines:
        b = m.NewBoolVar("")
        m.Add(sum(xp(p) for p in L) == 2 + 3 * b)
    # B-plane tables
    t0 = time.time(); sizes = []
    for pl in PLb:
        pls = set(pl)
        lj = [j for j, (l, L, pairs) in enumerate(ext) if set(l) <= pls]
        assert len(lj) == 13
        # points of the extended plane
        u = Pb[PLb.index(pl)]
        shape = [len(doms[j]) for j in lj]
        rows = np.indices(shape, dtype=np.int8).reshape(len(shape), -1).T.copy()
        plane3 = set()
        for j in lj: plane3 |= set(ext[j][1])
        assert len(plane3) == 91
        cand = set()
        for p in plane3: cand |= set(P3.lines_on[p])
        in_lines = [c for c in cand if set(P3.lines[c]) <= plane3]
        assert len(in_lines) == 91
        pos = {j: i for i, j in enumerate(lj)}
        for c in in_lines:
            base = 0; terms = []
            for p in P3.lines[c]:
                if p in Bset: base += int(p in Ts)
                else:
                    j, k = owner[p]; terms.append((pos[j], j, k))
            s = np.full(len(rows), base, dtype=np.int16)
            for (i, j, k) in terms:
                ind = np.array([int(k in d) for d in doms[j]], dtype=np.int8)
                s += ind[rows[:, i]]
            rows = rows[(s == 2) | (s == 5)]
            if len(rows) == 0: break
        sizes.append(len(rows))
        if len(rows) == 0:
            return "INFEASIBLE(B-plane table empty)", time.time() - t0, sizes
        m.AddAllowedAssignments([V[j] for j in lj], rows.tolist())
    m.Add(sum(int(p in Ts) for p in B) + sum(Y.values()) * 2 == size) if False else None
    tot = len(Ts) + 2 * sum(Y.values())
    m.Add(tot == size)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
    st = sv.Solve(m)
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = sorted(Ts | {p for (j, k), y in Y.items() if sv.Value(y) for p in ext[j][2][k]})
        chi = np.zeros(820, dtype=int); chi[S] = 1
        print("   SOLUTION line values", set((chi @ P3.inc).tolist()), len(S), flush=True)
        pickle.dump(S, open("/home/claude/tis/SOLUTION_baer.pkl", "wb"))
    return sv.StatusName(st), time.time() - t0, sizes


if __name__ == "__main__":
    found = pickle.load(open("/home/claude/tis/baer_T_classes.pkl", "rb"))
    tl = float(sys.argv[1]) if len(sys.argv) > 1 else 900
    res = []
    for size, T, types in found:
        st, dt, sizes = run(size, T, tl)
        print(f"Baer CSP: |S|={size} |T|={len(T)}: {st} ({dt:.1f}s; B-plane table sizes min {min(sizes)} max {max(sizes)})", flush=True)
        res.append((size, T, st))
    pickle.dump(res, open("/home/claude/tis/res_baer.pkl", "wb"))
