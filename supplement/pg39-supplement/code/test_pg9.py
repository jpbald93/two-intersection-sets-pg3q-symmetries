import time, random, pickle
import numpy as np
from pg9 import PG, NORM, orbits, perm_order, FROB, mat_pow, mat_mul
from classes import reps

t0 = time.time()
P2 = PG(2)
assert P2.N == 91 and len(P2.lines) == 91 and all(len(L) == 10 for L in P2.lines)
G = P2.inc.astype(int) @ P2.inc.T.astype(int)
assert (G[~np.eye(91, dtype=bool)] == 1).all()
print("PG(2,9) ok", time.time() - t0)

P3 = PG(3)
assert P3.N == 820 and len(P3.lines) == 7462 and all(len(L) == 10 for L in P3.lines)
assert len(P3.planes) == 820 and all(len(P) == 91 for P in P3.planes)
G = P3.inc.astype(int) @ P3.inc.T.astype(int)
assert (G[~np.eye(820, dtype=bool)] == 1).all() and (np.diag(G) == 91).all()
# lines in planes: each plane contains 91 lines
LP = P3.inc.T.astype(int) @ P3.plane_inc.astype(int)     # lines x planes, = 10 iff line in plane
assert ((LP == 10).sum(axis=0) == 91).all() and ((LP == 10).sum(axis=1) == 10).all()
print("PG(3,9) ok", time.time() - t0)

# Hermitian surface x0^4+x1^4+x2^4+x3^4 = 0
H = [k for k, p in enumerate(P3.pts) if sum(NORM[c] for c in p) % 3 == 0]
chi = np.zeros(820, dtype=int); chi[H] = 1
inter = chi @ P3.inc
vals = {int(v): int((inter == v).sum()) for v in set(inter.tolist())}
print("Hermitian surface:", len(H), "points; line intersections", vals)
assert len(H) == 280 and set(vals) == {1, 4, 10}

# random collineations
random.seed(1)
for _ in range(5):
    while True:
        A = [[random.randrange(9) for _ in range(4)] for _ in range(4)]
        try:
            perm = P3.perm_from_matrix(A, frob=random.random() < .5)
            if len(set(perm)) == 820: break
        except Exception:
            pass
    assert P3.is_collineation(perm)
print("collineations ok")

# class representatives
for name, (A, fr) in reps().items():
    perm = P3.perm_from_matrix(A, frob=fr)
    assert P3.is_collineation(perm)
    o = perm_order(perm)
    fix = sum(1 for x in range(820) if perm[x] == x)
    orbs, _ = orbits(820, [perm])
    lp = P3.line_perm(perm)
    lorbs, _ = orbits(len(P3.lines), [lp])
    print(f"{name:24s} order {o:3d} fixed pts {fix:4d} point orbits {len(orbs):4d} line orbits {len(lorbs):5d}")
    assert o == int(name.split()[0])
pickle.dump(P3, open("/home/claude/tis/P3.pkl", "wb"))
pickle.dump(P2, open("/home/claude/tis/P2.pkl", "wb"))
print("all tests passed", time.time() - t0)
