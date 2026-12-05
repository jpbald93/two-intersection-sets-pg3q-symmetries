"""Baer involution: combinatorial conditions on T = S cap B, B = PG(3,3) (and B-planes PG(2,3))."""
import itertools
def pg(n, q=3):
    pts = []
    for v in itertools.product(range(q), repeat=n + 1):
        if any(v):
            k = next(i for i, c in enumerate(v) if c)
            if v[k] == 1: pts.append(v)
    return pts
def lines_of(pts, q=3):
    pid = {p: i for i, p in enumerate(pts)}
    def norm(v):
        k = next(i for i, c in enumerate(v) if c); iv = 1 if v[k] == 1 else 2
        return tuple((iv * c) % 3 for c in v)
    L = set()
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            S = frozenset(pid[norm(tuple((s * x + t * y) % 3 for x, y in zip(pts[a], pts[b])))]
                          for s in range(3) for t in range(3) if s or t)
            L.add(S)
    return [sorted(l) for l in L]
P2 = pg(2); L2 = lines_of(P2)
assert len(P2) == 13 and len(L2) == 13
ok = {}
for mask in range(1 << 13):
    T = {i for i in range(13) if mask >> i & 1}
    ts = [len(T & set(l)) for l in L2]
    if 4 in ts: continue
    nodd = sum(t % 2 for t in ts)
    if nodd == len(T): ok.setdefault(26, []).append(T)
    if nodd == len(T) + 3: ok.setdefault(35, []).append(T)
for K in (26, 35):
    sizes = {}
    for T in ok.get(K, []): sizes[len(T)] = sizes.get(len(T), 0) + 1
    print(K, "-plane: admissible fixed parts by size:", dict(sorted(sizes.items())))
