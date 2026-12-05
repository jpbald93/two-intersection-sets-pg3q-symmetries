# Computation A (Section 8.1 of the paper, draft v4)

Code, raw results and logs of the first search, originally reported in the note "Two-intersection sets with
respect to lines in PG(3,9): a symmetric search" (1 December 2026; its LaTeX source is `note_2026-12-01.tex`,
its original file list `README_note.md`). Computation B (`../code/`) shares no code with it.

Requirements: Python 3, numpy, python-sat (CaDiCaL 1.5.3, Glucose 4), OR-Tools 9.15 (CP-SAT);
drat-trim (github.com/marijnheule/drat-trim) for the certified runs.

Setup: `sh ../scripts/setup_A.sh [workdir]` copies everything into a work directory, rewrites the development
path `/home/claude/pg39` and builds the PG(3,9) cache `pg39.pkl` (a few seconds). Quick checks:

    python3 verify_p41.py            # order 41: all C(20,7) = 77520 unions, none valid (under 1 s)
    python3 sat_verify.py p7 120     # (E1) CaDiCaL, order 7 (UNSAT in well under a second)
    python3 search.py p7 600 260     # (E2) CP-SAT, order 7, |K| = 260

## Encodings (paper, Section 8.1)
| encoding | file | solver |
|---|---|---|
| (E1) minimal CNF of the line conditions | `sat_verify.py`, `sat_inv.py` (with WLOG unit clauses), `sat_batch.py` | CaDiCaL 1.5.3 |
| (E2) CP-SAT model with plane conditions and the identities of Table 1 | `search.py` | CP-SAT |
| (E3) auxiliary-free CNF | `alt_verify.py`, `alt_batch.py`, `units.py` | Glucose 4 |

## Map from Table 4 (column "Computation A") to files
| class | runs | raw results |
|---|---|---|
| 41, 13, 7 | `search.py`, `sat_verify.py`, `alt_verify.py`; `verify_p41.py` (all 77520 unions) | `results.jsonl`, `sat_results.jsonl`, `alt_results.jsonl` |
| 5a, 5b, 5c | `sat_verify.py`, `sat_inv.py` (5b with WLOG), `alt_verify.py` | `sat_results.jsonl`, `alt_results.jsonl`, `inv_p5b_wlog.log` |
| 3 (sanity runs) | `sat_verify.py` | `sat_results.jsonl` |
| 2a (homology) | `homology_planar_classes.py` (19 classes), `homology_second_plane*.py`, `p2a_split.py`, `sat_inv.py`, `sat_batch.py` | `inv.log`, `inv2.log`, `hcases.txt`, `homology_*_reps*.json` |
| 2b (biaxial) | `sat_inv.py` (cases p2b_22, p2b_25, p2b_55) | `inv.log`, `inv2.log` |
| 2d (Baer) | `baer_planar_classes.py` (6 classes), `baer_b0_second_plane.py`, `sat_inv.py` | `inv2.log`, `certs.log`, `bcases.txt`, `baer_*_reps.json` |
| positive controls | `control.py`, `planar.py`, `sat_planar_control.py`, `alt_planar_control.py` | `alt.log` |
| Proposition 6.3 (24012 and 7452 invariant sections; 19 and 6 orbits) | `planar_inv.py`, `homology_planar_classes.py`, `baer_planar_classes.py` | `inv.log` |

`fill.py` regenerates the result tables of the original note from the raw results; `runq.sh` is the job
runner; `generators.json` records the generator matrices of the cyclic groups; `hcases.txt`, `vcases.txt`
and `bcases.txt` list the homology and Baer subcases; `TIMER.txt` the wall-clock
budget of the original session.

## DRAT certificates
The runs marked with a dagger in Table 4 were checked with drat-trim at run time. The proofs (48 to 133 MB
each) were checked and then deleted; `certs.log` records, for each certified case, CaDiCaL's result, the
drat-trim verdict (`VERIFIED`), the checking time and the proof size. `sat_inv.py` writes the CNF and DRAT
files to `certs/` and runs drat-trim again when re-run. Computation B's runs and the 2163 lifts of
Proposition 5.1 have no certificates (see the Discussion of the paper).
