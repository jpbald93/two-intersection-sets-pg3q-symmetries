# LAYER 15 — claim-by-claim comparison with the source literature

Paper: *Symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square*
(`PAPER.md`, 2026-12-05). Audit date 2026-12-05, on `SCOUT.md` (search of 2026-12-04, raw
responses in `scout/raw/`), `GATE.md` (20-row claim sheet, decision REFRAME), and the paper's §12.
Sources were re-opened for this audit only where marked `[re-read]`; the others stand on the
2026-12-04 record.

**Evidence levels**

- `[re-read]` — the passage quoted was re-read today, in the copy in `scout/raw/`, and is verbatim.
- `[record]` — the source was read on 2026-12-04 and summarised in `SCOUT.md`; not re-opened today.
- `[secondary]` — the source itself is closed; the statement is taken from a secondary quotation
  that is named.
- `[not found]` — searched, nothing on the claim; that is not proof of absence, and the search
  universe is listed in `SCOUT.md` §0 and its gaps in §4.

**Verdicts.** `EXISTS-FULL` — the claim is in the literature as stated. `EXISTS-PARTIAL` — a
weaker or special-case form exists and is cited. `NONE-FOUND` — no source found; the paper's.

| id | claim (paper locus) | nearest prior work, with the exact words held | verdict | evidence |
|---|---|---|---|---|
| L15-01 | The two sizes of a non-trivial set of type (m, m+s), m = (s−1)²/2, in PG(3,q), q = s² odd (Thm A preamble, Lemma 9(1)) | Innamorati–Zuanni, *On the parameters of two-intersection sets in PG(3,q)*, Atti Accad. Pelorit. Pericol. 96 (2018) A7, Result 2.1(3): "if n − m = q then we obtain [k − m(q + 1)][k(q + 1) − (m + q)(q² + 1)] = 0" — the two sizes as the two roots. Tallini Scafati 1972/76 is the origin. | `EXISTS-FULL` (for the sizes); the paper says so and cites both | `[re-read]` (`scout/raw/zuanni2018_param.txt`, Result 2.1 and Remark 3.4) |
| L15-02 | Every plane meets K in m(q+s+1) or (m+s)(q−s+1) points (Lemma 9(2)) | Same paper, Lemma 4.2: "If there are j-lines, then the number of n-planes through a j-line does not depend on the chosen j-line. If we denote by w_n(j) ≥ 0 such a number, then (n − m)w_n(j) = k − m(q + 1) + jq." Specialising j = m, n and the two sizes gives the two section sizes in one line; the paper's §3 does the schedule at q = 9 and §4 at general s. The specialisation is not printed there. | `EXISTS-PARTIAL` — the line↔plane link is the source's, the specialisation is the paper's | `[re-read]` (same file, Lemma 4.2) |
| L15-03 | No element of order p = char F_q of PGL(4,q) fixes K (Thm A(1)) | Nothing. zbMATH queries `two-intersection collineation`, `two-intersection symmetry`, `two-intersection group`, `set of type (m,n) PG(3,q)` returned no paper on collineation groups of two-intersection sets; arXiv `all:"two-intersection"` 50 records, none. | `NONE-FOUND` | `[record]` 2026-12-04, `SCOUT.md` §0.2, §0.1 |
| L15-04 | No prime-order collineation dividing q+1 that fixes every line of a Desarguesian spread and no point fixes K, including every fixed-point-free involution (Thm A(2)) | Nothing (same queries). The spread-type classification of PGL(4,q) elements is classical (Hirschfeld–Thas), used as a tool, not claimed. | `NONE-FOUND` | `[record]` |
| L15-05 | An element of odd prime order r \| q²+1 fixing K forces \|K\| = K₊ (Thm A(3)) | Nothing. The arithmetic (r divides no factor of 2K₋) is the paper's; it is kernel-checked as `singer`. | `NONE-FOUND` | `[record]` |
| L15-06 | Singer-type element on an invariant plane: r \| s²+s+1 forces \|K∩π₀\| = h_m, r \| s²−s+1 forces h_n, and the m-Baer-subplane structure at r = s²+s+1 (Thm B(1)–(2)) | Nothing found. Gavrilyuk–Matkin use the Singer-cycle orbit structure of the plane only for their q = 9 remark, not this restriction. | `NONE-FOUND` | `[record]` |
| L15-07 | A homology of odd order r \| q−1 has its centre outside K if r \| s−1 and in K if r \| s+1; CQ is an n-line iff [Q∈K] ≠ [C∈K] (Thm B(3)) | Nothing found. | `NONE-FOUND` | `[record]` |
| L15-08 | Baer involution (s ≥ 5): parity rule, \|K\| = K₋ + s(N_odd − s(s+1)b), \|K∩π̄\| = h_m + s(N_odd(π) − x_π), N_odd(π) − x_π ∈ {0,s} (Thm B(4)) | Nothing found; Marshall 2026 is a non-existence proof and does not state restrictions. The q = 9 instance (s = 3) is the paper's own Lemma 7.10, used in its computation. | `NONE-FOUND` | `[record]` |
| L15-09 | No set of type (8,13) in PG(3,25) admits a collineation of order 7 (Prop. 5.1) | Nothing; the case is called open in the sources. Marshall's own parameter table, §2 of `LITERATURE-CHECK.md`: "**(8,13,6448), (8,13,6573), (13,18,9703), (13,18,9828)** … **open; next case; sections would be (8,13)- or (13,18)-sets of PG(2,25)**". | `NONE-FOUND` — and the priority sentence is supported | `[re-read]` (`scout/raw/marshall_lit.md` §2) |
| L15-10 | No set of type (18,25) in PG(3,49) admits a collineation of order 43 (Remark 5.2) | Nothing at q = 49 in any characteristic (`all:"PG(3,25)"` 0, q = 49 searches empty). | `NONE-FOUND` | `[record]` |
| L15-11 | Up to PΓL(3,9), 3 sets of type (2,5) of size 26 (stabilisers 80, 26, 16) and 7 of size 35 (64, 40, 32, 32, 16, 16, 2), with 9 634 464 and 61 827 948 sets in total (Thm C) | Penttila–Royle, Des. Codes Cryptogr. 6 (1995) 229–245, Tables 6–7. Closed full text, not read here. Lane–Harvard (PhD, Colorado State 2014, advisor Penttila), p. 37: "Penttila-Royle (1995) classify all two intersection sets in PG(2,9)". The class list and group orders are compared with Marshall's `LITERATURE-CHECK.md` §1.4, which reads both tables. | `EXISTS-FULL` for the classification; the totals and element data are the paper's recomputation | `[secondary]` (PR95); `[re-read]` (Lane–Harvard quotation and Marshall §1.4 in `scout/raw/marshall_lit.md`) |
| L15-12 | A non-trivial set of type (2,5) in PG(3,9) has trivial stabiliser in PΓL(4,9) (Thm D) | Marshall 2026 (Zenodo 10.5281/zenodo.24451166, unrefereed). README: "no set of points of PG(3,9) meeting every line in 2 or 5 points", with 1 224 SAT children and LRAT checked by `cake_lpr`. Implies the trivial stabiliser; the paper presents D as an independent check of the symmetric part, not as new. | `EXISTS-FULL` (implied) | `[re-read]` (`scout/raw/marshall_README.md`) |
| L15-13 | The prime-order subgroups of PΓL(4,9) are the ten classes of Table 3, with the fixed points, fixed lines and orbit counts | Elementary linear algebra (Jordan and rational canonical forms); the class list is not new mathematics. The orbit and fixed-line counts are the paper's computation and are recomputed in `VERIFICATION.md` §4. | `EXISTS-PARTIAL` — method is classical, the table's counts are the paper's | `[record]` |
| L15-14 | The subgroup of order q+s+1 of a Singer cycle of PG(2,q) has q−s+1 orbits, the Baer subplanes, partitioning the plane (Remark 3.3) | Classical (Bose; Hirschfeld, *Finite Projective Spaces of Three Dimensions*, §4). Used, not claimed. | `EXISTS-PARTIAL` | `[record]` |
| L15-15 | The q = 9 instances: order 3 (Prop. 7.2), order 5a and 2c, order 7 (Prop. 7.4, Cor. 7.6) | Instances of L15-03/04/06 at q = 9; all subsumed by Marshall's non-existence, kept as independent short proofs. | `EXISTS-PARTIAL` (via Thm D) | `[record]` |
| L15-16 | The n-lines form a Cameron–Liebler line class with parameter ½(q²+1) or ½(q−1)² and two point characters, for every odd square q (Lemma 9(3)) | Gavrilyuk–Matkin, arXiv:1803.10442, closing section: "the lines meeting O in the same number of points form a Cameron-Liebler line class [via Penttila, Geom. Dedicata 37 (1991), Lemma 8]"; their q = 9 instance gives the parameters 32/41. The general-q count is the same row-space argument, presented as a routine extension. | `EXISTS-PARTIAL` | `[re-read]` (quoted in `scout/raw/marshall_lit.md` §1.3) |
| L15-17 | Table 1 invariants: 5-line counts, point characters, 35-plane counts, CL parameter, SRG parameters, 3-rank 590 (Table 1, Lemma 5) | CL parameter and characters from Gavrilyuk–Matkin 2018; the counts follow from the standard equations (L15-01/02); Hamada's formula gives 590 as well, but the paper reports the value as computed directly and checks only the PG(2,9) value (37) against Hamada (Lemma 7). | `EXISTS-PARTIAL` | `[record]` |

## Priority sentence

§12 carries: "To our knowledge the collineation restrictions of Theorems A and B, the order-7
exclusion at q = 25 and the order-43 exclusion at q = 49 are new." The audit supports that, with
one qualification the paper already makes: the *sizes and plane sections* (L15-01/02) are Tallini
Scafati's, Theorem C is Penttila–Royle's classification and Theorem D is implied by Marshall's
unrefereed proof. The novelty is the restrictions, not the parameters.

## What this layer could not establish

- **Tallini Scafati's originals** (Atti Accad. Lincei (8) 53 (1972) 71–81; 60 (1976) 782–788) were
  not read; every attribution runs through Innamorati–Zuanni 2018 and Calderbank–Kantor 1986
  Thm 12.5. The paper cites them, correctly, at second hand.
- **Penttila–Royle's tables** were not read directly (Springer paywall, no open copy); the
  comparison is Marshall's, whose `LITERATURE-CHECK.md` §1.4 records reading both tables. A
  dissertation sentence (Lane–Harvard p. 37–38) attributes a 35-set to PΩ(3,3) ≅ A₄, order 12,
  which conflicts with the published seven group orders (none divisible by 3); `SCOUT.md` §2 flags
  it, and a local test found no A₄-invariant (2,5)-set in PG(2,9). The paper's own Theorem C
  computation agrees with PR95's orders, so the paper's numbers are not affected — but the
  literature reading is second-hand and that is recorded in `SCOUT.md` §4 and in the paper's §12.
- **No MathSciNet or Google Scholar**; Hexagon, Zoom, OSF and ResearchGate were not searched
  (or returned nothing usable). A private or unindexed formalisation would not appear in the GitHub
  search.
- **Nothing on collineation groups of two-intersection sets** was found in any source. That is the
  paper's ground, and the absence is a search result, not a theorem.
- One round-2 suggestion was **not** applied and is noted here so it is not lost: the fresh reader
  proposed citing Hamada's formula for the 3-rank 590 itself, not only for the PG(2,9) check. The
  paper keeps 590 as a computed value (re-run here: 590, kernel 230, 101 s), which is the stronger
  claim; the citation is a matter of taste and can be added before publication.
