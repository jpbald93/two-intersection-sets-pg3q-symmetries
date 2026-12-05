"""Planar sets of type (8,13) in PG(2,25) invariant under a given planar collineation of prime order.
Modes:
  o7   : element of order 7 of a Singer cycle (fixed-point-free), size 273 (and 248 for reference)
  o13  : Q (+) 1, Q a 2x2 block of order 13: fixes R=(0:0:1) and the line x2=0 setwise;
         size 248 with R in K, size 273 with R not in K
usage: python3 psym.py MODE TL WORKERS"""
import sys, time, pickle, json
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, "/home/claude/tis")
import pg25
from pg25 import orbits_of, mat_pow, block_diag
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
L = P2.lines

def solve(gp, K, tl, workers, fixed=()):
    lab, no = orbits_of(P2.N, [gp])
    m = cp_model.CpModel(); X = [m.NewBoolVar("") for _ in range(no)]
    seen = set(); dom = cp_model.Domain.FromValues([8, 13])
    for row in L:
        key = tuple(sorted(lab[row]))
        if key in seen: continue
        seen.add(key)
        cnt = np.bincount(lab[row]); idx = np.nonzero(cnt)[0]
        m.AddLinearExpressionInDomain(sum(int(cnt[j]) * X[j] for j in idx), dom)
    sizes = np.bincount(lab, minlength=no)
    m.Add(sum(int(sizes[j]) * X[j] for j in range(no)) == K)
    for p, v in fixed: m.Add(X[lab[p]] == v)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = workers
    st = sv.Solve(m)
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [p for p in range(P2.N) if sv.Value(X[lab[p]])]
        chi = np.zeros(P2.N, int); chi[sol] = 1
        assert set(chi[L].sum(1).tolist()) <= {8, 13} and chi.sum() == K
    return sv.StatusName(st), round(sv.WallTime(), 1), no, len(seen), sol

if __name__ == "__main__":
    mode, tl, w = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    if mode == "o7":
        c, C = pg25.primitive_companion(3, seed=1)
        gp = P2.perm_from_matrix(mat_pow(C, 93))
        for K in (273, 248):
            st, t, no, nl, sol = solve(gp, K, tl, w)
            print(json.dumps(dict(mode=mode, K=K, status=st, t=t, orbits=no, line_orbits=nl, found=sol is not None)), flush=True)
            if sol: pickle.dump(sol, open(f"o7_{K}.pkl", "wb"))
    if mode == "o13":
        c, C = pg25.primitive_companion(2, seed=1)              # order 624
        Q = mat_pow(C, 48)                                     # order 13
        G = block_diag(Q, np.eye(1, dtype=np.int64))
        gp = P2.perm_from_matrix(G); R = P2.pid((0, 0, 1))
        assert gp[R] == R and int((gp == np.arange(P2.N)).sum()) == 1
        for K, v in ((248, 1), (273, 0)):
            st, t, no, nl, sol = solve(gp, K, tl, w, fixed=[(R, v)])
            print(json.dumps(dict(mode=mode, K=K, R_in_K=v, status=st, t=t, orbits=no, line_orbits=nl, found=sol is not None)), flush=True)
            if sol: pickle.dump(sol, open(f"o13_{K}.pkl", "wb"))
