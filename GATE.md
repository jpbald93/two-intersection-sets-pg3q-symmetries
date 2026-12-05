---
paper: PaperTIV4
gate_version: 1
claims_frozen_at: 2026-12-04T20:33:00Z
prior_art_started_at: 2026-12-04T20:34:00Z
prior_art_finished_at: 2026-12-04T20:41:00Z
formalization_started_at: 2026-12-04T20:50:00Z
decision: REFRAME
---

# GATE — PaperTIV4: prior-art gate before formalization

Timing: **pre-formalization**. No Lean file of ours existed when the claim sheet was frozen.
The author's `supplement/pg39-supplement/lean/TwoIntersection.lean` (Lean 4.25, core only)
predates this gate and is input, not our formalisation; it is verified and extended, not
counted as the formalisation this gate permits.

## Claim sheet (frozen at `claims_frozen_at`)

One row per declaration we intend to state in Lean. Claims as propositions with hypotheses.

| id | claim (with hypotheses) | lean name | relies on |
|---|---|---|---|
| F1 | For s : ℤ, `(s⁴+1)(s²−s+1) = 1 + (s⁴+s²+1)(s²−s) + s³` (twice the larger size; Tallini's closed form) | `Kp2_eq` | `Kp2` |
| F2 | For s : ℤ, `(s−1)²(s²+1)(s²+s+1) = 1 + (s⁴+s²+1)(s²−s) − s³` (twice the smaller size) | `Km2_eq` | `Km2` |
| F3 | For s : ℤ, `(s²+1) − (s−1)² = 2s` (n − m = s) | `n2_sub_m2` | `m2`, `n2` |
| F4 | For s : ℤ and N = 2\|K\| equal to either size, the standard line equations of Lemma 2.1 hold after eliminating τ_m (written without division, multiplied by 16s) | `standard_eq` | `m2`, `n2`, `Kp2`, `Km2` |
| F5 | For s, X : ℤ, `X² − X((n₂+m₂) + s²(n₂+m₂−2)) + (s⁴+s²+1)m₂n₂` factors as `(X − m₂(s²+s+1))(X − n₂(s²−s+1))` (the two planar sizes) | `planar_sizes` | `m2`, `n2` |
| F6 | If p ≥ 3, s = p·u and 2m + 2s = s² + 1, then m and m+s are neither 0 nor 1 mod p (the residue used in Theorem A(1)) | `char_p` | — |
| F7 | If every spread line met K in m points then 2\|K\| = (q²+1)·2m, which is strictly below both 2K₊ and 2K₋ for s ≥ 2; same with n above both | `spread_m_identities`, `spread_n_identities`, `spread_contradiction` | `m2`, `n2`, `Kp2`, `Km2` |
| F8 | s = 2t+1 odd: m = 2t² is even and n = 2t²+2t+1 is odd (fixed-point-free involution forces m-lines) | `parity` | — |
| F9 | If r ≥ 3 odd, r \| s²+1, 2n = s²+1 and n = m+s, then r \| n and r ∤ m (odd spread case) | `spread_odd` | — |
| F10 | If r is an odd prime and r \| (a+1)⁴+1, then r divides none of a², (a+1)²+1, (a+1)²+(a+1)+1 (the Singer-type divisibility, written with s = a+1) | `singer` | — |
| F11 | If r \| s⁴+1 then r \| K₊ (immediate from the factorisation) | `singer_plus` | `Kp2` |
| F12 | For q = 9, the triples (m,n,k), 0 ≤ m < n ≤ 10, 1 ≤ k ≤ 819, passing the standard equations and integrality conditions are exactly the 16 listed, including (2,5,260) and (2,5,287) | `survivors_eq` | `passes` |
| F13 | The q = 9 size quadratic k²+74620 = 547k has only k = 260, 287 below 1000; the planar quadratic x²+910 = 61x only x = 26, 35 below 100 | `size_quadratic`, `planar_quadratic` | — |
| F14 | Table 1 arithmetic: 5-lines 2912/3731, point characters 56/26 and 65/35, 35-planes 260/533, CL parameters 32/41, and Gavrilyuk–Metsch mod 10 for all four characters | `table1` | — |
| F15 | q = 9 spread instances: 82·2 and 82·5 are neither 260 nor 287 | `spread_q9` | — |
| F16 | q = 9 residues of Lemma 7.5 (41, 13, 7, 5 mod the two sizes and the two planar sizes) | `congruences_q9` | — |
| F17 | Homology and biaxial sizes: 365−3\|A\| and 182+3\|A\| give 260/287 for \|A\| = 26/35; the biaxial formula gives 260 for (2,2),(5,5) and 287 for (2,5),(5,2) | `involution_sizes` | — |
| F18 | Baer counting: from Σn_c = 130, Σc n_c = 13b, Σc(c−1)n_c = b(b−1), the size is 260+30b−3b²+12n₃; and that identity forces b = 0 or b ≥ 10 (size 260), b ≤ 1 or b ≥ 9 (size 287) | `baer_identity`, `baer_consequence` | — |
| F19 | Orbit–stabiliser arithmetic of Theorem C and Proposition 6.3: \|PΓL(3,9)\| = 84 913 920, the nine homology-invariant sums give 24 012, the four Baer sums 7 452, and the totals 9 634 464 / 61 827 948 | `invariant_counts` | — |
| F20 | q = 25: m = 8, n = 13, K₊ = 6573, K₋ = 6448, h_m = 248, h_n = 273, and the CL parameters 313 and 288; q = 49: m = 18, n = 25, K₊ = 51 643, K₋ = 51 300, h_m = 1026, h_n = 1075 | `q25_numbers`, `q49_numbers` | `m2`, `n2`, `Kp2`, `Km2` |

## Verdicts

| id | verdict | locator | consequence |
|---|---|---|---|
| F1 | `EXISTS-PARTIAL` | Tallini Scafati 1972/76; Innamorati–Zuanni, AAPP 96 (2018) A7, Result 2.1(3), Remark 3.3 | mine as a formalisation; must cite Tallini, must not present the formula as new |
| F2 | `EXISTS-PARTIAL` | same as F1 | same |
| F3 | `EXISTS-PARTIAL` | definitional (n = m+s) | cite |
| F4 | `EXISTS-PARTIAL` | Innamorati–Zuanni 2018, Result 2.1(1)–(6) | cite; the identity is a rearrangement |
| F5 | `EXISTS-PARTIAL` | Tallini Scafati planar analogue (paper's Lemma 2.2, cited [14]) | cite |
| F6 | `NONE-FOUND` | SCOUT.md §0 (nine sources) | mine to state; the residue argument is the paper's |
| F7 | `NONE-FOUND` | SCOUT.md §0 | mine |
| F8 | `NONE-FOUND` | elementary parity, not printed elsewhere | mine |
| F9 | `NONE-FOUND` | SCOUT.md §0 | mine |
| F10 | `NONE-FOUND` | SCOUT.md §0 | mine |
| F11 | `NONE-FOUND` | SCOUT.md §0 | mine |
| F12 | `EXISTS-PARTIAL` | Tallini's parameter equations (F4); the exhaustive list at q = 9 is the paper's Prop 2.3 | cite the equations; the list is a finite check |
| F13 | `EXISTS-PARTIAL` | same equations; arithmetic | cite |
| F14 | `EXISTS-PARTIAL` | Gavrilyuk–Matkin 2018 (CL parameter, characters); counts from F4 | cite GM18 |
| F15 | `NONE-FOUND` | elementary | mine |
| F16 | `NONE-FOUND` | elementary residues | mine |
| F17 | `NONE-FOUND` | paper's Lemmas 7.8–7.9 | mine |
| F18 | `NONE-FOUND` | paper's Lemma 7.10 | mine |
| F19 | `EXISTS-PARTIAL` | class data Penttila–Royle 1995, Tables 6–7 (via Marshall `LITERATURE-CHECK.md`); the group order is standard; orbit–stabiliser is standard | cite PR95; this is an arithmetic check, not a new classification |
| F20 | `EXISTS-PARTIAL` | specialisations of F1/F2/F5 at s = 5, 7 | cite |

## Gaps of this search

See `SCOUT.md` §4: closed Springer full texts read via zbMATH reviews; Penttila–Royle read
via Marshall's comparison; no MathSciNet/Google Scholar; Tallini Scafati's originals not
read. A private or unindexed Lean formalisation would not appear in the GitHub search.

## Decision

`REFRAME`. Two rows are `EXISTS-FULL` at the level of the paper's prose, not of the Lean
sheet: **P11 (Theorem C)** is Penttila–Royle's classification (Tables 6–7, exactly the 3 + 7
classes and stabiliser orders), and **P12 (Theorem D)** is implied by Marshall's 2026
non-existence proof. The paper is therefore reframed as: new = the collineation
restrictions (Theorem A, Theorem B, Proposition 5.1, Remark 5.2); not new = sizes and plane
sections (Tallini Scafati), the planar classification (Penttila–Royle), non-existence and
trivial stabiliser at q = 9 (Marshall). The abstract, §1.2 and §10 must say so explicitly,
and no first-ness language attaches to C or D. With that reframing every Lean row is
`NONE-FOUND` or `EXISTS-PARTIAL` with a named gap, so formalisation may start.
