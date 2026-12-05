"""F_5 structure of the order-31 orbit model: every line orbit meets K in 8 or 13 = 3 (mod 5) points,
so the orbit vector X satisfies A X = 3 (mod 5).  Compute rank and the affine solution space."""
import sys, pickle, numpy as np, time
sys.path.insert(0, "/home/claude/tis")
D = pickle.load(open("/home/claude/tis/o31/o31setup.pkl", "rb"))
P3 = pickle.load(open("/home/claude/tis/P3_25.pkl", "rb"))
lab, no = D['lab'], D['no']
R = np.sort(lab[P3.lines], axis=1); U = np.unique(R, axis=0)
A = np.zeros((len(U), no), dtype=np.int64)
for i, row in enumerate(U):
    A[i] = np.bincount(row, minlength=no)
print("line orbits", len(U), "point orbits", no, flush=True)
def rref_mod(A, b, p=5):
    M = np.concatenate([A % p, (b % p)[:, None]], axis=1).astype(np.int64)
    r = 0; piv = []
    for c in range(A.shape[1]):
        nz = np.nonzero(M[r:, c] % p)[0]
        if len(nz) == 0: continue
        i0 = r + nz[0]; M[[r, i0]] = M[[i0, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        col = M[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        M[nzr] = (M[nzr] - np.outer(col[nzr], M[r])) % p
        piv.append(c); r += 1
        if r == M.shape[0]: break
    consistent = not (M[r:, -1] % p).any()
    return M[:r], piv, consistent
t0 = time.time()
M, piv, cons = rref_mod(A, np.full(len(U), 3))
print("rank", len(piv), "kernel dim", no - len(piv), "consistent", cons, "time %.1f" % (time.time() - t0))
free = [c for c in range(no) if c not in piv]
print("free columns:", free[:60], "...")
pickle.dump(dict(M=M, piv=piv, free=free), open("rref31.pkl", "wb"))
