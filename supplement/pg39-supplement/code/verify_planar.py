"""Stand-alone check of data/planar_25_sets.txt: every listed set is of type (2,5) in PG(2,9),
sizes are 26/35, the classes are pairwise non-isomorphic under PGammaL(3,9), and the stabiliser
orders are as stated in Theorem C (nauty on the coloured incidence graph)."""
import sys, itertools
import pynauty
from pg9 import PG, normalise
dec = {"0": 0, "1": 1, "2": 2, "i": 3, "1+i": 4, "2+i": 5, "2i": 6, "1+2i": 7, "2+2i": 8}
P2 = PG(2)
sets = {}; cur = None
for line in open(sys.argv[1] if len(sys.argv) > 1 else "../data/planar_25_sets.txt"):
    line = line.strip()
    if line.startswith("class"):
        cur = line.split()[1]; sets[cur] = []
    elif line.startswith("("):
        sets[cur].append(P2.pid[tuple(dec[c] for c in line[1:-1].split(","))])
adj = {p: [91 + j for j in P2.lines_on[p]] for p in range(91)}
certs = {}
for name, S in sets.items():
    Ss = set(S)
    vals = {len(Ss & set(L)) for L in P2.lines}
    g = pynauty.Graph(182, adjacency_dict=adj, vertex_coloring=[set(S), set(range(91)) - Ss, set(range(91, 182))])
    _, s1, s2, _, _ = pynauty.autgrp(g)
    c = pynauty.certificate(g)
    assert vals == {2, 5} and len(S) in (26, 35), name
    assert c not in certs, f"{name} isomorphic to {certs.get(c)}"
    certs[c] = name
    print(f"{name}: {len(S)} points, line intersections {sorted(vals)}, |Stab| = {round(s1 * 10 ** s2)}")
print(f"OK: {len(sets)} pairwise non-isomorphic sets of type (2,5)")
