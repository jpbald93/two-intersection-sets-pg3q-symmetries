"""Singer difference set of PG(2,49): D = {i in Z_2451 : Tr_{F_{49^3}/F_49}(w^i) = 0}, w primitive in
F_{7^6} = F_7[x]/(f).  Check that D is a planar difference set."""
import itertools, pickle
p = 7
def polymulmod(a, b, f):
    n = len(f) - 1; r = [0] * (2 * n - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b): r[i + j] = (r[i + j] + ai * bj) % p
    for k in range(len(r) - 1, n - 1, -1):          # f monic
        c = r[k]
        if c:
            for j in range(n + 1): r[k - n + j] = (r[k - n + j] - c * f[j]) % p
    return r[:n]
def powmod(a, e, f):
    res = [1] + [0] * (len(f) - 2); b = a[:]
    while e:
        if e & 1: res = polymulmod(res, b, f)
        b = polymulmod(b, b, f); e >>= 1
    return res
N6 = p ** 6 - 1
fac = [2, 3, 19, 43]   # 7^6 - 1 = 117648 = 2^4 * 3^2 * 19 * 43
assert N6 == 2**4 * 3**2 * 19 * 43
x = [0, 1, 0, 0, 0, 0]
for coeffs in itertools.product(range(p), repeat=6):
    f = list(coeffs) + [1]
    if f[0] == 0: continue
    # primitive: x^(N6/r) != 1 for each prime r, and x^N6 == 1
    one = [1, 0, 0, 0, 0, 0]
    if powmod(x, N6, f) != one: continue
    if all(powmod(x, N6 // r, f) != one for r in fac): break
print("primitive polynomial", f)
q = 49; n = q * q + q + 1
def trace(y):   # y + y^49 + y^(49^2)
    a = y; b = powmod(y, 49, f); c = powmod(y, 49 * 49, f)
    return [(a[i] + b[i] + c[i]) % p for i in range(6)]
D = []; y = [1, 0, 0, 0, 0, 0]
for i in range(n):
    if trace(y) == [0] * 6: D.append(i)
    y = polymulmod(y, x, f)
print("|D| =", len(D))
diffs = sorted((a - b) % n for a in D for b in D if a != b)
assert diffs == list(range(1, n)), "not a difference set"
print("planar difference set OK")
pickle.dump(D, open("D49.pkl", "wb"))
