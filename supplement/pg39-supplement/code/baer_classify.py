"""Classify the possible fixed parts T = S cap B for a Baer involution (B = PG(3,3)) up to PGL(4,3),
by generating all subsets of PG(3,3) with no full line and at most 9 points on any plane, level by
level, with isomorph rejection by nauty certificates; then test the conditions of the Baer lemma:
  every plane section admissible (26-plane: even size and N_odd = |T_pl|; 35-plane: odd and +3),
  N_odd(T) = 4|T| (|S| = 260) or 4|T| + 9 (|S| = 287)."""
import sys, time, pickle, itertools
import pynauty
exec(open("/home/claude/tis/baer_pre.py").read().split("P2 = pg(2)")[0])
P = pg(3); L = lines_of(P)
def dot(u, v): return sum(a * b for a, b in zip(u, v)) % 3
PL = [[i for i, p in enumerate(P) if dot(u, p) == 0] for u in P]
Lset = [set(l) for l in L]; PLset = [set(p) for p in PL]
lines_on = [[j for j, l in enumerate(L) if i in l] for i in range(40)]
planes_on = [[k for k, pl in enumerate(PL) if i in pl] for i in range(40)]
lines_in_plane = [[j for j, l in enumerate(L) if Lset[j] <= PLset[k]] for k in range(40)]
adj = {i: [40 + j for j in lines_on[i]] for i in range(40)}


def cert(T):
    Ts = set(T)
    g = pynauty.Graph(170, adjacency_dict=adj,
                      vertex_coloring=[set(i for i in range(40) if i in Ts), set(i for i in range(40) if i not in Ts), set(range(40, 170))])
    return pynauty.certificate(g)


def check(T):
    Ts = set(T)
    t = [len(Ts & Lset[j]) for j in range(130)]
    if max(t) == 4: return None
    odd = [x % 2 for x in t]
    types = []
    for k in range(40):
        tp = len(Ts & PLset[k]); no = sum(odd[j] for j in lines_in_plane[k])
        if tp % 2 == 0 and no == tp: types.append(26)
        elif tp % 2 == 1 and no == tp + 3: types.append(35)
        else: return None
    N = sum(odd)
    if N == 4 * len(T): return 260, types
    if N == 4 * len(T) + 9: return 287, types
    return None


def main():
    level = {cert([]): ()}
    found = []
    t0 = time.time()
    for k in range(0, 28):
        for T in level.values():
            r = check(T)
            if r: found.append((r[0], T, r[1]))
        print(f"level {k}: {len(level)} classes; admissible so far {len(found)} ({time.time()-t0:.0f}s)", flush=True)
        if k == 27: break
        nxt = {}
        for T in level.values():
            Ts = set(T)
            for p in range(40):
                if p in Ts: continue
                # no full line, at most 9 per plane
                if any(len(Ts & Lset[j]) == 3 for j in lines_on[p]): continue
                if any(len(Ts & PLset[kk]) == 9 for kk in planes_on[p]): continue
                U = tuple(sorted(Ts | {p}))
                c = cert(U)
                if c not in nxt: nxt[c] = U
        level = nxt
        if not level: break
    for sz, T, types in found:
        print(f"|S|={sz} |T|={len(T)} T={T} planes: {types.count(26)} even(26), {types.count(35)} odd(35)")
    pickle.dump(found, open("/home/claude/tis/baer_T_classes.pkl", "wb"))


if __name__ == "__main__":
    main()
