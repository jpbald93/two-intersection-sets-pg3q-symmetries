| # | location | severity | what is wrong | why | fix |
|---|---|---|---|---|---|
| 1 | §11 "Not re-run", DRAT sentence | MAJOR | The non-existence/exclusion results that rest on Computation A/B cannot be checked from the deposit. The DRAT certificates were deleted, the full suites were not re-run, and the full $q=49$ model was not rebuilt. | Anything in Theorem B/D or the $q=49$ order-43 exclusion that depends on UNSAT verdicts is supported only by solver output from the original session. "Regenerable by `sat_inv.py`" is not a certificate. Proposition 13 ($q=25$, order 7) is better off: it has two independent enumerations plus CP-SAT and CaDiCaL, though the text does not say that CaDiCaL proofs were checked by a DRAT checker either. | Deposit the certificates, or mark each dependent result as "computational, uncertified". State explicitly whether the $q=49$ exclusion and the $q=25$ CaDiCaL runs have checked proofs. |
| 2 | §12 final list vs §11 `GATE.md` | MINOR | The frozen scope ("only the collineation restrictions and the $q=25$, $q=49$ exclusions") and the "what is new" list (A, B, Prop 13, Remark 14) both omit Lemma 9(3). Yet §12 claims Lemma 9(3) extends Gavrilyuk–Matkin's Cameron–Liebler observation to every odd square $q$. | This is an unfrozen novelty claim, so the priority statements are internally inconsistent. | Either add Lemma 9(3) to the claimed-new list and to the scout verdicts, or describe it as a routine generalisation. |
| 3 | §11 "Review" | MINOR | Three LLM reviewers are called "independent", and "No mathematical blocker was found" is offered as a verification layer. | Model reviews are not independent of each other in any certifying sense and are not peer review. The sentence lends unearned weight. | Describe them as automated pre-review. Drop "independent" and the blocker statement as evidence. |
| 4 | §10 "the finite enumerations depend on no axiom" | NIT | This sits next to a report that `#print axioms` lists `propext`, `Quot.sound` and `Classical.choice`. | The claim is presumably per-declaration (kernel `decide`), but as written it reads as contradicting the global audit. | Name the enumeration declarations whose axiom list is empty. |
| 5 | §11 Recomputation, "orbit–stabiliser totals 24 012 and 7 452" | NIT | These two numbers are not explained here. | 7 452 equals $7462-10$ (lines of PG(3,9) minus the fixed lines of one order-3 class), so their meaning is ambiguous to a reader. | Say what is being totalled. |

**Checked and sound:**

- **Order-3 rows of Table 4.** $|\text{lines}|=82\cdot91=7462$, and the stated line-orbit counts agree with $(7462-f)/3+f$:
  - $f=172$ gives 2602 (172 is right for an elation: $91+91-10$);
  - $f=91$ gives 2548;
  - $f=10$ gives 2494.
- **PG(2,9) class totals.** With $|P\Gamma L(3,9)|=84\,913\,920$:
  - stabilisers 80, 26, 16 give $9\,634\,464$;
  - stabilisers 64, 40, 32, 32, 16, 16, 2 give $61\,827\,948$.
  
  Both match the stated totals.
- **3-rank of PG(2,9).** Hamada gives $6^2+1=37$, as stated.
- **Order-41 enumeration.** $820/41=20$ orbits, $\binom{20}{7}=77\,520$, and $7\cdot41=287\equiv2\pmod 3$, which is consistent with the standard equations for type $(2,5)$.
- **Prime divisibility.** The primes used divide the right quantities:
  - $7,31\mid 651=25^2+25+1$;
  - $13\mid 26=25+1$;
  - $43\mid 2451=49^2+49+1$;
  - $41\mid 82=9^2+1$.
- **Enumeration range.** $k\le819$ and $n\le10$ fit $|\mathrm{PG}(3,9)|=820$ and $q+1=10$.
- **Prior-art attributions.** Tallini Scafati, Penttila–Royle and Marshall are credited correctly, and Theorem C/D are not claimed as new. The "no earlier work" claim is hedged and scoped to this object.
- **Lean scope.** The statement that the Lean tree checks only the arithmetic, not the geometric reductions, is honest and repeated.

I could not verify from this text the 3-rank 590 for PG(3,9) (it is not the point–plane Hamada value of 101, so the matrix in question should be named) or the $q=25$ rank 16. These are not flagged as errors.

VERDICT: The arithmetic and attribution content is sound, and the internal numbers I could check are correct. The main weakness is that the SAT-dependent exclusions lack deposited proof certificates (MAJOR). That point needs fixing or an explicit "uncertified" label before the computational theorems are stated unconditionally. The remaining items are scope and wording corrections.