"""Exhaustive classification of (2,5)-sets in PG(2,9) by SAT with orbit blocking.

Normal form of a set S: the line at infinity l0 (x0 = 0) is a 5-secant with S cap l0 = T
(T a representative of a PGammaL(2,9)-orbit of 5-subsets of l0) and O = (1,0,0) in S.
Every solution found is turned into its whole isomorphism class: all normal-form images
of S are generated explicitly and blocked, so each SAT call returns a new class and the
final UNSAT call certifies completeness (for that T-type)."""
import sys, time, itertools, pickle
from pysat.solvers import Cadical153
import pynauty
from pg9 import MUL, ADD, NEG, INV, FROB, normalise
from satplane import plane_model
from planar import linf, O, lines, pts, pid, P2, canon

NPT = 91
lines_set = [set(L) for L in lines]


def matvec(M, x):
    return tuple(_dot(M[r], x) for r in range(3))


def _dot(a, b):
    s = 0
    for u, v in zip(a, b):
        s = ADD[s][MUL[u][v]]
    return s


def inv3(M):
    A = [list(M[r]) + [1 if r == c else 0 for c in range(3)] for r in range(3)]
    for c in range(3):
        p = next(r for r in range(c, 3) if A[r][c])
        A[c], A[p] = A[p], A[c]
        iv = INV[A[c][c]]; A[c] = [MUL[iv][x] for x in A[c]]
        for r in range(3):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [ADD[A[r][k]][NEG[MUL[f][A[c][k]]]] for k in range(6)]
    return [row[3:] for row in A]


def perm_of(M, frob=False):
    out = []
    for p in pts:
        x = tuple(FROB[c] for c in p) if frob else p
        out.append(pid[normalise(matvec(M, x))])
    return out


def stab_l0_O():
    """All collineations fixing O=(1,0,0) and l0 (x0=0): x -> diag(1,A) x^(sigma), A in GL(2,9)."""
    G = []
    for a, b, c, d in itertools.product(range(9), repeat=4):
        if ADD[MUL[a][d]][NEG[MUL[b][c]]] == 0:
            continue
        M = [[1, 0, 0], [0, a, b], [0, c, d]]
        for fr in (False, True):
            G.append(perm_of(M, fr))
    return G


GSTAB = stab_l0_O()
assert len(GSTAB) == 11520
linf_set = set(linf)


def index_by_target(T):
    """dict: 5-subset T' of l0 (frozenset) -> list of h in GSTAB with h(T') = T."""
    Tf = frozenset(T); D = {}
    for h in GSTAB:
        pre = frozenset(p for p in linf if h[p] in Tf)
        D.setdefault(pre, []).append(h)
    return D


def normal_images(S, T, D):
    """All images of S (under PGammaL(3,9)) in normal form (l0 cap = T, O in S)."""
    Sset = set(S); imgs = set()
    for L in lines:
        if len(Sset & set(L)) != 5:
            continue
        u, w = pts[L[0]], pts[L[1]]
        for o in S:
            if o in L:
                continue
            M = [[pts[o][r], u[r], w[r]] for r in range(3)]       # columns O', u, w
            g1 = perm_of(inv3(M))
            Tp = frozenset(g1[p] for p in Sset if p in L)
            assert Tp <= linf_set and g1[o] == O
            for h in D.get(Tp, []):
                imgs.add(frozenset(h[g1[p]] for p in S))
    return imgs


def aut_info(S):
    """|Aut(S)| and a summary of its elements (order, #fixed points) acting on points."""
    n = 182
    adj = {p: [91 + j for j in P2.lines_on[p]] for p in range(91)}
    Sset = set(S)
    col = [set(p for p in range(91) if p in Sset), set(p for p in range(91) if p not in Sset), set(range(91, 182))]
    g = pynauty.Graph(n, directed=False, adjacency_dict=adj, vertex_coloring=col)
    gens, s1, s2, _, _ = pynauty.autgrp(g)
    gens = [tuple(x[:91]) for x in gens]
    ident = tuple(range(91)); grp = {ident}; frontier = [ident]
    while frontier:
        nf = []
        for a in frontier:
            for gg in gens:
                b = tuple(gg[a[i]] for i in range(91))
                if b not in grp:
                    grp.add(b); nf.append(b)
        frontier = nf
    from pg9 import perm_order
    summ = {}
    for a in grp:
        key = (perm_order(list(a)), sum(1 for i in range(91) if a[i] == i))
        summ[key] = summ.get(key, 0) + 1
    return len(grp), dict(sorted(summ.items()))


def classify(K, tl=None):
    G1440 = None
    subsets = list(itertools.combinations(range(10), 5))
    # PGammaL(2,9)-orbits on 5-subsets of l0 (use GSTAB restricted to l0)
    seen = set(); reps = []
    l0acts = {tuple(h[p] for p in linf) for h in GSTAB}
    pos = {p: i for i, p in enumerate(linf)}
    for Tset in subsets:
        T = frozenset(linf[i] for i in Tset)
        if T in seen:
            continue
        orb = {frozenset(h[p] for p in T) for h in GSTAB}
        seen |= orb; reps.append(T)
    classes = {}
    for T in reps:
        D = index_by_target(T)
        fixed = [(p, 1 if p in T else 0) for p in linf] + [(O, 1)]
        e, X, B = plane_model(lines, P2.lines_on, K, fixed)
        s = Cadical153(bootstrap_with=e.cls)
        t0 = time.time(); nfound = 0; nblock = 0
        while s.solve():
            m = s.get_model()
            S = [p for p in range(NPT) if m[X[p] - 1] > 0]
            c, a = canon(S)
            imgs = normal_images(S, T, D)
            assert frozenset(S) in imgs
            for I in imgs:
                s.add_clause([(-X[p] if p in I else X[p]) for p in range(NPT)])
            nblock += len(imgs)
            if c not in classes:
                classes[c] = S
            nfound += 1
            print(f"  K={K} T#{reps.index(T)}: class found |Aut|={a:.0f}, {len(imgs)} normal images ({time.time()-t0:.0f}s)", flush=True)
        s.delete()
        print(f" K={K} T#{reps.index(T)}: done, {nfound} classes through this T-type, {nblock} blocked, {time.time()-t0:.0f}s", flush=True)
    return classes


if __name__ == "__main__":
    res = {}
    for K in map(int, sys.argv[1:] or ["26", "35"]):
        cl = classify(K)
        res[K] = list(cl.values())
        print(f"K={K}: {len(cl)} classes", flush=True)
        for S in res[K]:
            n, summ = aut_info(S)
            print(f"   |Aut|={n} elements (order,fixedpts):count {summ}", flush=True)
        pickle.dump(res, open("/home/claude/tis/planar_classes.pkl", "wb"))
