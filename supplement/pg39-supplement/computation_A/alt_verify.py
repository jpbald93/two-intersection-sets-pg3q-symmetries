"""Second, independent check: a different CNF encoding (no auxiliary variables at all) and a different solver.
For each line-orbit representative with orbit variables x_j (multiplicity c_j) we forbid
  - every minimal subset S with weight(S) > 5           (clause:  OR_{j in S} ~x_j)
  - every subset S with weight(S) <= 5, not in {2,5}     (clause:  OR_{j in S} ~x_j  OR  OR_{j not in S} x_j)
Solver: Glucose 4 (PySAT).   Usage: python3 alt_verify.py CASE [maxseconds] [units-subcase]"""
import sys, json, time, threading, itertools, numpy as np
from pysat.solvers import Glucose4
import search, geom
G = search.G
case = sys.argv[1]; maxs = float(sys.argv[2]) if len(sys.argv) > 2 else 1800
sub = case; case = case.split('_')[0]
recs = [json.loads(l) for l in open('/home/claude/pg39/results.jsonl') if json.loads(l)['case'] == case]
gens = [(np.array(A, dtype=np.int8), f) for A, f in recs[0]['gens']] if recs else search.case_generators(case)
perms = [G.perm_of_matrix(A, frob=f) for A, f in gens]
orb, no = geom.orbits(G.N, perms)
X = lambda j: int(j) + 1
clauses = []; seen = set()
for l in G.lines:
    cnt = np.bincount(orb[l], minlength=no); nz = np.nonzero(cnt)[0]
    key = tuple(zip(nz.tolist(), cnt[nz].tolist()))
    if key in seen: continue
    seen.add(key)
    vs = [j for j, _ in key]; w = dict(key); d = len(vs)
    for r in range(d + 1):
        for S in itertools.combinations(vs, r):
            ws = sum(w[j] for j in S)
            if ws > 5:
                if all(ws - w[j] <= 5 for j in S):
                    clauses.append([-X(j) for j in S])
            elif ws not in (2, 5):
                Sset = set(S)
                clauses.append([-X(j) for j in S] + [X(j) for j in vs if j not in Sset])
import units as _u
for (pt, inK) in _u.wlog_units(sub, G): clauses.append([X(orb[pt]) if inK else -X(orb[pt])])
print(sub, 'orbits', no, 'line constraints', len(seen), 'clauses', len(clauses), flush=True)
s = Glucose4(bootstrap_with=clauses)
timer = threading.Timer(maxs, lambda: s.interrupt()); timer.start()
t = time.time(); res = s.solve_limited(expect_interrupt=True); timer.cancel(); dt = time.time() - t
out = dict(case=sub, solver='Glucose4, aux-free truth-table encoding', result={True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[res], seconds=round(dt, 2))
print(json.dumps(out), flush=True)
open('/home/claude/pg39/alt_results.jsonl', 'a').write(json.dumps(out) + '\n')
