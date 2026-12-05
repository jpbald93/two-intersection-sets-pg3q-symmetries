"""Independent check with a different solver and a minimal encoding:
CaDiCaL (PySAT), ONLY the line conditions |K ∩ l| in {2,5} (no size, plane or redundant constraints;
the size is forced by counting anyway).  Usage: python3 sat_verify.py CASE [maxseconds]"""
import sys, json, time, numpy as np, threading
from pysat.solvers import Cadical153
import search, geom
G = search.G
case = sys.argv[1]; maxs = float(sys.argv[2]) if len(sys.argv) > 2 else 3600
ALLOWED = [int(a) for a in sys.argv[3].split(',')] if len(sys.argv) > 3 else [2, 5]
CAP = max(ALLOWED)
recs = [json.loads(l) for l in open('/home/claude/pg39/results.jsonl') if json.loads(l)['case'] == case]
gens = [(np.array(A, dtype=np.int8), f) for A, f in recs[0]['gens']] if recs else search.case_generators(case)
perms = [G.perm_of_matrix(A, frob=f) for A, f in gens]
orb, no = geom.orbits(G.N, perms)
nv = [no]
def new():
    nv[0] += 1; return nv[0]
X = lambda j: j + 1
clauses = []
seen = set()
for l in G.lines:
    cnt = np.bincount(orb[l], minlength=no); nz = np.nonzero(cnt)[0]
    key = tuple(zip(nz.tolist(), cnt[nz].tolist()))
    if key in seen: continue
    seen.add(key)
    # DP over terms: R[v] <-> partial sum == v (v = 0..5)
    R = {0: None}  # None == constant true
    prev = {0: 'T'}
    for (j, c) in key:
        cur = {}
        for v in range(CAP + 1):
            srcs = []
            if v in prev: srcs.append((prev[v], -X(j)))
            if v - c in prev: srcs.append((prev[v - c], X(j)))
            if not srcs: continue
            r = new(); cur[v] = r
            for (p, lit) in srcs:   # p & lit -> r
                cl = [r, -lit] + ([] if p == 'T' else [-p]); clauses.append(cl)
            # r & ~x -> prev[v] ; r & x -> prev[v-c]
            if v in prev: (clauses.append([-r, X(j), prev[v]]) if prev[v] != 'T' else None)
            else: clauses.append([-r, X(j)])
            if v - c in prev: (clauses.append([-r, -X(j), prev[v - c]]) if prev[v - c] != 'T' else None)
            else: clauses.append([-r, -X(j)])
        # overflow: prev[u] & x -> false for u + c > 5
        for u, p in prev.items():
            if u + c > CAP: clauses.append([-X(j)] + ([] if p == 'T' else [-p]))
        prev = cur
    fin = [prev[v] for v in ALLOWED if v in prev]
    clauses.append(fin)
print(case, 'orbits', no, 'distinct line constraints', len(seen), 'vars', nv[0], 'clauses', len(clauses), flush=True)
if '--control' in sys.argv:
    # positive control: exclude the trivial solutions (whole space, fixed point, fixed plane)
    fixedpts = [i for i in range(G.N) if all(p[i] == i for p in perms)]
    hidx = {tuple(h): i for i, h in enumerate(G.hyps.tolist())}
    fixedh = [i for i, h in enumerate(G.hyps.tolist()) if all(hidx[tuple(sorted(p[h].tolist()))] == i for p in perms)]
    for f in fixedpts: clauses.append([-int(X(orb[f]))])
    for h in fixedh: clauses.append(sorted({-int(X(orb[i])) for i in G.hyps[h]}))
    print('control: fixed points', len(fixedpts), 'fixed planes', len(fixedh), flush=True)
clauses = [[int(a) for a in c] for c in clauses]
s = Cadical153(bootstrap_with=clauses)
t = time.time()
timer = threading.Timer(maxs, lambda: s.interrupt()); timer.start()
res = s.solve_limited(expect_interrupt=True)
timer.cancel()
dt = time.time() - t
out = dict(case=case, allowed=ALLOWED, solver='CaDiCaL-1.5.3 (line constraints only)', result={True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[res], seconds=round(dt, 2))
if res:
    mdl = set(l for l in s.get_model() if l > 0)
    K = np.array([X(orb[i]) in mdl for i in range(G.N)])
    out['size'] = int(K.sum()); out['line_values'] = sorted(set(K[G.lines].sum(1).tolist()))
print(json.dumps(out), flush=True)
open('/home/claude/pg39/sat_results.jsonl', 'a').write(json.dumps(out) + '\n')
