"""Order-31 elements of PGL(4,25) of type (cubic block) + 1: orbit structure, normaliser action on the
21 orbits of the invariant plane pi0 (Baer subplanes), and orbit representatives of the possible sections."""
import sys, pickle, itertools, time
import numpy as np
sys.path.insert(0, "/home/claude/tis")
import pg25
from pg25 import MUL, ADD, INV, NEG, mat_mul, mat_pow, block_diag, orbits_of
P3 = pickle.load(open("/home/claude/tis/P3_25.pkl", "rb"))

def nullspace(A):
    """Right null space of A (rows x cols) over F_25."""
    A = np.array(A, dtype=np.int64) % 32; A = A.copy(); rows, cols = A.shape
    piv = []; r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if A[i, c]), None)
        if p is None: continue
        A[[r, p]] = A[[p, r]]; inv = INV[A[r, c]]; A[r] = MUL[inv, A[r]]
        for i in range(rows):
            if i != r and A[i, c]:
                f = A[i, c]; A[i] = ADD[A[i], MUL[NEG[f], A[r]]]
        piv.append(c); r += 1
    free = [c for c in range(cols) if c not in piv]; basis = []
    for fcol in free:
        v = np.zeros(cols, dtype=np.int64); v[fcol] = 1
        for i, pc in enumerate(piv): v[pc] = NEG[A[i, fcol]]
        basis.append(v)
    return basis

def det3(M):
    def m(a, b): return MUL[a, b]
    def a(x, y): return ADD[x, y]
    t1 = m(M[0,0], a(m(M[1,1], M[2,2]), NEG[m(M[1,2], M[2,1])]))
    t2 = m(M[0,1], a(m(M[1,0], M[2,2]), NEG[m(M[1,2], M[2,0])]))
    t3 = m(M[0,2], a(m(M[1,0], M[2,1]), NEG[m(M[1,1], M[2,0])]))
    return a(a(t1, NEG[t2]), t3)

c3, C3 = pg25.primitive_companion(3, seed=5)
G3 = mat_pow(C3, (25**3 - 1) // 31)
g = P3.perm_from_matrix(block_diag(G3, np.eye(1, dtype=np.int64)))
s = P3.perm_from_matrix(block_diag(C3, np.eye(1, dtype=np.int64)))
C25 = mat_pow(C3, 25)
# solve M C3 = C25 M  (unknown M, 9 entries): equations sum_k M[i,k] C3[k,j] - C25[i,k] M[k,j] = 0
E = np.zeros((9, 9), dtype=np.int64)
for i in range(3):
    for j in range(3):
        row = 3 * i + j
        for k in range(3):
            E[row, 3 * i + k] = ADD[E[row, 3 * i + k], C3[k, j]]
            E[row, 3 * k + j] = ADD[E[row, 3 * k + j], NEG[C25[i, k]]]
M = None
for v in nullspace(E):
    cand = v.reshape(3, 3)
    if det3(cand): M = cand; break
if M is None:
    B = nullspace(E)
    for coeffs in itertools.product(range(25), repeat=len(B)):
        cand = np.zeros(9, dtype=np.int64)
        for cf, b in zip(coeffs, B): cand = ADD[cand, MUL[cf, b]]
        cand = cand.reshape(3, 3)
        if det3(cand): M = cand; break
assert np.array_equal(mat_mul(M, C3), mat_mul(C25, M))
mperm = P3.perm_from_matrix(block_diag(M, np.eye(1, dtype=np.int64)))
lab, no = orbits_of(P3.N, [g])
P0 = P3.pid((0, 0, 0, 1))
pi0 = np.where(P3.P[:, 3] == 0)[0]
print("orbits", no, "pi0 points", len(pi0))
# label pi0 orbits by j mod 21 where point = C3^j e0
e0 = P3.pid((1, 0, 0, 0)); jlab = {}
p = e0
for j in range(651):
    jlab[int(p)] = j % 21; p = s[p]
assert len(jlab) == 651
orb_of_label = {}
for pt, j in jlab.items(): orb_of_label.setdefault(j, set()).add(int(lab[pt]))
assert all(len(v) == 1 for v in orb_of_label.values())
L2O = [next(iter(orb_of_label[j])) for j in range(21)]       # label -> orbit index
# permutations of labels induced by s and M
ps = [jlab[int(s[e])] for e in [next(pt for pt, jj in jlab.items() if jj == j) for j in range(21)]]
pm = [jlab[int(mperm[e])] for e in [next(pt for pt, jj in jlab.items() if jj == j) for j in range(21)]]
# check they are well defined on labels
for pt, j in jlab.items():
    assert jlab[int(s[pt])] == ps[j] and jlab[int(mperm[pt])] == pm[j]
print("s on labels:", ps); print("M on labels:", pm)
# group generated
grp = {tuple(range(21))}; frontier = [tuple(range(21))]
while frontier:
    new = []
    for h in frontier:
        for gen in (ps, pm):
            k = tuple(gen[h[i]] for i in range(21))
            if k not in grp: grp.add(k); new.append(k)
    frontier = new
print("group order on labels", len(grp))
grp = [list(h) for h in grp]
reps = []; seen = set(); t0 = time.time()
for S in itertools.combinations(range(21), 8):
    m = 0
    for i in S: m |= 1 << i
    if m in seen: continue
    orb = set()
    for h in grp:
        mm = 0
        for i in S: mm |= 1 << h[i]
        orb.add(mm)
    seen |= orb
    reps.append((S, len(orb)))
print("section representatives", len(reps), "check total", sum(o for _, o in reps), time.time() - t0)
pickle.dump(dict(g=g, s=s, M=M, mperm=mperm, lab=lab, no=no, P0=P0, pi0=pi0, L2O=L2O, reps=reps, grp=grp), open("o31setup.pkl", "wb"))
