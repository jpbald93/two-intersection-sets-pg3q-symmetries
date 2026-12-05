"""v3: as v2, but reduce the pi1 candidates by the full group preserving (K∩pi0, n, pi1):
4D maps diag(lam, M) (and Frobenius), M = [[p,q,r],[0,s,0],[0,0,d]] on (x1,x2,x3).  On pi0 (coords x0,x1,x2) this is
diag(lam,[[p,q],[0,s]]); on pi1 (coords x0,x1,x3) it is diag(lam,[[p,r],[0,d]]).  Keep (lam,p,frob) for which some q,s
preserve K∩pi0; then r,d are free.  Output homology_pi1_reps_v3.json in the v2 format (same pi0 sets)."""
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
v2 = json.load(open('/home/claude/pg39/homology_pi1_reps_v2.json'))
reps = json.load(open('/home/claude/pg39/homology_planar_reps.json'))
Gc = []
for entries in itertools.product(range(9), repeat=4):
    B = np.array(entries, dtype=np.int8).reshape(2, 2)
    if geom.ADD[geom.MUL[B[0, 0], B[1, 1]], geom.NEG[geom.MUL[B[0, 1], B[1, 0]]]] == 0: continue
    A = np.eye(3, dtype=np.int8); A[1:, 1:] = B
    for fr in (False, True): Gc.append(perm(A, fr))
Gc = np.unique(np.array(Gc, dtype=np.int64), axis=0)
target = [j for j, r in enumerate(reps) if (not r['centre_in']) and r['baer_points'] == 5]
cls = {j: {tuple(sorted(x)) for x in Gc[:, [P.index[tuple(p)] for p in reps[j]['points']]].tolist()} for j in target}
out = {}; cover = {}
for k in ('0', '1', '2'):
    S0 = sorted(P.index[tuple(p)] for p in v2[k]['pi0']); S0set = set(S0)
    allowed = set()
    for lam, p_, q, s_ in itertools.product(range(1, 9), range(1, 9), range(9), range(1, 9)):
        for fr in (False, True):
            if (lam, p_, fr) in allowed: continue
            A = np.array([[lam, 0, 0], [0, p_, q], [0, 0, s_]], dtype=np.int8)
            if set(perm(A, fr)[S0].tolist()) == S0set: allowed.add((lam, p_, fr))
    G1 = []
    for (lam, p_, fr) in allowed:
        for r, d in itertools.product(range(9), range(1, 9)):
            G1.append(perm(np.array([[lam, 0, 0], [0, p_, r], [0, 0, d]], dtype=np.int8), fr))
    G1 = np.unique(np.array(G1, dtype=np.int64), axis=0)
    Kn = {tuple(int(c) for c in P.pts[i][:2]) for i in S0 if P.pts[i][2] == 0}
    cands = set()
    for j in target:
        for S in cls[j]:
            if {tuple(int(c) for c in P.pts[i][:2]) for i in S if P.pts[i][2] == 0} == Kn: cands.add(S)
    seen = set(); lst = []
    for S in sorted(cands):
        if S in seen: continue
        orb = {tuple(sorted(x)) for x in G1[:, list(S)].tolist()}
        assert orb <= cands, 'group does not preserve candidates'
        seen |= orb; lst.append([(int(P.pts[i][0]), int(P.pts[i][1]), 0, int(P.pts[i][2])) for i in S])
        v2idx = []
        for jj, T in enumerate(v2[k]['pi1']):
            Tp = tuple(sorted(P.index[(t[0], t[1], t[3])] for t in T))
            if Tp in orb: v2idx.append(jj)
        cover.setdefault(k, []).append(v2idx)
    out[k] = dict(pi0=v2[k]['pi0'], pi1=lst, v2_equivalent=cover[k])
    print('H%s: (lam,p,frob) allowed %d, |G1| = %d, candidates %d, reps %d (v2 had %d)' % (k, len(allowed), len(G1), len(cands), len(lst), len(v2[k]['pi1'])), flush=True)
json.dump(out, open('/home/claude/pg39/homology_pi1_reps_v3.json', 'w'))
