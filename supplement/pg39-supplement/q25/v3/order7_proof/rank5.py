import pickle, numpy as np
d = pickle.load(open("setup7.pkl", "rb"))
def rank_mod_p(A, p):
    A = A.copy() % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i, c] % p), None)
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p); A[r] = (A[r] * inv) % p
        for i in range(rows):
            if i != r and A[i, c]: A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
    return r
for n, key in ((31, "D31"), (93, "D93"), (651, "D")):
    Dn = [x % n for x in d[key]]
    A = np.zeros((n, n), dtype=np.int64)
    for u in range(n):
        for dd in Dn: A[u, (dd + u) % n] += 1
    print(n, "rank mod 5:", rank_mod_p(A, 5), " (kernel", n - rank_mod_p(A, 5), ")")
