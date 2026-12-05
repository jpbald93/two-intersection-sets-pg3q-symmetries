| # | Location | Issue | Severity |
|---|---|---|---|
| 1 | *Higher dimensions*, "Conversely … [1, Thm. C]" | The converse is cited to Bald, whose title concerns PG(n,7) only. Using it for PG(4,q) with general odd square q looks like a citation mismatch. The step "solid restrictions take ≤2 parameters ⇒ point weights take ≤2 values" is not justified. Also, "trivial or comes from such a set" needs an argument that a two-valued weight vector yields a set of type (m,n). | Major (unsupported claim) |
| 2 | *Higher dimensions*, q=9 | "Solid sections of type (2,5)" ignores complements. A set could be of type (5,8), which is excluded only via its complement. The text also gives no argument that (2,5)/(5,8) is the only admissible (m,n) with n−m=3 in PG(3,9). | Minor |
| 3 | *Relation to [12]* vs *Comparison with Penttila and Royle* | The first passage says agreement of Theorem C with [14] is "as compared in Marshall's LITERATURE-CHECK.md". The last passage says the agreement was checked independently by the author. The provenance of the comparison is stated inconsistently. | Minor |
| 4 | Proof of Prop. 29, "11 340 or 9 882 … according to the type of K∩ℓ" | Five points on a line of PG(3,9) fall into more than one PΓL(2,9)-orbit in general. Only two counts are given, and there is no argument that only two orbits arise from the eight (section, ℓ) choices. | Minor (gap) |
| 5 | *General q*, "here 16 of 31" | The mod-p reduction claim (16 of 31 coordinates determined) is stated without derivation or reference. It cannot be checked from the text. | Minor |
| 6 | *General q*, "Theorem A and Lemma 9 hold in general" | Asserted without qualification. Lean/verification coverage for general q is not indicated. | Minor (possible overclaim) |
| 7 | Certificates | DRAT/LRAT certificates for all SAT runs of §9 and the 2 163 lifts (Prop. 13) are deferred to future work. Results resting on these runs (Theorem D) are therefore not independently certified. Any claim elsewhere of certified status should be qualified. | Moderate (status) |
| 8 | Reference [1] | An unpublished 2026 preprint is used for a structural converse. It should be flagged as unrefereed, as is done for [12]. | Minor |

The following were checked and are consistent:

- **Quotient-plane claim.** The 2-secants through a point of K form a type-(2,5) set in the quotient plane: 2-lines per plane are 5 for 26-sections and 2 for 35-sections.
- **Planes through ℓ.** 260 = 215+9·5 and 287 = 215+9·8, giving 5 or 8 planes of size 35 through ℓ. This leaves ≥1 further 26-plane.
- **Transitivity.** The affine maps fix π₀ pointwise and are transitive on the nine planes through ℓ other than π₀.
- **Orbit total.** 18 + 37 + 14 = 69 orbits.
- **Point counts.** 91+91−10 = 172 fixed points, 820−172 = 648 free points, and 648−517 = 131.
- **Line class parameters.** |K|=260 gives 2 912 five-lines, i.e. parameter 32 = (q−1)²/2. |K|=287 gives 3 731 five-lines, i.e. parameter 41 = (q²+1)/2, matching Bruen–Drudge.
- **Point weights.** For |K|=260 the weights are two-valued (56 and 26).
- **q=25 primes.** The prime divisors of |PΓL(4,25)| are 2, 3, 5, 7, 13, 31, 313, consistent with the listed open orders.
- **References.** The bibliographic data for [2–4, 6, 13, 14, 18] look correct.

VERDICT: Largely sound in its computations and normal-form reduction. The higher-dimensional converse is unsupported or mis-cited, the comparison provenance is inconsistent, and several claims (two-count dichotomy, mod-p reduction, certification status) need justification or qualification.