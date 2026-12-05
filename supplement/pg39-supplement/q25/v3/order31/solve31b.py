"""Order 31 in PG(3,25), stronger model: line-orbit constraints plus redundant plane-orbit constraints
(|K cap plane| in {248, 273}), pi0 section fixed to a union of 8 Baer subplanes, P0 fixed by |K|."""
import sys, pickle, time, json
import numpy as np
sys.path.insert(0, "/home/claude/tis")
from ortools.sat.python import cp_model
D = pickle.load(open("/home/claude/tis/o31/o31setup.pkl", "rb"))
P3 = pickle.load(open("/home/claude/tis/P3_25.pkl", "rb"))
planes = np.load("/home/claude/tis/o31/planes25.npy")
lab, no, P0, L2O = D['lab'], D['no'], D['P0'], D['L2O']
osz = np.bincount(lab, minlength=no)
def rows_of(arr):
    R = np.sort(lab[arr], axis=1); U = np.unique(R, axis=0); out = []
    for row in U:
        cnt = np.bincount(row); idx = np.nonzero(cnt)[0]
        out.append([(int(j), int(cnt[j])) for j in idx])
    return out
lrows = rows_of(P3.lines); prows = rows_of(planes)
print("line orbits", len(lrows), "plane orbits", len(prows), flush=True)
def model(S, K, use_planes=True):
    m = cp_model.CpModel(); X = [m.NewBoolVar("") for _ in range(no)]
    dl = cp_model.Domain.FromValues([8, 13]); dp = cp_model.Domain.FromValues([248, 273])
    for r in lrows: m.AddLinearExpressionInDomain(sum(c * X[j] for j, c in r), dl)
    if use_planes:
        for r in prows: m.AddLinearExpressionInDomain(sum(c * X[j] for j, c in r), dp)
    m.Add(sum(int(osz[j]) * X[j] for j in range(no)) == K)
    for i in range(21): m.Add(X[L2O[i]] == (1 if i in S else 0))
    m.Add(X[lab[P0]] == (1 if K == 6573 else 0))
    return m
if __name__ == "__main__":
    a, b, tl, w = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    reps = D['reps']
    for idx in range(a, min(b, len(reps))):
        S = set(reps[idx][0])
        for K in (6573, 6448):
            sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = w
            t0 = time.time(); st = sv.Solve(model(S, K))
            print(json.dumps(dict(idx=idx, S=sorted(S), K=K, status=sv.StatusName(st), t=round(time.time() - t0, 2))), flush=True)
