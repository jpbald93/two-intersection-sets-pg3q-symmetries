"""SAT encoding of (2,5)-sets in PG(2,9) and solution enumeration (CaDiCaL via pysat)."""
import itertools
from pysat.solvers import Cadical153


class Enc:
    def __init__(self):
        self.nv = 0; self.cls = []

    def new(self):
        self.nv += 1; return self.nv

    def totalizer(self, lits):
        """Unary outputs r[1..n] with r[k] <-> (sum lits >= k) (both directions). Returns [None, r1, ..., rn]."""
        if len(lits) == 1:
            return [None, lits[0]]
        h = len(lits) // 2
        a = self.totalizer(lits[:h]); b = self.totalizer(lits[h:])
        p, q = len(a) - 1, len(b) - 1
        r = [None] + [self.new() for _ in range(p + q)]
        for i in range(p + 1):
            for j in range(q + 1):
                if i + j >= 1:
                    c = [r[i + j]]
                    if i: c.append(-a[i])
                    if j: c.append(-b[j])
                    self.cls.append(c)
                c = [-r[i + j + 1]] if i + j + 1 <= p + q else None
                if c is not None:
                    if i + 1 <= p: c.append(a[i + 1])
                    if j + 1 <= q: c.append(b[j + 1])
                    self.cls.append(c)
        return r

    def exactly(self, lits, k):
        r = self.totalizer(lits)
        if k >= 1: self.cls.append([r[k]])
        if k + 1 <= len(lits): self.cls.append([-r[k + 1]])


def plane_model(lines, lines_on, K, fixed=()):
    """Variables: x_p = p+1 (p in 0..90), b_L = 92+L.  Returns (Enc, xvars, bvars)."""
    e = Enc(); NP = len(lines_on); NL = len(lines)
    X = [e.new() for _ in range(NP)]; B = [e.new() for _ in range(NL)]
    non, noff = (5, 2) if K == 26 else (8, 5)
    for j, L in enumerate(lines):
        r = e.totalizer([X[p] for p in L])
        e.cls += [[r[2]], [-r[6]], [-r[3], r[5]], [-B[j], r[5]], [B[j], -r[3]]]
    for p in range(NP):
        r = e.totalizer([B[j] for j in lines_on[p]])
        # x_p -> exactly non ; not x_p -> exactly noff
        e.cls += [[-X[p], r[non]], [-X[p], -r[non + 1]], [X[p], r[noff]], [X[p], -r[noff + 1]]]
    e.exactly(X, K)
    e.exactly(B, 26 if K == 26 else 56)
    for p, v in fixed:
        e.cls.append([X[p] if v else -X[p]])
    return e, X, B


def enumerate_sets(lines, lines_on, K, fixed=(), limit=None, block_vars=None):
    e, X, B = plane_model(lines, lines_on, K, fixed)
    s = Cadical153(bootstrap_with=e.cls)
    out = []
    bv = block_vars if block_vars is not None else range(len(X))
    while s.solve():
        m = s.get_model()
        S = [p for p in range(len(X)) if m[X[p] - 1] > 0]
        out.append(S)
        Sset = set(S)
        s.add_clause([(-X[p] if p in Sset else X[p]) for p in bv])
        if limit and len(out) >= limit:
            break
    s.delete()
    return out
