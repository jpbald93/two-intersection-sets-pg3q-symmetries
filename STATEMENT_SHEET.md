# STATEMENT_SHEET — every numbered statement against the Lean tree

Pin `6ee71c9` (Lean 4.33.1, Mathlib `0df444a360`), 23 declarations in `TIV4/Basic.lean`.
Verdicts: **FULL** = the Lean statement is the paper's statement (modulo the doubling below);
**NARROWER** = Lean proves a named part of it, the rest is prose or computation; **NONE** = no
Lean counterpart. The doubling convention: the paper's `m`, `n`, `K±`, `h_m`, `h_n` are stored
doubled (`m2`, `n2`, `Kp2`, `Km2`, and the factors `m2*(q+s+1)`), and `double_injective` converts
a doubled identity back to the paper's identity.

| paper statement | Lean declarations | verdict | what is and is not covered |
|---|---|---|---|
| Lemma 2.1 (standard equations, t_in/t_out) | `standard_eq`, `survivors_eq` | NARROWER | `standard_eq` proves the second equation for both prescribed sizes after eliminating τ_m; `survivors_eq` uses the full system in the q=9 enumeration. The integrality of t_in/t_out is evaluated in the enumeration, not stated as a general lemma. |
| Lemma 2.2 (plane sections) | `planar_sizes` | NARROWER | The quadratic factorisation is proved as a polynomial identity; the geometric dichotomy (first/second kind) is not formalised. |
| Proposition 2.3 (parameter list at q=9) | `survivors_eq` | NARROWER | The 16 surviving triples are proved by kernel `decide`; the exclusion of (0,3) by the non-existence of maximal arcs, and of the trivial types, is prose. |
| Corollary 2.4 (two-weight code, SRG eigenvalues) | — | NONE | The character-sum identity and the SRG parameters are not formalised; the eigenvalues in Table 1 are checked numerically in `table1` only through the CL parameters. |
| Lemma 2.5 (Cameron–Liebler class) | `table1` | NARROWER | The parameter counts 2912/3731 = 32·91/41·91 and the point characters are kernel-checked; the row-space characterisation is prose. |
| Lemma 2.6 (duality) | — | NONE | The incidence count a = |K∩ℓ| or 3+|K∩ℓ| is prose; no Lean statement. |
| Lemma 2.7 (mod 3, rank 590) | — | NONE | The rank is a computation (`code/rank39.py`), re-run at 590 and 37; not formalised. |
| Lemma 3.1 (orbit congruence) | — | NONE | Geometric; prose only. |
| Lemma 3.2 (sizes, plane sections, CL counts) | `Kp2_eq`, `Km2_eq`, `n2_sub_m2`, `planar_sizes`, `standard_eq` | NARROWER | The two closed forms and the planar factorisation are FULL as identities; part (3)'s point counts are not formalised. |
| Theorem A(1) (order p) | `char_p` | NARROWER | The residue m ≡ n ≡ ½ mod p is FULL; the geometric line argument is prose. |
| Theorem A(2) (spread type) | `spread_m_identities`, `spread_n_identities`, `spread_contradiction`, `spread_odd`, `parity`, `spread_q9` | NARROWER | The size contradictions for r=2 and odd r | q+1 are FULL as arithmetic; the spread geometry is prose. |
| Theorem A(3) (order | q²+1) | `singer`, `singer_plus` | NARROWER | The divisibility `r | K₊` and `r ∤ K₋` is FULL (all four factor cases); irreducibility and r | |K| are prose. |
| Remark 3.3 (Baer subplane partition) | — | NONE | Classical geometry; only the 203490 count appears, as prose. |
| Remark 3.4 (field automorphisms) | — | NONE | Prose. |
| Theorem B(1) (Singer type on a plane) | — | NONE | Prose. |
| Theorem B(2) (Baer subplane case) | — | NONE | Prose. |
| Theorem B(3) (homologies) | — | NONE | Prose. |
| Theorem B(4) (Baer involutions) | `baer_identity`, `baer_consequence` | NARROWER | The counting identity and the b bounds are FULL; the parity/geometry is prose. |
| Proposition 5.1 (q=25, order 7) | — | NONE | The rank 16 / 199299 / 2163 / no-lift computation is not formalised; it is re-run and recorded in VERIFICATION.md. |
| Remark 5.2 (q=49, order 43) | — | NONE | Re-run: 95 projected solutions, all 95 lifts UNSAT. |
| Theorem C (planar classification, totals) | `invariant_counts`, `q9_incidence_numbers`, `pgammaL39_order` | NARROWER | The group order, 91·81 = 7371, the two centraliser quotients and the totals 9634464/61827948 are FULL; the classification itself is Penttila–Royle's and computational. |
| Proposition 6.3 (invariant sections) | `invariant_counts` | NARROWER | The sums 24012 and 7452 are FULL; the 19/6 orbit data are computational. |
| Corollary 6.4 (orders 3,7,13,5) | — | NONE | Reads off Table 2; no Lean statement. |
| Proposition 7.1 (classes of prime order) | — | NONE | Prose and computation. |
| Proposition 7.2 (order 3) | `char_p` (general q) | NARROWER | The q=9 instance is the general residue; the line argument is prose. |
| Proposition 7.4 (spread type at q=9) | `spread_q9` | NARROWER | 82·2 and 82·5 are neither 260 nor 287; the group action is prose. |
| Lemma 7.5 (orders 41,13,7) | `congruences_q9` | NARROWER | The residues are FULL. |
| Corollary 7.6 (no order 7) | — | NONE | The planar check is computational. |
| Lemma 7.7 (order 5) | — | NONE | Prose. |
| Lemma 7.8 (homology sizes) | `involution_sizes` | NARROWER | 365−3|A| and 182+3|A| are FULL for |A| = 26,35. |
| Lemma 7.9 (biaxial sizes) | `involution_sizes` | NARROWER | The formula and the four cases are FULL. |
| Lemma 7.10 (Baer counting) | `baer_identity`, `baer_consequence` | NARROWER | Identity and b bounds FULL; extended-line geometry prose. |
| Proposition 7.11 (nine Baer fixed parts) | — | NONE | Orderly generation; computational. |
| Theorem D (trivial stabiliser) | — | NONE | Depends on the classification of prime-order subgroups and Table 4; computational. |
| Proposition 10.1 (normal form for a search) | — | NONE | Prose and counts (648 = 820−172, 69 = 18+37+14) checked by hand. |
| Table 1 invariants | `table1` | NARROWER | 5-lines, characters, 35-planes, CL parameters and Gavrilyuk–Metsch are FULL. |
| Table 3 classes and orbits | — | NONE | Recomputed outside Lean (all rows), recorded in VERIFICATION.md. |
| Table 4 (computations) | — | NONE | Solver runs; not formalised. |
| Parameters at q=9,25,49 (Table 2 of the paper, §2) | `q9_numbers`, `q25_numbers`, `q49_numbers`, `double_injective` | FULL | The six numbers per order are kernel-checked. |

**Counts.** 23 declarations; 0 FULL numbered theorems in the strict sense (the numbered theorems
have geometric content), 4 statements FULL as arithmetic identities (`Kp2_eq`, `Km2_eq`,
`planar_sizes`, the two number tables), 16 NARROWER, 17 NONE. The paper says this: §10 lists the
arithmetic that is checked and states that the geometric reductions, the classification of
prime-order collineations and the SAT computations are not formalised.
