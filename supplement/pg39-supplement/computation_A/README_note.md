# Two-intersection sets w.r.t. lines in PG(3,9) — code for the 2-hour experiment

Requirements: Python 3, numpy, `python-sat` (CaDiCaL, Glucose), `ortools` (CP-SAT).

| file | purpose |
|---|---|
| `geom.py` | GF(9) = GF(3)[i]/(i^2+1) (element a+bi encoded as a+3b), PG(2,9)/PG(3,9): points, lines, planes, matrix action |
| `params.py` | finite enumeration of feasible (m,n,|K|) via the standard equations (Prop. 2.3) |
| `search.py` | cyclic-group generators for each conjugacy class, orbit reduction, CP-SAT model (E2) |
| `sat_verify.py` | minimal CNF encoding of line conditions only + CaDiCaL (E1); `--control` mode |
| `sat_inv.py` | E1 with WLOG unit clauses for the involution classes and class 5b |
| `alt_verify.py` | auxiliary-free CNF encoding + Glucose4 (E3) |
| `verify_p41.py` | solver-free check of all C(20,7) candidate sets for the Singer subgroup of order 41 |
| `planar.py`, `sat_planar_control.py`, `alt_planar_control.py`, `control.py` | positive controls |
| `planar_inv.py` | enumeration of planar (2,5)-sets invariant under a homology / Baer involution |
| `units.py` | WLOG unit clauses shared by `alt_verify.py` |
| `fill.py` | fills the result tables of the paper from the logs |
| `baer_planar_classes.py`, `homology_planar_classes.py` | classification of involution-invariant planar (2,5)-sets (6 and 19 classes) |
| `baer_b0_second_plane.py`, `homology_second_plane.py`, `homology_second_plane_v2.py`, `homology_second_plane_v3.py` | second-plane splits (Baer: 8 subcases; homology: 27 with centre in K, 35 orbits with centre not in K — v3 maps each orbit to equivalent v2 subcases `p2a_V*`) |
| `p2a_split.py`, `runq.sh`, `alt_batch.py` | earlier homology normalisation; job runner; batched Glucose cross-check |
| `inv2.log`, `certs/` | session-2 results; CNFs of the DRAT-certified cases (drat-trim from github.com/marijnheule/drat-trim) |
| `results.jsonl`, `sat_results.jsonl`, `alt_results.jsonl`, `inv.log`, `alt.log` | raw results (`results.jsonl` includes the generator matrices; the CNF scripts regenerate the same matrices from the fixed RNG seed or read them from there) |

Run e.g. `python3 search.py p7 600 287`, `python3 sat_verify.py p5a 600`, `python3 sat_inv.py p2b_25 600`.
Note: `pg39.pkl` is a cache created on first run by `geom.PG(3)` (see `search.py`).
