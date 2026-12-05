"""PG(2,25) and PG(3,25) over F_25 = F_5[w]/(w^2 - 2); element a + b w is coded a + 5b.
Sparse representation: lines as int32 arrays of 26 point indices."""
import itertools
import numpy as np

Q = 25
_el = [(a, b) for b in range(5) for a in range(5)]          # code = a + 5b


def _mul(x, y):
    a, b = x; c, d = y
    return ((a * c + 2 * b * d) % 5, (a * d + b * c) % 5)     # w^2 = 2


MUL = np.array([[_el.index(_mul(_el[i], _el[j])) for j in range(Q)] for i in range(Q)], dtype=np.int64)
ADD = np.array([[_el.index(((_el[i][0] + _el[j][0]) % 5, (_el[i][1] + _el[j][1]) % 5)) for j in range(Q)] for i in range(Q)], dtype=np.int64)
NEG = np.array([_el.index(((-a) % 5, (-b) % 5)) for (a, b) in _el], dtype=np.int64)
INV = np.zeros(Q, dtype=np.int64)
for i in range(1, Q):
    INV[i] = next(j for j in range(1, Q) if MUL[i, j] == 1)
# Frobenius x -> x^5 : (a + b w)^5 = a + b w^5 = a + b * 4 w (w^4 = 4, w^5 = 4w) -> a - b w
FROB = np.array([_el.index((a, (-b) % 5)) for (a, b) in _el], dtype=np.int64)
NORM = np.array([MUL[x, FROB[x]] for x in range(Q)], dtype=np.int64)   # x^6, in F_5


def fpow(x, e):
    r = 1
    for _ in range(e):
        r = MUL[r, x]
    return int(r)


PRIM = next(g for g in range(2, Q) if len({fpow(g, e) for e in range(24)}) == 24)


class PGq:
    """PG(n,25): points = normalised vectors (first nonzero = 1), indexed by base-25 code order."""

    def __init__(self, n):
        self.n = n; self.d = n + 1
        pts = []
        for lead in range(self.d):
            for tail in itertools.product(range(Q), repeat=self.d - lead - 1):
                pts.append((0,) * lead + (1,) + tail)
        self.pts = pts
        self.N = len(pts)
        self.P = np.array(pts, dtype=np.int64)
        self._code = {p: i for i, p in enumerate(pts)}
        self._build_lines()

    def pid(self, v):
        return self._code[v]

    def normalise_rows(self, V):
        """V: (k, d) int array of nonzero vectors; returns point indices."""
        V = np.asarray(V, dtype=np.int64)
        lead = (V != 0).argmax(axis=1)
        piv = V[np.arange(len(V)), lead]
        inv = INV[piv]
        W = MUL[inv[:, None], V]
        # code: lexicographic index -> use dictionary via tuple keys (vectorised through base-25 integer)
        key = np.zeros(len(V), dtype=np.int64)
        for c in range(self.d):
            key = key * 32 + W[:, c]
        return np.array([self._keyidx[k] for k in key.tolist()], dtype=np.int64)

    def _build_lines(self):
        keyidx = {}
        for i, p in enumerate(self.pts):
            k = 0
            for c in p:
                k = k * 32 + c
            keyidx[k] = i
        self._keyidx = keyidx
        d = self.d
        # RREF 2 x d matrices: pivots i < j
        rows = []
        for i, j in itertools.combinations(range(d), 2):
            free1 = [c for c in range(d) if c > i and c != j]
            free2 = [c for c in range(d) if c > j]
            for vals1 in itertools.product(range(Q), repeat=len(free1)):
                for vals2 in itertools.product(range(Q), repeat=len(free2)):
                    r1 = [0] * d; r2 = [0] * d
                    r1[i] = 1; r2[j] = 1
                    for c, v in zip(free1, vals1): r1[c] = v
                    for c, v in zip(free2, vals2): r2[c] = v
                    rows.append((r1, r2))
        R1 = np.array([r[0] for r in rows], dtype=np.int64)
        R2 = np.array([r[1] for r in rows], dtype=np.int64)
        nL = len(rows)
        lines = np.zeros((nL, Q + 1), dtype=np.int32)
        lines[:, 0] = self.normalise_rows(R2)
        for t in range(Q):
            V = ADD[R1, MUL[t, R2]]                  # r1 + t r2
            lines[:, t + 1] = self.normalise_rows(V)
        lines.sort(axis=1)
        self.lines = lines
        self.nL = nL

    def perm_from_matrix(self, A, frob=False):
        A = np.array(A, dtype=np.int64)
        V = self.P
        if frob:
            V = FROB[V]
        W = np.zeros_like(V)
        for r in range(self.d):
            acc = np.zeros(len(V), dtype=np.int64)
            for c in range(self.d):
                acc = ADD[acc, MUL[A[r, c], V[:, c]]]
            W[:, r] = acc
        return self.normalise_rows(W)


def orbits_of(N, gens):
    parent = np.arange(N)
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for g in gens:
        for x in range(N):
            a, b = find(x), find(int(g[x]))
            if a != b: parent[a] = b
    roots = np.array([find(x) for x in range(N)])
    uniq, lab = np.unique(roots, return_inverse=True)
    return lab, len(uniq)


# ---------------- matrices over F_25
def mat_mul(A, B):
    A = np.array(A); B = np.array(B)
    n, k = A.shape; m = B.shape[1]
    C = np.zeros((n, m), dtype=np.int64)
    for i in range(n):
        for j in range(m):
            acc = 0
            for t in range(k):
                acc = ADD[acc, MUL[A[i, t], B[t, j]]]
            C[i, j] = acc
    return C


def mat_pow(A, e):
    n = len(A); R = np.eye(n, dtype=np.int64); B = np.array(A, dtype=np.int64)
    while e:
        if e & 1: R = mat_mul(R, B)
        B = mat_mul(B, B); e >>= 1
    return R


def companion(coeffs):
    d = len(coeffs); C = np.zeros((d, d), dtype=np.int64)
    for i in range(1, d): C[i, i - 1] = 1
    for i in range(d): C[i, d - 1] = NEG[coeffs[i]]
    return C


def _prime_factors(n):
    out, p = [], 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out


def primitive_companion(d, seed=0):
    import random
    rnd = random.Random(seed)
    target = Q ** d - 1; primes = _prime_factors(target); I = np.eye(d, dtype=np.int64)
    while True:
        c = [rnd.randrange(Q) for _ in range(d)]
        if c[0] == 0: continue
        C = companion(c)
        if not np.array_equal(mat_pow(C, target), I): continue
        if all(not np.array_equal(mat_pow(C, target // p), I) for p in primes):
            return c, C


def block_diag(*Ms):
    n = sum(len(M) for M in Ms); R = np.zeros((n, n), dtype=np.int64); o = 0
    for M in Ms:
        M = np.array(M); k = len(M); R[o:o + k, o:o + k] = M; o += k
    return R
