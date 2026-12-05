"""Lift each class representative n (Z_31 level) to S in Z_93: choose, for each k, n_k of the three
residues k, k+31, k+62, so that every line orbit meets K = preimage of S in 8 or 13 points,
i.e. #{d in D93 : d + u in S} in {8, 13} for all u in Z_93.  Solved by CP-SAT, one problem per class."""
import sys, pickle, time, json
from ortools.sat.python import cp_model
d = pickle.load(open("setup7.pkl", "rb")); D93 = d["D93"]
reps = pickle.load(open(sys.argv[1], "rb"))["reps"]
tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 60
lo = int(sys.argv[3]) if len(sys.argv) > 3 else 0
hi = int(sys.argv[4]) if len(sys.argv) > 4 else len(reps)
DOMV = [int(a) for a in sys.argv[5].split(",")] if len(sys.argv) > 5 else [8, 13]
dom = cp_model.Domain.FromValues(DOMV)
for idx in range(lo, min(hi, len(reps))):
    nvec = reps[idx]
    m = cp_model.CpModel(); x = [m.NewBoolVar(f"x{j}") for j in range(93)]
    for k in range(31):
        m.Add(x[k] + x[k + 31] + x[k + 62] == nvec[k])
    for u in range(93):
        m.AddLinearExpressionInDomain(sum(x[(dd + u) % 93] for dd in D93), dom)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tlim; sv.parameters.num_workers = 1
    t0 = time.time(); st = sv.Solve(m)
    out = dict(idx=idx, status=sv.StatusName(st), t=round(time.time() - t0, 2))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out["S"] = [j for j in range(93) if sv.Value(x[j])]
    print(json.dumps(out), flush=True)
