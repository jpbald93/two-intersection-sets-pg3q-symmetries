"""Involution of type (2,2) (biaxial): g = diag(1,1,-1,-1), fixed lines l1 = <e0,e1>, l2 = <e2,e3>.
Lemma: a = |S cap l1|, b = |S cap l2| in {2,5}; for P in l1, Q in l2 the transversal PQ meets S in
P,Q (as in S) plus k pairs, k = 1 (P,Q not in S), 2 (exactly one in S), 0 (both in S); and
|S| = 260 for (a,b) = (2,2),(5,5), 287 for (2,5).
Case split: A1 = S cap l1 and A2 = S cap l2 up to PGL(2,9) x PGL(2,9) (and swap), then the section
of the plane tau = <l1, e2> (x3 = 0), which is a planar (2,5)-set invariant under the homology
diag(1,1,-1) with axis l1, is enumerated (SAT) and reduced modulo the stabiliser; for each
representative the 3D orbit model is decided by CP-SAT."""
import sys, time, pickle, itertools
import numpy as np
from pysat.solvers import Cadical153
from pg9 import normalise, NEG, MUL, ADD, FROB, orbits
from satplane import plane_model
import cases
from cases import P3, P2, perm, solve, m1

line_pts = sorted({normalise((a, b)) for a in range(9) for b in range(9) if a or b})
lpid = {p: i for i, p in enumerate(line_pts)}
GL2 = [(a, b, c, d) for a, b, c, d in itertools.product(range(9), repeat=4) if ADD[MUL[a][d]][NEG[MUL[b][c]]]]


def act_line(M, i):
    a, b, c, d = M; x, y = line_pts[i]
    return lpid[normalise((ADD[MUL[a][x]][MUL[b][y]], ADD[MUL[c][x]][MUL[d][y]]))]


PGL2 = sorted({tuple(act_line(M, i) for i in range(10)) for M in GL2})


def subset_reps(k):
    seen = set(); out = []
    for T in itertools.combinations(range(10), k):
        if T in seen:
            continue
        out.append(T); seen |= {tuple(sorted(h[i] for i in T)) for h in PGL2}
    return out


# plane x3 = 0 as PG(2,9) with coordinates (x0,x1,x2): P2 indexing
def p2_index(x):
    return P2.pid[normalise(x)]


def plane_options(A1):
    """All (2,5)-sets in the plane (x0,x1,x2) invariant under diag(1,1,-1) whose section on the
    axis x2 = 0 is A1 (indices into line_pts) -- both statuses of the centre e2."""
    axis = {p2_index((line_pts[i][0], line_pts[i][1], 0)): int(i in A1) for i in range(10)}
    h = [p2_index((p[0], p[1], NEG[p[2]])) for p in P2.pts]
    out = []
    for K in (26, 35):
        e, X, B = plane_model(P2.lines, P2.lines_on, K, list(axis.items()))
        for p in range(91):
            if h[p] != p:
                e.cls += [[-X[p], X[h[p]]], [X[p], -X[h[p]]]]
        s = Cadical153(bootstrap_with=e.cls)
        while s.solve():
            mm = s.get_model()
            S = [p for p in range(91) if mm[X[p] - 1] > 0]
            out.append(S)
            Sset = set(S)
            s.add_clause([(-X[p] if p in Sset else X[p]) for p in range(91)])
        s.delete()
    return out


def run(tl=600):
    C2 = P2.pid[(0, 0, 1)]
    results = []
    for a, b in ((2, 2), (2, 5), (5, 5)):
        for A1 in subset_reps(a):
            opts = plane_options(A1)
            # group acting on the plane section: diag(B, mu), B in GL(2,9) with B(A1) = A1, mu in F9*
            stab = [M for M in GL2 if tuple(sorted(act_line(M, i) for i in A1)) == tuple(A1)]
            gens = []
            for M in stab:
                for mu in range(1, 9):
                    A3 = [[M[0], M[1], 0], [M[2], M[3], 0], [0, 0, mu]]
                    gens.append([p2_index(tuple(ADD[ADD[MUL[A3[r][0]][x[0]]][MUL[A3[r][1]][x[1]]]][MUL[A3[r][2]][x[2]]] for r in range(3))) for x in P2.pts])
            gens = [list(x) for x in {tuple(g) for g in gens}]
            optset = {frozenset(S) for S in opts}
            reps_by_status = {0: [], 1: []}
            seen = set()
            for S in opts:
                fs = frozenset(S)
                if fs in seen:
                    continue
                orb = {fs}; fr = [fs]
                while fr:
                    nf = []
                    for T in fr:
                        for g in gens:
                            U = frozenset(g[p] for p in T)
                            if U not in orb:
                                orb.add(U); nf.append(U)
                    fr = nf
                assert orb <= optset
                seen |= orb
                reps_by_status[int(C2 in fs)].append(sorted(fs))
            print(f"a={a} A1={A1}: {len(opts)} invariant plane sections, orbit reps: centre out {len(reps_by_status[0])}, centre in {len(reps_by_status[1])}", flush=True)
            for A2 in subset_reps(b):
                if a == 5 and b == 5 and A2 < A1:
                    pass
                # Q0 = e2 = line_pts index of (1,0) on l2 coordinates (x2,x3)
                q0 = lpid[(1, 0)]
                # we may move Q0 anywhere on l2 using PGL(2,9)_{A2}: choose Q0 status in/out; need a point
                # of l2 with that status -- move A2 so that Q0 has the required status
                for status in (0,):          # one plane through l1 suffices (exhaustive)
                    # choose an image of A2 under PGL2 with q0 in/out as required
                    A2img = None
                    for hh in PGL2:
                        T = tuple(sorted(hh[i] for i in A2))
                        if (q0 in T) == bool(status):
                            A2img = T; break
                    if A2img is None:
                        continue
                    for S2 in reps_by_status[status]:
                        fixed = []
                        for i in range(10):
                            fixed.append((P3.pid[normalise((line_pts[i][0], line_pts[i][1], 0, 0))], int(i in A1)))
                            fixed.append((P3.pid[normalise((0, 0, line_pts[i][0], line_pts[i][1]))], int(i in A2img)))
                        S2set = set(S2)
                        for k, x in enumerate(P2.pts):
                            fixed.append((P3.pid[normalise(tuple(x) + (0,))], int(k in S2set)))
                        g = perm([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, m1, 0], [0, 0, 0, m1]])
                        st, dt, S, no = solve([g], fixed, tl=tl, sizes=(287,) if a != b else (260,))
                        print(f"  (a,b)=({a},{b}) A1={A1} A2={A2img} Q0 {'in' if status else 'out'} |sec|={len(S2)}: {st} ({dt:.1f}s)", flush=True)
                        results.append((a, b, A1, A2img, status, S2, st))
                        if S is not None:
                            pickle.dump(S, open("/home/claude/tis/SOLUTION_biaxial.pkl", "wb"))
    return results


if __name__ == "__main__":
    r = run(float(sys.argv[1]) if len(sys.argv) > 1 else 600)
    pickle.dump(r, open("/home/claude/tis/res_biaxial.pkl", "wb"))
