"""Write the F_5 parametrisation of {n : A n = 4 (mod 5)} for the Z_31 projected problem, for enum31.c."""
import pickle, sys, numpy as np
# usage: prep31.py RES TOTAL LMIN LMAX  (line sums allowed: LMIN, LMIN+5, ..., LMAX)
RES, TOTAL, LMIN, LMAX = (int(a) for a in sys.argv[1:5]) if len(sys.argv) > 4 else (4, 39, 24, 39)
d = pickle.load(open("setup7.pkl", "rb")); D31 = d["D31"]
p = 5; n = 31
A = np.zeros((n, n), dtype=np.int64)
for u in range(n):
    for dd in D31: A[u, (dd + u) % n] += 1
Aug = np.concatenate([A % p, np.full((n, 1), RES)], axis=1)
r = 0; pivots = []
for c in range(n):
    piv = next((i for i in range(r, n) if Aug[i, c] % p), None)
    if piv is None: continue
    Aug[[r, piv]] = Aug[[piv, r]]
    Aug[r] = (Aug[r] * pow(int(Aug[r, c]), p - 2, p)) % p
    for i in range(n):
        if i != r and Aug[i, c]: Aug[i] = (Aug[i] - Aug[i, c] * Aug[r]) % p
    pivots.append(c); r += 1
assert all(Aug[i, n] == 0 for i in range(r, n)), "inconsistent"
free = [c for c in range(n) if c not in pivots]
print("rank", r, "pivots", len(pivots), "free", len(free))
# n_pivot[i] = Aug[i, n] - sum_f Aug[i, f] n_f  (mod 5)
with open("param31.h", "w") as f:
    f.write(f"#define NP {len(pivots)}\n#define NF {len(free)}\n#define TOTAL {TOTAL}\n#define LMIN {LMIN}\n#define LMAX {LMAX}\n")
    f.write("static const int PIV[NP] = {" + ",".join(map(str, pivots)) + "};\n")
    f.write("static const int FREE[NF] = {" + ",".join(map(str, free)) + "};\n")
    f.write("static const int CONST[NP] = {" + ",".join(str(int(Aug[i, n])) for i in range(r)) + "};\n")
    f.write("static const int COEF[NF][NP] = {" + ",".join("{" + ",".join(str(int((-Aug[i, fcol]) % p)) for i in range(r)) + "}" for fcol in free) + "};\n")
    f.write("static const int AM[31][31] = {" + ",".join("{" + ",".join(str(int(A[u, k])) for k in range(n)) + "}" for u in range(n)) + "};\n")
