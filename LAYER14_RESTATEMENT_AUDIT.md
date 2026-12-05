# LAYER 14 — independent restatement audit

Pin `6ee71c9` (Lean 4.33.1, Mathlib `0df444a360`), `TIV4/Basic.lean`; paper
`PAPER.md` of 2026-12-05 (preamble removed; the prose sections are unchanged from the
2026-12-04 hand-back). Audit date 2026-12-05.

## What this layer asks

Layers 1–9 show that the proofs are accepted, the axioms are standard and the hypotheses are
used. Layer 12 (the statement sheet) walks from the paper to the tree, statement by statement.
Layer 14 walks the other way: for each declaration, **does the Lean statement say what the paper
says where it is attached** — not whether it is true, and not whether it is proved well. It is done
by an auditor that wrote neither the paper nor the Lean and saw neither this paper's statement
sheet nor its review record.

Instrument: **Claude Opus 5.5** (`claude-opus-5-5`), three dispatches in parallel plus one
follow-up for two declarations a token limit cut from the first pass. The prompt carried the
paper's prose (§§2–5, 7–8) and the declarations verbatim, nothing else. The conventions declared
to it: sizes stored doubled, `decide` for finite enumerations, and the verdict scale
SAME / NARROWER / STRONGER / DIFFERENT / ORPHAN. Raw answers:
`reviews/LAYER14_AUDITOR_OPUS55_general-q.md`, `..._q9-parameters.md`,
`..._q9-parameters-2.md`, `..._q9-counts.md`. The model is from the same family as the round-2
fresh reader, but the task is different and it was given no review, no statement sheet and no
comparison file.

## Verdicts

37 of the tree's 39 declarations were put under audit; the two not sent (`sq_pos'`, `pos4`) are
one-line positivity helpers used inside `spread_contradiction` and are trivially true
(`x > 0 → x² > 0`, `2 ≤ s → 0 < s⁴+1`).

| group | declarations | SAME | NARROWER | STRONGER | DIFFERENT | ORPHAN |
|---|---|---|---|---|---|---|
| general q (Theorem A arithmetic) | 19 | 15 | 2 | 0 | 0 | 2 |
| q = 9 parameters | 7 | 4 | 3 | 0 | 0 | 0 |
| q = 9 counts, Baer, group order | 9 | 1 | 6 | 1 | 0 | 1 |
| q = 9 residues and involution sizes | 2 | 0 | 1 | 0 | 1 | 0 |
| **total** | **37** | **20** | **12** | **1** | **1** | **3** |

No declaration is false, and none claims more than the paper in a way that matters. The
`NARROWER` rows are the expected ones: the tree proves the arithmetic a geometric step reduces to
and leaves the geometry to the prose (that is what §10 of the paper says). The three `ORPHAN`s are
support code (`IsPrime`, `euclid`, `double_injective`), each correct and each needed.

## Findings and dispositions

| id | finding | severity | disposition |
|---|---|---|---|
| L14-F1 | The docstrings number statements by the **v4 draft**, not the final paper: "Lemma 2.1" (final Lemma 1), "Proposition 2.3" (Prop. 3), "Proposition 6.3" (Prop. 16), "Table 1" for entries of the paper's Table 2. No paper sentence depends on these numbers — the paper cites declarations by name — but a reader of the tree is sent to the wrong place. | NIT (documentation) | **Recorded, mapping added to `lean/PIN.md`.** The tree is not edited: a comment-only edit would change the tree under a pin already quoted by the paper, and the pin's identity is its content (RECEIPT sha256). The mapping fixes the reader's end. |
| L14-F2 | `involution_sizes` bundles the four arithmetic instances (365−3\|A\|, 182+3\|A\| at \|A\| = 26, 35) and the biaxial evaluations, incl. (5,2)→287, which the paper does not list. It is not Lemma 25 or 26 as stated; it is the arithmetic those lemmas reduce to, plus one symmetric case. | MINOR (record) | **Recorded.** `STATEMENT_SHEET.md` already lists Lemmas 25–26 as NONE, so the paper claims nothing from this declaration. The symmetric case (5,2) is true. No text change. |
| L14-F3 | `baer_consequence` is **stronger** in the 260 branch: it proves `b = 0 ∨ b ≥ 10`, where the paper (Lemma 27) says `b ∈ {0,1}` or `b ≥ 9`. `b = 1` and `b = 9` are excluded, and indeed Prop. 28 lists `b = 9, 27` as admissible with size 287 only. | MINOR (record) | **Recorded, no change.** The Lean is right and sharper; the paper's union is the weaker, cleaner statement it needs. Adding the sharper form would be a mathematical change made after review, for no gain. |
| L14-F4 | `congruences_q9` proves `260 % 41 ≠ 0` where the paper prints `260 ≡ 14 (mod 41)`. The eleven other residues match exactly, and `287 % 5 ≠ 0` is an unstated step behind Lemma 24's "5 \| \|K\|". | NIT | **Recorded.** `260 = 6·41 + 14` by hand; the printed residue is right and the Lean assertion is true but weaker. No text change. |
| L14-F5 | `invariant_counts` and `q9_incidence_numbers` use `Nat` floor division; exactness (`% = 0`) is asserted for the two central quotients (7371, 7560) but not for every term. All terms are in fact exact, so the floor sums equal the rational sums. | NIT | **Recorded.** The sums 24012, 7452, 9 634 464, 61 827 948 were re-derived by direct sum in `VERIFICATION.md` §4; the auditor re-derived them independently and agrees. |
| L14-F6 | `q9_numbers` omits the Cameron–Liebler row (32, 41) that `q25_numbers` and `q49_numbers` carry, so the three rows of Table 1 are not checked uniformly. | NIT | **Recorded.** The CL parameters at q = 9 are `invariant_counts`' concern (Table 2, 2912 = 32·91); no paper claim depends on the missing row. |

Nothing found in this layer required a change to the paper. That is the layer's verdict: the tree
does not overstate what the paper says, and the mismatches are in the tree's own comments and in
the granularity of three arithmetic bundles.

## What this layer does not establish

It does not check the proofs, only the statements against the prose. It shares with every other
layer the interpretation gap in the geometric notions (point, line, plane, collineation, spread),
none of which is formalised; and it is a single model's reading, not a proof. Its agreement with
layer 13 (blind re-statement, different model, different task) is the cross-check that matters.
