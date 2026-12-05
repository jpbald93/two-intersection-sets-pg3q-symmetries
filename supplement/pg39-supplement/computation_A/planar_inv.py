# Planar (2,5)-sets in PG(2,9) invariant under an involution: homology diag(-1,1,1) and Baer involution x->x^3.
# Exhaustive via CaDiCaL (all solutions enumerated with blocking clauses) and CP-SAT cross-check.
import numpy as np, geom, itertools, time, json
from pysat.solvers import Cadical153, Glucose4
from ortools.sat.python import cp_model
P = geom.PG(2)
def perm(A, frob=False):
    V = P.pts
    if frob: V = geom.FROB[V]
    W = np.zeros_like(V)
    for i in range(3):
        s = np.zeros(len(V), dtype=np.int8)
        for j in range(3): s = geom.ADD[s, geom.MUL[A[i, j]][V[:, j]]]
        W[:, i] = s
    return P.idx_of_vectors(W)
m1 = int(geom.NEG[1])
cases = {'homology': perm(np.diag([m1, 1, 1]).astype(np.int8)), 'baer': perm(np.eye(3, dtype=np.int8), True)}
for name, p in cases.items():
    orb, no = geom.orbits(P.N, [p])
    X = lambda j: int(j) + 1; clauses = []; seen = set()
    for l in P.lines:
        cnt = np.bincount(orb[l], minlength=no); nz = np.nonzero(cnt)[0]
        key = tuple(zip(nz.tolist(), cnt[nz].tolist()))
        if key in seen: continue
        seen.add(key); vs = [j for j, _ in key]; w = dict(key)
        for r in range(len(vs) + 1):
            for S in itertools.combinations(vs, r):
                ws = sum(w[j] for j in S)
                if ws > 5:
                    if all(ws - w[j] <= 5 for j in S): clauses.append([-X(j) for j in S])
                elif ws not in (2, 5):
                    Ss = set(S); clauses.append([-X(j) for j in S] + [X(j) for j in vs if j not in Ss])
    s = Cadical153(bootstrap_with=clauses); sols = []
    t = time.time()
    while s.solve():
        mdl = s.get_model(); xs = [j for j in range(no) if mdl[j] > 0]
        K = [i for i in range(P.N) if orb[i] in set(xs)]
        assert set(np.isin(P.lines, K).sum(1).tolist()) <= {2, 5}
        sols.append(len(K)); s.add_clause([-X(j) for j in xs] + [X(j) for j in range(no) if j not in xs])
    # CP-SAT cross-check (count feasibility only)
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(no)]
    for key in seen:
        y = m.NewBoolVar(''); m.Add(sum(c * x[j] for j, c in key) == 2 + 3 * y)
    cs = cp_model.CpSolver(); cs.parameters.num_workers = 1; cs.parameters.max_time_in_seconds = 120
    st = cs.Solve(m)
    print(json.dumps(dict(involution=name, fixed_points=int((p == np.arange(P.N)).sum()), orbits=int(no),
                          n_invariant_25_sets=len(sols), sizes=sorted(set(sols)), cadical_seconds=round(time.time() - t, 2),
                          cpsat=cs.StatusName(st))), flush=True)
