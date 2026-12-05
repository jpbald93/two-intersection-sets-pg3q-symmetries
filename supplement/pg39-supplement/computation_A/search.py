"""Symmetry-reduced search for sets of type (2,5) w.r.t. lines in PG(3,9)
(equivalently: non-trivial two-intersection sets w.r.t. lines; sizes 260 or 287).
Usage: python3 search.py CASE [timelimit] [size]
"""
import sys, time, pickle, json, numpy as np
from ortools.sat.python import cp_model
import geom
from geom import MUL, ADD, NEG, INV, mat_mul, perm_order, orbits

G = pickle.load(open('/home/claude/pg39/pg39.pkl', 'rb'))
if not hasattr(G, 'lines_through'):
    G.lines_through = [[] for _ in range(G.N)]
    for i, l in enumerate(G.lines.tolist()):
        for p in l: G.lines_through[p].append(i)
    G.hyps_through = [[] for _ in range(G.N)]
    for i, h in enumerate(G.hyps.tolist()):
        for p in h: G.hyps_through[p].append(i)
    G.lines_in_hyp = []
    for h in G.hyps.tolist():
        hs = np.zeros(G.N, bool); hs[h] = True
        G.lines_in_hyp.append(np.nonzero(hs[G.lines].all(1))[0].tolist())
    G.lines_through = [np.array(a) for a in G.lines_through]
    G.hyps_through = [np.array(a) for a in G.hyps_through]
    G.lines_in_hyp = [np.array(a) for a in G.lines_in_hyp]
    pickle.dump(G, open('/home/claude/pg39/pg39.pkl', 'wb'))
rng = np.random.default_rng(12345)

def rand_mat(n):
    while True:
        A = rng.integers(0, 9, size=(n, n)).astype(np.int8)
        # invertible check via gaussian elimination
        M = A.copy(); r = 0; ok = True
        for c in range(n):
            piv = next((i for i in range(r, n) if M[i, c]), None)
            if piv is None: ok = False; break
            M[[r, piv]] = M[[piv, r]]
            M[r] = MUL[INV[M[r, c]]][M[r]]
            for i in range(n):
                if i != r and M[i, c]:
                    M[i] = ADD[M[i], MUL[NEG[M[i, c]]][M[r]]]
            r += 1
        if ok: return A

def lin_order(A):
    n = A.shape[0]; I = np.eye(n, dtype=np.int8); P = A.copy(); o = 1
    while not np.array_equal(P, I):
        P = mat_mul(P, A); o += 1
        if o > 10**5: return None
    return o

def mat_pow(A, e):
    n = A.shape[0]; R = np.eye(n, dtype=np.int8); B = A.copy()
    while e:
        if e & 1: R = mat_mul(R, B)
        B = mat_mul(B, B); e >>= 1
    return R

def elem_of_order(n, o):
    """random element of GL(n,9) of exact (linear) order o."""
    while True:
        A = rand_mat(n); lo = lin_order(A)
        if lo and lo % o == 0:
            B = mat_pow(A, lo // o)
            if lin_order(B) == o: return B

def blockdiag(*Bs):
    n = sum(b.shape[0] for b in Bs); M = np.zeros((n, n), dtype=np.int8); i = 0
    for b in Bs:
        k = b.shape[0]; M[i:i+k, i:i+k] = b; i += k
    return M

I1 = np.eye(1, dtype=np.int8); I2 = np.eye(2, dtype=np.int8)
def E(n, pairs):
    M = np.eye(n, dtype=np.int8)
    for (i, j) in pairs: M[i, j] = 1
    return M

def case_generators(case):
    """returns list of (matrix, frob) generators of a cyclic/small group."""
    if case == 'p41':
        return [(elem_of_order(4, 41), False)]
    if case == 'p13':
        return [(blockdiag(elem_of_order(3, 13), I1), False)]
    if case == 'p7':
        return [(blockdiag(elem_of_order(3, 7), I1), False)]
    if case in ('p5a', 'p5b', 'p5c'):
        A = elem_of_order(2, 5)
        if case == 'p5a': return [(blockdiag(A, A), False)]
        if case == 'p5b': return [(blockdiag(A, mat_pow(A, 2)), False)]
        return [(blockdiag(A, I2), False)]
    if case == 'p3a': return [(E(4, [(0, 1)]), False)]                 # Jordan (2,1,1): elation
    if case == 'p3b': return [(E(4, [(0, 1), (2, 3)]), False)]         # Jordan (2,2)
    if case == 'p3c': return [(E(4, [(0, 1), (1, 2)]), False)]         # Jordan (3,1)
    m1 = geom.NEG[1]
    if case == 'p2a': return [(np.diag([m1, 1, 1, 1]).astype(np.int8), False)]   # homology
    if case == 'p2b': return [(np.diag([m1, m1, 1, 1]).astype(np.int8), False)]  # fixes two skew lines pointwise
    if case == 'p2c':
        lam = geom.NONSQ[0]
        J = np.array([[0, lam], [1, 0]], dtype=np.int8)                 # J^2 = lam (non-square)
        return [(blockdiag(J, J), False)]
    if case == 'p2d': return [(np.eye(4, dtype=np.int8), True)]          # Baer involution x -> x^3
    if case == 'singer820':
        return [(elem_of_order(4, 820 * 8 // 8 * 1), False)] if False else [(singer(), False)]
    raise ValueError(case)

def singer():
    # element of GL(4,9) whose projective order is 820
    while True:
        A = rand_mat(4); p = G.perm_of_matrix(A)
        if perm_order(p) == 820: return A

def build_and_solve(perms, sizes=(260,), timelimit=600, workers=1, log=False, extra=None, redundant=True):
    N = G.N
    orb, no = orbits(N, perms)
    osize = np.bincount(orb, minlength=no)
    # line orbit reps: use canonical representative = all lines (dedup by multiset signature is unsafe) -> group lines by orbit
    lperms = []
    for p in perms:
        img = np.sort(p[G.lines], axis=1)
        lperms.append(np.array([G.line_index[tuple(r)] for r in img.tolist()], dtype=np.int32))
    lorb, nlo = orbits(len(G.lines), lperms)
    lreps = np.unique(lorb, return_index=True)[1]
    hperms = []
    hidx = {tuple(h): i for i, h in enumerate(G.hyps.tolist())}
    for p in perms:
        img = np.sort(p[G.hyps], axis=1)
        hperms.append(np.array([hidx[tuple(r)] for r in img.tolist()], dtype=np.int32))
    horb, nho = orbits(len(G.hyps), hperms)
    hreps = np.unique(horb, return_index=True)[1]

    m = cp_model.CpModel()
    x = [m.NewBoolVar('x%d' % i) for i in range(no)]
    assert len(sizes) == 1
    k = sizes[0]
    # constants (q=9, type (2,5)):
    t_in, t_out = {260: (56, 26), 287: (65, 35)}[k]       # 5-lines through a point in / not in K
    w_in, w_out = {260: (35, 26), 287: (65, 56)}[k]       # 35-planes through a point in / not in K
    y = {}
    for li in lreps:
        cnt = np.bincount(orb[G.lines[li]], minlength=no)
        nz = np.nonzero(cnt)[0]
        y[lorb[li]] = yy = m.NewBoolVar('')
        m.Add(sum(int(cnt[j]) * x[j] for j in nz) == 2 + 3 * yy)
    z = {}
    for hi in hreps:
        cnt = np.bincount(orb[G.hyps[hi]], minlength=no)
        nz = np.nonzero(cnt)[0]
        z[horb[hi]] = zz = m.NewBoolVar('')
        m.Add(sum(int(cnt[j]) * x[j] for j in nz) == 26 + 9 * zz)
        if redundant:
            # number of 5-lines inside the plane: 26 (section size 26) or 56 (size 35)
            hset = set(G.hyps[hi].tolist())
            lin = [i for i in G.lines_in_hyp[hi]]
            c = np.bincount(lorb[lin], minlength=nlo); nzl = np.nonzero(c)[0]
            m.Add(sum(int(c[j]) * y[j] for j in nzl) == 26 + 30 * zz)
    if redundant:
        preps = np.unique(orb, return_index=True)[1]
        for pi in preps:
            ls = G.lines_through[pi]
            c = np.bincount(lorb[ls], minlength=nlo); nzl = np.nonzero(c)[0]
            m.Add(sum(int(c[j]) * y[j] for j in nzl) == t_out + (t_in - t_out) * x[orb[pi]])
            hs = G.hyps_through[pi]
            c = np.bincount(horb[hs], minlength=nho); nzh = np.nonzero(c)[0]
            m.Add(sum(int(c[j]) * z[j] for j in nzh) == w_out + (w_in - w_out) * x[orb[pi]])
    tot = sum(int(osize[j]) * x[j] for j in range(no))
    m.Add(tot == k)
    if extra: extra(m, x, orb)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = timelimit
    s.parameters.num_workers = workers
    s.parameters.log_search_progress = log
    t = time.time(); st = s.Solve(m); dt = time.time() - t
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [i for i in range(N) if s.Value(x[orb[i]])]
    info = dict(point_orbits=int(no), line_orbits=int(nlo), plane_orbits=int(nho),
                orbit_sizes=dict(zip(*[a.tolist() for a in np.unique(osize, return_counts=True)])),
                status=s.StatusName(st), seconds=round(dt, 2), branches=s.NumBranches(), conflicts=s.NumConflicts())
    return info, sol

def check_solution(sol):
    K = np.zeros(G.N, bool); K[sol] = True
    li = set(K[G.lines].sum(1).tolist()); hi = set(K[G.hyps].sum(1).tolist())
    return len(sol), sorted(li), sorted(hi)

def fixed_structure(p):
    fp = int((p == np.arange(len(p))).sum())
    img = np.sort(p[G.lines], axis=1)
    fl = sum(1 for i, r in enumerate(img.tolist()) if G.line_index[tuple(r)] == i)
    return fp, fl

if __name__ == '__main__':
    case = sys.argv[1]; tl = float(sys.argv[2]) if len(sys.argv) > 2 else 600
    sizes = (int(sys.argv[3]),)
    red = (sys.argv[4] != 'nored') if len(sys.argv) > 4 else True
    gens = case_generators(case)
    perms = [G.perm_of_matrix(A, frob=f) for A, f in gens]
    ords = [perm_order(p) for p in perms]
    fs = [fixed_structure(p) for p in perms]
    info, sol = build_and_solve(perms, sizes=sizes, timelimit=tl, redundant=red)
    info['redundant'] = red
    info.update(case=case, sizes=list(sizes), gen_orders=ords, fixed_points_lines=fs,
                gens=[(A.tolist(), f) for A, f in gens])
    if sol: info['check'] = check_solution(sol); info['solution'] = sol
    print(json.dumps(info))
    with open('/home/claude/pg39/results.jsonl', 'a') as fh: fh.write(json.dumps(info) + '\n')
