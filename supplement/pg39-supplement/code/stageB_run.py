"""Run Stage B cubes: pi0 and pi1 sections fixed (see stageB_cubes.py), all other points free,
size 260 or 287 free.  usage: python3 stageB_run.py conflict_budget pencil(0/1) cube_index [cube_index ...]"""
import sys, time, pickle, threading
import numpy as np
from pysat.solvers import Cadical153
sys.path.insert(0, "/home/claude/tis")
from sat3d import build, P3
cubes = pickle.load(open("/home/claude/tis/stageB_cubes.pkl", "rb"))
budget = int(sys.argv[1]); pencil = sys.argv[2] == '1'; idx = [int(x) for x in sys.argv[3:]]
ident = list(range(820))
for ci in idx:
    j, lk, lpts, S0, sec = cubes[ci]
    pi0 = [k for k, p in enumerate(P3.pts) if p[3] == 0]
    O = P3.pid[(0, 0, 0, 1)]
    # pi1 points: l and p + b O
    pi1 = set(lpts) | {O}
    for p in lpts:
        for b in range(1, 9):
            v = list(P3.pts[p]); v[3] = b
            from pg9 import normalise
            pi1.add(P3.pid[normalise(tuple(v))])
    S0s, secs = set(S0), set(sec)
    fixed = [(p, int(p in S0s)) for p in pi0] + [(p, int(p in secs)) for p in pi1 if p not in set(pi0)]
    t0 = time.time()
    e, X, orbs, lab = build([ident], fixed, pencil=pencil)
    s = Cadical153(bootstrap_with=e.cls)
    tb = time.time() - t0
    s.conf_budget(budget)
    t1 = time.time(); r = s.solve_limited()
    st = s.accum_stats()
    status = {True: "SAT", False: "UNSAT", None: "TIMEOUT"}[r]
    print(f"cube {ci} (26_{j}, line {lk}, pencil={pencil}, {e.nv} vars, {len(e.cls)} clauses): {status} after {time.time()-t1:.0f}s (build {tb:.0f}s); conflicts {st.get('conflicts')}, decisions {st.get('decisions')}", flush=True)
    if r:
        m = s.get_model(); S = [p for p in range(820) if m[X[lab[p]] - 1] > 0]
        chi = np.zeros(820, dtype=int); chi[S] = 1
        print("FOUND |S| =", len(S), "line values", set((chi @ P3.inc).tolist()), flush=True)
        pickle.dump(S, open(f"/home/claude/tis/STAGEB_SOLUTION_cube{ci}.pkl", "wb"))
    s.delete()
