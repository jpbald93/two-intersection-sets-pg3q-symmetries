"""Continuation of planar4 for selected (T, D) cases, with an extra WLOG normalisation by the
homotheties x -> lambda x about O (they fix l0 pointwise, hence T and the directions D, and act
regularly on the 8 points of a line through O other than O and its point at infinity): on the first
2-secant direction d not in T, the second point of S on Od is fixed to one representative.
Starts from the classes saved by planar4 (global blocking).  usage: python3 planar5.py ti di [di ...]"""
import sys, time, pickle, itertools
from pysat.solvers import Cadical153
sys.path.insert(0, "/home/claude/tis")
from planar2 import GSTAB, index_by_target, normal_images, aut_info, linf, O, lines, P2, canon
from satplane import plane_model
K = 35
OUT = "/home/claude/tis/planar35_classes.pkl"
lid = {tuple(L): j for j, L in enumerate(lines)}
def line_OP(d): return next(L for L in lines if O in L and d in L)
subsets = list(itertools.combinations(range(10), 5))
seen = set(); reps = []
for Tset in subsets:
    T = frozenset(linf[i] for i in Tset)
    if T in seen: continue
    seen |= {frozenset(h[p] for p in T) for h in GSTAB}; reps.append(T)
ti = int(sys.argv[1]); dis = [int(x) for x in sys.argv[2:]]
T = reps[ti]; Dt = index_by_target(T)
known = pickle.load(open(OUT, "rb"))
classes = {}
for S in known:
    classes[canon(S)[0]] = S
imgs = {c: normal_images(S, T, Dt) for c, S in classes.items()}
stabT = [h for h in GSTAB if frozenset(h[p] for p in T) == T]
seen2 = set(); dreps = []
for pair in itertools.combinations(linf, 2):
    fp = frozenset(pair)
    if fp in seen2: continue
    seen2 |= {frozenset(h[p] for p in fp) for h in stabT}; dreps.append(tuple(sorted(fp)))
print(f'T#{ti}: {len(dreps)} D-cases', flush=True)
if dis == [-1]: dis = list(range(len(dreps)))
for di in dis:
    d1, d2 = dreps[di]
    base_fixed = [(p, 1 if p in T else 0) for p in linf] + [(O, 1)]
    dn = next((d for d in (d1, d2) if d not in T), None)
    subcases = [None]
    if dn is not None:
        Lg = line_OP(dn)
        aff = [p for p in Lg if p != O and p != dn]
        assert len(aff) == 8
        subcases = [aff[0]]          # homotheties act regularly on aff
    for pstar in subcases:
        fixed = list(base_fixed)
        if pstar is not None:
            fixed += [(p, int(p == pstar)) for p in aff]
        e, X, B = plane_model(lines, P2.lines_on, K, fixed)
        for d in linf:
            j = lid[tuple(line_OP(d))]
            e.cls.append([-B[j]] if d in (d1, d2) else [B[j]])
        s = Cadical153(bootstrap_with=e.cls); nb = 0
        for c in classes:
            for I in imgs[c]:
                s.add_clause([(-X[p] if p in I else X[p]) for p in range(91)]); nb += 1
        t0 = time.time(); hits = 0
        while s.solve():
            m = s.get_model(); S = [p for p in range(91) if m[X[p] - 1] > 0]
            c, a = canon(S)
            assert c not in classes
            classes[c] = S; imgs[c] = normal_images(S, T, Dt); hits += 1
            allc = pickle.load(open(OUT, "rb"))
            if all(canon(x)[0] != c for x in allc):
                allc.append(S); pickle.dump(allc, open(OUT, "wb"))
            print(f"   NEW class |Aut|={a:.0f} (T#{ti} D#{di})", flush=True)
            for I in imgs[c]:
                s.add_clause([(-X[p] if p in I else X[p]) for p in range(91)])
        s.delete()
        print(f"  T#{ti} D#{di} {(d1, d2)} pstar={pstar}: complete, {hits} new, {nb} pre-blocked, {time.time()-t0:.0f}s", flush=True)
