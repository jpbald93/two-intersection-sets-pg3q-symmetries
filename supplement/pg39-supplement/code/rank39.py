# 3-ranks of point-line incidence of PG(2,9) and PG(3,9); GF(9) = F3[i]/(i^2+1)
import itertools, numpy as np, time
E = [(a, b) for a in range(3) for b in range(3)]           # a + b i
idx = {e: k for k, e in enumerate(E)}
def mul(x, y): a, b = x; c, d = y; return ((a*c - b*d) % 3, (a*d + b*c) % 3)
def add(x, y): return ((x[0]+y[0]) % 3, (x[1]+y[1]) % 3)
M = [[idx[mul(E[i], E[j])] for j in range(9)] for i in range(9)]
A = [[idx[add(E[i], E[j])] for j in range(9)] for i in range(9)]
INV = [None] + [next(j for j in range(9) if M[i][j] == idx[(1, 0)]) for i in range(1, 9)]
def norm(v):
    i = next(k for k in range(len(v)) if v[k]); iv = INV[v[i]]; return tuple(M[iv][c] for c in v)
def space(n):
    pts = sorted({norm(v) for v in itertools.product(range(9), repeat=n) if any(v)})
    pid = {p: k for k, p in enumerate(pts)}
    lines = set()
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            u, w = pts[a], pts[b]
            L = frozenset(pid[norm(tuple(A[M[s][u[c]]][M[t][w[c]]] for c in range(n)))]
                          for s in range(9) for t in range(9) if s or t)
            lines.add(L)
            if len(lines) > 0 and False: pass
    return pts, [sorted(L) for L in lines]
def rank3(rows):
    R = np.array(rows, dtype=np.int64) % 3; r = 0; m, n = R.shape
    for c in range(n):
        p = next((i for i in range(r, m) if R[i, c]), None)
        if p is None: continue
        R[[r, p]] = R[[p, r]]; R[r] = (R[r] * R[r, c]) % 3          # inverse of 1 is 1, of 2 is 2
        nz = np.nonzero(R[:, c])[0]
        for i in nz:
            if i != r: R[i] = (R[i] - R[i, c] * R[r]) % 3
        r += 1
        if r == m: break
    return r
for n in (3, 4):
    t0 = time.time(); pts, lines = space(n)
    Inc = np.zeros((len(pts), len(lines)), dtype=np.int64)
    for j, L in enumerate(lines): Inc[L, j] = 1
    r = rank3(Inc)
    print(f"PG({n-1},9): {len(pts)} points, {len(lines)} lines, 3-rank {r}, left kernel dim {len(pts)-r} ({time.time()-t0:.0f}s)", flush=True)
