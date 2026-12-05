"""Batch E1 runner: CaDiCaL with WLOG units given as assumptions (one CNF per group).
Usage: python3 sat_batch.py BASE casefile per-case-seconds"""
"""Involution cases with WLOG normalisations coming from the centraliser of the involution.
Same minimal encoding as sat_verify.py (only |l ∩ K| in {2,5}), plus unit clauses for the subcase.
Usage: python3 sat_inv.py SUBCASE maxseconds
  p2a_frame      : homology h=diag(-1,1,1,1); 4 frame points of the axis plane x0=0 in K
  p2b_22,p2b_25,p2b_55 : h=diag(-1,-1,1,1), (|K∩l1|,|K∩l2|) fixed, normalised by PGL(2,9) x PGL(2,9)
  p2d_0, p2d_1, p2d_2  : Baer involution x->x^3; |K∩PG(3,3)| = 0, = 1 (point e0), >= 2 (e0,e1 in K)
"""
import sys, json, time, threading, numpy as np
from pysat.solvers import Cadical153
import search, geom
G = search.G
sub = sys.argv[1]; maxs = float(sys.argv[3]); CASEFILE = sys.argv[2]
base = sub.split('_')[0]
gens = search.case_generators(base)
perms = [G.perm_of_matrix(A, frob=f) for A, f in gens]
orb, no = geom.orbits(G.N, perms)
X = lambda j: int(j) + 1
nv = [no]; clauses = []
def new():
    nv[0] += 1; return nv[0]
seen = set()
for l in G.lines:
    cnt = np.bincount(orb[l], minlength=no); nz = np.nonzero(cnt)[0]
    key = tuple(zip(nz.tolist(), cnt[nz].tolist()))
    if key in seen: continue
    seen.add(key); prev = {0: 'T'}
    for (j, c) in key:
        cur = {}
        for v in range(6):
            srcs = []
            if v in prev: srcs.append((prev[v], -X(j)))
            if v - c in prev: srcs.append((prev[v - c], X(j)))
            if not srcs: continue
            r = new(); cur[v] = r
            for (p, lit) in srcs: clauses.append([r, -lit] + ([] if p == 'T' else [-p]))
            if v in prev: (clauses.append([-r, X(j), prev[v]]) if prev[v] != 'T' else None)
            else: clauses.append([-r, X(j)])
            if v - c in prev: (clauses.append([-r, -X(j), prev[v - c]]) if prev[v - c] != 'T' else None)
            else: clauses.append([-r, -X(j)])
        for u, p in prev.items():
            if u + c > 5: clauses.append([-X(j)] + ([] if p == 'T' else [-p]))
        prev = cur
    clauses.append([prev[v] for v in (2, 5) if v in prev])

def dp_constraint(key, allowed, cap):
    prev = {0: 'T'}
    for (j, c) in key:
        cur = {}
        for v in range(cap + 1):
            srcs = []
            if v in prev: srcs.append((prev[v], -X(j)))
            if v - c in prev: srcs.append((prev[v - c], X(j)))
            if not srcs: continue
            r = new(); cur[v] = r
            for (p, lit_) in srcs: clauses.append([r, -lit_] + ([] if p == 'T' else [-p]))
            if v in prev: (clauses.append([-r, X(j), prev[v]]) if prev[v] != 'T' else None)
            else: clauses.append([-r, X(j)])
            if v - c in prev: (clauses.append([-r, -X(j), prev[v - c]]) if prev[v - c] != 'T' else None)
            else: clauses.append([-r, -X(j)])
        for u, p in prev.items():
            if u + c > cap: clauses.append([-X(j)] + ([] if p == 'T' else [-p]))
        prev = cur
    clauses.append([prev[v] for v in allowed if v in prev])

if '--planes' in sys.argv:
    seenh = set()
    for h in G.hyps:
        cnt = np.bincount(orb[h], minlength=no); nz = np.nonzero(cnt)[0]
        key = tuple(zip(nz.tolist(), cnt[nz].tolist()))
        if key in seenh: continue
        seenh.add(key); dp_constraint(key, (26, 35), 35)
    print('added plane constraints', len(seenh), flush=True)


import units as _units
cases = open(CASEFILE).read().split()
clauses = [[int(a) for a in c] for c in clauses]
s = Cadical153(bootstrap_with=clauses)
for c in cases:
    U = _units.wlog_units(c, G)
    assum = sorted({X(orb[p]) if b else -X(orb[p]) for p, b in U})
    t = time.time(); res = s.solve(assumptions=assum); dt = time.time() - t
    out = dict(case=c, solver='CaDiCaL-1.5.3 (line constraints, WLOG units as assumptions, batch)', result={True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[res], seconds=round(dt, 2))
    if res:
        mdl = set(l for l in s.get_model() if l > 0)
        K = np.array([X(orb[i]) in mdl for i in range(G.N)])
        out['size'] = int(K.sum()); out['line_values'] = sorted(set(K[G.lines].sum(1).tolist()))
    print(json.dumps(out), flush=True)
    open('/home/claude/pg39/inv2.log', 'a').write(json.dumps(out) + '\n')
