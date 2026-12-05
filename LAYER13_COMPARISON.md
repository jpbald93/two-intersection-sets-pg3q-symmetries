# LAYER13_COMPARISON — blind re-statement against the pinned Lean

Date: 2026-12-04. Writer: Argon (`genspark-gemini-proxy/gemini-4-argon`), given only the paper's
prose for nine arithmetic claims (definitions in words, no Lean). Comparator: Astra
(`genspark-llm-proxy/gpt-6.2-astra`), given the blind statements and the pinned signatures.
Raw: `reviews/LAYER13_BLIND_ARGON.md`, `reviews/LAYER13_COMPARATOR_ASTRA.md`,
`reviews/LAYER13_COMPARATOR_ASTRA_L9.md`.

The writer saw no Lean, no `STATEMENT_SHEET.md`, and no review. The comparator saw no prose of the
writer's reasoning, only the statements.

| item | claim | blind writer | Lean | verdict |
|---|---|---|---|---|
| L1 | 2K± closed forms | two identities, own `q`, `m` | `Kp2_eq`, `Km2_eq` | IDENTICAL |
| L2 | standard line equations at q=9 | assumes the three equations and eliminates; fixes q=9 | `standard_eq` proves the eliminated identity for every s and both sizes | DIFFERENT in shape: the blind statement assumes what the Lean proves. Weaker, not a counterexample. |
| L3 | planar quadratic factorisation | factored polynomial in doubled quantities | `planar_sizes` | IDENTICAL |
| L4 | residue mod p | over all integers | `char_p` over Nat with p ≥ 3 | STRONGER domain (negative s allowed); content identical on the paper's domain |
| L5 | spread size contradiction | four inequalities | `spread_contradiction` via `spread_m_identities`, `spread_n_identities` | IDENTICAL |
| L6 | r | s⁴+1 divides no factor | all integers s | `singer` with s = a+1 over Nat | STRONGER domain; same prime-factor obstruction |
| L7 | q=9 parameter list | membership predicate with bounded witnesses | `survivors_eq`: ordered list equality | DIFFERENT in shape; the 16 entries agree. The Lean statement is the stronger (list equality). |
| L8 | Baer counting | identity plus bounds with witness equations | `baer_identity`/`baer_consequence` with the three counting equations as hypotheses | DIFFERENT in shape; identity identical, consequence weaker in Lean (bounds from one scalar equality) |
| L9 | orbit–stabiliser totals | quotients and sums | `invariant_counts` | WEAKER at first: 84 913 920 was a numeral. Closed by adding `pgammaL39_order` (2·9³(9²−1)(9³−1) = 84 913 920) and `q9_incidence_numbers`; the comparator then accepted the arithmetic, noting only that the Lean statement does not assert that the numeral is the group order, which `pgammaL39_order` now does. |

**Result.** No blind statement contradicts its Lean counterpart, and no Lean statement was found
false or vacuous. The two domain extensions (L4, L6) are harmless: the paper's s is positive, and
the Lean statement is the one used. The shape differences L2, L7, L8 are recorded as such in
`STATEMENT_SHEET.md`: the Lean statements are the stronger directions. One false sentence was
produced by the blind writer in its explanatory prose (`832 ∤ 11232`); it is not in the Lean and
the correct division (11232 = 27·416) is the one used in the paper.

**Gate.** Passed with the L9 bridge added. The comparison is a check that the Lean says what the
paper says, not that the paper is true: for that, the mathematical review and the recomputation in
`VERIFICATION.md` are the record.
