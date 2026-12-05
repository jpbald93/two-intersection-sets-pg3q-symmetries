"""Independent check of the Baer B-plane tables: for each admissible T and each B-plane, count the
planar (2,5)-sets in PG(2,9) invariant under x -> x^3 with fixed part = image of T cap plane,
by SAT in the standard plane.  Compare with the table sizes of baer_csp (printed by run)."""
import sys, pickle, itertools
sys.path.insert(0, "/home/claude/tis")
from satplane import plane_model
from pysat.solvers import Cadical153
from pg9 import normalise, FROB, MUL, ADD
P2 = pickle.load(open("/home/claude/tis/P2.pkl", "rb"))
exec(open("/home/claude/tis/baer_pre.py").read().split("P2 = pg(2)")[0])
Pb = pg(3)
def dotb(u, v): return sum(a * b for a, b in zip(u, v)) % 3
sig2 = [P2.pid[normalise(tuple(FROB[c] for c in p))] for p in P2.pts]
B2 = [k for k in range(91) if sig2[k] == k]; assert len(B2) == 13
def count(fixedpart_mask_pts, K):
    e, X, Bv = plane_model(P2.lines, P2.lines_on, K, [(k, int(k in fixedpart_mask_pts)) for k in B2])
    for p in range(91):
        if sig2[p] != p: e.cls += [[-X[p], X[sig2[p]]], [X[p], -X[sig2[p]]]]
    s = Cadical153(bootstrap_with=e.cls); n = 0
    while s.solve():
        mm = s.get_model(); n += 1
        s.add_clause([(-X[p] if mm[X[p]-1] > 0 else X[p]) for p in range(91)])
    s.delete(); return n
found = pickle.load(open("/home/claude/tis/baer_T_classes.pkl", "rb"))
for size, T, types in found:
    Ts = set(T); res = []
    for u in Pb:
        pl = [i for i, p in enumerate(Pb) if dotb(u, p) == 0]
        # basis of the plane over F3
        basis = []
        for i in pl:
            cand = basis + [Pb[i]]
            # independence check over F3 by brute force on combinations
            ok = all(any(c) is False or tuple(sum(cc * v[k] for cc, v in zip(c, cand)) % 3 for k in range(4)) != (0,0,0,0)
                     for c in itertools.product(range(3), repeat=len(cand)) if any(c))
            if ok: basis = cand
            if len(basis) == 3: break
        img = {}
        for k in B2:
            y = P2.pts[k]
            v = tuple(sum(y[r] * basis[r][c] for r in range(3)) % 3 for c in range(4))
            vb = normalise(v)
            img[k] = Pb.index(vb)
        F = {k for k in B2 if img[k] in Ts}
        K = 26 if len(F) % 2 == 0 else 35
        res.append(count(F, K))
    print(f"|S|={size} |T|={len(T)}: planar SAT counts per B-plane: min {min(res)} max {max(res)}; zero in {res.count(0)} planes", flush=True)
