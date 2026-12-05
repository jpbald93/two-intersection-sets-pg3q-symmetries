# positive control for the aux-free encoding of alt_verify.py: PG(2,9), trivial group -> must find (2,5)-sets
import itertools, numpy as np, geom
from pysat.solvers import Glucose4
P = geom.PG(2); X = lambda j: int(j) + 1; clauses = []
for l in P.lines:
    vs = list(l)
    for r in range(11):
        for S in itertools.combinations(vs, r):
            if r > 5:
                if r == 6: clauses.append([-X(j) for j in S])
            elif r not in (2, 5):
                Ss = set(S); clauses.append([-X(j) for j in S] + [X(j) for j in vs if j not in Ss])
s = Glucose4(bootstrap_with=clauses); found = set()
while s.solve() and len(found) < 2:
    m = s.get_model(); K = [i for i in range(P.N) if m[i] > 0]
    assert set(np.isin(P.lines, K).sum(1).tolist()) <= {2, 5}
    found.add(len(K)); s.add_clause([-X(i) for i in K] + [X(i) for i in range(P.N) if i not in K])
print('aux-free encoding finds planar (2,5)-sets of sizes', sorted(found))
