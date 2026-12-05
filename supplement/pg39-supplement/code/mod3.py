"""GF(3) analysis of the orbit model: line sums of a (2,5)-set are all 2 mod 3.
For a group G, x (orbit indicator) satisfies  M x = 2 (mod 3), M = line-orbit x point-orbit
multiplicity matrix.  Compute rank, number of free coordinates f, and an RREF parametrisation."""
import pickle, sys
import numpy as np
from pg9 import orbits
from classes import reps

P3 = pickle.load(open("/home/claude/tis/P3.pkl", "rb"))


def rref3(M, rhs):
    """Row-reduce [M | rhs] over GF(3). Returns (R, r_rhs, pivots) or None if inconsistent."""
    A = np.concatenate([M % 3, (rhs % 3)[:, None]], axis=1).astype(np.int64)
    m, n1 = A.shape; n = n1 - 1; r = 0; piv = []
    for c in range(n):
        p = None
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        p = r + nz[0]
        A[[r, p]] = A[[p, r]]
        A[r] = (A[r] * A[r, c]) % 3          # 1->1, 2->2*2=4=1
        col = A[:, c].copy(); col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            A[idx] = (A[idx] - np.outer(col[idx], A[r])) % 3
        piv.append(c); r += 1
        if r == m:
            break
    if np.any(A[r:, n] % 3):
        return None
    return A[:r, :n], A[:r, n], piv


def orbit_system(gens):
    orbs, lab = orbits(820, gens)
    rows = {}
    for L in P3.lines:
        v = np.zeros(len(orbs), dtype=np.int64)
        for p in L:
            v[lab[p]] += 1
        rows[tuple(v)] = v
    M = np.array(list(rows.values()))
    return orbs, lab, M


if __name__ == "__main__":
    for name, (A, fr) in reps().items():
        perm = P3.perm_from_matrix(A, frob=fr)
        orbs, lab, M = orbit_system([perm])
        res = rref3(M, 2 * np.ones(len(M), dtype=np.int64))
        if res is None:
            print(f"{name:24s} orbits {len(orbs)}: mod-3 system INCONSISTENT")
            continue
        R, rr, piv = res
        print(f"{name:24s} orbits {len(orbs):4d} distinct line rows {len(M):5d} rank {len(piv):4d} free {len(orbs)-len(piv):4d}", flush=True)
