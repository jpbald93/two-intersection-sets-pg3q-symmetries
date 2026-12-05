"""Cross-check of many WLOG subcases with encoding (E3) and Glucose 4: the aux-free CNF of the line conditions is
built once per group, and each subcase is solved under its unit literals as assumptions.
Usage: python3 alt_batch.py BASE casefile [per-case seconds]"""
import sys, json, time, threading, itertools, numpy as np
from pysat.solvers import Glucose4
import search, geom, units
G = search.G
base = sys.argv[1]; cases = open(sys.argv[2]).read().split(); lim = float(sys.argv[3]) if len(sys.argv) > 3 else 600
gens = search.case_generators(base)
perms = [G.perm_of_matrix(A, frob=f) for A, f in gens]
orb, no = geom.orbits(G.N, perms)
X = lambda j: int(j) + 1
clauses = []; seen = set()
for l in G.lines:
    cnt = np.bincount(orb[l], minlength=no); nz = np.nonzero(cnt)[0]
    key = tuple(zip(nz.tolist(), cnt[nz].tolist()))
    if key in seen: continue
    seen.add(key); vs = [j for j, _ in key]; w = dict(key)
    for r in range(len(vs) + 1):
        for S in itertools.combinations(vs, r):
            ws = sum(w[j] for j in S)
            if ws > 5:
                if all(ws - w[j] <= 5 for j in S): clauses.append([-X(j) for j in S])
            elif ws not in (2, 5):
                Ss = set(S); clauses.append([-X(j) for j in S] + [X(j) for j in vs if j not in Ss])
print(base, 'orbits', no, 'clauses', len(clauses), flush=True)
s = Glucose4(bootstrap_with=clauses)
for c in cases:
    U = units.wlog_units(c, G)
    assum = sorted({X(orb[p]) if b else -X(orb[p]) for p, b in U})
    timer = threading.Timer(lim, lambda: s.interrupt()); timer.start()
    t = time.time(); res = s.solve_limited(assumptions=assum, expect_interrupt=True); timer.cancel(); dt = time.time() - t
    s.clear_interrupt()
    out = dict(case=c, solver='Glucose4, aux-free encoding, units as assumptions (batch)',
               result={True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[res], seconds=round(dt, 2))
    if res:
        m = set(l for l in s.get_model() if l > 0)
        K = np.array([X(orb[i]) in m for i in range(G.N)])
        out['size'] = int(K.sum()); out['line_values'] = sorted(set(K[G.lines].sum(1).tolist()))
    print(json.dumps(out), flush=True)
    open('/home/claude/pg39/alt_results.jsonl', 'a').write(json.dumps(out) + '\n')
