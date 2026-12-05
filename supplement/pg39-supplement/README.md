# Supplement: symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square

Material for the paper "Symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square:
general restrictions, the case q = 25, and a check for q = 9" (J. Bald, draft v4, 4 December 2026; source
`paper.tex`). Changes from v3 are listed in `CHANGES.md`. Numbering below is that of draft v4.

- Theorem A (Section 3): sizes, plane sections; elements of order p, spread-type elements, elements of odd
  prime order dividing q^2+1 (general odd square q).
- Theorem B (Section 4): Singer-type elements on an invariant plane, homologies, Baer involutions.
- Proposition 5.1: no set of type (8,13) in PG(3,25) admits a collineation of order 7; Remark 5.2: order 43
  for q = 49.
- Theorem C (Section 6): the sets of type (2,5) in PG(2,9) (3 classes of size 26, 7 of size 35).
- Theorem D (Sections 7-8): a set of type (2,5) in PG(3,9) has trivial stabiliser in PGammaL(4,9), proved by
  two computations that share no code.

## Contents
| folder | what |
|---|---|
| `computation_A/` | Computation A (Section 8.1): code, raw results, logs, DRAT log; see its README |
| `code/`, `data/`, `logs/` | Computation B (Section 8.2) and the planar classification (Section 6); claims in `CLAIMS_computationB.md` |
| `q25/` | q = 25 (Section 5) and other q (Remark 5.2) |
| `lean/` | Lean 4.25 formalisation of the arithmetic core (Section 9); see lean/README.md |
| `scripts/` | `setup.sh` + `quick_check.sh` (Computation B), `setup_A.sh` (Computation A), `setup_q25.sh` (q = 25) |

All scripts were developed with absolute paths (`/home/claude/tis` for Computation B and q = 25,
`/home/claude/pg39` for Computation A). The setup scripts copy the code into a work directory and rewrite
these paths; run the code only from such a work directory.

## Computation B and the planar classification
Requirements: Python 3.13, numpy, OR-Tools 9.15 (CP-SAT), python-sat 1.9 (CaDiCaL 1.5.3), pynauty 2.8.8.

    sh scripts/setup.sh          # creates work/, rewrites the development path, runs the geometry self-test
    sh scripts/quick_check.sh    # re-runs the fast checks (a few minutes)
    cd work && python3 orbitcheck.py   # 19 and 6 centraliser orbits (Proposition 6.3)

| paper | file(s) | log |
|---|---|---|
| Lemma 2.7 (3-ranks) | rank39.py, mod3.py | |
| Theorem C, Table 2 | satplane.py, planar2.py (26), planar4.py + planar5.py (35), verify_planar.py | planar2.log, planar4.log, planar5_*.log |
| Remark 6.2 (validation) | masscheck.py | masscheck26.log |
| Proposition 6.3 (invariant sections) | orbitcheck.py | orbitcheck.log |
| Proposition 7.1, Table 3 (classes) | classes.py, test_pg9.py | |
| Corollary 7.6 (order 7) | odd_cases.py 7 | odd7.log |
| 41, 13 | symsearch.py, odd_cases.py 13, sat3d.py, crosscheck.py | sym25_120.log, odd13.log, crosscheck*.log |
| 5c (Lemma 7.7) | five_a.py | five_a.log |
| 5b | five_b.py | five_b26.log, five_b35.log |
| 2a (homology, Lemma 7.8) | homology.py | homology26.log, homology35.log, htest.log, crosscheck*.log |
| 2b (biaxial, Lemma 7.9) | biaxial.py | biaxial.log, crosscheck3/5/6.log |
| 2d (Baer, Lemma 7.10, Proposition 7.11) | baer_pre.py, baer_classify.py, baer_csp.py, baer_validate.py | baer_classify.log, baer_csp.log |
| positive controls | symsearch.py (1,4,10), planted.py | hermitian_control.log |
| Proposition 10.1 (normal form for a search without symmetry; experiment not finished) | stageB.py, stageB_cubes.py, stageB_run.py | stageB_run2.log |

Data files: `data/planar_25_sets.txt` (Theorem C), `data/baer_fixed_parts.txt` (Proposition 7.11).

## q = 25 and other q (Section 5)
    sh scripts/setup_q25.sh /path/to/work25                 # about 1 minute
    cd /path/to/work25/order7_proof && sh run_o7.sh          # Proposition 5.1, about 15 minutes

| paper | file(s) | log | outcome |
|---|---|---|---|
| Section 5, models | q25/pg25.py, q25/v3/make_pg25.py | | PG(2,25), PG(3,25) |
| Section 5, order 313 (Singer type; 52 point orbits, 1302 line orbits giving 990 distinct conditions) | q25/sym25.py | logs/sym25_313.log | infeasible for both sizes (CP-SAT, 4 s); control (values {0,1,2}, 626 points) feasible |
| Remark 3.3 for q = 25 (invariant 248-sets of the Singer subgroup of order 31 in PG(2,25): all 203490 unions of 8 Baer subplanes) | q25/planar25.py | logs/planar25_singer.log | |
| order 31, direct 3D orbit model (526 point orbits) | q25/cyc25.py | logs/cyc25_31.log | UNKNOWN after 900 s (superseded by the order31 reduction) |
| **Proposition 5.1 (order 7)** | `q25/v3/order7_proof/`: setup7.py (Singer model, multipliers), rank5.py, prep31.py + enum31.c (enumeration over Z_31 using the F_5 parametrisation), enum31_np.py (independent re-enumeration), classes31.py, lift93.py (CP-SAT), lift93_sat.py (CaDiCaL), ctrl_*.py (positive control); `run_o7.sh` | order7_proof/logs/*.log | 199299 projected vectors, 2163 classes, no lift (both solvers); the control finds a unital |
| order 7, earlier direct attempts | q25/v3/orders7_13/psym.py, o7sat.py, o7ls.py, proj31.py | q25/v3/logs/o7*.log | undecided (not used in the proof) |
| order 31: 3240 section classes under the order-63 group used in the computation (1656 under the full order-126 normaliser) | q25/v3/order31/setup31.py, planes25.py, solve31*.py, rank31.py | q25/v3/logs/test31*.log | undecided |
| order 13 (Q+1+1): invariant plane sections, 3D model | q25/v3/orders7_13/psym2.py, o13_3d.py, o13_split.py; data q25/v3/data/*.pkl | q25/v3/logs/o13*.log | 1464 sections of size 248, 636 of size 273; 3D cases undecided |

### Other orders (Remark 5.2, `q25/v3/other_q/`)
- `singer.py p e out.pkl`: Singer difference set of PG(2,p^e) (checked to be a planar difference set);
  D25/D49/D81/D121.pkl are the sets used.
- `gen_proj.py Dfile p h M size m n`: the two-level search for general q (projection to Z_M, mod-p
  parametrisation, class reduction, CP-SAT lifts). Logs: gen_q25_o7.log (reproduces 199299 / 2163 / no lift
  for q = 25), gen_q49_o43.log (q = 49, order 43: 95 vectors, 3 classes, no lift), gen_q49_ctrl_unital.log
  (control: the unital of PG(2,49) is found).
- `recheck49.py`: independent check for q = 49 (re-enumeration with reversed pivot order: 95 vectors;
  CaDiCaL lifts of all 95 projected solutions: all UNSAT), log recheck49.log. `check49.py` (CP-SAT
  enumeration without the mod-p reduction) finished only the control and was stopped after 20 minutes on the
  main case. `direct.py`: direct 57-variable model (CP-SAT UNKNOWN in 120 s).
- `proj_mod9.py`, `lift81.py`: q = 81, order 73 (mod-9 elimination; 12090 vectors, 314 classes; lifts not
  decided).

## Related work
L. Marshall's announced non-existence proof for q = 9: https://github.com/LeeMarshall1113/pg39-type25
(doi:10.5281/zenodo.24451165), not yet refereed.

## Integrity
`SHA256SUMS` lists every file of this supplement: `sha256sum -c SHA256SUMS`.
