"""Planes of PG(3,25) as arrays of 651 point indices (dual coordinates = point list order)."""
import sys, pickle, numpy as np
sys.path.insert(0, "/home/claude/tis")
from pg25 import MUL, ADD
P3 = pickle.load(open("/home/claude/tis/P3_25.pkl", "rb"))
X = P3.P
planes = np.zeros((P3.N, 651), dtype=np.int32)
for i, h in enumerate(P3.pts):
    acc = np.zeros(P3.N, dtype=np.int64)
    for c in range(4):
        if h[c]: acc = ADD[acc, MUL[h[c], X[:, c]]]
    idx = np.nonzero(acc == 0)[0]; assert len(idx) == 651
    planes[i] = idx
np.save("/home/claude/tis/o31/planes25.npy", planes)
print("done", planes.shape)
