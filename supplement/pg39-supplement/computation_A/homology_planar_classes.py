"""Classify the planar (2,5)-sets of PG(2,9) invariant under the Baer involution x -> x^3,
up to the centraliser PGL(3,3) (which is what the stabiliser of a Baer-subplane-carrying plane induces).
Output: homology_planar_reps.json  (list of representatives as lists of planar point tuples, with orbit sizes)."""
import itertools, json, time, numpy as np, geom
from pysat.solvers import Cadical153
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
sigma = perm(np.diag([int(geom.NEG[1]), 1, 1]).astype(np.int8))
orb, no = geom.orbits(P.N, [sigma])
# --- enumerate all sigma-invariant (2,5)-sets (same aux-free encoding as before) ---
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
s = Cadical153(bootstrap_with=clauses); sets = []
t = time.time()
while s.solve():
    mdl = s.get_model(); xs = [j for j in range(no) if mdl[j] > 0]
    K = np.array([i for i in range(P.N) if orb[i] in set(xs)])
    assert set(np.isin(P.lines, K).sum(1).tolist()) <= {2, 5}
    sets.append(K); s.add_clause([-X(j) for j in xs] + [X(j) for j in range(no) if j not in xs])
print('homology-invariant (2,5)-sets:', len(sets), round(time.time() - t, 1), 's', flush=True)
# --- centraliser of the planar homology diag(-1,1,1) in PGammaL(3,9): diag(1,B), B in GL(2,9), and Frobenius ---
G33 = []
for entries in itertools.product(range(9), repeat=4):
    B = np.array(entries, dtype=np.int8).reshape(2, 2)
    det = geom.ADD[geom.MUL[B[0,0], B[1,1]], geom.NEG[geom.MUL[B[0,1], B[1,0]]]]
    if det == 0: continue
    A = np.eye(3, dtype=np.int8); A[1:, 1:] = B
    for fr in (False, True): G33.append(perm(A, fr))
G33 = np.array(G33, dtype=np.int64)
G33 = np.unique(G33, axis=0); print('|centraliser image| =', len(G33), flush=True)
key = lambda K: np.sort(np.asarray(K, dtype=np.int64)).tobytes()
remaining = {key(K): K for K in sets}
reps = []
while remaining:
    k0, K = next(iter(remaining.items()))
    assert k0 in {r.tobytes() for r in np.sort(G33[:, K], axis=1)}
    imgs = np.sort(G33[:, K], axis=1)
    orbit = {r.tobytes() for r in imgs}
    for o in orbit: remaining.pop(o, None)
    # Baer-subplane intersection size of the rep
    B = [i for i in range(P.N) if P.pts[i][0] == 0]  # axis
    reps.append(dict(points=[tuple(int(c) for c in P.pts[i]) for i in K], size=int(len(K)), orbit=len(orbit),
                     baer_points=int(np.isin(K, B).sum()), centre_in=bool(P.index[(1,0,0)] in K.tolist())))
reps.sort(key=lambda r: (r['size'], r['baer_points'], -r['orbit']))
assert sum(r['orbit'] for r in reps) == len(sets)
json.dump(reps, open('/home/claude/pg39/homology_planar_reps.json', 'w'))
print('classes:', len(reps))
for i, r in enumerate(reps): print(i, 'size', r['size'], '|K∩axis|', r['baer_points'], 'centre in K', r['centre_in'], 'orbit', r['orbit'])
