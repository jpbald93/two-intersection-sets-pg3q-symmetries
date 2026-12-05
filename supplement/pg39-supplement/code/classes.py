"""Representatives of the conjugacy classes of subgroups of prime order in PGammaL(4,9).

Each entry: name -> (matrix, frob_flag).  The collineation is x -> A x (or A x^3).
Orders in PGammaL(4,9): |PGL(4,9)| = 9^6 (9^2-1)(9^3-1)(9^4-1) / ... ; prime divisors 2,3,5,7,13,41.
"""
from pg9 import (companion, mat_pow, block_diag, find_primitive_poly, NONSQUARES, PRIM, NEG)

_c2, C2 = find_primitive_poly(2)     # order 80
_c3, C3 = find_primitive_poly(3)     # order 728
_c4, C4 = find_primitive_poly(4)     # order 6560

I1 = [[1]]
I2 = [[1, 0], [0, 1]]


def reps():
    R = {}
    R["41 (Singer)"] = (mat_pow(C4, 6560 // 41), False)
    R["13 (cubic+1)"] = (block_diag(mat_pow(C3, 728 // 13), I1), False)
    R["7 (cubic+1)"] = (block_diag(mat_pow(C3, 728 // 7), I1), False)
    Q1 = mat_pow(C2, 16)                 # eigenvalues zeta, zeta^9 = zeta^4
    Q2 = mat_pow(C2, 32)                 # eigenvalues zeta^2, zeta^3
    R["5 (Q+1+1)"] = (block_diag(Q1, I2), False)
    R["5 (Q+Q, Singer type)"] = (block_diag(Q1, Q1), False)
    R["5 (Q1+Q2)"] = (block_diag(Q1, Q2), False)
    # unipotent elements of order 3 (Jordan types)
    R["3 (2,1,1) elation"] = ([[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], False)
    R["3 (2,2)"] = ([[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 0, 1]], False)
    R["3 (3,1)"] = ([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 0, 1]], False)
    m1 = NEG[1]
    R["2 homology (1,3)"] = ([[m1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], False)
    R["2 (2,2)"] = ([[m1, 0, 0, 0], [0, m1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], False)
    lam = NONSQUARES[0]
    M = [[0, lam], [1, 0]]               # M^2 = lam I, lam nonsquare: fixed-point-free
    R["2 fpf (F_81 type)"] = (block_diag(M, M), False)
    R["2 Baer (Frobenius)"] = ([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], True)
    return R
