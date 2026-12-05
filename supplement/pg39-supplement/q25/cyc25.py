"""PG(3,25): elements C ⊕ 1 of order r in {31, 7} (C an irreducible cubic block of order r)."""
import sys, time, pickle
import numpy as np
sys.path.insert(0, "/home/claude/tis")
import pg25
from sym25 import solve, P3
r = int(sys.argv[1]); tl = float(sys.argv[2])
c3, C3 = pg25.primitive_companion(3, seed=5)           # order 25^3 - 1 = 15624
G = pg25.block_diag(pg25.mat_pow(C3, (25 ** 3 - 1) // r), np.eye(1, dtype=np.int64))
g = P3.perm_from_matrix(G)
P0 = P3.pid((0, 0, 0, 1)); assert g[P0] == P0
fixedpts = int((g == np.arange(P3.N)).sum()); print("order", r, "fixed points", fixedpts, flush=True)
for K in (6573, 6448):
    st, dt, no, nl, S = solve([g], {8, 13}, sizes=(K,), tl=tl)
    print(f"order {r} (cubic+1), |K| = {K}: {st} ({dt:.1f}s, {no} orbits, {nl} line orbits)", flush=True)
