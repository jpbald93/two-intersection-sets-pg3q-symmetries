"""Refined second-plane split for the homology case with C ∉ K (pi0 in H0,H1,H2).
Replace the pi0 representative by an equivalent set containing e1=(0,1,0) on the axis line m0 (possible: |K∩m0|=2).
Through e1 there is a 5-line m1 of K∩α (a point of a planar (2,5)-set lies on >=5 five-lines, and m0 is a 2-line).
The plane <C,m1> contains n=<C,e1>; the pointwise stabiliser of pi0 maps it to pi1={x2=0}.  Hence WLOG K∩pi1 lies
in a class with centre ∉ K and 5 axis points (H12..H18), agreeing with pi0 on n.  Reduce modulo the 72-group.
Output: homology_pi1_reps_v2.json {k: {'pi0': points, 'pi1': [point lists]}}"""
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
Gc = []
for entries in itertools.product(range(9), repeat=4):
    B = np.array(entries, dtype=np.int8).reshape(2, 2)
    if geom.ADD[geom.MUL[B[0, 0], B[1, 1]], geom.NEG[geom.MUL[B[0, 1], B[1, 0]]]] == 0: continue
    A = np.eye(3, dtype=np.int8); A[1:, 1:] = B
    for fr in (False, True): Gc.append(perm(A, fr))
Gc = np.unique(np.array(Gc, dtype=np.int64), axis=0)
cls = [{tuple(sorted(x)) for x in Gc[:, [P.index[tuple(p)] for p in r['points']]].tolist()} for r in reps]
C = P.index[(1, 0, 0)]; e1 = P.index[(0, 1, 0)]
m0 = [i for i in range(P.N) if P.pts[i][0] == 0]   # axis line of pi0 (planar x0=0)
H72 = np.array([perm(np.array([[1, 0, 0], [0, 1, a], [0, 0, d]], dtype=np.int8)) for a in range(9) for d in range(1, 9)], dtype=np.int64)
target = [j for j, r in enumerate(reps) if (not r['centre_in']) and r['baer_points'] == 5]
print('pi1 classes used:', target)
out = {}
for k in (0, 1, 2):
    # an equivalent pi0 set: axis line m0 must be a 2-line through e1 ... choose a member with K∩m0 ∋ e1 and |K∩m0| = 2
    S0 = next(S for S in sorted(cls[k]) if e1 in S and sum(1 for i in m0 if i in S) == 2)
    Kn = {tuple(int(c) for c in P.pts[i][:2]) for i in S0 if P.pts[i][2] == 0}
    cands = set()
    for j in target:
        for S in cls[j]:
            if {tuple(int(c) for c in P.pts[i][:2]) for i in S if P.pts[i][2] == 0} == Kn: cands.add(S)
    seen = set(); lst = []
    for S in sorted(cands):
        if S in seen: continue
        orb = {tuple(sorted(x)) for x in H72[:, list(S)].tolist()}
        assert orb <= cands
        seen |= orb; lst.append([(int(P.pts[i][0]), int(P.pts[i][1]), 0, int(P.pts[i][2])) for i in S])
    out[k] = dict(pi0=[tuple(int(c) for c in P.pts[i]) for i in S0], pi1=lst)
    print('pi0 class H%d: %d candidates, %d representatives' % (k, len(cands), len(lst)), flush=True)
json.dump(out, open('/home/claude/pg39/homology_pi1_reps_v2.json', 'w'))
