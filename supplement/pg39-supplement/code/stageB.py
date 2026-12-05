"""Stage B (no symmetry assumed): first experiments.
Every (2,5)-set S has a 26-plane; put it at pi0 = {x3 = 0} with S cap pi0 = a class rep 26_j.
The pointwise stabiliser of pi0 is x -> lambda x + t on AG(3,9) = PG(3,9) \\ pi0; so WLOG
O = (0,0,0,1) in S, and for a direction d0 in pi0 \\ S0 (taken up to Aut(S0)) the line O d0
contains a second point of S (it is a 2- or 5-secant through O), WLOG the point O + d0 (dilations).
usage: python3 stageB.py j size orbit_index time_limit_s"""
import sys, time, pickle, threading
import numpy as np
from pysat.solvers import Cadical153
sys.path.insert(0, "/home/claude/tis")
from sat3d import build, P3
from pg9 import normalise, ADD
import pynauty

j = int(sys.argv[1]); size = int(sys.argv[2]); oi = int(sys.argv[3]); tl = float(sys.argv[4])
P2 = pickle.load(open("/home/claude/tis/P2.pkl", "rb"))
S0 = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))[26][j]
S0s = set(S0)
# Aut(S0) orbits on points of pi0 not in S0
adj = {p: [91 + k for k in P2.lines_on[p]] for p in range(91)}
g = pynauty.Graph(182, adjacency_dict=adj, vertex_coloring=[set(S0), set(range(91)) - S0s, set(range(91, 182))])
_, _, _, orb, _ = pynauty.autgrp(g)
reps = sorted({orb[p] for p in range(91) if p not in S0s})
d0 = reps[oi]
to3 = lambda k: P3.pid[normalise(tuple(P2.pts[k]) + (0,))]
O = P3.pid[(0, 0, 0, 1)]
dv = P2.pts[d0]
P0 = P3.pid[normalise(tuple(dv) + (1,))]          # O + d0
fixed = [(to3(k), int(k in S0s)) for k in range(91)] + [(O, 1), (P0, 1)]
ident = list(range(820))
t0 = time.time()
e, X, orbs, lab = build([ident], fixed, sizes=(size,))
print(f"Stage B: S0 = 26_{j}, |S| = {size}, direction orbit {oi}/{len(reps)} (rep {d0}); "
      f"{e.nv} vars, {len(e.cls)} clauses, built in {time.time()-t0:.0f}s", flush=True)
s = Cadical153(bootstrap_with=e.cls)
timer = threading.Timer(tl, s.interrupt); timer.start()
t1 = time.time()
r = s.solve_limited(expect_interrupt=True)
timer.cancel()
st = s.accum_stats()
print(f"result {r} after {time.time()-t1:.0f}s; stats {st}", flush=True)
if r:
    m = s.get_model(); S = [p for p in range(820) if m[X[lab[p]] - 1] > 0]
    chi = np.zeros(820, dtype=int); chi[S] = 1
    print("FOUND |S| =", len(S), "line values", set((chi @ P3.inc).tolist()), flush=True)
    pickle.dump(S, open(f"/home/claude/tis/STAGEB_SOLUTION_{j}_{size}_{oi}.pkl", "wb"))
