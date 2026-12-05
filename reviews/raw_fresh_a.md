| # | location | severity | what is wrong | why | fix |
|---|---|---|---|---|---|
| 1 | §1.3 "For q=25 the orders 2, 3, 13 and 31 remain open"; §1.1 "elements … that remain are listed in Section 6" | MAJOR | The list of open prime orders leaves out **313**. | q²+1 = 626 = 2·313, and 313 is prime. Theorem A(3) does not exclude an element of order 313. It only forces \|K\| = ½(q²+1)(q−s+1) = 7825 = 25·313. So 313 is still possible unless Section 6 excludes it separately, and nothing in the text does. | Add 313 to the open list, or give the argument that excludes it. |
| 2 | §1.1, Theorem C justification | MINOR | Agreement with Penttila–Royle is certified through Marshall's `LITERATURE-CHECK.md`. That is a file belonging to the unrefereed work [12], not the authors' own comparison. | The independence claimed for the q=9 cross-checks is weakened if the literature comparison itself is delegated to [12]. | Compare directly with [14, Tables 6–7] and state the comparison. |
| 3 | §1.3 "DRAT certificates … checked and then deleted, and not every run has one" | MINOR | Certificates that have been deleted cannot be re-checked. Runs with no certificate rest on trusting the solver. | Theorem D is computer-assisted, so reproducibility matters. Two independent computations reduce this risk but do not remove it. | Archive the certificates or regenerate them. Tabulate which Theorem D cases are certified and which are solver-only. |

**Checks that passed** (no error found):

- **Size formula.** ½(1+(q²+q+1)(q−s)+s³) equals ½(q²+1)(q−s+1), using s³ = sq. The minus sign gives ½(s−1)²(q+1)(q+s+1). For q=9 these are 287 and 260.
- **Plane sections.** The sizes are m(q+s+1) and (m+s)(q−s+1). For q=9 these are 26 and 35.
- **Cameron–Liebler parameters.** Counting incidences gives 41·91 five-secants when \|K\|=287, and 32·91 when \|K\|=260. This matches the parameters 41 and 32 quoted from Gavrilyuk–Matkin.
- **Theorem C counts.** \|PΓL(3,9)\| = 84 913 920. The orbit sums for size 26 (stabilisers 26, 16, 80) give 9 634 464. The orbit sums for size 35 (stabilisers 2, 16, 16, 32, 32, 40, 64) give 61 827 948. Both totals agree with the stated numbers.
- **Theorem A(1) residue.** Since s ≡ 0 mod p, both m and n are ≡ ½ mod p.
- **Theorem A(2) parenthetical.** A fixed-point-free involution A of PGL(4,q) satisfies A² = λ with λ a non-square. Then F_q[A] ≅ F_{q²}, and A fixes every line of the resulting Desarguesian spread. This is correct, and 2 divides q+1.
- **Theorem A(3).**
  - An odd prime r dividing q²+1 has ord_r(q) = 4, so the element has no fixed points and r divides \|K\|.
  - r divides ½(q²+1)(q−s+1).
  - r divides none of (s−1)², q+1 (gcd with q²+1 is at most 2) or s²+s+1 (that would force s ≡ −1, giving s²+s+1 = 1). So the 260-type size is excluded, as stated.
- **Orders 7 and 43.** 7 divides q²+q+1 = 651 = 3·7·31 for q=25, and 43 divides 2451 = 3·19·43 for q=49. This is consistent with the Singer-on-a-plane reduction.
- **Order 5 at q=25.** The field automorphism group has order 2, so every element of order 5 lies in PGL. Theorem A(1) therefore covers all of them.

**Not verifiable from the excerpt:** Theorem B, the Section 6 search, Proposition 16's numbers (24 012 and 7 452 invariant sets), and the solver runs. No error is claimed for these.

VERDICT: The arithmetic, attributions and novelty claims are sound and appropriately hedged. One substantive overclaim needs fixing: the q=25 list of open orders omits 313, which Theorem A(3) leaves open. Minor revision.