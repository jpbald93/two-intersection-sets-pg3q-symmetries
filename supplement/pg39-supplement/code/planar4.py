"""35-sets of type (2,5) in PG(2,9): SAT classification with orbit blocking (see planar3.py), now with
(i) a seeding phase and (ii) global blocking: every D-case starts with blocking clauses for all normal
images of all classes known so far.  Classes are saved after every discovery."""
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
Ds = [index_by_target(T) for T in reps]
classes = {}            # cert -> S
images = {}             # (cert, ti) -> set of normal images
log = []
def add_class(S, how):
    c, a = canon(S)
    if c in classes: return c, False
    classes[c] = S
    for ti, T in enumerate(reps):
        images[(c, ti)] = normal_images(S, T, Ds[ti])
    pickle.dump(list(classes.values()), open(OUT, "wb"))
    print(f"   NEW class #{len(classes)} |Aut|={a:.0f} ({how}); normal images per T-type {[len(images[(c, ti)]) for ti in range(len(reps))]}", flush=True)
    return c, True
t00 = time.time()
# phase 1: seeding (time-limited, no D split)
for ti, T in enumerate(reps):
    fixed = [(p, 1 if p in T else 0) for p in linf] + [(O, 1)]
    e, X, B = plane_model(lines, P2.lines_on, K, fixed)
    s = Cadical153(bootstrap_with=e.cls); t0 = time.time()
    while time.time() - t0 < 240:
        s.conf_budget(300000)
        r = s.solve_limited()
        if not r: break
        m = s.get_model(); S = [p for p in range(91) if m[X[p] - 1] > 0]
        c, new = add_class(S, f"seed T#{ti}")
        for I in images[(c, ti)]:
            s.add_clause([(-X[p] if p in I else X[p]) for p in range(91)])
    s.delete()
print(f"seeding done: {len(classes)} classes ({time.time()-t00:.0f}s)", flush=True)
# phase 2: exhaustive D-split with global blocking
for ti, T in enumerate(reps):
    stabT = [h for h in GSTAB if frozenset(h[p] for p in T) == T]
    seen2 = set(); dreps = []
    for pair in itertools.combinations(linf, 2):
        fp = frozenset(pair)
        if fp in seen2: continue
        seen2 |= {frozenset(h[p] for p in fp) for h in stabT}; dreps.append(tuple(sorted(fp)))
    print(f"T#{ti}: {len(dreps)} direction-pair cases", flush=True)
    for di, (d1, d2) in enumerate(dreps):
        fixed = [(p, 1 if p in T else 0) for p in linf] + [(O, 1)]
        e, X, B = plane_model(lines, P2.lines_on, K, fixed)
        for d in linf:
            j = lid[tuple(line_OP(d))]
            e.cls.append([-B[j]] if d in (d1, d2) else [B[j]])
        s = Cadical153(bootstrap_with=e.cls)
        nb = 0
        for c in list(classes):
            for I in images[(c, ti)]:
                s.add_clause([(-X[p] if p in I else X[p]) for p in range(91)]); nb += 1
        t0 = time.time(); hits = 0
        while s.solve():
            m = s.get_model(); S = [p for p in range(91) if m[X[p] - 1] > 0]
            c, new = add_class(S, f"T#{ti} D#{di}")
            hits += 1
            assert new, "solver returned a blocked class"
            for I in images[(c, ti)]:
                s.add_clause([(-X[p] if p in I else X[p]) for p in range(91)])
        s.delete()
        print(f"  T#{ti} D#{di} {(d1, d2)}: complete, {hits} new classes, {nb} pre-blocked, {time.time()-t0:.0f}s (elapsed {time.time()-t00:.0f}s)", flush=True)
print(f"K=35: {len(classes)} classes", flush=True)
res = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))
res[35] = list(classes.values())
pickle.dump(res, open("/home/claude/tis/planar_classes.pkl", "wb"))
for S in res[35]:
    n, summ = aut_info(S)
    print(f"   |Aut|={n} elements (order,fixedpts):count {summ}", flush=True)
