import pickle
d = pickle.load(open("setup7.pkl", "rb")); M31 = d["M31"]
sols = [tuple(int(c) for c in l.strip()) for l in open("ctrl/sols.txt")]
def img(v, mm, t):
    w = [0] * 31
    for k in range(31): w[(mm * k + t) % 31] = v[k]
    return tuple(w)
reps = sorted({min(img(v, mm, t) for mm in M31 for t in range(31)) for v in sols})
print("control: Z_31 solutions", len(sols), "classes", len(reps))
pickle.dump(dict(reps=reps), open("ctrl/reps.pkl", "wb"))
