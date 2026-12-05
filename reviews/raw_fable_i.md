Scope: only §§10–12 were supplied, so I checked their internal arithmetic and consistency. Theorems A–D, Lemma 9 and Prop. 13 themselves were not seen.

**Checked and sound** (recomputed by hand):
- Planar sizes 26/35 for type (2,5) in PG(2,9), and solid sizes 260/287 in PG(3,9).
- 5-secant counts 2912 = 32·91 and 3731 = 41·91, so the Cameron–Liebler parameters 32/41 are right.
- m ≡ n ≡ ½ (mod p) holds for (2,5) at q=9 and (8,13) at q=25.
- Class totals 9 634 464 and 61 827 948 equal Σ|PΓL(3,9)|/|Stab| with |PΓL(3,9)| = 84 913 920.
- Order-3 line-orbit counts 2602/2548/2494 follow from 172/91/10 fixed lines out of 7462.
- 820 − 590 = 230; rank 37 for PG(2,9) matches the known formula 6²+1.
- C(20,7) = 77 520 and 287 = 7·41; 41 ∤ 260, so only K₊ needs the order-41 enumeration.
- 7 | 25²+25+1 and 43 | 49²+49+1; 3 models × 8 parts = 24 reports.

| # | location | severity | what is wrong | why | fix |
|---|---|---|---|---|---|
| 1 | §10 Thm A(2) vs §11 "Not re-run" | MAJOR | §10 says A(2) gives a contradiction for odd r