| # | location | severity | what is wrong | why | fix |
|---|---|---|---|---|---|
| 1 | §2, definition of *homology* | NIT | The definition admits the identity. | The identity fixes every hyperplane pointwise and every point outside it. The rest of the definition is fine, since a collineation fixing a hyperplane pointwise is a central collineation. | Write "a non-identity collineation fixing…". |
| 2 | §2, definition of *Singer cycle* | NIT | The image of $\mathbb F_{q^3}^\times$ is the Singer **group**, cyclic of order $q^2+q+1$. A Singer **cycle** is a generator of that group. | The term is misapplied. Any order or orbit statement later in the paper must refer to the right object. | Say "a generator of the image of $\mathbb F_{q^3}^\times$" or rename the object "Singer group". |
| 3 | Prop. 3, proof | MINOR | The classification rests on an unreported computer enumeration. A short hand proof exists. | From eq:std, $\sum_\ell(|K\cap\ell|-m)(|K\cap\ell|-n)=0$ gives $k^2+90k-91k(m+n)+7462mn=0$. The discriminant is a perfect square only for the listed types. For example, $(2,5)$ gives $\Delta=27^2$ and $k=260,287$. $(1,4)$ and $(6,9)$ give $\Delta=13833$, not a square. $(3,6)$ and $(4,7)$ give $\Delta<0$. Other types fail integrality, e.g. $(0,4)$ gives $B=6233.5$. I checked the surviving list (including $(0,3)$ with $k=183$, and $(7,10)$ with $k=637$) and it is correct. | Replace or supplement the enumeration with this discriminant argument so the proof is verifiable without code. |
| 4 | Lemma 7 and the remark after it | NIT | The 3-rank 590 is described as "computed directly". Only the PG(2,9) value is cross-checked against Hamada. | Hamada's formula for points vs lines of PG(3,9) gives $1+361+100+64+64=590$. The coefficients come from $(1+x+x^2)^4$. So the value is a theorem, not merely a computation. | Cite Hamada for 590 as well. Keep the computation as a check. |

**Checks performed, all sound:**

* **Table 1:** every entry at $q=9,25,49$ is correct. This covers $(m,n)$, $K_\pm$ and $h_m,h_n$. The Cameron–Liebler parameters $\tfrac12(q-1)^2$ and $\tfrac12(q^2+1)$ follow from $x=(k-m(q^2+1))/s$ and $q=s^2$.
* **Lemmas 1–2:** the standard equations, the formulas for $t_{\rm in}$ and $t_{\rm out}$, and the divisibility $(n-m)\mid 9$ are correct. So are the planar quadratic (coefficient $10(m+n)-9$) and the existence argument for a mixed plane. For $(2,5)$ the quadratic is $x^2-61x+910$, with roots 26 and 35.
* **Prop. 3:**
  * The $(0,3)$ case needs a 21-point maximal arc of degree 3 in PG(2,9), which does not exist. The citations of Cossu and of Ball–Blokhuis–Mazzocca are appropriate.
  * The listed exclusions $(0,2)$, $(0,5)$, $(0,6)$ and their complements are correct.
* **Table 2:** every entry checks.
  * Line counts: $B=2912/3731$ and $A=4550/3731$.
  * Point and plane counts: $n_P=56/26$ and $65/35$. The numbers of 35-planes through a point are $35/26$ and $65/56$, with totals 260 and 533.
  * Planar counts: 26 and 56 five-lines in a 26-plane and a 35-plane respectively.
  * Codes and graphs: the code weights are correct. The SRG parameters $(6561,2080,679,650)$ and $(6561,2296,787,812)$ follow from the eigenvalues $55,-26$ and $28,-53$.
* **Corollary 4:** the character-sum formula is correct.
* **Lemma 5:** the decomposition of $\chi_{\mathcal L}$ is correct. The Gavrilyuk–Metsch congruences hold for both $(32;26,56)$ and $(41;35,65)$, so the claim that they do not exclude either case is accurate.
* **Lemma 6:** the identity $\sum_{\pi\supset\ell}|K\cap\pi|=|K|+9|K\cap\ell|$ holds, as do $a=|K\cap\ell|$ for $|K|=260$ and $a=3+|K\cap\ell|$ for $|K|=287$. The dual sizes 260 and $820-533=287$ are correct.
* **Lemma 7:** $\chi_K+\mathbf 1$ has full weight. Each line sum is $|K\cap\ell|+10\equiv 0\pmod 3$. The kernel dimension is $230$.

**Overclaims:** none in this excerpt. Tallini Scafati is credited for the sizes and plane sections and Calderbank–Kantor for the code/graph correspondence; [13] is cited for the Cameron–Liebler characterisation and Gavrilyuk–Metsch for the modular equality. Penttila–Royle and Marshall are not drawn on in this section. The main theorems (A–D) are outside the excerpt and were not assessed.

VERDICT: The mathematics in §§2–3 is correct. Only minor and presentational fixes are needed: definitional precision and replacing the computer check with short proofs.