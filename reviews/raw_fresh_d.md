| # | Location | Issue | Severity |
|---|---|---|---|
| 1 | Proof (2), "neither $h_m$ nor $h_n$" | This is stated without computation, but it holds. With all $\lambda_j=\lambda$, every plane through $P_0$ has size $(q+1)\lambda-q[P_0\in K]$. For $\lambda=m$ this is $h_m-sm-q[P_0\in K]$, which is below $h_m$. For $\lambda=n$, equality with $h_m$ or $h_n$ would need $m=q+1-s$ or $m=q+1-2s$, and neither occurs. A one-line justification would help. | Presentation only |
| 2 | Part (1), orbit claim | The proof does not say why $g$ has no fixed points besides $P_0$ and those on $\pi_0$. This follows because a further fixed point $Q$ would make $P_0Q$ invariant, and $P_0Q$ meets $\pi_0$ in a fixed point. The argument also covers semilinear $g$. | Minor gap |
| 3 | Part (2), linearity | The relevant fact is that $r$ is a prime not dividing $\lvert\mathrm{P\Gamma L}:\mathrm{PGL}\rvert=2e$; "exceeds" implies this. Membership in a Singer cycle also needs $r\nmid q^2-1$, which holds. | Minor wording |
| 4 | Part (4), "invariant line = extended line of $B$" | This is delegated to Lemma 27, which I could not check. It is true: an involutory collineation on an invariant line fixes a Baer subline, so the line contains $s+1$ points of $B$. | Not checked against source |
| 5 | Remark 12, $s=3$ | This relies on Lemma 27, which I could not check. The local claim is correct: for $c=4$, the even target $m=2$ is unreachable. | Not checked against source |

Computations I checked and found correct:

- **Basic identities:** $h_n-h_m=q$; $K_-=m(q+1)(q+s+1)$; $2K_+=(q^2+1)(q-s+1)$, checked at $s=3$: 260 and 287.
- **Part (1) residues:** $K_+\equiv1$, $K_-\equiv0$ modulo $r\mid s^2+s+1$, and $K_+\equiv0$, $K_-\equiv(s^2-s)^2\equiv1$ modulo $r\mid s^2-s+1$.
- **Part (1) non-divisibility:** $r\nmid h_n$ and $r\nmid h_m$ in the respective cases.
- **Part (2) counts:** the plane-sum formula and the count $\#\{\lambda_j=n\}=m+s[P_0\in K]$, with $m+s\le s^2-s+1$.
- **Part (3) residues:** $m\equiv0$, $n\equiv1$ modulo $r\mid s-1$, and $m\equiv2$, $n\equiv1$ modulo $r\mid s+1$.
- **Part (3) existence of points:** $K\cap\alpha$ is nonempty and $\alpha\not\subseteq K$, as needed.
- **Part (3) characterisation:** the $n$-line criterion holds in both cases.
- **Part (4) parity and range:** $m$ is even and $n$ is odd; $s+1\le m$ for $s\ge5$; $j\le(q-s)/2$ is satisfiable.
- **Part (4) formulas:** the global and planar formulas, and the derived conditions $N_{\rm odd}\in\{(s+1)b,\,(s+1)b+s^2\}$ and $N_{\rm odd}(\pi)-x_\pi\in\{0,s\}$.
- **Remark 12, $s=5$ elliptic quadric:** $N_{\rm odd}=156=(s+1)b$; plane differences are 0 for conic sections and 5 for tangent planes.
- **Remark 12, $s=5$ single point:** $N_{\rm odd}=31=6+25$; plane differences are 5 and 0.
- **Remark 12 hedging:** the remark claims only that the necessary conditions are satisfied, not that such $K$ exist, so it is not an overclaim.

VERDICT: Sound. The only issues are presentational: two justifications are left implicit, and two items depend on Lemma 27, which I could not check.