# REVIEW_TRIAGE — three-model review of draft v4

Date: 2026-12-04. Draft reviewed: `supplement/pg39-supplement/paper.tex` (v4, 4 December 2026),
in eight parts (P1 introduction; P2 §2 parameters at q=9; P3 §§3–4 general q; P4 §5 q=25;
P5 §6 planar; P6 §7 prime orders; P7 §8 computations; P8 §§9–10 and references).

Models: **Astra** `genspark-llm-proxy/gpt-6.2-astra`; **Opus** `genspark-llm-proxy/claude-opus-4-5`;
**Argon** `genspark-gemini-proxy/gemini-4-argon` (`generateContent`, `thinkingBudget` 8000,
`maxOutputTokens` 20000). Raw reports: `reviews/raw_<model>_p<k>.md`, 24 files. Prompts and runner:
`reviews/run_reviews.py`.

**Totals.** 146 rows parsed: 0 BLOCKER, 14 MAJOR, the rest MINOR/NIT or explicit self-checks that
found no error. No reviewer found a mathematical error in a theorem statement. The MAJOR rows are
one attribution problem (three reviewers), one garbled proof, one scope overclaim, and two
arithmetic claims that turned out to be reviewer errors (below). Every row is dispositioned;
`APPLIED` means the text changed, `REJECTED` means the finding is wrong and the check is recorded,
`NO CHANGE` means the point is already correct or is a style preference.

| id | source | location | sev | finding | disposition |
|---|---|---|---|---|---|
| T1 | Opus P1.1; Argon P1.1; Astra P1.1 | Theorem A | MAJOR | Sizes and plane sections appear as new results of the paper | **APPLIED.** A sentence before Theorem A now says they are Tallini Scafati's and that (1)–(3) are the new content; the abstract says "the two possible sizes and the two plane-section sizes are classical"; §1.3 repeats it; Table 1 is labelled a specialisation. |
| T2 | Argon P1.2; Astra P1.2; Opus P8.6; Astra P5.1 | Theorem C | MAJOR | The planar classification is presented as a paper theorem rather than Penttila–Royle's | **APPLIED.** Theorem C is now "a recomputation of Penttila and Royle [14, Tables 6–7]", cites PR95 directly in the statement, and §12 says the class list and stabiliser orders are theirs. The totals and element data remain ours. |
| T3 | Opus P3.1 | Proof of Theorem A(3) | MAJOR | The printed chain $s^4+1=(s-1)c_1+2=\dots$ does not prove $r\nmid$ each factor and is garbled | **APPLIED.** Rewritten as four cases: $r\mid s\pm1$ gives $s^4+1\equiv2$; $r\mid s^2+1$ gives $s^4+1\equiv2$; $r\mid s^2+s+1$ gives $r\mid s+1$ and then $r\mid1$. The Lean declaration `singer` proves exactly this. |
| T4 | Astra P3.1 | Theorem B(4) | MAJOR | "Every value of $c$ can occur" is a global realisation claim the counting does not give | **APPLIED.** Now "the pair count on a single line excludes no value of $c$; we do not claim that every value is realised by a global $K$." |
| T5 | Opus P8.11; Astra P8.6 | Prop. 10.1, dimension 131 | MAJOR | The affine-space claim is not derived | **APPLIED.** Now "a modular relaxation that is either empty or an affine space of dimension 131 (648 free coordinates, 517 independent conditions); the binary part is not solved." |
| T6 | Opus P5.7 | Prop. 6.3, homology total | MAJOR | Reviewer recomputed $11520\sum h/|{\rm Stab}|=22428$, not 24012 | **REJECTED.** The reviewer's own sum repeats $11/80$ and omits $11/40$: the nine terms are $5/16+11/80+1/2+5/16+1/16+11/40+5/32+5/32+11/64=667/320$ and $11520\cdot667/320=24012$. The arithmetic is kernel-checked in `invariant_counts`. No change. |
| T7 | Opus P4.6 | Order 31, "8+5[P0∈K] of 21 classes" | MAJOR | Reviewer got a non-integral 13-line count | **REJECTED.** The reviewer used $q^2+1=626$ lines through $P_0$ and $6572$ incidences; a point of $\PG(3,q)$ lies on $q^2+q+1=651$ lines and $\sum_{\ell\ni P_0}|K\cap\ell|=|K|+650[P_0\in K]$. With 13 13-classes and 8 8-classes: $403\cdot13+248\cdot8=7223=6573+650$. Consistent. No change. |
| T8 | Argon P6.3 | Prop. 7.11 plane parity | MAJOR | Reviewer says $N_{\rm odd}(\pi)=x+3$ is impossible and the parity pairing is swapped | **REJECTED.** $\pi$ is a plane of $B=\PG(2,3)$: 13 points, 4 lines per point, so $\sum_\ell|X\cap\ell|=4x$ is even and $N_{\rm odd}$ is always even; hence $N_{\rm odd}=x$ forces $x$ even (26-plane) and $N_{\rm odd}=x+3$ forces $x$ odd (35-plane), exactly as printed. The reviewer used 13 lines per point (PG(2,9)). No change. |
| T9 | Astra P7.1; Argon P7.1; Opus P7.1 | §8, "share no code" | MAJOR | Shared geometry modules would make the independence claim false | **REJECTED (premise), wording tightened.** The reviewer prompt asserted shared modules; the supplement has none: `computation_A/geom.py` and `code/pg9.py` are different files with different implementations. The text now says what is shared (the standard encoding $a+3b$) and what is not (field, incidence, orbit models, drivers). |
| T10 | Opus P1.4; Argon P1.3 | "A search of arXiv, Zenodo and GitHub" | MINOR | Unverifiable and omits zbMATH/MathSciNet | **APPLIED.** Now "the sources listed in Section 12"; §12 lists arXiv, zbMATH, Crossref, Semantic Scholar, Zenodo, Hexagon, GitHub, atlas-lean/Mathlib and web. |
| T11 | Opus P2.3 | Prop. 2.3, (0,3) exclusion | MINOR | The second-kind plane must be justified before $(n-m)\mid9$ | **NO CHANGE.** Lemma 2.2 already proves at least one plane is of the second kind (last sentence), and the proof cites it. |
| T12 | Opus P2.12 | Lemma 2.7, "full weight" | NIT | Conventions of the incidence matrix unclear | **NO CHANGE.** "point–line incidence matrix" is standard and the line-sum computation is given. |
| T13 | Astra P2.1 | Cor. 2.4 | NIT | $9h-|K|$ are the restricted eigenvalues, not all | **APPLIED.** "restricted eigenvalues ... (and valency $8|K|$)". |
| T14 | Opus P3.2–3.5 | Theorem B(2)–(4) steps | MINOR | Several one-line justifications are thin | **APPLIED (part).** B(2) now says why the action lies in a Singer cycle; B(4)'s scope is fixed (T4); the $c\le s+1\le m$ inequality is in the text. The $\Lambda$ derivation already carries the $-q[P_0\in K]$ correction; Astra P3.2 confirmed it. |
| T15 | Astra P3.3 | Remark 4.1 | MINOR | The two examples do not prove "not a few configurations" | **APPLIED.** Now says the conditions leave both size branches open at $s=5$ and do not reduce the case. |
| T16 | Astra P3.4 | Remark 3.3 | NIT | A line is not itself a Baer subline | **APPLIED.** "every line meets exactly one member of the partition in a Baer subline." |
| T17 | Opus P4.1–4.5, P4.7–4.16 | §5 arithmetic | MINOR | Reviewer checks | **NO CHANGE** for the checks that passed (prime list, 52/1302 orbits, $21\cdot31=651$, $203490$, normaliser orders 63/126). Astra P4.4's 505-variable and m0 wording applied (T18). |
| T18 | Astra P4.3–4.4 | §5 order 31 and 13 | NIT | "505 free variables" and "$m_0$ is a 13-line" wording | **APPLIED.** "505 outside $\pi_0$, 504 free once the size is fixed"; "$m_0$ is a 13-line and $K\cap m_0$ is one of its two orbits." |
| T19 | Astra P4.1–4.2 | Prop. 5.1 and order 313 | MAJOR (auditability) | The enumeration and non-lift are reported, not independently checkable in the text | **APPLIED (record).** §11 now records the re-run: rank 16, two independent enumerations both 199299, 2163 classes, all lifts infeasible by CP-SAT and by CaDiCaL; the order-313 matrix is named in the text (`q25/sym25.py`). |
| T20 | Opus P5.4, P5.8 | Table 2 / Prop. 6.3 | MAJOR | Reviewer's own arithmetic | **REJECTED.** Row sums and the Baer total 7452 check; the homology total is T6. Reviewers' "MAJOR" labels came from their own slips, not the paper. |
| T21 | Opus P5.11, P5.13 | Prop. 6.3 orbits, Remark 6.2 | MINOR | Cannot verify 19/6 orbits or 2940/2562 | **NO CHANGE.** Both are computation outputs recorded in the supplement (`orbitcheck.py`, `masscheck.py`); the paper cites them. Astra P5.2 confirmed the aggregate check $180\cdot2940+72\cdot2562=11520\cdot26\cdot21(1/26+1/16+1/80)$; the blocking-scope sentence was added (T22). |
| T22 | Astra P5.2 | Theorem C method | MINOR | Blocking scope across instances | **APPLIED.** "Each image is excluded by a blocking clause computed in the current instance ... known classes are re-blocked under the new normal form, and outputs are deduplicated across instances." |
| T23 | Opus P6.1–6.14 | §7 | MINOR | Checks, one false start on order-5 bijectivity withdrawn by the reviewer | **NO CHANGE** except Table 3 (T24) and Cor. 7.6 (T25). |
| T24 | Astra P6.1; Argon P6.1; Opus P6.1 | Table 3, order 3 | MINOR | Fixed lines and line orbits missing; "fixed" undefined | **APPLIED.** Filled with the recomputed values 172/91/10 fixed lines and 2602/2548/2494 line orbits; caption defines pointwise fixed and the type order. Astra's values were right; Argon's (910/82/91) were not. |
| T25 | Argon P6.2 | Cor. 7.6 | MINOR | "$2^{13}$ unions" overstates the search | **APPLIED.** "$\binom{13}{5}=1287$ unions of five orbits (there are 13 orbits of size 7)." |
| T26 | Astra P6.2 | Lemmas 7.8–7.9 | MINOR | Says the whole line rather than $K\cap$ line | **APPLIED.** Both lemmas now say "$K\cap CQ$" / "$K\cap PQ$". |
| T27 | Astra P6.3 | Lemma 7.10 | MINOR | "Two such lines meet in a point of B" omits skew | **APPLIED.** "if they meet, they meet in a fixed point, hence in B (they may also be skew)". |
| T28 | Astra P6.4 | Prop. 7.11 | MINOR | Counts are pre-filter | **APPLIED.** The plane filter and the global identity are described, and "before filtering" is said. |
| T29 | Argon P4.1 | §5 prime list | MINOR | Reviewer suspected 41 missing, then withdrew | **NO CHANGE.** The list is complete. |
| T30 | Argon P4.2 | Prop. 5.1 circulant | NIT | Sign convention of $A$ | **NO CHANGE.** $A_{t,k}$ counts $d\equiv k-t$; rank and solution count unaffected, as the reviewer notes. |
| T31 | Opus P7.2–7.9; Argon P7.2–7.4; Astra P7.2–7.5 | §8 description | MINOR | E1 "minimal", E3 encoding, 2a "five classes", 2d 5+8, 41 as control, "both computations report" | **APPLIED.** All six: E1 called a layered partial-sum CNF; E3 described per line with exact low-weight assignments; 2a's five are "orbits of marked sections"; 2d's 5+8 derived and 11/13 DRAT stated, $b=1$ separate; the 41 enumeration is called an exclusion check; the Results paragraph now says each class is excluded by the named route. |
| T32 | Opus P7.7; Astra P8.4 | DRAT retention | MAJOR | A DRAT claim without retained proofs is weaker than it reads | **APPLIED.** "the proof files (48–133 MB each) were deleted after checking and are not in the supplement, but `sat_inv.py` regenerates and re-checks them. Not every run has a DRAT certificate; the dagger marks those that do." Also in §1.3 and §11. |
| T33 | Opus P7.9 | 2a positive control | MINOR | The seeded Hermitian is a weak control | **NO CHANGE.** The seeded run is described as a seeded run, and the unseeded timeout is reported; A's 2a has its own 27+35 subcase computation. |
| T34 | Opus P8.1 | "Lean 4.25" | MAJOR | Reviewer doubts Lean 4.25 exists | **REJECTED.** The reviewer's release knowledge is stale; the supplement's `lean-toolchain` is 4.25.0 and the file compiles. Our pinned tree is Lean 4.33.1 with Mathlib `0df444a360`, and §10 states that. |
| T35 | Opus P8.2; Astra P8.1–8.2 | §9 scope and reproducibility | MAJOR | "The arithmetic content is formalised" reads broader than the checklist; build/axiom claims unverifiable | **APPLIED.** §10 is rewritten around the pinned tree, its 21 declarations, the 8708-job build, the axiom print, and an explicit list of what is not formalised. The supplement's 4.25 file is mentioned as included and compiling. |
| T36 | Opus P8.7 | PG(4,q) claim | MAJOR | A self-citation carries a load-bearing reduction | **APPLIED.** "under the hypotheses of [1, Thm. C]" and a sentence separating the solid-section corollary from a classification of arbitrary CL classes. |
| T37 | Opus P8.16 | Marshall citation | MAJOR | Unrefereed source needs a stable identifier and access date | **PARTIAL.** DOI and repository are in the reference and "(not peer reviewed)" is stated; no access date is needed for a DOI. The text now cites Marshall's `LITERATURE-CHECK.md` for the PR95 comparison. |
| T38 | Astra P8.3; Argon P8.1 | "third route" | MINOR | An unfinished search is not a third proof | **APPLIED.** "a proposed third route, not a completed one." |
| T39 | Astra P8.7; Opus P8.14–8.15 | References | MINOR | Bibliographic checks | **VERIFIED.** Gavrilyuk–Matkin J. Combin. Des. 26 (2018) 563–580; KLPR Des. Codes Cryptogr. 93 (2025) 359–372; Marshall DOI 10.5281/zenodo.24451165; PR95 Des. Codes Cryptogr. 6 (1995) 229–245; Zuanni J. Geom. 108 (2017) 1137–1155 (Crossref). |
| T40 | Opus P8.12 | 28-minute experiment | NIT | Solver unnamed | **NO CHANGE.** The sentence says "a first SAT experiment"; naming the solver of an abandoned run adds nothing. |
| T41 | All P3/P5/P6 self-checks | — | — | Reviewers' "no error" rows on Table 2 sums, Baer count, congruences, Jordan types | **RECORDED.** These are the checks that establish the statements; no text change. |

**Verdict after triage:** no blocker; nine text changes of substance (T1–T5, T9 wording, T24, T31,
T32, T35, T36), the rest wording or record. The fresh-model re-review and Astra's second report are
in `REVIEW_TRIAGE_ROUND2.md` / `reviews/`.

## The two reviewer errors, recorded

Both are instructive and are kept here rather than silently dropped:

1. **The homology total (T6).** Opus transcribed the nine fractions with $11/80$ twice and $11/40$
   missing, getting $623/320$ instead of $667/320$. The kernel-checked `invariant_counts` and a
   direct sum both give $24012$. This is the Paper B lesson again: a fresh computation that
   disagrees with a verified result is the bug.
2. **The order-31 line count (T7).** Opus used $q^2+1=626$ lines through a point of $\PG(3,25)$
   (that is the number of points of a plane, not lines through a point) and $|K|-1$ incidences;
   with $651$ lines and $|K|+650[P_0\in K]$ the count is exactly $403\cdot13+248\cdot8=7223$.
   Argon's Prop. 7.11 parity objection (T8) is the same shape: it used 13 lines per point in
   $\PG(2,9)$ where the plane is $\PG(2,3)$ with 4.

## Round 2 — blind fresh-model review and Astra's second report

A fresh model (Opus 5.5, which saw no round-1 report) re-read the revised paper in parts
(`reviews/raw_fresh_*.md`). Astra was given the three rejected findings and the revised passages
(`reviews/REVIEW_ASTRA_ROUND2.md`). Every new finding is dispositioned here.

| id | source | location | sev | finding | disposition |
|---|---|---|---|---|---|
| R1 | Fresh P1 | §1.3 q=25 open orders | MAJOR | 313 is omitted from the open list | **REJECTED.** Section 6 excludes 313 by the Singer orbit model (|K| = 6573 = 21·313, 52 point orbits, 1302 line orbits, CP-SAT infeasible in 4 s), and §1.1 says the remaining orders are listed in Section 6. The §1.3 sentence lists the orders that remain after all of Section 6, so 313 is correctly absent. |
| R2 | Fresh P5 | Lemma 7.10 (Lemma 27 in the revised numbering) | MAJOR | The $n_3$ coefficient should be 18, not 12 | **REJECTED.** The reviewer's own intermediate $N_{\rm odd}=14b-b^2+6n_3$ is wrong: $N_{\rm odd}=n_1+n_3=14b-b^2+4n_3$. Then $|K|=260+3N_{\rm odd}-12b=260+30b-3b^2+12n_3$ as printed. `baer_identity` proves the identity from the three counting equations in the kernel. Third recorded reviewer error. |
| R3 | Fresh P5 | Table 3 caption | MINOR | "Fixed lines" are invariant, not pointwise fixed | **APPLIED.** The column is now headed "invariant lines", and the caption says fixed points are pointwise and the line column is setwise. The values (82 for 5a, 2 for 5b, 182 for 2a, 130 for 2d) are indeed invariant lines. This was a real mislabel; the numbers were right. |
| R4 | Fresh P5 | Prop. 7.4 | MINOR | The contradiction with 260/287 is implicit | **APPLIED.** "neither of which is 260 or 287." |
| R5 | Fresh P2 | §2 definitions | NIT | Homology should be non-identity; "Singer cycle" vs "Singer group" | **APPLIED.** Both definitions corrected. |
| R6 | Fresh P2 | Prop. 2.3 | MINOR | A discriminant proof would avoid the computer enumeration | **APPLIED.** One sentence added: the discriminant of $k^2+90k-91k(m+n)+7462mn$ is a square only for the listed types. The enumeration stays as the kernel-checked record. |
| R7 | Fresh P3 | Theorem A(1), A(3) | NIT/MINOR | The rescaling to unipotent / $A^r=I$ is not justified | **APPLIED.** Both steps now state the rescaling and why it is available ($p$-th power bijective on $\F_q^\times$; $r\nmid q-1$). |
| R8 | Fresh P4 | Theorem B(1) | MINOR | No argument that a further fixed point is impossible; "exceeds" vs $r\nmid 2e$ | **APPLIED.** The fixed-point argument is inserted. The "exceeds" wording is kept: $r=q+s+1>2e$ implies $r\nmid 2e$. |
| R9 | Fresh P4 | Theorem B(2) | MINOR | The "neither $h_m$ nor $h_n$" step needs its computation | **APPLIED.** The two substitutions are now shown. |
| R10 | Fresh P8 | Theorem D proof | MAJOR | Marshall is not cited there | **APPLIED.** The proof now says Marshall proves the stronger statement and that this is the independent check of the symmetric part. |
| R11 | Fresh P8 | §8 computations | MINOR | Uncertified runs are not labelled | **APPLIED.** §11 now says which exclusions are computational and uncertified (Theorem D, order 43, order 313) and which have DRAT. |
| R12 | Fresh P9 | §11 vs §12 | MINOR | Lemma 9(3)'s general-q CL count is claimed as an extension but is not in the frozen scope | **APPLIED.** §12 now calls it a routine extension, not new mathematics; `SCOUT.md` has a P17 row (`EXISTS-PARTIAL`, Gavrilyuk–Matkin for q=9). |
| R13 | Fresh P9 | §11 review wording | MINOR | "Independent" overstates model review | **APPLIED.** "pre-reviewed", "automated pre-review, not peer review". |
| R14 | Fresh P9 | §10 axioms | NIT | "The finite enumerations depend on no axiom" is ambiguous | **APPLIED.** The eight declarations are named. |
| R15 | Astra R2 | the three rejections | — | Are T6, T7, T8 right? | **UPHELD.** Astra recomputed all three and upheld the rejections: 667/320 → 24012; 651 lines and 31(21·8+5a) → a = 8+5[P0∈K]; N_odd ≡ 0 mod 2 in PG(2,3). No new mathematical error in the revised passages. |

Round-2 verdict: no blocker; one real mislabel fixed (R3), the rest wording or record, and three
reviewer errors now on record (T6, T7/T8, R2). The 313 omission (R1) is not an error: Section 6
excludes it.
