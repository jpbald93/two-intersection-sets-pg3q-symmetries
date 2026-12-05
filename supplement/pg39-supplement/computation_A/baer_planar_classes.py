"""Classify the planar (2,5)-sets of PG(2,9) invariant under the Baer involution x -> x^3,
up to the centraliser PGL(3,3) (which is what the stabiliser of a Baer-subplane-carrying plane induces).
Output: baer_planar_reps.json  (list of representatives as lists of planar point tuples, with orbit sizes)."""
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
sigma = perm(np.eye(3, dtype=np.int8), True)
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
print('sigma-invariant (2,5)-sets:', len(sets), round(time.time() - t, 1), 's', flush=True)
# --- PGL(3,3) as permutations ---
G33 = []
for entries in itertools.product(range(3), repeat=9):
    A = np.array(entries, dtype=np.int8).reshape(3, 3)
    # determinant over GF(3) (entries 0,1,2 are GF(3) in our encoding)
    d = int(round(np.linalg.det(A.astype(float)))) % 3
    if d == 0: continue
    # projective: keep one of A, 2A (first nonzero entry == 1)
    if A.flatten()[np.nonzero(A.flatten())[0][0]] != 1: continue
    G33.append(perm(A))
G33 = np.array(G33, dtype=np.int64); print('|PGL(3,3)| =', len(G33), flush=True)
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
    B = [i for i in range(P.N) if all(int(c) in (0, 1, 2) for c in P.pts[i])]
    reps.append(dict(points=[tuple(int(c) for c in P.pts[i]) for i in K], size=int(len(K)), orbit=len(orbit),
                     baer_points=int(np.isin(K, B).sum())))
reps.sort(key=lambda r: (r['size'], r['baer_points'], -r['orbit']))
assert sum(r['orbit'] for r in reps) == len(sets)
json.dump(reps, open('/home/claude/pg39/baer_planar_reps.json', 'w'))
print('classes:', len(reps))
for i, r in enumerate(reps): print(i, 'size', r['size'], '|K∩PG(2,3)|', r['baer_points'], 'orbit', r['orbit'])
