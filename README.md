# Symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square

Lean 4 / Mathlib development, verification record and prior-art search accompanying the paper
`paper.pdf` (LaTeX source `paper.tex`, markdown source `PAPER.md`).

**v1.0.0 (2026-12-05).** A non-trivial set of points of PG(3,q) meeting every line in one of two
sizes exists only if q = s² is an odd square, and then it has type (m, m+s) with m = (s−1)²/2; the
two sizes and the two plane-section sizes are classical (Tallini Scafati). The paper restricts the
collineations that can fix such a set — elements of order p = char F_q, fixed-point-free elements of
spread type, and elements of odd prime order dividing q²+1 (Theorem A); Singer-type elements on an
invariant plane, homologies of odd prime order, and Baer involutions (Theorem B). For q = 25 it
excludes a collineation of order 7 by an exhaustive search on an invariant plane section, reduced
mod 5 in a quotient of a Singer group; the same method excludes order 43 for q = 49. For q = 9 it
re-derives the plane-section classification (Theorem C) and the triviality of the stabiliser in
PΓL(4,9) for sets of type (2,5) (Theorem D). The prior-art gate reframed the paper: the sizes and
plane sections are Tallini Scafati's, the planar classification is Penttila–Royle's, and non-existence
at q = 9 is Marshall's, so the paper claims only the collineation restrictions and the q = 25, q = 49
exclusions. `SCOUT.md` and `GATE.md` record that decision.

What is formalised in Lean is the arithmetic core, not the geometry: for general odd square q the
closed forms of the two sizes and the two plane-section sizes, the residue m ≡ n ≡ ½ (mod p) behind
Theorem A(1), the spread computations of Theorem A(2) and the divisibility argument of Theorem A(3);
for q = 9 the parameter enumeration of Proposition 3, the quadratics, the Table 2 numbers, the
congruences of Lemma 22, the size formulas of Lemmas 25–26, the Baer counting identity, and the
orbit–stabiliser arithmetic of Proposition 16 and Theorem C, with |PΓL(3,9)| = 84 913 920 checked
from 2·9³(9²−1)(9³−1) and the incidence counts 91·81 = 7371 and |PΓL|/11232 = 7560. The geometric
reductions — invariant lines and planes, spreads, fixed points, the classification of prime-order
collineations, the SAT computations — are not formalised, and `STATEMENT_SHEET.md` says so for every
numbered statement. The tree is 23 declarations in `TIV4/Basic.lean`, with no `sorry`, `admit` or
`native_decide` and only the three standard axioms.

## Layout

| path | what it is |
|---|---|
| `TIV4/Basic.lean` | the arithmetic core, 23 declarations |
| `TIV4/Axioms.lean` | the axiom print for every declaration |
| `TIV4.lean`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` | the development and its pin |
| `PIN.md` | toolchain, Mathlib revision, job count, axiom line, pin, docstring/numbering map |
| `RECEIPT.txt` | the completion receipt: pin, build, axioms, SHA-256 of the Lean sources |
| `check.sh` | builds, prints the axioms, and rejects `sorry`/`admit`/`native_decide` |
| `paper.pdf`, `paper.tex`, `PAPER.md` | the paper (23 pp) and its sources |
| `make_paper_md.py` | regenerates `PAPER.md` from `paper.tex` (pandoc) |
| `SCOUT.md` | the nine-source novelty search, verdict row per claim |
| `GATE.md` | the frozen 20-row prior-art gate, decision REFRAME |
| `REVIEW_TRIAGE.md` | every finding of the three-model review and the blind re-review, with dispositions |
| `STATEMENT_SHEET.md` | every numbered statement against the Lean tree (FULL / NARROWER / NONE) |
| `LAYER13_COMPARISON.md` | the blind re-statement and its comparison |
| `LAYER14_RESTATEMENT_AUDIT.md` | the independent audit of 37 declarations against the prose |
| `LAYER15_CLAIMS.md` | 17 claims against the literature, with exact words and evidence levels |
| `VERIFICATION.md` | every gate, its command and its observed output; what was and was not re-run |
| `CHANGE_LOG.md` | what changed from the author's draft v4 and why |
| `reviews/` | the raw reports: Astra, Opus, Argon (eight parts each), the blind re-review, and the prompts |
| `supplement/` | the author's `pg39-supplement-v4` tree (code, data, logs, the Lean 4.25 file) |
| `scout/raw/` | the raw search responses quoted in `SCOUT.md` |

The paper refers to the formalisation as the tree `lean/`; in this repository the pinned Lean tree is
at the root, and the same files appear under `lean/` in the deposit.

## Build and check

Requires [elan](https://github.com/leanprover/elan) with `leanprover/lean4:v4.33.1` and Mathlib at
`0df444a360` (see `PIN.md`).

```
lake exe cache get && lake build
./check.sh
```

The recorded build was 8 708 jobs, exit 0, on a machine with a prebuilt Mathlib at the same pin.
`check.sh` reproduces `BUILD.log` and `AXIOMS.log` and rejects forbidden constructs.

## Deposit

The self-verifying deposit (`Paper-TIV4-deposit.zip`, release asset) contains
the paper, all records, the reviews, the Lean tree at the pin and the supplement; `sha256sum -c
SHA256SUMS` verifies from its own unpack.

## Status

Published at v1.0.2 on 2026-12-27; v1.0.2 is the text-only erratum that adds the missing order-13
types to §6 and §13 (`CHANGE_LOG.md` §12). The paper is CC BY 4.0, the Lean code Apache 2.0.
Zenodo/DOI is the author's separate step.
