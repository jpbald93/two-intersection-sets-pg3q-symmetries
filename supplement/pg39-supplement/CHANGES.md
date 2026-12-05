# Changes: two-intersection sets paper, draft v3 → v4 (4 December 2026)

New title: "Symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square: general
restrictions, the case q = 25, and a check for q = 9". The v3 source is kept as `paper_v3_original.tex`.

## Novelty search (arXiv, Zenodo, GitHub and web, 4 December 2026)
- Sets of type (8,13) in PG(3,25): no work found other than this paper. L. Marshall's repositories and Zenodo
  record (the announced non-existence proof for q = 9) contain nothing on q = 25.
- q = 9: Marshall's announced proof (not yet refereed) implies Theorem D. The paper already said so; v4 now
  presents Theorem D as an independent check of the part of that result that concerns symmetric sets.
- The planar classification (Theorem C) agrees with Marshall's report and, through it, with Penttila and Royle
  (1995). It was obtained independently of both; this is now said explicitly.
- General odd square q: no prior restrictions on the collineations of such sets were found. The general
  existence background (Tallini Scafati; Calderbank–Kantor; Kurz–Landjev–Pavese–Rousseva; Ihringer) is cited.

## Changes to the paper (numbers refer to the referee report)
1. Reframing (major 1): new title and abstract (212 words, was 409). The general-q results now come first:
   Theorem A (was C), Theorem B (was D), the q = 25 section, then q = 9 as "a check". Order of sections:
   parameters, general q (Sections 3–4), q = 25 (Section 5), q = 9 plane sections (6), prime orders (7),
   computations (8), Lean (9), discussion (10). The introduction states Proposition 5.1 (order 7, q = 25).
2. Theorem A(1) and A(3) (major 3) are now stated for elements of PGL(4,q). New Remark 3.4: semilinear elements
   of these prime orders exist only when the prime divides [F_q : F_p] = 2e (order p first for q = 3^6), so for
   q in {9, 25, 49, 81, 121, 169} the statements hold for all collineations.
3. Order-31 case (major 5): the full normaliser induces Z_21 ⋊ ⟨5⟩ of order 126 on the Baer subplanes,
   with 1656 orbits on 8-subsets; the paper says so and that the computations used the order-63 subgroup
   (3240 classes).
4. Section 10 (major 6): the unfinished search without symmetry is reduced to Proposition 10.1 (the normal
   form) and a short paragraph; DRAT/LRAT certificates for all SAT runs of Section 8 and for the 2163 lifts of
   Proposition 5.1 are named as future work (major 4).
5. Order 313: "1302 line orbits, all of length 313, giving 990 distinct line conditions".
6. Lemma 3.2(3): the numbers of n-lines through a point are given in a 2×2 table (with the values for q = 9).
7. Remark 3.3 for q = 25 rephrased ("all such unions are sets of type (8,13)").
8. Penttila–Royle paragraph: now also says that Theorem C agrees with their tables as reported by Marshall.
9. Data and code paragraph names `computation_A/`, `code/`, `q25/` and the Lean file.
10. References: Gavrilyuk–Matkin, J. Combin. Des. 26 (2018) 563–580; Kurz–Landjev–Pavese–Rousseva,
   Des. Codes Cryptogr. 93 (2025) 359–372.
11. Fonts: T1 + Latin Modern (Type 1 only).

Already in v3 and kept: the citation of Theorem C of the PG(n,7) paper for PG(4,q) (Section 10) and of
Ihringer [Ih23] for large dimension (now in the first paragraph of the introduction).

## Supplement
1. `computation_A/` now contains Computation A (major 2): 45 files – code, raw results (`*.jsonl`), logs,
   `certs.log` (drat-trim verdicts), the original note's source – and a new README mapping Table 4 to files.
   The DRAT proofs themselves (48–133 MB each) were deleted after checking in the original session; re-running
   `sat_inv.py` regenerates and re-checks them.
2. New `scripts/setup_A.sh` and `scripts/setup_q25.sh`: copy the code into a work directory and rewrite the
   hard-coded development paths (`/home/claude/pg39`, `/home/claude/tis`). Both tested: `verify_p41.py`
   (77520 unions, none valid), `sat_verify.py p7` (UNSAT), `search.py p7` runs, `make_pg25.py` and
   `order7_proof/setup7.py` run.
3. README.md rewritten with the v4 numbering (the v3 README used v1/v2 numbers); CLAIMS_computationB.md,
   lean/README.md, scripts/quick_check.sh and two docstrings updated.
4. lean/TwoIntersection.lean: comments only (theorem and lemma numbers); recompiled with Lean 4.25.0 (17 s),
   axioms unchanged (propext, Quot.sound, Classical.choice; none for the kernel enumerations).
5. SHA256SUMS regenerated.

## Not done
- No new DRAT/LRAT certificates (major 4): this needs a re-run of all Computation B SAT runs with proof output.
- The order-31 and order-13 cases for q = 25 remain open, as in v3.
- Remark 5.2 (q = 49, order 43) was not independently re-checked by the referee.
