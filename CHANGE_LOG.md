# CHANGE_LOG — draft v4 (4 December 2026) to the house-format hand-back

The mathematics is Josh's. This log records what the pipeline changed: framing, corrections forced
by the review, the formalisation, the verification, and the typesetting. Nothing was pushed.

## 1. Framing (from the prior-art gate)

The scout (`SCOUT.md`) and gate (`GATE.md`) found two claims that are not new and one that is
implied by unrefereed work:

- **Sizes and plane sections** are Tallini Scafati's (1972/76), with the standard-parameter form in
  Innamorati–Zuanni (2018) and Zuanni (2017). Theorem A now says so in a sentence before it; the
  abstract says the sizes are classical; §1.3 repeats it; Table 1 is called a specialisation.
- **Theorem C** is Penttila–Royle's classification (1995, Tables 6–7, the same 3 + 7 classes and
  stabiliser orders). It is now "a recomputation", cites PR95 in the statement, and §12 says the
  class list is theirs; the totals and the element/fixed-point data are ours.
- **Theorem D** is implied by Marshall's 2026 non-existence proof. The text already said so; §9's
  proof now says it again, and §12 frames D as the independent check of the symmetric part.

The novelty claim is now exactly Theorems A(1)–(3), B(1)–(4), Proposition 5.1 and Remark 5.2, and
§12 says so. The general-$q$ Cameron–Liebler count in Lemma 3.2(3) is called a routine extension of
Gavrilyuk–Matkin, not new mathematics.

## 2. Corrections to the mathematics

- **Theorem A(3), proof.** The printed chain `s⁴+1 = (s−1)c₁+2 = …` was garbled and did not cover
  `r | s±1`. Replaced by four explicit cases; the Lean declaration `singer` proves the same.
- **Theorem B(1).** A further fixed point outside `{P₀} ∪ π₀` is now ruled out explicitly.
- **Theorem B(2).** The two substitutions behind "neither h_m nor h_n" are now shown.
- **Theorem B(4).** "Every value of c can occur" was a global realisation claim; now only the local
  pair count excludes no value.
- **Table 3.** The order-3 rows were blank: filled with fixed lines 172/91/10 and line orbits
  2602/2548/2494, recomputed from the ten representatives. The column headed "fixed lines" was
  mislabelled: the entries are invariant (setwise fixed) lines, and the heading and caption now say
  so.
- **Proposition 7.2 (order 3 at q=9).** The contradiction with |K| ∈ {260, 287} is now stated.
- **Remark 3.3.** A line meets one partition member in a Baer subline; it is not itself one.
- **Remark 4.1.** The necessary conditions leave both size branches open; they do not "reduce" the
  Baer case.
- **Definitions.** Homology is non-identity; Singer group vs Singer cycle distinguished.

## 3. Computation disclosures

- **DRAT.** §8.1 and Table 4 now say the checked proof files were deleted and are regenerable, and
  the dagger marks the runs that had one. §1.3 and §11 repeat it.
- **Uncertified runs.** §11 now labels Theorem D, the order-43 exclusion and the order-313 model as
  computational and uncertified (no deposited proof object), with the second computation as the
  mitigation.
- **Table 4.** 2d's 5 + 8 splits are derived (b = 1, b ≥ 2 with c ∈ {2,3}; X = ∅), 11 of 13 carry
  DRAT, b = 1 is separate. 2a's "five classes" is now "five orbits of marked sections". The 41
  enumeration is called an exclusion check, not a positive control. The Results paragraph says each
  class is excluded by the named route rather than "both computations report infeasibility".
- **2b.** The three runs are stated as (a₁,a₂) = (2,2), (2,5), (5,5), with three points of K ∩ ℓᵢ
  fixed and the rest free (3-transitivity).
- **2a's positive control** is described as a seeded run.

## 4. Formalisation (new)

`lean/` is a new tree, not the supplement's file:

- Lean 4.33.1, Mathlib `0df444a360`, pin `6ee71c9`, package `TIV4`.
- `TIV4/Basic.lean`: 23 declarations, 382 lines, no `sorry`/`admit`/`native_decide`.
- It contains the supplement's arithmetic core (ported unchanged) plus `q9_numbers`, `q25_numbers`,
  `q49_numbers`, `double_injective`, `pgammaL39_order` and `q9_incidence_numbers`.
- `lake build`: 8 708 jobs, exit 0; `#print axioms`: 8 declarations on the three standard axioms,
  4 on `propext, Quot.sound`, 3 on `propext`, 8 on none.
- The supplement's file (Lean 4.25, core only) is kept in `supplement/`; the pinned tree is its port
  to Lean 4.33.1 with Mathlib (only `import Mathlib` and one `simp only` replaced by explicit
  rewrites, plus the numbers and bridges); §10 says so.

## 5. Verification actually run

Recorded in `VERIFICATION.md`: Table 3 recomputed; 3-ranks 590/37; order-41 enumeration 77 520/0;
order-7 at q=25 (rank 16, 199 299 twice, 2 163 classes, CP-SAT and CaDiCaL all UNSAT); order-43 at
q=49 (95/95 UNSAT); Computation B fast checks; five planted defects rejected; layer 13 blind
re-statement (3 identical, 2 domain-stronger, 3 shape-different, 1 weaker — closed by the group-order
bridge). Not re-run: the full A/B suites, the deleted DRAT certificates, the order-31/13 models.

## 6. Review

24 raw reports from Astra, Opus and Argon (8 parts each), 146 rows, 0 blockers. `REVIEW_TRIAGE.md`
dispositions every row; three reviewer errors are kept on record (homology sum, order-31 line count,
the Baer n₃ coefficient) with the correct arithmetic. A fresh Opus 5.5 blind re-review
(`reviews/raw_fresh_*.md`) and Astra's second report (`reviews/REVIEW_ASTRA_ROUND2.md`) found no new
mathematical error; the one real catch was the Table 3 "fixed lines" label, now corrected.

## 7. Typesetting

House format: title, author, date, abstract (no title-block preamble — removed on 2026-12-05 at Josh's
request, §9 below), 13 numbered sections with 1.1–1.3 and
§9.1–9.3, Verification, Prior art, Limits, AI paragraph, 19 references (Innamorati–Zuanni and
Zuanni added). Built with the Latin Modern preamble of Papers B/C/L/M (the variant Paper A and
CLN7 use), xelatex, no missing glyphs, 23 pages. The AI paragraph omits the hand-check clause
because no hand check has been confirmed for this paper; that is the one deliberate format-check
failure.

## 8. Not done / not claimed

- No DRAT/LRAT certificates for the runs that lack them; the q=25 order-31 and order-13 cases, and
  q=81, remain undecided.
- The geometric reductions and the classification of prime-order collineations are not formalised.
- Nothing pushed; no repository created; publishing is Josh's call.

## 9. Revision, 5 December 2026

Josh asked for the preamble to be taken out. The italic note that stood between the date and the
abstract is gone from `paper.tex` and `PAPER.md`: it named the Lean pin, the three record files and
the supplement reproduction, and page 1 now carries the title, author, date and abstract only. The
pin and the record names are unchanged in the body (§10–§11 name the pinned tree and the records)
and in this deposit, so nothing is lost but the front matter. `make_paper_md.py` no longer writes
the block. Rebuilt with xelatex, no missing glyphs, 23 pages, PDF sha256
`104696f4316b70c22077416b1ece7e32dbc1c4b329752ad9e408102267d9817a`.

The format checker now reports two further deliberate failures, the missing `*Final version,
YYYY-MM-DD.*` title block (two checks: the block itself and the pin it must name), on top of the
one already recorded for the absent hand-check clause. That is the price of removing the preamble
and it was Josh's call; nothing else in the checker fails.

## 10. Layers 14 and 15, 5 December 2026

Josh asked whether all fifteen layers had been done. Thirteen had been; 14 (independent
restatement audit) and 15 (claim-by-claim comparison with the literature) had been done only in
substance, inside `STATEMENT_SHEET.md`, `GATE.md` and `SCOUT.md`. Both are now run and written up.

- **Layer 14** — Claude Opus 5.5, given the prose and the declarations and nothing else, audited 37
  of the 39 declarations: 20 SAME, 12 NARROWER, 1 STRONGER, 1 DIFFERENT, 3 ORPHAN. No declaration
  overstates the paper. Six findings, all documentation or granularity, dispositioned in
  `LAYER14_RESTATEMENT_AUDIT.md`; the substantive one (docstring statement numbers are the v4
  draft's) is answered by a mapping table added to `lean/PIN.md`, the tree itself untouched at its
  pin.
- **Layer 15** — `LAYER15_CLAIMS.md`: 17 claims, each against the nearest prior work with the
  exact words where the source could be read and an evidence level per row. 3 `EXISTS-FULL`
  (Tallini Scafati's sizes via Innamorati–Zuanni Result 2.1(3), re-read; Penttila–Royle's planar
  classification, read second-hand; Theorem D implied by Marshall), 6 `EXISTS-PARTIAL`, 8
  `NONE-FOUND` (the six collineation restrictions and the two exclusions). The priority sentence
  of §12 survives; the reading gaps (Tallini originals, PR95's tables) are stated.
- **The paper** gained one sentence in §11 naming the layers and the two new records, and
  `VERIFICATION.md` §10–§11 now carries a layer map 1–15. Rebuilt: 23 pp, no missing glyphs, PDF
  sha256 `104696f4316b70c22077416b1ece7e32dbc1c4b329752ad9e408102267d9817a`. The format checker
  reports the same three deliberate failures as before (no title block, by the preamble removal of
  §9; the absent hand-check clause) and no others.

## 11. Repository link in §10, 5 December 2026

The paper's Lean paragraph named the pin but not the repository. Josh asked for the link, so §10
now reads "in the tree `lean/` of the repository <https://github.com/jpbald93/two-intersection-sets-pg3q-symmetries>,
pinned at commit `6ee71c9`". One sentence changed; no mathematics, no numbering, no other text.
`PAPER.md` was regenerated from `paper.tex` and differs in that line only. Rebuilt with xelatex
twice: 23 pages, no missing glyphs, PDF sha256
`b11619f9718a3ac25222cdd36d488b1ad01e25685a5028c0c96ed8353f74e61a`. The format checker reports the
same three deliberate failures as in §10 and nothing else. The repository was advanced to v1.0.1 with
this PDF and a rebuilt deposit; the Lean tree is untouched at the pin.

## 12. Erratum: order-13 types in §6 and §13, 27 December 2026

The q = 25 section (§6) and the limits section (§13) read as if Q⊕1⊕1 were the only open
order-13 type. In PΓL(4,25) the subgroups of order 13 have five conjugacy classes: the spread
type (already excluded by Theorem A(2)), Q⊕1⊕1, and Q1⊕Qb for b = 2, 3, 5 (fixed-point-free,
not of spread type). Only the type Q⊕1⊕1 had been analysed, so the three types Q1⊕Qb were
missing from the open list. §6 now carries one sentence listing the five types and stating that
the Q1⊕Qb types (b = 2, 3, 5) are not excluded and remain open; the existing Q⊕1⊕1 paragraph is
unchanged. §13's parenthetical "(type Q⊕1⊕1)" becomes "(types Q⊕1⊕1 and Q1⊕Qb, b = 2, 3, 5)".
The introduction's pointer in §1.1 ("The elements of prime order of PΓL(4,25) that remain are
listed in Section 6") and the sentence in §1.3 ("For q = 25 the orders 2, 3, 13 and 31 remain
open") were checked and still read correctly. No theorem, proof, computation or Lean file
changed, and nothing was re-run. Rebuilt with xelatex twice: 23 pages, no missing glyphs, PDF
sha256 `f5ddd02a8bb73770bc6c46bb47a7d2b1a50dea30c1be8e43b01f581a97540d66`; `PAPER.md`
regenerated from `paper.tex`. The repository was advanced to v1.0.2 with this PDF and a rebuilt
deposit; the Lean tree is untouched at the pin.
