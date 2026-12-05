"""Independent checks for q = 49, order 43: (1) enumerate the projected Z_19 problem with CP-SAT
(enumerate_all_solutions, no mod-p reduction); (2) lift every projected solution (not only class
representatives) with CaDiCaL."""
import pickle, json, time
from ortools.sat.python import cp_model
from pysat.solvers import Cadical153
from pysat.card import ITotalizer
D = pickle.load(open("D49.pkl", "rb")); Q1, M, f = 57, 19, 3
def run(size, mm, nn):
    k = size // 43; vals = sorted({a * mm + (f - a) * nn for a in range(f + 1)})
    md = cp_model.CpModel(); n = [md.NewIntVar(0, f, "") for _ in range(M)]
    md.Add(sum(n) == k)
    for t in range(M): md.AddLinearExpressionInDomain(sum(n[(d + t) % M] for d in D), cp_model.Domain.FromValues(vals))
    sv = cp_model.CpSolver(); sv.parameters.enumerate_all_solutions = True; sv.parameters.num_workers = 1
    sv.parameters.max_time_in_seconds = 3000
    sols = []
    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(s): super().__init__()
        def on_solution_callback(s): sols.append(tuple(s.Value(v) for v in n))
    t0 = time.time(); st = sv.StatusName(sv.Solve(md, CB()))
    res = {"SAT": 0, "UNSAT": 0}
    for nv in sols:
        top = Q1; cls = []
        for kk in range(M):
            lits = [kk + j * M + 1 for j in range(f)]
            for pat in range(1 << f):
                if bin(pat).count("1") != nv[kk]:
                    cls.append([(-l if (pat >> i) & 1 else l) for i, l in enumerate(lits)])
        for u in range(Q1):
            tot = ITotalizer(lits=[((d + u) % Q1) + 1 for d in D], ubound=nn + 1, top_id=top)
            top = tot.top_id; cls += tot.cnf.clauses; rhs = tot.rhs
            cls.append([rhs[mm - 1]]); cls.append([-rhs[nn]])
            for v in range(mm + 1, nn): cls.append([-rhs[v - 1], rhs[v]])
            tot.delete()
        with Cadical153(bootstrap_with=cls) as s: res["SAT" if s.solve() else "UNSAT"] += 1
    print(json.dumps(dict(size=size, type=[mm, nn], cpsat_enum=st, level1=len(sols), lifts=res, t=round(time.time() - t0, 1))), flush=True)
run(344, 1, 8)
run(1075, 18, 25)
