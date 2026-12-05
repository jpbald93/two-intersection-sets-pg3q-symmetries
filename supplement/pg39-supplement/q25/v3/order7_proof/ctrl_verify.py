import json, pickle
d = pickle.load(open("setup7.pkl", "rb")); D = d["D"]
r = [json.loads(l) for l in open("logs/ctrl_lift93.log")]
from collections import Counter
print(Counter(x["status"] for x in r))
for x in r:
    if "S" in x:
        S = set(x["S"]); K = {a for a in range(651) if a % 93 in S}
        counts = sorted({sum((dd + t) % 651 in K for dd in D) for t in range(651)})
        print("class", x["idx"], "size", len(K), "line intersection numbers", counts)
