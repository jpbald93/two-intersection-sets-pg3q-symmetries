"""Local search for J in Z_93, |J| = 39, with sum_{d in D} [ (d+t) mod 93 in J ] in {8,13} for all t."""
import pickle, sys, numpy as np, random, time
sys.path.insert(0, "/home/claude/tis")
import pg25
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
c, C = pg25.primitive_companion(3, seed=1)
S = P2.perm_from_matrix(C)
e0 = P2.pid((1, 0, 0)); expo = np.full(P2.N, -1); p = e0
for j in range(651):
    expo[p] = j; p = S[p]
D = sorted(int(expo[x]) for x in P2.lines[0])
A = np.zeros((93, 93), dtype=np.int64)        # A[t, i] = multiplicity of i in D + t (mod 93)
for t in range(93):
    for d in D: A[t, (d + t) % 93] += 1
def cost(cnt):
    return np.minimum(np.abs(cnt - 8), np.abs(cnt - 13)).sum()
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
best = 10**9; t0 = time.time(); found = None
while time.time() - t0 < float(sys.argv[2]) if len(sys.argv) > 2 else 300:
    J = set(rng.sample(range(93), 39)); x = np.zeros(93, np.int64); x[list(J)] = 1
    cnt = A @ x; cur = cost(cnt); T = 2.0
    for it in range(200000):
        i = rng.choice(list(J)); o = rng.randrange(93)
        if o in J: continue
        newcnt = cnt - A[:, i] + A[:, o]; nc = cost(newcnt)
        if nc <= cur or rng.random() < np.exp((cur - nc) / T):
            J.remove(i); J.add(o); cnt = newcnt; cur = nc
        T = max(0.05, T * 0.99997)
        if cur < best: best = cur
        if cur == 0:
            found = sorted(J); break
    if found: break
print("best cost", best, "found", found, "time", round(time.time() - t0, 1))
