# Existence of sets of type (2,5) in PG(2,9) of sizes 26 and 35 (the possible plane sections).
import geom, numpy as np, sys
from ortools.sat.python import cp_model
P = geom.PG(2)
print('PG(2,9):', P.N, 'points', len(P.lines), 'lines')
for k in (26, 35):
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(P.N)]
    for l in P.lines:
        y = m.NewBoolVar(''); m.Add(sum(x[i] for i in l) == 2 + 3 * y)
    m.Add(sum(x) == k)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120; s.parameters.num_workers = 1
    st = s.Solve(m); print(k, s.StatusName(st), round(s.WallTime(), 2))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        K = [i for i in range(P.N) if s.Value(x[i])]
        cnt = np.bincount(np.isin(P.lines, K).sum(1), minlength=11)
        print('  line intersection distribution', {i: int(c) for i, c in enumerate(cnt) if c})
        print('  points', [tuple(int(v) for v in P.pts[i]) for i in K])
