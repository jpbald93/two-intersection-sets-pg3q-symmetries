"""Second-plane split for the homology case h = diag(-1,1,1,1), centre C=e0, axis x0=0.
pi0 = {x3=0} carries one of H0..H4.  n = {x2=x3=0} is the line C e1 in pi0.  The subgroup of the centraliser
fixing pi0 pointwise, x -> (x0, x1 + a x3, x2 + b x3, d x3), is transitive on the 9 other planes through n,
so WLOG pi1 = {x2=0}.  K ∩ pi1 is a homology-invariant planar (2,5)-set with the same centre status, agreeing with
K on n.  The subgroup fixing pi1 (b=0) still acts; keep one representative per orbit.
Output: homology_pi1_reps.json  {k: [list of point lists (PG(3,9) coords on pi1)]}"""
import json, itertools, numpy as np, geom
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
reps = json.load(open('/home/claude/pg39/homology_planar_reps.json'))
# centraliser image on a plane through the centre: diag(1,B), B in GL(2,9), and Frobenius
Gc = []
for entries in itertools.product(range(9), repeat=4):
    B = np.array(entries, dtype=np.int8).reshape(2, 2)
    if geom.ADD[geom.MUL[B[0, 0], B[1, 1]], geom.NEG[geom.MUL[B[0, 1], B[1, 0]]]] == 0: continue
    A = np.eye(3, dtype=np.int8); A[1:, 1:] = B
    for fr in (False, True): Gc.append(perm(A, fr))
Gc = np.unique(np.array(Gc, dtype=np.int64), axis=0)
cls_sets = []
for r in reps:
    K = np.array([P.index[tuple(p)] for p in r['points']])
    imgs = {tuple(sorted(x)) for x in Gc[:, K].tolist()}
    assert len(imgs) == r['orbit']
    cls_sets.append(imgs)
C = P.index[(1, 0, 0)]
H72 = np.array([perm(np.array([[1, 0, 0], [0, 1, a], [0, 0, d]], dtype=np.int8)) for a in range(9) for d in range(1, 9)], dtype=np.int64)
out = {}
for k in range(5):
    rep0 = [P.index[tuple(p)] for p in reps[k]['points']]
    cin = C in rep0
    Kn = {tuple(int(c) for c in P.pts[i][:2]) for i in rep0 if P.pts[i][2] == 0}
    cands = set()
    for j, r in enumerate(reps):
        if r['centre_in'] != cin: continue
        for S in cls_sets[j]:
            Sn = {tuple(int(c) for c in P.pts[i][:2]) for i in S if P.pts[i][2] == 0}
            if Sn == Kn: cands.add(S)
    seen = set(); lst = []
    for S in sorted(cands):
        if S in seen: continue
        orb = {tuple(sorted(x)) for x in H72[:, list(S)].tolist()}
        assert orb <= cands
        seen |= orb
        lst.append([(int(P.pts[i][0]), int(P.pts[i][1]), 0, int(P.pts[i][2])) for i in S])
    out[k] = lst
    print('pi0 class H%d (centre in K: %s): %d candidates, %d representatives' % (k, cin, len(cands), len(lst)), flush=True)
json.dump(out, open('/home/claude/pg39/homology_pi1_reps.json', 'w'))
