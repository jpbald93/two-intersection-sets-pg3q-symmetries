"""WLOG unit literals (same normalisations as sat_inv.py), as (point_index, in_K) pairs."""
def wlog_units(sub, G):
    P = lambda *v: G.index[tuple(v)]
    base = sub.split('_')[0]; U = []
    if sub.startswith('p2a_S'):
        from p2a_split import p2a_split_units
        import numpy as _np
        U = p2a_split_units(sub, lambda *v: int(G.idx_of_vectors(_np.array([v], dtype=_np.int8))[0]))
    elif sub.startswith('p2a_frame'):
        U = [(P(0, 1, 0, 0), 1), (P(0, 0, 1, 0), 1), (P(0, 0, 0, 1), 1), (P(0, 1, 1, 1), 1)]
        if sub == 'p2a_frameC1': U.append((P(1, 0, 0, 0), 1))
        if sub == 'p2a_frameC0': U.append((P(1, 0, 0, 0), 0))
    elif sub == 'p5b_wlog':
        U = [(P(1, 0, 0, 0), 1), (P(0, 0, 1, 0), 1)]
    elif base == 'p2b':
        a1, a2 = int(sub[-2]), int(sub[-1])
        l1 = [i for i in range(G.N) if G.pts[i][2] == 0 and G.pts[i][3] == 0]
        l2 = [i for i in range(G.N) if G.pts[i][0] == 0 and G.pts[i][1] == 0]
        def fix(line, a, e, f, s):
            if a == 2: return [(i, int(i in (e, f))) for i in line]
            return [(e, 1), (f, 1), (s, 1)]
        U = fix(l1, a1, P(1, 0, 0, 0), P(0, 1, 0, 0), P(1, 1, 0, 0)) + fix(l2, a2, P(0, 0, 1, 0), P(0, 0, 0, 1), P(0, 0, 1, 1))
    elif sub.startswith('p2a_H'):
        import json as _json
        reps = _json.load(open('/home/claude/pg39/homology_planar_reps.json'))
        k = int(sub[5:].split('_')[0])
        rep = {tuple(p) for p in reps[k]['points']}
        U = [(i, int(tuple(int(c) for c in G.pts[i][:3]) in rep)) for i in range(G.N) if G.pts[i][3] == 0]
        if '_Q' in sub:
            qs = {tuple(p) for p in _json.load(open('/home/claude/pg39/homology_pi1_reps.json'))[str(k)][int(sub.split('_Q')[1])]}
            U += [(i, int(tuple(int(c) for c in G.pts[i]) in qs)) for i in range(G.N) if G.pts[i][2] == 0]
    elif sub.startswith('p2a_V'):
        import json as _json
        k = sub[5:].split('_')[0]; d = _json.load(open('/home/claude/pg39/homology_pi1_reps_v2.json'))[k]
        rep = {tuple(p) for p in d['pi0']}
        U = [(i, int(tuple(int(c) for c in G.pts[i][:3]) in rep)) for i in range(G.N) if G.pts[i][3] == 0]
        qs = {tuple(p) for p in d['pi1'][int(sub.split('_Q')[1])]}
        U += [(i, int(tuple(int(c) for c in G.pts[i]) in qs)) for i in range(G.N) if G.pts[i][2] == 0]
    elif sub.startswith('p2d_P'):
        import json as _json
        reps = _json.load(open('/home/claude/pg39/baer_planar_reps.json'))
        rep = {tuple(p) for p in reps[int(sub[5:].split('_')[0].rstrip('e'))]['points']}
        U = [(i, int(tuple(int(c) for c in G.pts[i][:3]) in rep)) for i in range(G.N) if G.pts[i][3] == 0]
        if '_Q' in sub:
            qs = {tuple(p) for p in _json.load(open('/home/claude/pg39/baer_b0_pi1_reps.json'))[int(sub.split('_Q')[1])]}
            U += [(i, int(tuple(int(c) for c in G.pts[i]) in qs)) for i in range(G.N) if G.pts[i][2] == 0]
        if sub.split('_')[1].endswith('e'): U += [(i, 0) for i in range(G.N) if all(int(c) in (0, 1, 2) for c in G.pts[i]) and G.pts[i][3] != 0]
    elif base == 'p2d':
        B = [i for i in range(G.N) if all(int(c) in (0, 1, 2) for c in G.pts[i])]
        if sub == 'p2d_0x':
            U = [(i, 0) for i in B]
            for z in range(3, 9):
                U += [(P(1, z, 0, 0), int(z in (3, 6))), (P(0, 0, 1, z), int(z in (3, 6)))]
        elif sub == 'p2d_0': U = [(i, 0) for i in B]
        elif sub == 'p2d_1': U = [(i, int(i == P(1, 0, 0, 0))) for i in B]
        elif sub == 'p2d_2': U = [(P(1, 0, 0, 0), 1), (P(0, 1, 0, 0), 1)]
        elif sub in ('p2d_2a', 'p2d_2b'):
            line = [i for i in range(G.N) if G.pts[i][2] == 0 and G.pts[i][3] == 0]
            e0, e1, ep, em = P(1, 0, 0, 0), P(0, 1, 0, 0), P(1, 1, 0, 0), P(1, 2, 0, 0)
            U = [(i, int(i in (e0, e1))) for i in line] if sub == 'p2d_2a' else [(e0, 1), (e1, 1), (ep, 1), (em, 0)]
    return U
