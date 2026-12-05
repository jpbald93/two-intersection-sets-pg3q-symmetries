"""Order 31 (cubic block + 1) in PG(3,25): for each representative pi0-section (union of 8 Baer subplanes),
decide whether a set of type (8,13) with |K| = 6573 (P0 in K) or 6448 (P0 not in K) exists. CP-SAT."""
import sys, pickle, time, json
import numpy as np
sys.path.insert(0, "/home/claude/tis")
from ortools.sat.python import cp_model
D = pickle.load(open("/home/claude/tis/o31/o31setup.pkl", "rb"))
P3 = pickle.load(open("/home/claude/tis/P3_25.pkl", "rb"))
lab, no, P0, L2O = D['lab'], D['no'], D['P0'], D['L2O']
osz = np.bincount(lab, minlength=no)
R = np.sort(lab[P3.lines], axis=1); U = np.unique(R, axis=0)
rows = []
for row in U:
    cnt = np.bincount(row); idx = np.nonzero(cnt)[0]
    rows.append([(int(j), int(cnt[j])) for j in idx])
pi0orbs = set(L2O)
def model(S, K):
    m = cp_model.CpModel(); X = [m.NewBoolVar("") for _ in range(no)]
    dom = cp_model.Domain.FromValues([8, 13])
    for r in rows: m.AddLinearExpressionInDomain(sum(c * X[j] for j, c in r), dom)
    m.Add(sum(int(osz[j]) * X[j] for j in range(no)) == K)
    for i in range(21): m.Add(X[L2O[i]] == (1 if i in S else 0))
    m.Add(X[lab[P0]] == (1 if K == 6573 else 0))
    return m
if __name__ == "__main__":
    a, b, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    reps = D['reps']
    for idx in range(a, min(b, len(reps))):
        S = set(reps[idx][0])
        for K in (6573, 6448):
            sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
            t0 = time.time(); st = sv.Solve(model(S, K))
            print(json.dumps(dict(idx=idx, S=sorted(S), K=K, status=sv.StatusName(st), t=round(time.time() - t0, 2))), flush=True)
