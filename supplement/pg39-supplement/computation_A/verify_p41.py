# Solver-free exhaustive check: no 41-invariant set of type (2,5) (|K| = 287 = 7*41; 260 is not divisible by 41).
import itertools, numpy as np, json, search, geom
G = search.G
A = np.array(json.loads(open('results.jsonl').readline())['gens'][0][0], dtype=np.int8)
p = G.perm_of_matrix(A); assert search.perm_order(p) == 41
orb, no = geom.orbits(G.N, [p]); assert no == 20
C = np.zeros((len(G.lines), 20), dtype=np.int64)
for i, l in enumerate(G.lines): C[i] = np.bincount(orb[l], minlength=20)
C = np.unique(C, axis=0)
combos = np.array(list(itertools.combinations(range(20), 7)))
X = np.zeros((len(combos), 20), dtype=np.int64); X[np.arange(len(combos))[:, None], combos] = 1
S = X @ C.T
ok = ((S == 2) | (S == 5)).all(1)
print('distinct line-count vectors', len(C), 'subsets tested', len(combos), 'valid', int(ok.sum()))
# also: max number of lines satisfied, for the record
print('best fraction of line-types satisfied', ((S == 2) | (S == 5)).mean(1).max())
