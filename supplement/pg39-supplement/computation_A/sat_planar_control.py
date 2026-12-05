# Positive control for the CaDiCaL encoding with CAP = 5: identical DP encoding of |l ∩ K| in {2,5},
# applied to PG(2,9) with trivial group, where (2,5)-sets of sizes 26 and 35 exist.
import numpy as np, geom, time
from pysat.solvers import Cadical153
P = geom.PG(2); ALLOWED = [2, 5]; CAP = 5
nv = [P.N]; clauses = []
def new():
    nv[0] += 1; return nv[0]
X = lambda j: j + 1
for l in P.lines:
    key = [(int(j), 1) for j in l]
    prev = {0: 'T'}
    for (j, c) in key:
        cur = {}
        for v in range(CAP + 1):
            srcs = []
            if v in prev: srcs.append((prev[v], -X(j)))
            if v - c in prev: srcs.append((prev[v - c], X(j)))
            if not srcs: continue
            r = new(); cur[v] = r
            for (p, lit) in srcs:
                clauses.append([r, -lit] + ([] if p == 'T' else [-p]))
            if v in prev: (clauses.append([-r, X(j), prev[v]]) if prev[v] != 'T' else None)
            else: clauses.append([-r, X(j)])
            if v - c in prev: (clauses.append([-r, -X(j), prev[v - c]]) if prev[v - c] != 'T' else None)
            else: clauses.append([-r, -X(j)])
        for u, p in prev.items():
            if u + c > CAP: clauses.append([-X(j)] + ([] if p == 'T' else [-p]))
        prev = cur
    clauses.append([prev[v] for v in ALLOWED if v in prev])
s = Cadical153(bootstrap_with=clauses); found = set()
t = time.time()
while s.solve() and len(found) < 2000:
    m = s.get_model(); K = [i for i in range(P.N) if m[i] > 0]
    vals = set(np.isin(P.lines, K).sum(1).tolist()); assert vals <= {2, 5}, vals
    found.add(len(K)); s.add_clause([-X(i) for i in K] + [X(i) for i in range(P.N) if i not in K])
    if len(found) == 2: break
print('sizes of (2,5)-sets found in PG(2,9) by the CaDiCaL encoding:', sorted(found), round(time.time() - t, 2), 's')
