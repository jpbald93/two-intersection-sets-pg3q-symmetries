"""Stage A drivers: (2,5)-sets in PG(3,9) invariant under a collineation of prime order,
reduced by the fixed-structure lemmas (see paper Section 7, draft v4)."""
import sys, time, pickle, itertools
import numpy as np
from ortools.sat.python import cp_model
from pg9 import orbits, normalise, NEG, MUL, ADD, FROB

P3 = pickle.load(open("/home/claude/tis/P3.pkl", "rb"))
P2 = pickle.load(open("/home/claude/tis/P2.pkl", "rb"))
m1 = NEG[1]


def embed_plane(S2, coord):
    """Embed a planar set (indices into P2.pts) into the plane of PG(3,9) where coordinate
    `coord` is 0 (the other three coordinates in order)."""
    out = []
    for k in S2:
        a = list(P2.pts[k]); a.insert(coord, 0)
        out.append(P3.pid[normalise(tuple(a))])
    return out


def plane_points(coord):
    return [k for k, p in enumerate(P3.pts) if p[coord] == 0]


def solve(gens, fixed, tl=600, workers=1, sizes=(260, 287), extra=None, log=True, hint=None):
    orbs, lab = orbits(820, gens)
    m = cp_model.CpModel()
    X = [m.NewBoolVar("") for _ in orbs]
    seen = set()
    for L in P3.lines:
        key = tuple(sorted(lab[p] for p in L))
        if key in seen:
            continue
        seen.add(key)
        b = m.NewBoolVar(""); m.Add(sum(X[lab[p]] for p in L) == 2 + 3 * b)
    seenp = set()
    for Pl in P3.planes:
        key = tuple(sorted(lab[p] for p in Pl))
        if key in seenp:
            continue
        seenp.add(key)
        b = m.NewBoolVar(""); m.Add(sum(X[lab[p]] for p in Pl) == 26 + 9 * b)
    m.AddLinearExpressionInDomain(sum(len(o) * X[j] for j, o in enumerate(orbs)), cp_model.Domain.FromValues(list(sizes)))
    for p, v in fixed:
        m.Add(X[lab[p]] == v)
    if extra:
        extra(m, X, lab, orbs)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(m); dt = time.time() - t0
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [p for j, o in enumerate(orbs) if sv.Value(X[j]) for p in o]
        chi = np.zeros(820, dtype=int); chi[S] = 1
        assert set((chi @ P3.inc).tolist()) <= {2, 5}
    return sv.StatusName(st), dt, S, len(orbs)


def perm(A, frob=False):
    return P3.perm_from_matrix(A, frob=frob)


# ---------------------------------------------------------------- homology
def homology_cases(planar, tl=600):
    """g = diag(1,1,1,-1): axis x3 = 0, centre C = (0,0,0,1).  C in S, A = S cap axis is a
    planar (2,5)-set: |A| = 26 gives |S| = 287, |A| = 35 gives |S| = 260 (Lemma)."""
    g = perm([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, m1]])
    C = P3.pid[(0, 0, 0, 1)]
    axis = plane_points(3)
    res = []
    for K, reps in planar.items():
        for i, S2 in enumerate(reps):
            A = set(embed_plane(S2, 3))
            fixed = [(C, 1)] + [(p, int(p in A)) for p in axis]
            st, dt, S, no = solve([g], fixed, tl=tl, sizes=(287,) if K == 26 else (260,))
            print(f"homology: axis section class {K}#{i}: {st} ({dt:.1f}s, {no} orbits)", flush=True)
            res.append((K, i, st, S))
    return res


# ---------------------------------------------------------------- involution (2,2)
def biaxial_cases(tl=600):
    """g = diag(1,1,-1,-1): fixed lines l1 = <e0,e1>, l2 = <e2,e3>."""
    g = perm([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, m1, 0], [0, 0, 0, m1]])
    l1 = [k for k, p in enumerate(P3.pts) if p[2] == 0 and p[3] == 0]
    l2 = [k for k, p in enumerate(P3.pts) if p[0] == 0 and p[1] == 0]
    # PGL(2,9)-orbit representatives of 2- and 5-subsets of a projective line (coordinates (a,b))
    line_pts = sorted({normalise((a, b)) for a in range(9) for b in range(9) if a or b})
    lpid = {p: i for i, p in enumerate(line_pts)}
    G = []
    for a, b, c, d in itertools.product(range(9), repeat=4):
        if ADD[MUL[a][d]][NEG[MUL[b][c]]] == 0:
            continue
        G.append(tuple(lpid[normalise((ADD[MUL[a][x]][MUL[b][y]], ADD[MUL[c][x]][MUL[d][y]]))] for (x, y) in line_pts))
    G = sorted(set(G)); assert len(G) == 720
    def reps(k, group):
        seen = set(); out = []
        for T in itertools.combinations(range(10), k):
            if T in seen:
                continue
            out.append(T); seen |= {tuple(sorted(h[i] for i in T)) for h in group}
        return out
    res = []
    for a in (2, 5):
        for b in (2, 5):
            if a == 5 and b == 2:
                continue                           # swap symmetry
            for A1 in reps(a, G):
                # A2 up to the full PGL(2,9) on l2 (independent of l1)
                for A2 in reps(b, G):
                    to3_1 = {i: P3.pid[normalise((line_pts[i][0], line_pts[i][1], 0, 0))] for i in range(10)}
                    to3_2 = {i: P3.pid[normalise((0, 0, line_pts[i][0], line_pts[i][1]))] for i in range(10)}
                    fixed = [(to3_1[i], int(i in A1)) for i in range(10)] + [(to3_2[i], int(i in A2)) for i in range(10)]
                    st, dt, S, no = solve([g], fixed, tl=tl)
                    print(f"biaxial: |S cap l1|={a} A1={A1} |S cap l2|={b} A2={A2}: {st} ({dt:.1f}s)", flush=True)
                    res.append((a, A1, b, A2, st, S))
    return res


if __name__ == "__main__":
    which = sys.argv[1]
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 600
    if which == "homology":
        planar = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))
        r = homology_cases(planar, tl)
        pickle.dump(r, open("/home/claude/tis/res_homology.pkl", "wb"))
    elif which == "biaxial":
        r = biaxial_cases(tl)
        pickle.dump(r, open("/home/claude/tis/res_biaxial.pkl", "wb"))


def solve_strong(gens, fixed, tl=600, workers=1, sizes=(260, 287), extra=None, star=True, local=True):
    """Orbit model with redundant constraints:
       line booleans b_L (5-secant), plane booleans c_P (35-plane), size indicator z (287),
       star: sum_{L on p} b_L = 26 + 9 z + 30 x_p   (n_p = 26/56 for 260, 35/65 for 287)
       local: for p in plane P: sum_{L on p, L in P} b_L = 2 + 3 x_p + 3 c_P."""
    orbs, lab = orbits(820, gens)
    m = cp_model.CpModel()
    X = [m.NewBoolVar("") for _ in orbs]
    # line orbits
    lorb = {}
    Bv = {}
    for j, L in enumerate(P3.lines):
        key = tuple(sorted(lab[p] for p in L))
        if key not in Bv:
            b = m.NewBoolVar(""); Bv[key] = b
            m.Add(sum(X[lab[p]] for p in L) == 2 + 3 * b)
        lorb[j] = Bv[key]
    Cv = {}; porb = {}
    for k, Pl in enumerate(P3.planes):
        key = tuple(sorted(lab[p] for p in Pl))
        if key not in Cv:
            c = m.NewBoolVar(""); Cv[key] = c
            m.Add(sum(X[lab[p]] for p in Pl) == 26 + 9 * c)
        porb[k] = Cv[key]
    z = m.NewBoolVar("z")
    if sizes == (260,): m.Add(z == 0)
    if sizes == (287,): m.Add(z == 1)
    m.Add(sum(len(o) * X[j] for j, o in enumerate(orbs)) == 260 + 27 * z)
    if star:
        done = set()
        for p in range(820):
            if lab[p] in done: continue
            done.add(lab[p])
            m.Add(sum(lorb[j] for j in P3.lines_on[p]) == 26 + 9 * z + 30 * X[lab[p]])
    if local:
        # lines in each plane
        LP = (P3.inc.T.astype(np.int32) @ P3.plane_inc.astype(np.int32)) == 10   # lines x planes
        lines_in_plane = [np.nonzero(LP[:, k])[0] for k in range(820)]
        seen = set()
        for k, Pl in enumerate(P3.planes):
            Ls = lines_in_plane[k]
            for p in Pl:
                key = (tuple(sorted(lab[q] for q in Pl)), lab[p], tuple(sorted(id(lorb[j]) for j in Ls if p in P3.lines[j])))
                if key in seen: continue
                seen.add(key)
                m.Add(sum(lorb[j] for j in Ls if j in set(P3.lines_on[p])) == 2 + 3 * X[lab[p]] + 3 * porb[k])
    for p, v in fixed:
        m.Add(X[lab[p]] == v)
    if extra:
        extra(m, X, lab, orbs)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(m); dt = time.time() - t0
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [p for j, o in enumerate(orbs) if sv.Value(X[j]) for p in o]
        chi = np.zeros(820, dtype=int); chi[S] = 1
        assert set((chi @ P3.inc).tolist()) <= {2, 5}
    return sv.StatusName(st), dt, S, len(orbs)
