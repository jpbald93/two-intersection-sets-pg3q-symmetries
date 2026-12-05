"""Independent check of the lifts with CaDiCaL (python-sat), sequential-counter-free encoding via
totalizers: for each line orbit u the sum s_u = #{d in D93 : x_{d+u}} must be 8 or 13."""
import sys, pickle, json, time
from pysat.solvers import Cadical153
from pysat.card import ITotalizer
from pysat.formula import IDPool
d = pickle.load(open("setup7.pkl", "rb")); D93 = d["D93"]
reps = pickle.load(open(sys.argv[1], "rb"))["reps"]
DOMV = [int(a) for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else [8, 13]
lo_v, hi_v = min(DOMV), max(DOMV)
res = {"UNSAT": 0, "SAT": 0}; sats = []
t0 = time.time()
for idx, nvec in enumerate(reps):
    x = list(range(1, 94)); top = 93; clauses = []
    for k in range(31):                       # exactly n_k of x_k, x_{k+31}, x_{k+62}
        a, b, c = x[k], x[k + 31], x[k + 62]
        nk = nvec[k]
        for (sa, sb, sc) in [(s1, s2, s3) for s1 in (0, 1) for s2 in (0, 1) for s3 in (0, 1)]:
            if sa + sb + sc != nk:            # forbid this pattern
                clauses.append([(-a if sa else a), (-b if sb else b), (-c if sc else c)])
    for u in range(93):
        lits = [x[(dd + u) % 93] for dd in D93]   # multiplicity 2 entries appear twice
        tot = ITotalizer(lits=lits, ubound=hi_v + 1, top_id=top)
        top = tot.top_id; clauses.extend(tot.cnf.clauses)
        rhs = tot.rhs                          # rhs[j] true  <=>  sum >= j+1
        clauses.append([rhs[lo_v - 1]])        # sum >= lo
        clauses.append([-rhs[hi_v]])           # sum <= hi
        # forbid each value v not in DOMV between lo and hi: not (sum >= v and not sum >= v+1)
        for v in range(lo_v + 1, hi_v):
            if v not in DOMV:
                clauses.append([-rhs[v - 1], rhs[v]])
        tot.delete()
    with Cadical153(bootstrap_with=clauses) as s:
        if s.solve():
            res["SAT"] += 1; m = set(l for l in s.get_model() if l > 0)
            sats.append((idx, [j for j in range(93) if j + 1 in m]))
        else:
            res["UNSAT"] += 1
print(json.dumps(dict(classes=len(reps), **res, sat_idx=[i for i, _ in sats], t=round(time.time() - t0, 1))))
for i, S in sats: print(i, S)
