"""Singer model of PG(2,25) for the order-7 case: exponents of the points of one line (a Singer difference
set D in Z_651), its reductions mod 93 and mod 31, and the multiplier groups."""
import sys, pickle, numpy as np
sys.path.insert(0, "/home/claude/tis")
import pg25
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
c, C = pg25.primitive_companion(3, seed=1)
S = P2.perm_from_matrix(C)
e0 = P2.pid((1, 0, 0)); expo = np.full(P2.N, -1); p = e0
for j in range(651):
    expo[p] = j; p = S[p]
assert (expo >= 0).all()
D = sorted(int(expo[x]) for x in P2.lines[0])
diffs = sorted(((a - b) % 651) for a in D for b in D if a != b); assert diffs == list(range(1, 651))
# every line is a translate of D
lineset = {tuple(sorted(int(expo[x]) for x in L)) for L in P2.lines}
assert all(tuple(sorted((d + t) % 651 for d in D)) in lineset for t in range(651))
def mult_group(n):
    Dn = sorted(d % n for d in D); res = []
    for m in range(1, n):
        if np.gcd(m, n) != 1: continue
        mD = sorted((m * d) % n for d in D)
        if any(sorted((d + s) % n for d in Dn) == mD for s in range(n)): res.append(m)
    return Dn, res
D93, M93 = mult_group(93); D31, M31 = mult_group(31)
print("multipliers mod 93:", M93, " mod 31:", M31)
print("D mod 93 multiplicities:", np.bincount(D93, minlength=93).tolist())
pickle.dump(dict(D=D, D93=D93, D31=D31, M93=M93, M31=M31, expo=expo.tolist()), open("setup7.pkl", "wb"))
