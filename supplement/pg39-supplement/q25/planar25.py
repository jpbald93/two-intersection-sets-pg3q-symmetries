"""Sets of type (8,13) in PG(2,25) (sizes 248 = 8*31 and 273 = 13*21), the possible plane sections of a
set of type (8,13) in PG(3,25).  Searches: invariant under subgroups of a Singer cycle (orders 31, 7, 3,
21, 93, ...), and with no symmetry.  usage: python3 planar25.py MODE TL"""
import sys, time, pickle
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, "/home/claude/tis")
import pg25
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
L = P2.lines
c, C = pg25.primitive_companion(3, seed=1)
S = P2.perm_from_matrix(C)
from pg25 import orbits_of


def model(gperm_list, K, tl, enum=False):
    if gperm_list:
        lab, no = orbits_of(P2.N, gperm_list)
    else:
        lab, no = np.arange(P2.N), P2.N
    m = cp_model.CpModel(); X = [m.NewBoolVar("") for _ in range(no)]
    seen = set()
    for row in L:
        key = tuple(sorted(lab[row]))
        if key in seen: continue
        seen.add(key)
        b = m.NewBoolVar(""); m.Add(sum(X[lab[p]] for p in row) == 8 + 5 * b)
    sizes = np.bincount(lab, minlength=no)
    m.Add(sum(int(sizes[j]) * X[j] for j in range(no)) == K)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 2
    sols = []
    if enum:
        sv.parameters.enumerate_all_solutions = True; sv.parameters.num_workers = 1
        class CB(cp_model.CpSolverSolutionCallback):
            def __init__(s): super().__init__()
            def on_solution_callback(s): sols.append([p for p in range(P2.N) if s.Value(X[lab[p]])])
        st = sv.Solve(m, CB())
    else:
        st = sv.Solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            sols.append([p for p in range(P2.N) if sv.Value(X[lab[p]])])
    return sv.StatusName(st), sv.WallTime(), no, sols


def check(Sset):
    chi = np.zeros(P2.N, dtype=np.int32); chi[Sset] = 1
    return sorted(set(chi[L].sum(axis=1).tolist()))


if __name__ == "__main__":
    mode = sys.argv[1]; tl = float(sys.argv[2])
    if mode == "singer":
        for d in (31, 7, 3, 21, 93, 217):
            g = S
            for K in (248, 273):
                gp = np.array(S)
                # element of order d in the Singer cycle: S^(651/d)
                e = 651 // d
                G = pg25.mat_pow(C, e)
                gp = P2.perm_from_matrix(G)
                st, wt, no, sols = model([gp], K, tl, enum=True)
                print(f"Singer subgroup of order {d}, size {K}: {st}, {len(sols)} invariant sets ({no} orbits, {wt:.1f}s)" +
                      (f"; line values {check(sols[0])}" if sols else ""), flush=True)
                if sols: pickle.dump(sols, open(f"/home/claude/tis/planar25_singer{d}_{K}.pkl", "wb"))
    if mode == "free":
        for K in (248, 273):
            st, wt, no, sols = model([], K, tl)
            print(f"no symmetry, size {K}: {st} ({wt:.1f}s)" + (f"; line values {check(sols[0])}" if sols else ""), flush=True)
            if sols: pickle.dump(sols, open(f"/home/claude/tis/planar25_free_{K}.pkl", "wb"))
