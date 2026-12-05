# Computation B: claims and where they are checked (numbering of draft v4)

1. Theorem C: PG(2,9) has exactly 3 sets of type (2,5) of size 26 (stabilisers 26, 16, 80) and 7 of size 35
   (stabilisers 2, 16, 16, 32, 32, 40, 64) up to PGammaL(3,9).
   logs/planar2.log (26), logs/planar4.log + logs/planar5_*.log (35: every (T, D) case ends "complete");
   validation logs/masscheck26.log (2940 and 2562 normal-form solutions, equal to the class images);
   code/verify_planar.py re-checks the data file.
2. Order 3, fixed-point-free involution, order 5 of type Q+Q: excluded by short proofs (Propositions 7.2 and 7.4).
3. Order 41, 13: infeasible orbit models (logs/sym25_120.log, logs/odd13.log, logs/crosscheck*.log).
4. Order 7: no 35-set in PG(2,9) with an order-7 symmetry (logs/odd7.log; Corollary 7.6 and Table 2).
5. Order 5 Q+1+1: logs/five_a.log (3 sub-cases, infeasible), CaDiCaL cross-check in logs/crosscheck*.log.
6. Order 5 Q1+Q2: logs/five_b26.log (65 reps), logs/five_b35.log (1728 reps), all infeasible.
7. Homology (Lemma 7.8): logs/homology26.log, logs/homology35.log (20 table CSPs, infeasible); cross-checks logs/htest.log, logs/crosscheck*.log.
8. Biaxial (Lemma 7.9): logs/biaxial.log (32 sub-cases, infeasible); cross-checks logs/crosscheck*.log.
9. Baer (Lemma 7.10, Proposition 7.11): logs/baer_classify.log (9 fixed parts), logs/baer_csp.log (all infeasible), table validation by baer_validate.py.
10. Positive controls: logs/hermitian_control.log, planted.py.
11. Proposition 6.3, cross-validation with Computation A (computation_A/): the classification reproduces its counts of
    homology-invariant (24012) and Baer-invariant (7452) planar (2,5)-sets via the orbit-stabiliser count.
    Totals: 9 634 464 sets of size 26 and 61 827 948 of size 35 in PG(2,9).
