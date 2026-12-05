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
sub = sys.argv[1]; maxs = float(sys.argv[2])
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

def P(*v): return G.index[tuple(v)]
def lit(pt, inK): return X(orb[pt]) if inK else -X(orb[pt])
units = []
if sub.startswith('p2a_S'):
    from p2a_split import p2a_split_units
    Pn = lambda *v: int(G.idx_of_vectors(np.array([v], dtype=np.int8))[0])
    units = [lit(pt, inK) for pt, inK in p2a_split_units(sub, Pn)]
elif sub.startswith('p2a_frame'):
    units = [lit(P(0, 1, 0, 0), 1), lit(P(0, 0, 1, 0), 1), lit(P(0, 0, 0, 1), 1), lit(P(0, 1, 1, 1), 1)]
    if sub == 'p2a_frameC1': units.append(lit(P(1, 0, 0, 0), 1))
    if sub == 'p2a_frameC0': units.append(lit(P(1, 0, 0, 0), 0))
elif sub == 'p5b_wlog':
    units = [lit(P(1, 0, 0, 0), 1), lit(P(0, 0, 1, 0), 1)]
elif base == 'p2b':
    a1, a2 = int(sub[-2]), int(sub[-1])
    l1 = [i for i in range(G.N) if G.pts[i][2] == 0 and G.pts[i][3] == 0]
    l2 = [i for i in range(G.N) if G.pts[i][0] == 0 and G.pts[i][1] == 0]
    def fix(line, a, e, f, s):
        if a == 2:
            return [lit(i, 1) if i in (e, f) else lit(i, 0) for i in line]
        return [lit(e, 1), lit(f, 1), lit(s, 1)]
    units = fix(l1, a1, P(1, 0, 0, 0), P(0, 1, 0, 0), P(1, 1, 0, 0)) + fix(l2, a2, P(0, 0, 1, 0), P(0, 0, 0, 1), P(0, 0, 1, 1))
elif sub.startswith('p2a_H'):
    # homology h=diag(-1,1,1,1): WLOG the invariant plane x3=0 (through the centre) meets K in the k-th class representative
    reps = json.load(open('/home/claude/pg39/homology_planar_reps.json'))
    k = int(sub[5:].split('_')[0])
    rep = {tuple(p) for p in reps[k]['points']}
    plane = [i for i in range(G.N) if G.pts[i][3] == 0]
    units = [lit(i, tuple(int(c) for c in G.pts[i][:3]) in rep) for i in plane]
    if '_Q' in sub:   # second invariant plane x2=0 fixed, see homology_second_plane.py
        qs = {tuple(p) for p in json.load(open('/home/claude/pg39/homology_pi1_reps.json'))[str(k)][int(sub.split('_Q')[1])]}
        units += [lit(i, tuple(int(c) for c in G.pts[i]) in qs) for i in range(G.N) if G.pts[i][2] == 0]
elif sub.startswith('p2a_V'):
    # refined homology split for C ∉ K (homology_second_plane_v2.py)
    k = sub[5:].split('_')[0]; d = json.load(open('/home/claude/pg39/homology_pi1_reps_v2.json'))[k]
    rep = {tuple(p) for p in d['pi0']}
    units = [lit(i, tuple(int(c) for c in G.pts[i][:3]) in rep) for i in range(G.N) if G.pts[i][3] == 0]
    qs = {tuple(p) for p in d['pi1'][int(sub.split('_Q')[1])]}
    units += [lit(i, tuple(int(c) for c in G.pts[i]) in qs) for i in range(G.N) if G.pts[i][2] == 0]
elif sub.startswith('p2d_P'):
    # Baer involution: WLOG the B-plane x3=0 meets K in the k-th PGL(3,3)-class representative
    reps = json.load(open('/home/claude/pg39/baer_planar_reps.json'))
    rep = {tuple(p) for p in reps[int(sub[5:].split('_')[0].rstrip('e'))]['points']}
    plane = [i for i in range(G.N) if G.pts[i][3] == 0]
    units = [lit(i, tuple(int(c) for c in G.pts[i][:3]) in rep) for i in plane]
    if '_Q' in sub:   # second B-plane x2=0 fixed (b=0 case), see baer_b0_second_plane.py
        q = json.load(open('/home/claude/pg39/baer_b0_pi1_reps.json'))[int(sub.split('_Q')[1])]
        qs = {tuple(p) for p in q}
        units += [lit(i, tuple(int(c) for c in G.pts[i]) in qs) for i in range(G.N) if G.pts[i][2] == 0]
    if sub.split('_')[1].endswith('e'):   # additionally K ∩ PG(3,3) empty
        units += [lit(i, 0) for i in range(G.N) if all(int(c) in (0, 1, 2) for c in G.pts[i])]
elif base == 'p2d':
    Bpts = [i for i in range(G.N) if all(int(c) in (0, 1, 2) for c in G.pts[i])]   # GF(3) = {0,1,2} in our encoding
    assert len(Bpts) == 40
    k = int(sub[-1]) if sub[-1].isdigit() else 0
    if sub == 'p2d_0x':
        # K ∩ B empty; WLOG (PGL(2,3) on two skew B-lines, via diag(B1,I), diag(I,B2)) the K-pair on
        # <e0,e1> is {(1,±i,0,0)} and on <e2,e3> is {(0,0,1,±i)}  (i = code 3, -i = code 6)
        units = [lit(i, 0) for i in Bpts]
        for z in range(9):
            if z in (0, 1, 2): continue
            units.append(lit(P(1, z, 0, 0), z in (3, 6)))
            units.append(lit(P(0, 0, 1, z), z in (3, 6)))
    elif sub in ('p2d_2a', 'p2d_2b'):
        # |K∩B| >= 2, WLOG e0,e1 in K (PGL(4,3) 2-transitive on B). B-line e0e1 has c = 2 or 3 points of K∩B (c=4 impossible).
        line = [i for i in range(G.N) if G.pts[i][2] == 0 and G.pts[i][3] == 0]
        e0, e1, ep, em = P(1, 0, 0, 0), P(0, 1, 0, 0), P(1, 1, 0, 0), P(1, 2, 0, 0)
        if sub == 'p2d_2a':   # c = 2: then |line ∩ K| = 2, so the line meets K exactly in {e0,e1}
            units = [lit(i, i in (e0, e1)) for i in line]
        else:                 # c = 3: WLOG (diag(1,-1,1,1)) e0+e1 in K, e0-e1 not in K
            units = [lit(e0, 1), lit(e1, 1), lit(ep, 1), lit(em, 0)]
    elif k == 0: units = [lit(i, 0) for i in Bpts]
    elif k == 1: units = [lit(i, 1) if i == P(1, 0, 0, 0) else lit(i, 0) for i in Bpts]
    else: units = [lit(P(1, 0, 0, 0), 1), lit(P(0, 1, 0, 0), 1)]
clauses += [[u] for u in units]
clauses = [[int(a) for a in c] for c in clauses]
print(sub, 'orbits', no, 'line constraints', len(seen), 'units', len(units), flush=True)
CERT = '--cert' in sys.argv
s = Cadical153(bootstrap_with=clauses, with_proof=CERT)
timer = threading.Timer(maxs, lambda: s.interrupt()); timer.start()
t = time.time(); res = s.solve_limited(expect_interrupt=True); timer.cancel(); dt = time.time() - t
out = dict(case=sub + ('+planes' if '--planes' in sys.argv else ''), solver='CaDiCaL-1.5.3 (line constraints + WLOG units)', result={True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[res], seconds=round(dt, 2))
if res:
    mdl = set(l for l in s.get_model() if l > 0)
    K = np.array([X(orb[i]) in mdl for i in range(G.N)])
    out['size'] = int(K.sum()); out['line_values'] = sorted(set(K[G.lines].sum(1).tolist()))
    out['solution'] = np.nonzero(K)[0].tolist()
if CERT and res is False:
    import os, subprocess
    os.makedirs('/home/claude/pg39/certs', exist_ok=True)
    base_fn = '/home/claude/pg39/certs/' + out['case'].replace('+', '_')
    nvars = max(abs(l) for c in clauses for l in c)
    with open(base_fn + '.cnf', 'w') as fh:
        fh.write('p cnf %d %d\n' % (nvars, len(clauses)))
        for c in clauses: fh.write(' '.join(map(str, c)) + ' 0\n')
    proof = s.get_proof()
    with open(base_fn + '.drat', 'w') as fh:
        for line in proof: fh.write(line + '\n')
    del proof
    t2 = time.time()
    r = subprocess.run(['/home/claude/tools/drat-trim/drat-trim', base_fn + '.cnf', base_fn + '.drat', '-t', '20000'], capture_output=True, text=True)
    verdict = 'VERIFIED' if 's VERIFIED' in r.stdout else ('NOT VERIFIED: ' + r.stdout[-300:])
    out['drat'] = verdict; out['drat_seconds'] = round(time.time() - t2, 1)
    out['proof_MB'] = round(os.path.getsize(base_fn + '.drat') / 1e6, 1)
    os.remove(base_fn + '.drat')   # keep disk usage small; the CNF is kept
print(json.dumps(out), flush=True)
open('/home/claude/pg39/sat_results.jsonl', 'a').write(json.dumps(out) + '\n')
