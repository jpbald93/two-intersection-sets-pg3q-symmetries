"""Order 5, type Q1+Q2: g = diag(Q1,Q2), invariant skew lines W1 = {x2=x3=0}, W2 = {x0=x1=0}, no fixed
points; |S| = 260, S cap W1 = o1, S cap W2 = o2 (single g-orbits; WLOG fixed by the centraliser).
Split on the section of the plane tau = <W1, R> with R = e2 in o2 (tau = {x3 = 0}): it is a planar
(2,5)-set with a 5-secant W1 meeting it in o1 and containing R.  All such sets are generated from the
planar classification (normal images), reduced modulo H = {diag(M,1,1) : M in F9[Q1]*, M(o1) = o1},
and for each representative the 3D orbit model is decided.
usage: python3 five_b.py K [tl]   (K = 26 or 35: size of the section of tau)"""
import sys, time, pickle, itertools
sys.path.insert(0, "/home/claude/tis")
from cases import P3, P2, perm, solve
from classes import reps
from pg9 import normalise, MUL, ADD
import planar2 as PL

K = int(sys.argv[1]); tl = float(sys.argv[2]) if len(sys.argv) > 2 else 900
R = reps()
A, fr = R["5 (Q1+Q2)"]
g = perm(A)
Q1 = [[A[0][0], A[0][1]], [A[1][0], A[1][1]]]
W1 = [k for k, p in enumerate(P3.pts) if p[2] == 0 and p[3] == 0]
W2 = [k for k, p in enumerate(P3.pts) if p[0] == 0 and p[1] == 0]
def orb(x):
    o = set()
    for _ in range(5): o.add(x); x = g[x]
    return o
o1 = orb(P3.pid[(1, 0, 0, 0)]); o2 = orb(P3.pid[(0, 0, 1, 0)])
Rin = P3.pid[(0, 0, 1, 0)]
# plane tau = {x3=0}, plane coords (x0,x1,x2); normal-form coords phi(x0,x1,x2) = (x2,x0,x1)
def tau_to_nf(k3):
    p = P3.pts[k3]; return P2.pid[normalise((p[2], p[0], p[1]))]
def nf_to_tau(k2):
    y = P2.pts[k2]; return P3.pid[normalise((y[1], y[2], y[0], 0))]
assert all(nf_to_tau(tau_to_nf(k)) == k for k in range(820) if P3.pts[k][3] == 0)
Tp = frozenset(tau_to_nf(k) for k in o1)
assert Tp <= set(PL.linf) and tau_to_nf(Rin) == PL.O
D = PL.index_by_target(Tp)
classes = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))[K]
opts = set()
for S2 in classes:
    opts |= PL.normal_images(S2, Tp, D)
print(f"K={K}: {len(opts)} candidate sections of tau (all classes)", flush=True)
# symmetry H: M = a I + b Q1 (a,b not both 0) preserving o1, acting as diag(M,1) on tau coords
Hs = []
for a, b in itertools.product(range(9), repeat=2):
    if a == 0 and b == 0: continue
    M = [[ADD[a][MUL[b][Q1[0][0]]], MUL[b][Q1[0][1]]], [MUL[b][Q1[1][0]], ADD[a][MUL[b][Q1[1][1]]]]]
    A3 = [[M[0][0], M[0][1], 0, 0], [M[1][0], M[1][1], 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    h = perm(A3)
    if {h[p] for p in o1} == o1:
        Hs.append([tau_to_nf(h[nf_to_tau(k)]) for k in range(91)])
print(f"|H| = {len(Hs)} (as maps of tau)", flush=True)
seen = set(); repsS = []
for S2 in sorted(opts, key=lambda s: sorted(s)):
    if S2 in seen: continue
    orbit = {frozenset(h[p] for p in S2) for h in Hs}
    assert orbit <= opts
    seen |= orbit; repsS.append(S2)
print(f"{len(repsS)} representatives up to H", flush=True)
res = []
for i, S2 in enumerate(repsS):
    sec = {nf_to_tau(k) for k in S2}
    fixed = [(p, int(p in o1)) for p in W1] + [(p, int(p in o2)) for p in W2]
    fixed += [(k, int(k in sec)) for k in range(820) if P3.pts[k][3] == 0]
    st, dt, S, no = solve([g], fixed, tl=tl, sizes=(260,))
    print(f"  5b K={K} rep #{i}: {st} ({dt:.1f}s)", flush=True)
    res.append(st)
    if S is not None:
        pickle.dump(S, open("/home/claude/tis/SOLUTION_5b.pkl", "wb"))
from collections import Counter
print("summary", Counter(res), flush=True)
