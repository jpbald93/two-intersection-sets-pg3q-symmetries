"""SAT (CaDiCaL) encoding of the orbit model for (2,5)-sets in PG(3,9) invariant under a group.
Variables: one per point orbit (x), one per line orbit (b: 5-secant), one per plane orbit (c: 35-plane),
z (|S| = 287).  Constraints (two-directional totalizers):
  line: sum x = 2 + 3b ;  plane: sum x = 26 + 9c ;  star: sum_{L on p} b = 26 + 9z + 30 x_p ;
  (|S| = 260 + 27 z follows from these.)"""
import sys, time, pickle
import numpy as np
from pysat.solvers import Cadical153
sys.path.insert(0, "/home/claude/tis")
from pg9 import orbits
from satplane import Enc

P3 = pickle.load(open("/home/claude/tis/P3.pkl", "rb"))


def build(gens, fixed=(), sizes=(260, 287), star=True, planes=True, pencil=False):
    orbs, lab = orbits(820, gens)
    e = Enc()
    X = [e.new() for _ in orbs]
    z = e.new()
    if sizes == (260,): e.cls.append([-z])
    if sizes == (287,): e.cls.append([z])
    Bk = {}; lb = [None] * len(P3.lines)
    for j, L in enumerate(P3.lines):
        key = tuple(sorted(lab[p] for p in L))
        if key not in Bk:
            b = e.new(); Bk[key] = b
            r = e.totalizer([X[lab[p]] for p in L])
            e.cls += [[r[2]], [-r[6]], [-r[3], r[5]], [-b, r[5]], [b, -r[3]]]
        lb[j] = Bk[key]
    pc = [None] * len(P3.planes)
    if planes:
        Ck = {}
        for k, Pl in enumerate(P3.planes):
            key = tuple(sorted(lab[p] for p in Pl))
            if key in Ck:
                pc[k] = Ck[key]; continue
            c = e.new(); Ck[key] = c; pc[k] = c
            r = e.totalizer([X[lab[p]] for p in Pl])
            # sum in {26, 35}; c <-> sum >= 27
            e.cls += [[r[26]], [-r[36]], [-r[27], r[35]], [-c, r[35]], [c, -r[27]]]
    if pencil and planes:
        # Lemma (duality): the number of 35-planes through a line L is |S cap L| + 3z = 2 + 3 b_L + 3 z
        import numpy as _np
        LP = (P3.inc.T.astype(_np.int32) @ P3.plane_inc.astype(_np.int32)) == 10
        doneL = set()
        for j in range(len(P3.lines)):
            if lb[j] in doneL: continue
            doneL.add(lb[j])
            ks = _np.nonzero(LP[j])[0]
            r = e.totalizer([pc[k] for k in ks])
            b = lb[j]
            for bv in (0, 1):
                for zv in (0, 1):
                    n = 2 + 3 * bv + 3 * zv
                    guard = [b if bv == 0 else -b, z if zv == 0 else -z]
                    e.cls.append(guard + [r[n]])
                    if n + 1 <= 10: e.cls.append(guard + [-r[n + 1]])
    if star:
        done = set()
        for p in range(820):
            if lab[p] in done: continue
            done.add(lab[p])
            r = e.totalizer([lb[j] for j in P3.lines_on[p]])
            x = X[lab[p]]
            # values: (x,z) -> 26,35,56,65
            for xv in (0, 1):
                for zv in (0, 1):
                    n = 26 + 9 * zv + 30 * xv
                    guard = [x if xv == 0 else -x, z if zv == 0 else -z]
                    e.cls.append(guard + [r[n]])
                    e.cls.append(guard + [-r[n + 1]])
    # |S| = 260 + 27 z is implied by the line and star constraints (Tallini Scafati counting)
    for p, v in fixed:
        e.cls.append([X[lab[p]] if v else -X[lab[p]]])
    return e, X, orbs, lab


def solve(gens, fixed=(), sizes=(260, 287), timeout=None, **kw):
    t0 = time.time()
    e, X, orbs, lab = build(gens, fixed, sizes, **kw)
    s = Cadical153(bootstrap_with=e.cls)
    tb = time.time() - t0
    ok = s.solve()
    S = None
    if ok:
        m = s.get_model()
        S = [p for j, o in enumerate(orbs) if m[X[j] - 1] > 0 for p in o]
        chi = np.zeros(820, dtype=int); chi[S] = 1
        assert set((chi @ P3.inc).tolist()) <= {2, 5}
    s.delete()
    return ("SAT" if ok else "UNSAT"), tb, time.time() - t0, S, len(orbs), e.nv, len(e.cls)
