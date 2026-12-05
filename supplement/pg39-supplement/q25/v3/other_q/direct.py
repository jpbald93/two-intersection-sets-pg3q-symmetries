"""Direct check (no projection): S subset Z_Q1, |S| = size/h, #{d in D: d + u in S (mod Q1)} in {m, n} for all u.
CP-SAT and CaDiCaL (totaliser).  usage: direct.py Dfile h size m n tlim"""
import sys, pickle, json, time
from ortools.sat.python import cp_model
from pysat.solvers import Cadical153
from pysat.card import ITotalizer, CardEnc, EncType
Dfile, h, size, mm, nn, tl = sys.argv[1], *map(int, sys.argv[2:7])
D = pickle.load(open(Dfile, "rb")); N = (len(D) - 1) ** 2 + len(D); Q1 = N // h; k = size // h
md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in range(Q1)]
md.Add(sum(x) == k)
dom = cp_model.Domain.FromValues([mm, nn])
for u in range(Q1): md.AddLinearExpressionInDomain(sum(x[(d + u) % Q1] for d in D), dom)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
t0 = time.time(); st = sv.StatusName(sv.Solve(md))
print(json.dumps(dict(solver="CP-SAT", Q1=Q1, status=st, t=round(time.time() - t0, 2))), flush=True)
# CaDiCaL
top = Q1; cls = []
card = CardEnc.equals(lits=list(range(1, Q1 + 1)), bound=k, top_id=top, encoding=EncType.totalizer)
top = max(top, card.nv); cls += card.clauses
for u in range(Q1):
    lits = [((d + u) % Q1) + 1 for d in D]
    tot = ITotalizer(lits=lits, ubound=nn + 1, top_id=top); top = tot.top_id; cls += tot.cnf.clauses
    rhs = tot.rhs; cls.append([rhs[mm - 1]]); cls.append([-rhs[nn]])
    for v in range(mm + 1, nn): cls.append([-rhs[v - 1], rhs[v]])
    tot.delete()
t0 = time.time()
with Cadical153(bootstrap_with=cls) as s: r = s.solve()
print(json.dumps(dict(solver="CaDiCaL", status="SAT" if r else "UNSAT", t=round(time.time() - t0, 2))), flush=True)
