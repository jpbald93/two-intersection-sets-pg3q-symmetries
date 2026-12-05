"""Order-31 model of solve31.py plus the F_5 parametrisation of A X = 3 (mod 5) (rref31.pkl):
for each pivot p, X_p = c_p + sum_f m_pf X_f - 5 t_p with an integer t_p."""
import sys, pickle, time, json
import numpy as np
from ortools.sat.python import cp_model
sys.argv_saved = list(sys.argv)
import solve31 as base
Rr = pickle.load(open("/home/claude/tis/o31/rref31.pkl", "rb"))
M, piv, free = Rr["M"], Rr["piv"], Rr["free"]
no = base.no
def model(S, K):
    m = base.model(S, K)
    X = [m.get_bool_var_from_proto_index(j) for j in range(no)]
    for i, p in enumerate(piv):
        coefs = [(f, int((-M[i, f]) % 5)) for f in free if M[i, f] % 5]
        c = int(M[i, -1])
        ub = (c + sum(cf for _, cf in coefs)) // 5 + 1
        t = m.NewIntVar(0, ub, f"t{p}")
        m.Add(X[p] == c + sum(cf * X[f] for f, cf in coefs) - 5 * t)
    return m
if __name__ == "__main__":
    a, b, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    reps = base.D['reps']
    for idx in range(a, min(b, len(reps))):
        S = set(reps[idx][0])
        for K in (6573, 6448):
            sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
            t0 = time.time(); st = sv.Solve(model(S, K))
            print(json.dumps(dict(idx=idx, S=sorted(S), K=K, status=sv.StatusName(st), t=round(time.time() - t0, 2))), flush=True)
