"""Planar (8,13)-sets in PG(2,25) invariant under a planar collineation, CP-SAT with line indicator
variables and the dual (point) equations: a point of S lies on t1 13-lines, a point off S on t0,
(t1,t0) = (13,8) for |S| = 248 and (18,13) for |S| = 273.
usage: psym2.py MODE K TL WORKERS [enum]"""
import sys, time, pickle, json
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, "/home/claude/tis")
import pg25
from pg25 import orbits_of, mat_pow, block_diag
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
L = P2.lines
lines_on = [[] for _ in range(P2.N)]
for j, row in enumerate(L):
    for p in row: lines_on[p].append(j)

def element(mode):
    if mode == "o7":
        c, C = pg25.primitive_companion(3, seed=1); return P2.perm_from_matrix(mat_pow(C, 93)), []
    if mode == "o31":
        c, C = pg25.primitive_companion(3, seed=1); return P2.perm_from_matrix(mat_pow(C, 21)), []
    if mode in ("o13in", "o13out"):
        c, C = pg25.primitive_companion(2, seed=1); Q = mat_pow(C, 48)
        gp = P2.perm_from_matrix(block_diag(Q, np.eye(1, dtype=np.int64))); R = P2.pid((0, 0, 1))
        return gp, [(R, 1 if mode == "o13in" else 0)]
    raise ValueError(mode)

def solve(mode, K, tl, workers, enum=False):
    gp, fixed = element(mode)
    lab, no = orbits_of(P2.N, [gp])
    # line orbits: line j -> orbit index via image under gp
    lineidx = {tuple(row): j for j, row in enumerate(L)}
    gl = np.array([lineidx[tuple(sorted(gp[row]))] for row in L])
    llab, nlo = orbits_of(len(L), [gl])
    m = cp_model.CpModel(); X = [m.NewBoolVar("") for _ in range(no)]; B = [m.NewBoolVar("") for _ in range(nlo)]
    done = set()
    for j, row in enumerate(L):
        if llab[j] in done: continue
        done.add(llab[j])
        cnt = np.bincount(lab[row]); idx = np.nonzero(cnt)[0]
        m.Add(sum(int(cnt[i]) * X[i] for i in idx) == 8 + 5 * B[llab[j]])
    t1, t0 = (13, 8) if K == 248 else (18, 13)
    pdone = set()
    for p in range(P2.N):
        if lab[p] in pdone: continue
        pdone.add(lab[p])
        cnt = np.bincount(llab[lines_on[p]]); idx = np.nonzero(cnt)[0]
        m.Add(sum(int(cnt[i]) * B[i] for i in idx) == t0 + (t1 - t0) * X[lab[p]])
    sizes = np.bincount(lab, minlength=no)
    m.Add(sum(int(sizes[i]) * X[i] for i in range(no)) == K)
    for p, v in fixed: m.Add(X[lab[p]] == v)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = workers
    sols = []
    if enum:
        sv.parameters.enumerate_all_solutions = True
        class CB(cp_model.CpSolverSolutionCallback):
            def __init__(s): super().__init__()
            def on_solution_callback(s): sols.append(tuple(i for i in range(no) if s.Value(X[i])))
        st = sv.Solve(m, CB())
    else:
        st = sv.Solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): sols.append(tuple(i for i in range(no) if sv.Value(X[i])))
    for S in sols[:50]:
        pts = [p for p in range(P2.N) if lab[p] in set(S)]
        chi = np.zeros(P2.N, int); chi[pts] = 1
        assert set(chi[L].sum(1).tolist()) <= {8, 13} and chi.sum() == K
    return sv.StatusName(st), round(sv.WallTime(), 1), no, nlo, sols, lab

if __name__ == "__main__":
    mode, K, tl, w = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    enum = len(sys.argv) > 5
    st, t, no, nlo, sols, lab = solve(mode, K, tl, w, enum)
    print(json.dumps(dict(mode=mode, K=K, status=st, t=t, orbits=no, line_orbits=nlo, nsols=len(sols))), flush=True)
    if sols: pickle.dump(dict(sols=sols, lab=lab), open(f"psym2_{mode}_{K}.pkl", "wb"))
