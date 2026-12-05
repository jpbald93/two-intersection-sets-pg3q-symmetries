"""Decide existence of a point set of PG(3,9) invariant under a given collineation group
whose line intersections lie in a given set of values.

usage: python3 symsearch.py VALUES TIMELIMIT [class-name-substring ...]
  VALUES = "2,5" (the problem) or "1,4,10" (Hermitian positive control)
"""
import sys, time, pickle
from ortools.sat.python import cp_model
from pg9 import orbits
from classes import reps

P3 = pickle.load(open("/home/claude/tis/P3.pkl", "rb"))


def build(gens, values, planes=None, sizes=None):
    orbs, lab = orbits(820, gens)
    m = cp_model.CpModel()
    X = [m.NewBoolVar(f"o{j}") for j in range(len(orbs))]
    seen = set(); nl = 0
    for L in P3.lines:
        key = tuple(sorted(lab[p] for p in L))
        if key in seen:
            continue
        seen.add(key); nl += 1
        expr = sum(X[lab[p]] for p in L)
        if values == (2, 5):
            b = m.NewBoolVar("")
            m.Add(expr == 2 + 3 * b)
        else:
            m.AddLinearExpressionInDomain(expr, cp_model.Domain.FromValues(list(values)))
    if planes:
        seenp = set()
        for Pl in P3.planes:
            key = tuple(sorted(lab[p] for p in Pl))
            if key in seenp:
                continue
            seenp.add(key)
            m.AddLinearExpressionInDomain(sum(X[lab[p]] for p in Pl), cp_model.Domain.FromValues(list(planes)))
    if sizes:
        m.AddLinearExpressionInDomain(sum(len(o) * X[j] for j, o in enumerate(orbs)),
                                      cp_model.Domain.FromValues(list(sizes)))
    return m, X, orbs, nl


def run(name, A, fr, values, tl):
    perm = P3.perm_from_matrix(A, frob=fr)
    if values == (2, 5):
        m, X, orbs, nl = build([perm], values, planes=(26, 35), sizes=(260, 287))
    else:
        m, X, orbs, nl = build([perm], values, sizes=(280,) if values == (1, 4, 10) else None)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 2
    t0 = time.time(); st = sv.Solve(m); dt = time.time() - t0
    extra = ""
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [p for j, o in enumerate(orbs) if sv.Value(X[j]) for p in o]
        import numpy as np
        chi = np.zeros(820, dtype=int); chi[S] = 1
        inter = chi @ P3.inc
        extra = f" |S|={len(S)} line values {sorted(set(inter.tolist()))}"
        assert set(inter.tolist()) <= set(values)
        pickle.dump(S, open(f"/home/claude/tis/sol_{values}_{name.split()[0]}_{abs(hash(name))%1000}.pkl", "wb"))
    print(f"{str(values):10s} {name:24s} orbits {len(orbs):4d} line-orbits {nl:5d}: {sv.StatusName(st)} ({dt:.1f}s){extra}", flush=True)


if __name__ == "__main__":
    values = tuple(int(v) for v in sys.argv[1].split(","))
    tl = float(sys.argv[2]); pats = sys.argv[3:]
    for name, (A, fr) in reps().items():
        if pats and not any(p in name for p in pats):
            continue
        run(name, A, fr, values, tl)
