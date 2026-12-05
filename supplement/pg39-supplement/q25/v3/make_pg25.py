"""Build and pickle the PG(2,25) and PG(3,25) models used by the q = 25 scripts (P2_25.pkl, P3_25.pkl)."""
import pickle, sys
sys.path.insert(0, "/home/claude/tis")
from pg25 import PGq
P2 = PGq(2); P3 = PGq(3)
print("PG(2,25):", P2.N, "points", P2.nL, "lines;  PG(3,25):", P3.N, "points", P3.nL, "lines")
pickle.dump(P2, open("/home/claude/tis/P2_25.pkl", "wb"))
pickle.dump(P3, open("/home/claude/tis/P3_25.pkl", "wb"))
