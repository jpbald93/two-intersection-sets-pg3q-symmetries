"""Mass check for the planar classification: the number of normal-form solutions found by plain
SAT enumeration (no symmetry) must equal the sum over classes of the number of normal images."""
import sys, time, pickle, itertools
sys.path.insert(0, "/home/claude/tis")
import planar2 as P
from satplane import enumerate_sets
K = int(sys.argv[1])
classes = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))[K]
subsets = list(itertools.combinations(range(10), 5))
seen = set(); reps = []
for Tset in subsets:
    T = frozenset(P.linf[i] for i in Tset)
    if T in seen: continue
    seen |= {frozenset(h[p] for p in T) for h in P.GSTAB}; reps.append(T)
for ti, T in enumerate(reps):
    D = P.index_by_target(T)
    expected = set()
    for S2 in classes:
        expected |= P.normal_images(S2, T, D)
    t0 = time.time()
    fixed = [(p, 1 if p in T else 0) for p in P.linf] + [(P.O, 1)]
    sols = enumerate_sets(P.lines, P.P2.lines_on, K, fixed)
    got = {frozenset(s) for s in sols}
    print(f"K={K} T#{ti}: plain enumeration {len(got)} solutions ({time.time()-t0:.0f}s); from classes {len(expected)}; equal: {got == expected}", flush=True)
