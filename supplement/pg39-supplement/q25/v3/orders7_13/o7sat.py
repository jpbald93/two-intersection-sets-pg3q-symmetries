"""SAT model (CaDiCaL) for 273-sets of type (8,13) in PG(2,25) invariant under the Singer subgroup of
order 7.  Points = Z_651 (Singer exponents), orbits = Z_93; lines D + t.  Variables x_i (i in Z_93),
y_t (t in Z_93: line D+t is a 13-line).  Line: sum_{d in D} x_{(d+t) mod 93} = 8 + 5 y_t.
Point (dual): sum over the 26 lines through a point = 13 + 5 x.  Symmetry: x_0 = 1."""
import sys, pickle, time
import numpy as np
sys.path.insert(0, "/home/claude/tis")
from satplane import Enc
from pysat.solvers import Cadical195
D = pickle.load(open("proj31.pkl", "rb"))["D"] if False else None
import pg25
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
c, C = pg25.primitive_companion(3, seed=1)
S = P2.perm_from_matrix(C)
e0 = P2.pid((1, 0, 0)); expo = np.full(P2.N, -1); p = e0
for j in range(651):
    expo[p] = j; p = S[p]
D = sorted(int(expo[x]) for x in P2.lines[0])
e = Enc()
X = [e.new() for _ in range(93)]; Y = [e.new() for _ in range(93)]
def eq_lits(lits, a, b, sel):
    """sum(lits) = a if not sel else b (a < b)."""
    r = e.totalizer(lits); n = len(lits)
    # sum >= a always ; sum <= b always ; sel -> sum >= b ; not sel -> sum <= a
    e.cls.append([r[a]])
    if b + 1 <= n: e.cls.append([-r[b + 1]])
    e.cls.append([-sel, r[b]])
    if a + 1 <= n: e.cls.append([sel, -r[a + 1]])
for t in range(93):
    lits = [X[(d + t) % 93] for d in D]
    eq_lits(lits, 8, 13, Y[t])
# lines through point j: t with j - t in D  (mod 651) -> t = j - d
for i in range(93):
    lits = [Y[(i - d) % 93] for d in D]
    eq_lits(lits, 13, 18, X[i])
e.exactly(X, 39)
e.cls.append([X[0]])
print("vars", e.nv, "clauses", len(e.cls), flush=True)
s = Cadical195(bootstrap_with=e.cls)
t0 = time.time(); res = s.solve(); dt = time.time() - t0
print("result", res, "time", round(dt, 1), flush=True)
if res:
    m = s.get_model(); J = [i for i in range(93) if m[X[i] - 1] > 0]
    print("J", J)
    pts = [p for p in range(P2.N) if expo[p] % 93 in set(J)]
    chi = np.zeros(P2.N, int); chi[pts] = 1
    print("check line values", sorted(set(chi[P2.lines].sum(1).tolist())), "size", chi.sum())
