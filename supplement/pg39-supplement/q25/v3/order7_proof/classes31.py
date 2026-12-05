import pickle, numpy as np
d = pickle.load(open("setup7.pkl", "rb")); D31 = d["D31"]; M31 = d["M31"]
sols = [tuple(int(c) for c in line.strip()) for line in open("enum31_sols.txt")]
S = set(sols); assert len(S) == len(sols)
A = np.zeros((31, 31), dtype=np.int64)
for u in range(31):
    for dd in D31: A[u, (dd + u) % 31] += 1
V = np.array(sols)
L = V @ A.T
assert (V.sum(1) == 39).all() and np.isin(L, [24, 29, 34, 39]).all() and ((V >= 0) & (V <= 3)).all()
def img(v, mm, t):
    w = [0] * 31
    for k in range(31): w[(mm * k + t) % 31] = v[k]
    return tuple(w)
# closure under the group
closed = all(img(v, mm, t) in S for v in sols[:2000] for mm in M31 for t in (1, 7))
reps = set()
for v in sols:
    reps.add(min(img(v, mm, t) for mm in M31 for t in range(31)))
reps = sorted(reps)
print("solutions", len(sols), "closed under group (sample)", closed, "classes", len(reps))
from collections import Counter
print("profile of n-values in reps:", Counter(tuple(sorted(Counter(r).items())) for r in reps).most_common(5))
pickle.dump(dict(reps=reps), open("reps31.pkl", "wb"))
