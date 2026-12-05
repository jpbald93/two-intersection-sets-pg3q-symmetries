# Positive control for the orbit/model machinery: under the order-7 group (unique up to conjugacy in PGL(4,9)),
# search for a 280-set meeting every line in 1, 4 or 10 points and every plane in 28 or 37 points.
# The Hermitian surface H(3,9) is such a set and admits an element of order 7, so the model MUST be feasible.
import json, numpy as np, search, geom
from ortools.sat.python import cp_model
G = search.G
rec = [json.loads(l) for l in open('results.jsonl') if '"case": "p7"' in l][0]
A = np.array(rec['gens'][0][0], dtype=np.int8)
p = G.perm_of_matrix(A); orb, no = geom.orbits(G.N, [p]); osize = np.bincount(orb)
m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(no)]
seen = set()
for l in G.lines:
    cnt = tuple(np.bincount(orb[l], minlength=no).tolist())
    if cnt in seen: continue
    seen.add(cnt); s = sum(c * x[j] for j, c in enumerate(cnt) if c)
    v = m.NewIntVarFromDomain(cp_model.Domain.FromValues([1, 4, 10]), ''); m.Add(s == v)
seenh = set()
for h in G.hyps:
    cnt = tuple(np.bincount(orb[h], minlength=no).tolist())
    if cnt in seenh: continue
    seenh.add(cnt); y = m.NewBoolVar(''); m.Add(sum(c * x[j] for j, c in enumerate(cnt) if c) == 28 + 9 * y)
m.Add(sum(int(osize[j]) * x[j] for j in range(no)) == 280)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 900; s.parameters.num_workers = 1
st = s.Solve(m); print('status', s.StatusName(st), round(s.WallTime(), 1))
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    K = np.array([s.Value(x[orb[i]]) for i in range(G.N)], bool)
    print('size', K.sum(), 'line values', sorted(set(K[G.lines].sum(1).tolist())), 'plane values', sorted(set(K[G.hyps].sum(1).tolist())))
    # check it is a Hermitian surface: find Hermitian form? report line-type counts
    print('line distribution', np.unique(K[G.lines].sum(1), return_counts=True))
