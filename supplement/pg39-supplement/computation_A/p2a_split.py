
def p2a_split_units(sub, P):
    """sub = p2a_S{1|2}_PQ{2|5}_C{0|1}. Returns list of (point, inK)."""
    _, s, pq, c = sub.split('_')
    reps = {'S1': [(1,0),(1,1),(1,2),(1,3),(0,1)], 'S2': [(1,0),(1,1),(1,3),(1,5),(0,1)]}
    S = set(reps[s])
    U = []
    for a, b in [(1, z) for z in range(9)] + [(0, 1)]:          # line l0: x0 = x3 = 0, points (0,a,b,0)
        U.append((P(0, a, b, 0), int((a, b) in S)))
    U.append((P(0, 0, 0, 1), 1))                                 # affine point P of the axis plane
    if pq == 'PQ2':                                              # line PQ, Q=(0,1,0,0): only P,Q in K
        U += [(P(0, t, 0, 1), 0) for t in range(1, 9)]
    else:                                                        # |K ∩ PQ| = 5: WLOG R=(0,1,0,1) in K
        U.append((P(0, 1, 0, 1), 1))
    U.append((P(1, 0, 0, 0), int(c == 'C1')))                    # centre
    return U
