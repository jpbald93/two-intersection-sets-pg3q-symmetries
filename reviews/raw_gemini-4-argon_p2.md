| # | location | severity (BLOCKER/MAJOR/MINOR/NIT) | what is wrong | why | fix |
|---|---|---|---|---|---|
| 1 | Lemma 2.7 | NIT | The word $\chi_K + \mathbf{1}$ is described as having "full weight" (i.e., weight 820). | In $\mathbb{F}_3$, $\chi_K(P)$ takes values in $\{0,1\}$, so $\chi_K(P)+1$ takes values in $\{1,2\}$, which is indeed everywhere non-zero. However, if $M$ is the $820 \times 7462$ point–line incidence matrix, the "transposed point–line incidence matrix" $M^T$ has rows indexed by lines. For a line $\ell$, $(M^T(\chi_K+\mathbf{1}))_\ell = |K\cap\ell| + 10 \equiv 2 + 1 \equiv 0 \pmod 3$, which is correct, and the 3-rank 590 matches Hamada's formula for lines in $\mathrm{PG}(3,9)$. No mathematical error, though stating the convention (points $\times$ lines vs. lines $\times$ points) would prevent ambiguity. | Optionally specify that the point–line incidence matrix has rows indexed by points and columns by lines. |

All checked mathematical claims in Section 2 are correct:
- **Lemma 2.1**: Standard counting equations and $t_{\mathrm{in}}, t_{\mathrm{out}}$ formulae are exact.
- **Lemma 2.2**: The $(n-m) \mid 9$ condition, the quadratic $x^2 - x(10(n+m)-9) + 91mn = 0$, and the exclusion of all planes being of the first kind are correct.
- **Proposition 2.3**: The integral solution enumeration for \eqref{eq:std} and $t_{\mathrm{in}}, t_{\mathrm{out}} \in [0,91]$ accurately lists all intermediate parameter sets; the exclusion of $(0,3)$ via non-existence of degree-3 maximal arcs in $\mathrm{PG}(2,9)$ (Cossu; Ball–Blokhuis–Mazzocca) and the $c \in \{2,5\} \cap \{0,10\} = \emptyset$ argument are sound.
- **Table 1 & Corollary 2.4**: All line/plane counts, code weights ($260-35=225$, etc.), SRG parameters $(v,k,\lambda,\mu)$, and character sum derivations are exact.
- **Lemma 2.5**: The Cameron–Liebler parameter $x = B/91 \in \{32, 41\}$, the row-space witness, and the Gavrilyuk–Metsch modular check ($\binom{32}{2} + 26(-6) = 340 \equiv 0 \pmod{10}$, etc.) are correct.
- **Lemma 2.6**: The dual intersection derivation $260 + 9a = |K| + 9|K\cap\ell|$ giving $a = |K\cap\ell|$ for $|K|=260$ and $a = 3 + |K\cap\ell|$ (so $10-a = 7-|K\cap\ell| \in \{2,5\}$ for $26$-planes) for $|K|=287$ is exact.
- **Lemma 2.7**: The $3$-rank of the point–line incidence matrix of $\mathrm{PG}(3,9)$ is indeed $590$ (giving code dimension $820 - 590 = 230$).

VERDICT: PASS (Section 2 is mathematically sound and accurately stated).