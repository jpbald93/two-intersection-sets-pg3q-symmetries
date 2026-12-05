"""Orbits of the centraliser C(h) on planar (2,5)-sets invariant under an involution h, computed
from the classification: they correspond to pairs (class S, Aut(S)-conjugacy class of involutions of
the given type in Aut(S)).  Compare with the note: 19 orbits (homology), 6 orbits (Baer)."""
import pickle, sys
sys.path.insert(0, "/home/claude/tis")
import pynauty
from pg9 import perm_order
P2 = pickle.load(open("P2.pkl", "rb"))
res = pickle.load(open("planar_classes.pkl", "rb"))
adj = {p: [91 + j for j in P2.lines_on[p]] for p in range(91)}
def group(S):
    Ss = set(S)
    g = pynauty.Graph(182, adjacency_dict=adj, vertex_coloring=[set(S), set(range(91)) - Ss, set(range(91, 182))])
    gens = [tuple(x[:91]) for x in pynauty.autgrp(g)[0]]
    I = tuple(range(91)); G = {I}; fr = [I]
    while fr:
        nf = []
        for a in fr:
            for s in gens:
                b = tuple(s[a[i]] for i in range(91))
                if b not in G: G.add(b); nf.append(b)
        fr = nf
    return G
def inv(a): 
    r = [0] * 91
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def comp(a, b): return tuple(a[b[i]] for i in range(91))
tot = {11: 0, 13: 0}
rows = []
for K in (26, 35):
    for j, S in enumerate(res[K]):
        G = group(S); Ss = set(S)
        for nfix in (11, 13):
            invs = [a for a in G if perm_order(list(a)) == 2 and sum(1 for i in range(91) if a[i] == i) == nfix]
            seen = set()
            for h in invs:
                if h in seen: continue
                cl = {comp(comp(x, h), inv(x)) for x in G}
                seen |= cl; tot[nfix] += 1
                fixed = [i for i in range(91) if h[i] == i]
                if nfix == 11:
                    # centre = fixed point not on the axis: the axis is the fixed line (10 fixed points)
                    axis = next(L for L in P2.lines if all(h[p] == p for p in L))
                    centre = next(p for p in fixed if p not in axis)
                    rows.append(f"homology  {K}_{j}: centre {'in' if centre in Ss else 'out'}, |S cap axis| = {len(Ss & set(axis))}, class size {len(cl)}")
                else:
                    rows.append(f"Baer      {K}_{j}: |S cap Fix| = {len(Ss & set(fixed))}, class size {len(cl)}")
print("\n".join(rows))
print(f"orbits of C(h) on invariant sets: homology {tot[11]}, Baer {tot[13]}")
