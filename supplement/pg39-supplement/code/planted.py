"""Planted-solution control: the standard Hermitian surface H: x0^4+x1^4+x2^4+x3^4 = 0 is invariant
under the homology, biaxial and Baer representatives; fixing the orbit variables to H must give a
feasible orbit model (values {1,4,10}), and the solver must also find some |S|=280 solution when
only half of the orbit variables are fixed to H."""
import sys, pickle, random
sys.path.insert(0, "/home/claude/tis")
from ortools.sat.python import cp_model
from symsearch import build, P3
from classes import reps
from pg9 import NORM, orbits
H = {k for k, p in enumerate(P3.pts) if sum(NORM[c] for c in p) % 3 == 0}
random.seed(1)
for name in ["2 homology (1,3)", "2 (2,2)", "2 Baer (Frobenius)"]:
    A, fr = reps()[name]
    g = P3.perm_from_matrix(A, frob=fr)
    assert {g[p] for p in H} == H, name
    m, X, orbs, nl = build([g], (1, 4, 10), sizes=(280,))
    half = random.sample(range(len(orbs)), len(orbs) // 2)
    for j in half:
        m.Add(X[j] == int(orbs[j][0] in H))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 300; sv.parameters.num_workers = 1
    st = sv.Solve(m)
    print(f"planted control {name}: H invariant; half of {len(orbs)} orbit variables fixed to H -> {sv.StatusName(st)} ({sv.WallTime():.1f}s)", flush=True)
