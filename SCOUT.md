# SCOUT — Symmetries of two-intersection sets in PG(3,q), q an odd square (draft v4)

Date: 2026-12-04. Tools: arXiv API (export.arxiv.org), zbMATH Open API, Crossref,
Semantic Scholar, Zenodo API, Hexagon (`/api/v1/works`), GitHub authenticated code search
(`gh api search/code`, account jpbald93), `git`/raw.githubusercontent reads of competitor
repositories, general web search, and the author's own supplement and repos.

Classification enum: `EXISTS-FULL` / `EXISTS-PARTIAL` / `NONE-FOUND` (closed; see
`AFM/NOVELTY_SCOUT_PROTOCOL.md`).

**Timing disclosure: pre-formalization.** This scout was run before any Lean file of ours
was created. The single `.lean` file in `supplement/` is the author's own input (Lean 4.25,
core only) and is treated as prior material throughout; it is not a formalisation produced
under this gate.

## 0. Log (in the order the checks ran)

All raw responses are in `scout/raw/`.

1. arXiv API, `all:"two-intersection"`, 50 results: 1 relevant (Momihara–Suda 2016/17,
   conference matrices and two-intersection sets), rest homonyms. `all:"two-character set"`
   3 results, none on PG(3,q). `all:"PG(3,25)"` 0. `abs:"sets of type" AND abs:"PG(3"` 2,
   neither relevant. `all:"Cameron-Liebler" AND all:"q = 25"` 0. `all:"Marshall" AND
   all:"PG(3,9)"` 0. Title/abstract sweeps `ti:"two-intersection"`, `abs:"two-intersection
   sets"`, `ti:"two-character"`, `abs:"Cameron-Liebler" AND abs:"PG(3"` — newest relevant:
   Ihringer arXiv:2411.16288 (survey, 2024), Ihringer arXiv:2312.03975, Gavrilyuk–Matkin
   arXiv:1803.10442 (2018). No 2025–26 paper on sets of type (8,13) or on collineations of
   two-intersection sets.
2. zbMATH Open API, `two-intersection set` (30 records) and `au:Zuanni` (38 records).
   Relevant records: Innamorati–Zuanni, *On the parameters of two-intersection sets in
   PG(3,q)*, AAPP 96 (2018) A7 (full text read); Zuanni, *On sets of type (m,m+q)₂ in
   PG(3,q)*, J. Geom. 108 (2017) 1091–1102 (zbMATH review by J. De Beule read in full);
   Zuanni, *On standard two-intersection sets in PG(r,q)*, J. Geom. 109 (2018) (review by
   S. T. Dougherty read); Innamorati–Zannetti–Zuanni, *Sets of type (q−1,n) in PG(3,q)*
   (2024); Zannetti–Zuanni, *On sets of type (m,q−1) in PG(3,q)* (2026); Zuanni, *On sets of
   type (q+3,n) in PG(3,q)* (2025). Queries `two-intersection collineation`,
   `two-intersection symmetry`, `two-intersection group`, `set of type (m,n) PG(3,q)`:
   no paper on collineation groups of two-intersection sets.
3. Crossref / Semantic Scholar for the four closed Springer items above (abstracts elided
   by the publisher); bibliographic data and the zbMATH reviews were used instead.
4. Zenodo API: `"two-intersection"` 9 records — Marshall's PG(3,9) record
   (10.5281/zenodo.24451166), the author's own Papers A and B records, Momihara–Suda 2017.
   `"PG(3,9)"` 2 records, both Marshall. Nothing on q = 25.
5. Hexagon `https://hexagonmath.org/api/v1/works?q=...`: `two intersection` 0,
   `two-intersection` 0, `Cameron-Liebler` 0, `intersection sets` 0. (`q=Cameron` returns 2
   unrelated works by authors named Cameron.)
6. GitHub authenticated code search, `language:Lean`: `"two-intersection"` 6 hits, all in
   `Qiuzhen-CFSG/CFSG` (group-theory "intersection" lemmas, unrelated); `"Cameron-Liebler"`
   0 Lean hits; `"PG(3,25)"` 23 hits, all `gap-packages/FinInG` test/example files;
   `"sets of type (8,13)"` 0. Same terms with no language filter: only bibliographic
   indexes and Marshall's `ai-math-results`. No Coq/Isabelle/Agda hit for
   `"two-intersection"`.
7. `facebookresearch/atlas-lean` full tree listing (56 071 paths): no finite-geometry or
   design entry; `WantedExt` has nothing on two-intersection sets, Cameron–Liebler classes
   or PG(3,q). Mathlib at the pin `0df444a360` (`~/paperN/.lake/packages/mathlib`):
   `grep -ril "two-intersection\|Cameron-Liebler\|two-character" Mathlib` — no hit.
8. Competitor reads: Marshall, `LeeMarshall1113/pg39-type25` (README, `LITERATURE-CHECK.md`,
   `PROOF-CHAIN.md` summary; default branch `main`, tree `a79594f`); Innamorati–Zuanni 2018
   full text (`scout/raw/zuanni2018_param.txt`); zbMATH reviews of Zuanni 2017/2018.
9. Author's own material: `AFM/PaperA/` (affine AG(2,q), explicitly excludes the projective
   dimension-three case and CL line classes: Paper A §1.1), `AFM/PaperB_new/` (CL line
   classes and affine sets), `AFM/PaperCLN7/` (CL line classes of PG(n,7)). No overlap with
   the projective PG(3,q) symmetry question; v4 cites the PG(n,7) paper only for the CL
   result in dimension 4.
10. General web search: `two-intersection sets PG(3,q) collineation symmetry 2025 2026`,
    `"sets of type (8,13)" OR "type (2,5)" PG(3,25) PG(3,9) nonexistence`, and the exact
    titles of the Zuanni papers. Newest substantive hit: Innamorati, *Symmetric Point Sets
    with Few Intersection Numbers in PG(r,q)*, Symmetry 17 (2025) 179 — "symmetric point
    set" there means equal intersection numbers with all subspaces of a given dimension,
    not a collineation symmetry; no overlap.

## 1. Verdict table (one row per claim the paper makes)

| id | claim (hypotheses as in v4) | verdict | who / where |
|---|---|---|---|
| P1 | For q = s² odd, a non-trivial set of type (m, m+s), m = (s−1)²/2, has \|K\| = ½(q²+1)(q−s+1) or ½(s−1)²(q+1)(q+s+1) | `EXISTS-PARTIAL` | Tallini Scafati 1972/76, standard parameters: Innamorati–Zuanni AAPP 96 (2018) A7, Result 2.1(3) and Remark 3.3 (k = m(q+1) or (m+q)(q²+1)/(q+1)); cited as [15] in the paper |
| P2 | Every plane meets such a K in m(q+s+1) or n(q−s+1) points | `EXISTS-PARTIAL` | the line/plane link is Innamorati–Zuanni 2018 §4; the specialisation to m = (s−1)²/2 and n = m+s is not printed there, but follows from Result 2.1(3)/(5)–(6) in one line |
| P3 | No element of order p = char F_q of PGL(4,q) fixes K (Thm A(1)) | `NONE-FOUND` | no source; the residue argument is the paper's |
| P4 | No prime-order collineation dividing q+1 that fixes every line of a Desarguesian spread and no point fixes K, including every fixed-point-free involution (Thm A(2)) | `NONE-FOUND` | no source |
| P5 | An element of PGL(4,q) of odd prime order r \| q²+1 fixing K forces \|K\| = K₊ (Thm A(3)) | `NONE-FOUND` | no source |
| P6 | Singer-type element on an invariant plane: r \| s²+s+1 forces \|K∩π₀\| = h_m and P₀∈K iff \|K\|=K₊; r \| s²−s+1 forces h_n and P₀∈K iff K₋; for r = s²+s+1 the section is m Baer subplanes and m+s[P₀∈K] of the λ_j equal n (Thm B(1)–(2)) | `NONE-FOUND` | no source |
| P7 | Homology of odd order r \| q−1: r \| s−1 ⇒ centre outside K, r \| s+1 ⇒ centre in K; CQ is an n-line iff [Q∈K] ≠ [C∈K] (Thm B(3)) | `NONE-FOUND` | no source |
| P8 | Baer involution (s ≥ 5): parity rule, \|K\| = K₋ + s(N_odd − s(s+1)b), \|K∩π̄\| = h_m + s(N_odd(π) − x_π), N_odd(π) − x_π ∈ {0,s} (Thm B(4)) | `NONE-FOUND` | no source; for s = 3 (q = 9) the same identity is Lemma 7.10, used in the q = 9 computation |
| P9 | No set of type (8,13) of size 273 in PG(2,25) is invariant under a collineation of order 7; hence none in PG(3,25) admits one (Prop 5.1) | `NONE-FOUND` | no source; the q = 25 case is called open in the paper and in the sources |
| P10 | No set of type (18,25) in PG(3,49) admits a collineation of order 43 (Remark 5.2) | `NONE-FOUND` | no source |
| P11 | Up to PΓL(3,9) there are 3 sets of type (2,5) of size 26 (stabilisers 80, 26, 16) and 7 of size 35 (64, 40, 32, 32, 16, 16, 2), with 9 634 464 and 61 827 948 sets in total (Thm C) | `EXISTS-FULL` | Penttila–Royle, Des. Codes Cryptogr. 6 (1995) 229–245, Tables 6–7 (3 + 7 classes, exactly these group orders); compared with Marshall's independent classification on 2026-11-22 in his `LITERATURE-CHECK.md` §Comparison |
| P12 | A non-trivial set of type (2,5) in PG(3,9) has trivial stabiliser in PΓL(4,9) (Thm D) | `EXISTS-FULL` | implied by Marshall 2026 (arXiv/Zenodo 10.5281/zenodo.24451166, unrefereed): no such set exists; the paper already says so |
| P13 | The prime-order subgroups of PΓL(4,9) are the ten classes of Table 3, with the stated fixed points/lines and orbits | `EXISTS-PARTIAL` | elementary linear algebra (Jordan/rational canonical forms); the table's orbit counts are computed here, the class list is not new mathematics |
| P14 | For q = s² the subgroup of order q+s+1 of a Singer cycle of PG(2,q) has q−s+1 orbits, the Baer subplanes, partitioning the plane (Remark 3.3) | `EXISTS-PARTIAL` | classical Baer-subplane/Singer-cycle fact (Bose; Hirschfeld, *Finite Projective Spaces of Three Dimensions*, §4); used, not claimed |
| P15 | q = 9 order-3, order-5a/2c, order-7 exclusions (Props 7.2, 7.4, Cor 7.6) | `EXISTS-PARTIAL` | instances of P3, P4, P6 at q = 9; subsumed by P12 (Marshall), kept as independent short proofs |
| P17 | The n-lines form a Cameron–Liebler line class with parameter ½(q²+1) or ½(q−1)² and only two point characters, for every odd square q (Lemma 9(3)) | `EXISTS-PARTIAL` | Gavrilyuk–Matkin 2018 prove the q = 9 instance (parameter 32/41); the general-q count is the same row-space argument and is presented as a routine extension, not as new mathematics |
| P16 | Table 1 invariants (5-lines, point characters, 35-planes, CL parameter, SRG parameters, 3-rank 590) | `EXISTS-PARTIAL` | the CL parameter and point characters are Gavrilyuk–Matkin 2018; the counts follow from the standard equations; the 3-rank is a computation reported here |

## 2. Competitor sources read in detail

**Marshall, `pg39-type25` (GitHub, tree `a79594f`, v1.0.1, Zenodo 10.5281/zenodo.24451166).**
README: theorem "no set of points of PG(3,9) meeting every line in 2 or 5 points", 1 224
SAT children, LRAT checked by `cake_lpr`, 1 250/1 251 cloud certificates re-run locally
bit-identically. `LITERATURE-CHECK.md` §Comparison (2026-11-22) reads Penttila–Royle's
Tables 6–7 in full and records the same 3 + 7 classes with the same stabiliser orders
(80, 26, 16 / 64, 40, 32, 32, 16, 16, 2); it also records an exhaustive order-3 check on
PG(2,9) (no (2,5)-set invariant under an elation or regular unipotent). The README's
opening sentence still says the Penttila–Royle comparison was not done — that sentence is
stale relative to the later section; the paper's claim that Marshall compared with
Penttila–Royle is supported by the later section, and should cite `LITERATURE-CHECK.md`,
not the README.

**Innamorati–Zuanni, AAPP 96 (2018) A7** (open access, full text read). Result 2.1 is
Tallini Scafati's theory of k-sets of type (m,n)₂ in PG(3,q): the parameter quadric, the
standard case n−m = q with its two sizes, the point-plane counts, and duality. Remark 3.3
specialises the standard sizes. §4 proves that the number of n-planes through a j-line is
independent of the line, `(n−m)w_n(j) = k − m(q+1) + jq`, i.e. exactly the line↔plane link
the paper's Lemma 3.2(2) needs. Nothing in the paper concerns collineations.

**Zuanni, J. Geom. 108 (2017)** (zbMATH review by J. De Beule, read in full). Classifies
irreducible H_m(q) (sets of type (m,m+q)₂ of size m(q+1)) for small parameters; the
complement of a partial spread is H_{q²+1−m}. Our K is a set of type (h_m, h_m+q)₂, so it
falls under this theory, but the paper uses only the standard parameters, not the
classification. No symmetry content.

**Penttila–Royle 1995** (not read directly; closed). Read through Marshall's comparison
(above) and Gavrilyuk–Matkin's remark. The planar classification of Theorem C is their
result.

## 3. Published mathematics (not formalisation)

- Tallini Scafati, Atti Accad. Lincei (8) 53 (1972) 71–81 and 60 (1976) 782–788: the
  existence restriction q = s², n−m = s, m = (s−1)²/2, and the two sizes.
- Calderbank–Kantor, Bull. London Math. Soc. 18 (1986) 97–122, Thm 12.5: restatement of the
  same; two-weight codes and strongly regular graphs.
- Penttila–Royle, Des. Codes Cryptogr. 6 (1995) 229–245: the planar classification at q = 9
  (Theorem C).
- Gavrilyuk–Matkin, J. Combin. Des. 26 (2018) 563–580: the 5-secants of a hypothetical
  (2,5)-set form a Cameron–Liebler line class with parameter 32 or 41; first open case
  PG(3,9).
- Marshall 2026: non-existence in PG(3,9) (unrefereed, certificates).
- Ihringer arXiv:2411.16288 §5.2; Kurz–Landjev–Pavese–Rousseva, Des. Codes Cryptogr. 93
  (2025) 359–372: surveys recording the problem as open.
- Innamorati–Zuanni 2018 and Zuanni 2017/2018: the parameter theory of (m,n)₂ sets, used
  for P1–P2.

## 4. Gaps of this search

- Springer full texts (Zuanni 2017, Zuanni 2018, Innamorati–Zannetti–Zuanni 2024,
  Zannetti–Zuanni 2026) are closed; they were read through zbMATH reviews, not compiled.
  None of the reviews mentions collineations, but a lemma buried in one of them cannot be
  excluded.
- zbMATH's API does not expose abstracts for these records; Crossref elides them.
- GitHub code search covers public code only; a private or unindexed formalisation would be
  invisible. `pg39-type25`'s release PDFs were not read line by line, only the README,
  `LITERATURE-CHECK.md` and the proof-chain summary.
- Penttila–Royle 1995 was not read directly; the comparison is taken from Marshall's
  `LITERATURE-CHECK.md` (which states it read the paper in full).
- Google Scholar proper, MathSciNet and OpenAIRE were not searched (no subscription /
  blocked); arXiv, zbMATH, Zenodo, Hexagon, GitHub and general web were.
- Tallini Scafati's original Italian notes were not read; the statements are taken from
  Calderbank–Kantor and Innamorati–Zuanni.

## 5. What the paper may claim, and what it may not

**May claim as new** (P3–P10): the collineation restrictions of Theorems A and B for
general odd square q; Proposition 5.1 (order 7 at q = 25) and Remark 5.2 (order 43 at
q = 49); the observation that the n-lines form a Cameron–Liebler class with two point
characters in this generality.

**May not claim as new:** the size and plane-section formulas (P1–P2: Tallini Scafati;
Innamorati–Zuanni for the line–plane link), the planar classification and its stabiliser
orders (P11: Penttila–Royle), non-existence at q = 9 and triviality of the stabiliser
(P12: Marshall), the Baer-subplane partition (P14), the conjugacy list of Table 3 (P13),
and the q = 9 order-3/5/7 exclusions as independent facts (P15: instances of the general
restrictions, and superseded by P12). The paper must present Theorem C as an independent
re-derivation agreeing with Penttila–Royle (as compared in Marshall's `LITERATURE-CHECK`),
and Theorem D as an independent verification of the symmetry part of Marshall's result.

**Priority sentence for the paper:** "To our knowledge the collineation restrictions of
Theorems A and B and the exclusions of Proposition 5.1 and Remark 5.2 are new; the size and
plane-section formulas are Tallini Scafati's, and Theorem C re-derives Penttila–Royle's
classification."
