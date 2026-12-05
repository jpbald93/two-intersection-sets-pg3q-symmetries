"""Necessary condition for a 273-set of type (8,13) in PG(2,25) invariant under the Singer subgroup of order 7:
project onto the 31 orbits of the subgroup of order 21.  n_k in {0,1,2,3} (number of order-7 orbits
chosen inside order-21 orbit k), sum n_k = 39, and for every line t: sum_{d in D} n_{(d+t) mod 31} in {24,29,34,39}."""
import sys, pickle, numpy as np
sys.path.insert(0, "/home/claude/tis")
import pg25
from ortools.sat.python import cp_model
P2 = pickle.load(open("/home/claude/tis/P2_25.pkl", "rb"))
c, C = pg25.primitive_companion(3, seed=1)
S = P2.perm_from_matrix(C)
# Singer exponent of each point: point_j = S^j(e0)
e0 = P2.pid((1, 0, 0)); expo = np.full(P2.N, -1); p = e0
for j in range(651):
    expo[p] = j; p = S[p]
assert (expo >= 0).all()
D = sorted(int(expo[x]) for x in P2.lines[0])
# check difference set
diffs = sorted(((a - b) % 651) for a in D for b in D if a != b); assert diffs == sorted(list(range(1, 651)))
D31 = [d % 31 for d in D]
print("D mod 31 multiplicities:", np.bincount(D31, minlength=31).tolist())
m = cp_model.CpModel(); n = [m.NewIntVar(0, 3, f"n{k}") for k in range(31)]
m.Add(sum(n) == 39)
dom = cp_model.Domain.FromValues([24, 29, 34, 39])
for t in range(31):
    m.AddLinearExpressionInDomain(sum(n[(d + t) % 31] for d in D31), dom)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 600; sv.parameters.num_workers = 1
sv.parameters.enumerate_all_solutions = True
sols = []
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(s): super().__init__()
    def on_solution_callback(s): sols.append([s.Value(v) for v in n])
st = sv.Solve(m, CB())
print("status", sv.StatusName(st), "solutions", len(sols))
for s_ in sols[:10]: print(s_)
pickle.dump(dict(D=D, sols=sols), open("proj31.pkl", "wb"))
