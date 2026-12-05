"""Remaining odd-order cases: order 7, order 5 of type Q+1+1 and Q1+Q2 (and order 13 again)."""
import sys, time, pickle, itertools
import numpy as np
sys.path.insert(0, "/home/claude/tis")
from cases import P3, P2, solve, perm
from classes import reps
from pg9 import orbits, normalise

R = reps()
tl = float(sys.argv[2]) if len(sys.argv) > 2 else 900
which = sys.argv[1]


def planar_invariant_sets(gperm2, K):
    """All (2,5)-sets of size K in PG(2,9) that are unions of orbits of the planar permutation gperm2."""
    orbs, lab = orbits(91, [gperm2])
    out = []
    n = len(orbs)
    assert n <= 22
    inc = P2.inc.astype(np.int64)
    sizes = np.array([len(o) for o in orbs])
    for mask in range(1 << n):
        sel = [j for j in range(n) if mask >> j & 1]
        if sizes[sel].sum() != K:
            continue
        chi = np.zeros(91, dtype=np.int64)
        for j in sel:
            chi[orbs[j]] = 1
        v = chi @ inc
        if np.all((v == 2) | (v == 5)):
            out.append([p for p in range(91) if chi[p]])
    return out


if which in ("7", "13"):
    name = "7 (cubic+1)" if which == "7" else "13 (cubic+1)"
    A, fr = R[name]
    g = perm(A)
    P0 = P3.pid[(0, 0, 0, 1)]
    assert g[P0] == P0
    # restriction to pi0 = {x3 = 0} in P2 coordinates
    to3 = [P3.pid[normalise(tuple(p) + (0,))] for p in P2.pts]
    from3 = {v: k for k, v in enumerate(to3)}
    g2 = [from3[g[to3[k]]] for k in range(91)]
    K = 35 if which == "7" else 26
    secs = planar_invariant_sets(g2, K)
    print(f"order {which}: {len(secs)} invariant {K}-sets in pi0", flush=True)
    size = 260 if which == "7" else 287
    for i, S2 in enumerate(secs):
        fixed = [(to3[k], int(k in set(S2))) for k in range(91)]
        # P0 in S iff |S| = 260 (order 7) / 287 (order 13); try both sizes generally
        for sz in (260, 287):
            st, dt, S, no = solve([g], fixed, tl=tl, sizes=(sz,))
            print(f"  order {which}: section #{i} |S|={sz}: {st} ({dt:.1f}s)", flush=True)
            if S is not None:
                pickle.dump(S, open(f"/home/claude/tis/SOLUTION_{which}.pkl", "wb"))

if which == "5a":
    A, fr = R["5 (Q+1+1)"]
    g = perm(A)
    ell = [k for k, p in enumerate(P3.pts) if p[0] == 0 and p[1] == 0]
    m_ = [k for k, p in enumerate(P3.pts) if p[2] == 0 and p[3] == 0]
    assert all(g[p] == p for p in ell)
    o1 = set(); x = P3.pid[(1, 0, 0, 0)]
    for _ in range(5):
        o1.add(x); x = g[x]
    assert len(o1) == 5
    # PGL(2,9)-orbit reps of 2- and 5-subsets of ell (coordinates (x2,x3))
    from biaxial import subset_reps, line_pts
    for a in (2, 5):
        for T in subset_reps(a):
            Tset = {P3.pid[normalise((0, 0) + line_pts[i])] for i in T}
            fixed = [(p, int(p in Tset)) for p in ell] + [(p, int(p in o1)) for p in m_]
            st, dt, S, no = solve([g], fixed, tl=tl)
            print(f"order 5 (Q+1+1): |S cap l|={a} T={T}: {st} ({dt:.1f}s)", flush=True)
            if S is not None:
                pickle.dump(S, open("/home/claude/tis/SOLUTION_5a.pkl", "wb"))

if which == "5b":
    A, fr = R["5 (Q1+Q2)"]
    g = perm(A)
    W1 = [k for k, p in enumerate(P3.pts) if p[2] == 0 and p[3] == 0]
    W2 = [k for k, p in enumerate(P3.pts) if p[0] == 0 and p[1] == 0]
    def orb(x):
        o = set()
        for _ in range(5):
            o.add(x); x = g[x]
        return o
    o1 = orb(P3.pid[(1, 0, 0, 0)]); o2 = orb(P3.pid[(0, 0, 1, 0)])
    assert len(o1) == 5 and len(o2) == 5
    fixed = [(p, int(p in o1)) for p in W1] + [(p, int(p in o2)) for p in W2]
    st, dt, S, no = solve([g], fixed, tl=tl, sizes=(260,))
    print(f"order 5 (Q1+Q2): {st} ({dt:.1f}s)", flush=True)
    if S is not None:
        pickle.dump(S, open("/home/claude/tis/SOLUTION_5b.pkl", "wb"))
