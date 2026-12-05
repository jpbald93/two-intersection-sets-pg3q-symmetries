"""Second-plane split for the Baer case with K ∩ B = ∅ (all B-plane sections in class P0).
pi0: x3=0 carries the P0 representative.  l = {x2=x3=0} ⊂ pi0 is a B-line.
The group fixing pi0 pointwise inside PGL(4,3): x -> (x0+a x3, x1+b x3, x2+c x3, d x3) permutes the three other B-planes
through l transitively, so WLOG pi1 = {x2=0}.  K ∩ pi1 is then a P0-class set of pi1 agreeing with K on l.
The subgroup fixing pi1 (c=0; a,b in GF(3), d in {1,2}) still acts; we keep one representative per orbit.
Output: baer_b0_pi1_reps.json (list of point lists in PG(3,9) coordinates for pi1)."""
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
reps = json.load(open('/home/claude/pg39/baer_planar_reps.json'))
rep0 = np.array([P.index[tuple(p)] for p in reps[0]['points']])
assert reps[0]['size'] == 26 and reps[0]['baer_points'] == 0
# all PGL(3,3) images of the P0 representative (planar coordinates)
G33 = []
for entries in itertools.product(range(3), repeat=9):
    A = np.array(entries, dtype=np.int8).reshape(3, 3)
    if int(round(np.linalg.det(A.astype(float)))) % 3 == 0: continue
    if A.flatten()[np.nonzero(A.flatten())[0][0]] != 1: continue
    G33.append(perm(A))
G33 = np.array(G33, dtype=np.int64)
images = {tuple(sorted(r)) for r in G33[:, rep0].tolist()}
print('P0 class size', len(images))
# K ∩ l from pi0: pi0 planar coords (x0,x1,x2), l = {x2 = 0}
on_l = lambda p: p[2] == 0
Kl = {tuple(int(c) for c in P.pts[i][:2]) for i in rep0 if on_l(P.pts[i])}   # (x0,x1) of K-points on l
lpts = {tuple(int(c) for c in P.pts[i][:2]) for i in range(P.N) if on_l(P.pts[i])}
# pi1 planar coords (y0,y1,y2) = (x0,x1,x3); l = {y2 = 0}
cands = []
for S in images:
    Sl = {tuple(int(c) for c in P.pts[i][:2]) for i in S if P.pts[i][2] == 0}
    if Sl == Kl: cands.append(S)
print('candidates agreeing on l:', len(cands))
# group fixing pi0 pointwise and pi1: y -> (y0 + a y2, y1 + b y2, d y2)
H = []
for a, b, d in itertools.product(range(3), range(3), (1, 2)):
    A = np.array([[1, 0, a], [0, 1, b], [0, 0, d]], dtype=np.int8)
    H.append(perm(A))
H = np.array(H, dtype=np.int64)
seen = set(); out = []
for S in cands:
    if S in seen: continue
    orb = {tuple(sorted(r)) for r in H[:, list(S)].tolist()}
    assert all(o in set(cands) for o in orb)
    seen |= orb
    out.append([(int(P.pts[i][0]), int(P.pts[i][1]), 0, int(P.pts[i][2])) for i in S])
print('pi1 representatives:', len(out))
json.dump(out, open('/home/claude/pg39/baer_b0_pi1_reps.json', 'w'))
