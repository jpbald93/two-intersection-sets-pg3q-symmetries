# Audit of the Lean declarations against the paper (Sections 2–4, Theorem A)

Each declaration is matched to the specific sentence it encodes. Where that sentence is only the arithmetic step of a geometric argument, I say so in the last column. The verdict then covers that sentence, not the whole lemma.

| declaration | paper sentence(s) (locus) | verdict | what differs |
|---|---|---|---|
| `m2` | §2/§4: $m=\tfrac12(s-1)^2$ | SAME | Stores $2m=(s-1)^2$ under the doubling convention. It is over `Int` with no oddness of $s$, which is harmless for a definition. The docstring printed after it belongs to `n2`; `m2`'s own docstring is not shown. |
| `n2` | §2: $n=m+s=\tfrac12(q+1)$ | SAME | Stores $2n=s^2+1$. |
| `Kp2` | §2: $K_+=\tfrac12(q^2+1)(q-s+1)$ | SAME | $(s^4+1)(s^2-s+1)=2K_+$. |
| `Km2` | §2: $K_-=\tfrac12(s-1)^2(q+1)(q+s+1)$ | SAME | $(s-1)^2(s^2+1)(s^2+s+1)=2K_-$. |
| `Kp2_eq` | Lemma 9(1), second clause: "these are the values $\tfrac12(1+(q^2+q+1)(q-s)\pm s^3)$ of [16]" | SAME | Pure polynomial identity, `+` sign. It does not touch the first clause, "$\lvert K\rvert$ is $K_+$ or $K_-$". |
| `Km2_eq` | same sentence, `−` sign | SAME | As above. |
| `n2_sub_m2` | §4: $n=m+s$ | SAME | $2n-2m=2s$; a consistency check of the two definitions. |
| `standard_eq` | Lemma 9(1) proof: "substitute in the standard equations of Lemma 1" | NARROWER | The algebra is correct: $T=4s\tau_n$ follows from the first two equations, and the third equation is multiplied by $16s$ with doubled $m,n,\lvert K\rvert$. However, the hypothesis is `N = Kp2 s ∨ N = Km2 s`, so it only shows that $K_\pm$ *satisfy* the equations. It does not show the converse, that every solution $N$ is $2K_\pm$. That converse is the content of Lemma 9(1) ("$\lvert K\rvert$ is $K_+$ or $K_-$"). It also does not check integrality or nonnegativity of $\tau_n,\tau_m$, nor $t_{\rm in},t_{\rm out}$. The docstring cites "Lemma 2.1"; the paper's numbering is Lemma 1, and that lemma is stated only for $q=9$. |
| `planar_sizes` | Lemma 9(2): "every plane meets $K$ in $m(q+s+1)$ or $n(q-s+1)$ points" | NARROWER | The doubled planar quadratic is correct: ×4 of $x^2-x(n+m+q(n+m-1))+(q^2+q+1)mn$. Its factorisation gives exactly the roots $2h_m,2h_n$. Missing geometric steps: that every plane section satisfies this quadratic, and that no plane is of the "first kind" (Lemma 2), so the plane statement itself is not proved. |
| `char_p` | Thm A(1): "$2m=(s-1)^2\equiv1\pmod p$ and $n\equiv m$, so $m,n\equiv\tfrac12\not\equiv0,1\pmod p$" | SAME | Arithmetic step only. "$p$ prime" is weakened to $p\ge3$ with $p\mid s$, which generalises harmlessly. The nilpotent lift and the invariant line with one fixed point (Lemma 8) are not formalised. |
| `spread_m_identities` | Thm A(2): $2(q^2+1)m=2K_+-s(q^2+1)=2K_--s(q-1)^2$ | SAME | $(q-1)^2$ is written $(s-1)^2(s+1)^2$, which is equal. The docstring says "strictly smaller", but the statement is only the identity; strictness is in `spread_contradiction`. |
| `spread_n_identities` | Thm A(2): $2(q^2+1)n=2K_++s(q^2+1)=2K_-+s(q+1)^2$ | SAME | Exact. |
| `spread_contradiction` | Thm A(2): "so neither is a possible size" | SAME | Adds $s\ge2$; the paper has $s\ge3$ odd implicitly. It proves all four inequalities, although the paper needs only $m$ with $K_\pm$ for $r=2$ and $n$ with $K_\pm$ for odd $r$; the extra cases are harmless. It depends on an unshown lemma `pos4`. |
| `parity` | §4: "note that $m$ is even and $n$ is odd" (used in Thm A(2), $r=2$) | SAME | With $s=2t+1$, it shows $2m=2(2t^2)$ and $2n=2(2t^2+2t+1)$. Evenness and oddness are left implicit in these forms. The docstring's claim that a fixed-point-free involution makes every spread line an $m$-line is **not** stated. |
| `spread_odd` | Thm A(2): "If $r$ is odd, then $r\mid n$ and $r\nmid m$ (otherwise $r$ divides $n-m=s$ and $s^2+1$)" | SAME | "$r$ prime" is weakened to odd $r\ge3$ (more general and still true). The step "every spread line meets $K$ in a multiple of $r$" is not formalised. |
| `IsPrime` | — | ORPHAN | Auxiliary definition, and correct. |
| `euclid` | — | ORPHAN | Auxiliary Euclid's lemma, and correct. |
| `singer` | Thm A(3): "$r$ divides none of the factors of $2K_-$ … So $r\nmid 2K_-$" | SAME | With $s=a+1$ it covers exactly the factors $(s-1)^2$, $s^2+1$ and $s^2+s+1$; the division identities check out. The paper also mentions "$r\mid s+1$", but $s+1$ is not a factor of $2K_-$, so the Lean omits an irrelevant case. The hypothesis `hodd` is redundant. The step "$g$ acts irreducibly, has no fixed points, hence $r\mid\lvert K\rvert$, hence $\lvert K\rvert=K_+$" is absent. |
| `singer_plus` | Thm A(3): "Now $r$ divides $2K_+=(q^2+1)(q-s+1)$" | SAME | Trivial divisibility over `Int`. |
| *(dangling docstring "One candidate (m, n, k) …")* | Prop. 3 proof: finite enumeration | not auditable | The declaration body is missing from the material. The Prop. 3 / Table 1–2 checks therefore cannot be confirmed. It again cites "Lemma 2.1", but the paper has Lemma 1. |

## Points not visible in the rows

- **What is covered.** Only the arithmetic of Lemma 9 and Theorem A is formalised. Nothing corresponds to:
  - Lemmas 1, 2, 5–8 and 22–27;
  - Theorem B or Remark 12;
  - Propositions 3, 16, 18, 19, 21 and 28;
  - Theorem C or Corollary 17.
- **Lemma 9(3).** The Cameron–Liebler parameters and the $n_P$ table are not checked at all, although the proof claims Lean coverage via the listed names, none of which address part (3).
- **Hypotheses.** None of the paper's hypotheses is silently strengthened. "$s$ odd" and "$r$ prime" are dropped in several places, and every such drop generalises correctly.
- **Vacuity.** No statement is vacuous. `char_p` with $u=0$ is vacuous, since $2m=1$ has no solution in `Nat`, but this is harmless.

AUDIT: 19 declarations — 15 SAME, 2 NARROWER (`standard_eq`, `planar_sizes`), 0 STRONGER, 0 DIFFERENT, 2 ORPHAN (`IsPrime`, `euclid`); 1 dangling docstring with no declaration.