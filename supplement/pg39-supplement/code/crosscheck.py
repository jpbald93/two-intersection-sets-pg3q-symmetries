"""Independent cross-checks of Stage A cases with the SAT (CaDiCaL) orbit encoding (sat3d.py),
which shares no constraint code with the CP-SAT models.  usage: python3 crosscheck.py CASE"""
import sys, time, pickle, itertools
sys.path.insert(0, "/home/claude/tis")
from sat3d import solve, P3
from classes import reps
from pg9 import normalise, NEG

R = reps(); m1 = NEG[1]
case = sys.argv[1]
t0 = time.time()


def report(label, out):
    st, tb, tt, S, no, nv, nc = out
    print(f"[SAT cross-check] {label}: {st} (build {tb:.0f}s, total {tt:.0f}s, {no} orbits, {nv} vars, {nc} clauses)", flush=True)


if case in ("41", "13"):
    name = "41 (Singer)" if case == "41" else "13 (cubic+1)"
    A, fr = R[name]
    report(name, solve([P3.perm_from_matrix(A)]))

if case == "5a":
    A, fr = R["5 (Q+1+1)"]; g = P3.perm_from_matrix(A)
    from biaxial import subset_reps, line_pts
    ell = [k for k, p in enumerate(P3.pts) if p[0] == 0 and p[1] == 0]
    mm = [k for k, p in enumerate(P3.pts) if p[2] == 0 and p[3] == 0]
    o1 = set(); x = P3.pid[(1, 0, 0, 0)]
    for _ in range(5): o1.add(x); x = g[x]
    for a in (2, 5):
        for T in subset_reps(a):
            Ts = {P3.pid[normalise((0, 0) + line_pts[i])] for i in T}
            fixed = [(p, int(p in Ts)) for p in ell] + [(p, int(p in o1)) for p in mm]
            report(f"5 (Q+1+1) T={T}", solve([g], fixed))

if case == "homology26":
    g = P3.perm_from_matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, m1]])
    P2 = pickle.load(open("/home/claude/tis/P2.pkl", "rb"))
    planar = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))
    C = P3.pid[(0, 0, 0, 1)]
    axis = [k for k, p in enumerate(P3.pts) if p[3] == 0]
    for i, S2 in enumerate(planar[26]):
        A = {P3.pid[normalise(tuple(P2.pts[k]) + (0,))] for k in S2}
        for cin in (1, 0):
            fixed = [(C, cin)] + [(p, int(p in A)) for p in axis]
            report(f"homology A=26#{i} C {'in' if cin else 'out'}", solve([g], fixed))

if case == "baer":
    exec(open("/home/claude/tis/baer_pre.py").read().split("P2 = pg(2)")[0])
    Pb = pg(3)
    sigma = P3.perm_from_matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], frob=True)
    B = [P3.pid[p] for p in Pb]
    found = pickle.load(open("/home/claude/tis/baer_T_classes.pkl", "rb"))
    for size, T, types in found:
        Ts = set(T)
        fixed = [(B[i], int(i in Ts)) for i in range(40)]
        report(f"Baer |S|={size} |T|={len(T)}", solve([sigma], fixed, sizes=(size,)))

if case == "biaxial":
    res = pickle.load(open("/home/claude/tis/res_biaxial.pkl", "rb"))
    P2 = pickle.load(open("/home/claude/tis/P2.pkl", "rb"))
    from biaxial import line_pts
    g = P3.perm_from_matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, m1, 0], [0, 0, 0, m1]])
    sel = [int(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else range(len(res))
    for idx in sel:
        (a, b, A1, A2, status, S2, st) = res[idx]
        fixed = []
        for i in range(10):
            fixed.append((P3.pid[normalise((line_pts[i][0], line_pts[i][1], 0, 0))], int(i in A1)))
            fixed.append((P3.pid[normalise((0, 0, line_pts[i][0], line_pts[i][1]))], int(i in A2)))
        S2s = set(S2)
        for k, x in enumerate(P2.pts):
            fixed.append((P3.pid[normalise(tuple(x) + (0,))], int(k in S2s)))
        report(f"biaxial #{idx} ({a},{b}) A1={A1} A2={A2} |sec|={len(S2)} (CP-SAT said {st})", solve([g], fixed, sizes=(260,) if a == b else (287,)))
print(f"case {case} finished in {time.time()-t0:.0f}s", flush=True)

if case == "homology35":
    import cases
    g = P3.perm_from_matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, m1]])
    P2 = pickle.load(open("/home/claude/tis/P2.pkl", "rb"))
    planar = pickle.load(open("/home/claude/tis/planar_classes.pkl", "rb"))
    C = P3.pid[(0, 0, 0, 1)]
    axis = [k for k, p in enumerate(P3.pts) if p[3] == 0]
    for i, S2 in enumerate(planar[35]):
        A = {P3.pid[normalise(tuple(P2.pts[k]) + (0,))] for k in S2}
        for cin in (1, 0):
            fixed = [(C, cin)] + [(p, int(p in A)) for p in axis]
            if cin:
                st, dt, S, no = cases.solve([g], fixed, tl=900)
                print(f"[CP-SAT generic cross-check] homology A=35#{i} C in: {st} ({dt:.1f}s)", flush=True)
            report(f"homology A=35#{i} C {'in' if cin else 'out'}", solve([g], fixed))
    print(f"case {case} finished in {time.time()-t0:.0f}s", flush=True)
