# VERIFICATION — PaperTIV4

Every layer that was run is recorded here with its command and its outcome; nothing is claimed
that was not run. Records: `SCOUT.md`, `GATE.md`, `REVIEW_TRIAGE.md`, `STATEMENT_SHEET.md`,
`LAYER13_COMPARISON.md`, `reviews/`, `lean/`.

## 1. Build and axioms

Pin `6ee71c9` (repo `lean/`, Lean 4.33.1, Mathlib `0df444a360`), 23 declarations in
`TIV4/Basic.lean` (382 lines) plus `TIV4/Axioms.lean`.

```
lake build                 # clean rebuild from an empty .lake/build
  ✔ [8708/8708] Build completed successfully (8708 jobs), exit 0
lake env lean TIV4/Axioms.lean
  23 × #print axioms
```

Axiom report: 8 declarations on `[propext, Classical.choice, Quot.sound]`, 4 on
`[propext, Quot.sound]`, 3 on `[propext]`, 8 on no axioms. No other axiom appears; no `sorry`,
`admit` or `native_decide` anywhere in the tree (`grep` clean). `BUILD.log` and `AXIOMS.log` are
in `lean/`.

## 2. Gate and tamper

Planted defects, each on a copy of the pinned tree, each expected to fail:

| probe | change | result |
|---|---|---|
| G1 conclusion mutation (`Kp2_eq`) | `+ s³` → `− s³` | build fails |
| G2 numeral mutation (`q25_numbers`) | `Kp2 5 = 13146` → `13147` | `decide` fails |
| G3 hypothesis ablation (`char_p`) | removed `hp : 3 ≤ p` | build fails |
| G4 list mutation (`survivors_eq`) | removed `(2,5,287)` | `decide` fails |
| G5 contradiction probe | appended `theorem : (1:Nat) = 2 := by decide` | build fails |

5/5 rejected. The pristine tree builds; there is no unused-hypothesis or shadowing warning in the
build log.

## 3. Definition bridges (layer 10)

The Lean statements are in doubled units. The bridge is explicit:
`m2 s = (s−1)²`, `n2 s = s²+1`, `Kp2 s = (s⁴+1)(s²−s+1)`, `Km2 s = (s−1)²(s²+1)(s²+s+1)`, and
`double_injective : 2x = 2y → x = y` converts every doubled identity back to the paper's. The
group order is bridged by `pgammaL39_order : 2·9³(9²−1)(9³−1) = 84913920` and
`q9_incidence_numbers : 91·81 = 7371 ∧ 84913920/11520 = 7371 ∧ 84913920/11232 = 7560`. The
remaining unbridged notions are geometric (point, line, plane, collineation, spread), and the
paper says they are not formalised.

## 4. Recomputation (what was run here, and what was not)

All from the supplement, on this machine or jack, on 2026-12-04.

| item | command | result |
|---|---|---|
| Table 3, all ten classes | `code/test_pg9.py`-style orbit run over the ten representatives | fixed points/lines and point/line orbits reproduced for every row; the three order-3 rows give fixed lines 172/91/10 and line orbits 2602/2548/2494 (these were missing and are now in the table) |
| 3-ranks | `code/rank39.py` | PG(2,9): 37 (kernel 54); PG(3,9): 590 (kernel 230), 101 s |
| order 41 | `computation_A/verify_p41.py` | 142 distinct line-count vectors, 77 520 unions tested, 0 valid |
| order 7 at q=25 | `q25/v3/order7_proof/run_o7.sh` | rank 16 over F5; two independent enumerations both 199 299; 2 163 classes; CP-SAT all 2 163 INFEASIBLE; CaDiCaL all 2 163 UNSAT (243.5 s); unital control found |
| order 43 at q=49 | `q25/v3/other_q/recheck49.py` | reversed pivots: 95 projected solutions; CaDiCaL: 95/95 UNSAT |
| Computation B fast checks | `scripts/setup.sh` + `scripts/quick_check.sh` | geometry self-tests pass; 10 planar classes with the stabiliser orders of Table 2; 9 Baer fixed parts; no order-7 invariant 35-set; 5c and 41 infeasible |
| class totals | `invariant_counts` (kernel) and direct sum | 24012, 7452, 9 634 464, 61 827 948 |

The full Computation A and Computation B suites were **not** re-run end to end: the solver
versions and the PG(3,9) models are as supplied. The DRAT certificates of the smaller Computation
A runs were checked in the original session and deleted; `sat_inv.py` regenerates them, but no
certificate is deposited. The order-31 and order-13 models at q=25 were not re-run (undecided in
any case). The q=49 model was not rebuilt; its projected enumeration and all 95 lifts were
re-checked.

## 5. Name and line anchors (layer 11)

`check_paper_format.py PAPER.md --final --pdf paper.pdf --lean-tree lean` reports no anchor
failure: every `File.lean` mention exists, every backticked Lean name resolves, and every display
block is a verbatim extract. The paper's Lean names are the pinned names (`Kp2_eq`, `Km2_eq`,
`standard_eq`, `planar_sizes`, `char_p`, `singer`, `survivors_eq`, `baer_identity`,
`invariant_counts`, `q9_incidence_numbers`).

## 6. Prose versus code (layer 12)

`STATEMENT_SHEET.md` gives the row-by-row verdict. No Lean declaration is stronger than the
sentence it is attached to. Three places where the paper is deliberately weaker than a possible
formalisation are recorded: Theorem B(4)'s "no value of c is excluded" (local, not global),
Theorem C's classification (recomputed, not formalised), and Theorem D (computational).

## 7. Blind re-statement and comparison (layer 13 — a gate)

Writer: Argon (Gemini-class), given only the paper's prose for nine arithmetic claims and no Lean.
Comparator: Astra, given the blind statements and the pinned signatures. Reports:
`reviews/LAYER13_BLIND_ARGON.md`, `reviews/LAYER13_COMPARATOR_ASTRA.md`,
`reviews/LAYER13_COMPARATOR_ASTRA_L9.md`; summary `LAYER13_COMPARISON.md`.

Outcome: 3 IDENTICAL (L1 sizes, L3 planar factorisation, L5 spread contradiction), 2
STRONGER-by-domain (L4 residue, L6 divisibility — the blind writer quantified over all integers,
the Lean over naturals), 3 DIFFERENT in shape but not in content (L2, L7, L8: the blind statement
assumes the counting equations or states membership instead of the ordered list), 1 WEAKER (L9,
the group order was a numeral until `pgammaL39_order` and `q9_incidence_numbers` were added; the
comparison then closed as WEAKER only because the Lean statement checks the arithmetic from
84913920). No blind statement was false; the only false sentence was a slip in the blind writer's
explanatory prose about a division, not in the Lean.

## 8. Review record

24 raw reports from three models (8 parts each) in `reviews/`; every finding in
`REVIEW_TRIAGE.md` (0 blockers, 14 MAJOR, 2 of them reviewer errors recorded with the correct
arithmetic). A blind fresh-model re-review (Opus 5.5, 7+ parts) is in `reviews/raw_fresh_*.md`;
Astra's second report is `reviews/REVIEW_ASTRA_ROUND2.md`. The paper's AI paragraph omits the
hand-check clause because Josh has not confirmed a hand check for this paper; this is the one
deliberate `check_paper_format.py` failure (the canonical sentence "The author reviewed the paper,
checked each numbered statement … by hand" is absent, as the rule requires when the clause is not
true).

## 9. Format gate

```
python3 check_paper_format.py PAPER.md --final --pdf paper.pdf --lean-tree lean
  ok no version token; ok abstract 214 words; ok 13 numbered sections; ok 19 references;
  ok 23 pages; ok anchors and Lean names; WARN title length; WARN title does not say "in Lean 4";
  FAIL title block absent (deliberate: preamble removed at Josh's request, 2026-12-05)
  FAIL pin not named in a title block (same cause)
  FAIL AI paragraph (deliberate, §8 above)
```

The two WARNs are accepted: the title is the mathematics and the paper is not a formalisation
paper (the Lean tree checks the arithmetic core only). The title-block failures are deliberate:
Josh asked on 2026-12-05 for the preamble between the date and the abstract to be taken out, and it
was removed whole rather than shortened, so no `*Final version, YYYY-MM-DD.*` block remains. The
pinned commit is still named in §10 and §11 and in this record. Rebuild after the removal:
xelatex twice, no missing glyphs, 23 pages, PDF sha256
`104696f4316b70c22077416b1ece7e32dbc1c4b329752ad9e408102267d9817a`; page 1 carries the title,
author, date and abstract only.

After the repository was published, §10 gained the repository URL at Josh's request (the link only;
the pin sentence is otherwise unchanged). The rebuild is recorded in `CHANGE_LOG.md` §11: 23 pages,
no missing glyphs, PDF sha256
`b11619f9718a3ac25222cdd36d488b1ad01e25685a5028c0c96ed8353f74e61a`, checker unchanged at the same
three deliberate failures.

## 10. Layer map, 1–15

The house ladder is the twelve layers of `AFM/AUDIT_INVENTORY.md` plus layers 13–15 added on
Paper A. This table says where each one is in this record; it was assembled on 2026-12-05 after
the requester asked whether all fifteen had been done, and it exposed two that had been done in
substance but not written up as layers — they are §11 below.

| layer | check | status | where |
|---|---|---|---|
| 1 | gate / clean build | done | §1: 8 708 jobs, exit 0 (`lean/BUILD.log`) |
| 2 | tamper suite | done | §2: G1–G5, 5/5 rejected (`lean/check.sh`, logs in the run record) |
| 3 | axiom audit | done | §1: 23 declarations printed, only propext / Classical.choice / Quot.sound (`lean/AXIOMS.log`) |
| 4 | conclusion mutations | done | §2: G1 (`Kp2_eq` sign), G2 (`q25_numbers` numeral), G4 (`survivors_eq` list) |
| 5 | contradiction probe | done | §2: G5 |
| 6 | hypothesis ablation | done | §2: G3 (`char_p` drops `3 ≤ p`) |
| 7 | unused-variable linter | done | §1: build log has 0 warnings; no linter `set_option` disables one |
| 8 | satisfiability of hypotheses | done | every universally quantified statement has its hypotheses instantiated by a computed object (the q = 9 enumeration `survivors_eq`, the q = 25/49 number rows, `char_p` at p = 3), so no hypothesis set is empty; G5 is the contradiction probe and finds none. No separate certificate file is claimed. |
| 9 | definition-bridge inventory | done | §3: doubled units with `double_injective`, group-order bridges; unbridged notions listed |
| 10 | bridge lemmas | done | §3 (same); the paper's §10 names what is not bridged |
| 11 | name / line anchors | done | §5: `check_paper_format.py --lean-tree` — every name and anchor resolves |
| 12 | prose versus code | done | §6 and `STATEMENT_SHEET.md` (39 statements) |
| 13 | blind re-statement and comparison | done | §7, `LAYER13_COMPARISON.md` (Argon blind, Astra comparator ×2) |
| 14 | independent restatement audit (declaration → prose) | done 2026-12-05 | §11, `LAYER14_RESTATEMENT_AUDIT.md` (Opus 5.5, 37 of 39 declarations) |
| 15 | claim-by-claim comparison with the literature | done 2026-12-05 | §11, `LAYER15_CLAIMS.md` (17 claims, evidence levels) |

## 11. Layers 14 and 15 (2026-12-05)

**Layer 14.** An auditor that wrote neither the paper nor the Lean (Claude Opus 5.5), given the
paper's prose and the declarations and nothing else, read 37 of the 39 declarations against the
sentences they are attached to: 20 SAME, 12 NARROWER, 1 STRONGER, 1 DIFFERENT, 3 ORPHAN (support
code). No declaration overstates the paper and none is false. Six findings, all documentation or
granularity, all dispositioned in `LAYER14_RESTATEMENT_AUDIT.md`; the one a reader of the tree
would trip over — the docstrings number statements by the v4 draft — is answered by a mapping
table added to `lean/PIN.md`, the tree itself being left at its pin.

**Layer 15.** Every claim the paper makes was put against the nearest prior work with the exact
words where the source could be read, and an evidence level for each row:
`LAYER15_CLAIMS.md`. One `EXISTS-FULL` (sizes and plane sections: Tallini Scafati via
Innamorati–Zuanni 2018, Result 2.1(3), re-read today), one `EXISTS-FULL` for the planar
classification (Penttila–Royle 1995, read second-hand through Marshall's `LITERATURE-CHECK.md`
§1.4), one `EXISTS-FULL` implied (Theorem D, Marshall 2026), six `EXISTS-PARTIAL`, and eight
`NONE-FOUND` — the six collineation restrictions and the two exclusions at q = 25 and q = 49. The
priority sentence in §12 survives the audit; the gaps (Tallini originals not read, PR95 closed,
nothing on collineation groups anywhere) are stated in the layer-15 file and were already stated
in `SCOUT.md` §4 and in the paper.

## 12. Erratum v1.0.2: order-13 open list (2026-12-27)

A text-only correction to §6 and §13: §6 now lists the five order-13 subgroup classes of
PΓL(4,25) (spread type, Q⊕1⊕1, Q1⊕Qb for b = 2, 3, 5) and marks the three Q1⊕Qb types open,
and §13's parenthetical reads "(types Q⊕1⊕1 and Q1⊕Qb, b = 2, 3, 5)". No theorem, proof or
computation changed; no Lean file changed and nothing was re-run. Rebuilt with xelatex twice:
23 pages, no missing glyphs, PDF sha256
`f5ddd02a8bb73770bc6c46bb47a7d2b1a50dea30c1be8e43b01f581a97540d66`; `PAPER.md` regenerated from
`paper.tex`. `check_paper_format.py PAPER.md --final --pdf paper.pdf --lean-tree .` reports the
same two accepted warnings and the same deliberate failures as §9 and nothing else. The deposit
was rebuilt (294 hashed files) and `sha256sum -c SHA256SUMS` passes 294/294 from a fresh unpack;
the Lean tree is untouched at the pin.
