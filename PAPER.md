# Symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square: general restrictions, the case q = 25, and a check for q = 9

## Abstract

By a theorem of Tallini Scafati, a non-trivial set of points of $\mathrm{PG}(3,q)$ meeting every line in one of two sizes
exists only if $q=s^2$ is an odd square, and then it has type $(m,m+s)$, $m=(s-1)^2/2$; the two possible sizes
and the two plane-section sizes are classical. No example is known. For every odd square $q$ we restrict the
collineations that can fix such a set: elements of order $p=\mathrm{char}\,\mathbb{F}_q$ of $\mathrm{PGL}(4,q)$,
fixed-point-free elements of spread type, and elements of odd prime order dividing $q^2+1$ (Theorem A);
Singer-type elements on an invariant plane, homologies of odd prime order, and Baer involutions (Theorem B).
The arithmetic core is formalised in Lean 4. For $q=25$, the first open case if Marshall's computer-assisted
non-existence proof for $q=9$ is correct, we show that no set of type $(8,13)$ admits a collineation of order
$7$, by an exhaustive search on an invariant plane section made feasible by reducing modulo $5$ in a quotient
of a Singer group; the same method excludes order $43$ for $q=49$. For $q=9$ we re-derive the plane-section
classification (Theorem C, Penttila--Royle) and show by two independent computations that a set of type
$(2,5)$ would have trivial stabiliser in $\mathrm{P}\Gamma\mathrm{L}(4,9)$ (Theorem D), independently confirming the part of
Marshall's result that concerns sets with a non-trivial symmetry.

## 1. Introduction

### 1.1 The theorem

Let $q$ be a prime power. A set $K$ of points of $\mathrm{PG}(r,q)$ is *of type $(m,n)$* with respect to lines, $0\le m<n\le q+1$, if every line meets $K$ in $m$ or $n$ points and both values occur. A point (type $(0,1)$), a hyperplane (type $(1,q+1)$) and their complements are the trivial examples.
In projective planes such sets are plentiful: unitals, Baer subplanes, maximal arcs and many sporadic sets; for the planes of order $9$ see Penttila and Royle [14].
In dimension $r\ge 3$ they are rigid. Tallini Scafati [16, 17] proved that a non-trivial set of type $(m,n)$ with respect to lines forces $q$ to be an odd square, $n-m=\sqrt q$ and, up to complementation,
$$m=\tfrac12(\sqrt q-1)^2,\qquad |K|=\tfrac12\Bigl(1+\tfrac{q^r-1}{q-1}(q-\sqrt q)\pm\sqrt q^{\,r}\Bigr);$$
see also Calderbank and Kantor [4, Thm. 12.5] and Kurz, Landjev, Pavese and Rousseva [11, Sec. 5]. No example is known in any dimension $r\ge 3$; non-existence is known only once the dimension is large compared with $q$ [8].
The smallest case is $q=9$, $r=3$: sets of type $(2,5)$ in $\mathrm{PG}(3,9)$ with $287$ or $260$ points. Ihringer's survey [9, Sec. 5.2] singles out this case, $(n,m,q)=(4,2,9)$ in his notation, and notes that it had been open for more than five decades. Gavrilyuk and Matkin [7] observed that the $5$-secants of such a set would form a Cameron--Liebler line class with parameter $32$ or $41$ and only two point characters.
Recently Marshall [12] announced a computer-assisted proof that no set of type $(2,5)$ exists in $\mathrm{PG}(3,9)$, with refutation certificates checked by a formally verified proof checker; it has not yet been refereed. So, assuming [12], the first open case is now $q=25$: sets of type $(8,13)$ in $\mathrm{PG}(3,25)$. A search of the sources listed in Section 12 on 4 December 2026 found no other work on this case.

This paper is about the symmetries such a set can have. Sections 4 and 5 give restrictions valid for every odd square $q$; Section 6 applies them to $q=25$; Sections 7--9 treat $q=9$, where the restrictions together with computations leave no non-trivial symmetry.

The two size formulas and the two plane-section sizes in the next statement are Tallini Scafati's [16, 17]; the new content is (1)--(3).

**Theorem A.** Let $q=s^2$ with $s$ odd, $p$ the characteristic, and $K$ a non-trivial set of type $(m,m+s)$, $m=\frac12(s-1)^2$, with respect to lines in $\mathrm{PG}(3,q)$. Then $|K|\in\{\frac12(q^2+1)(q-s+1),\ \frac12(s-1)^2(q+1)(q+s+1)\}$, every plane meets $K$ in $m(q+s+1)$ or $(m+s)(q-s+1)$ points, and

1.  no element of order $p$ of $\mathrm{PGL}(4,q)$ fixes $K$;

2.  no collineation of prime order dividing $q+1$ that fixes every line of a Desarguesian line spread and no point fixes $K$ (this includes every fixed-point-free involution of $\mathrm{PGL}(4,q)$);

3.  if an element of $\mathrm{PGL}(4,q)$ of odd prime order dividing $q^2+1$ fixes $K$, then $|K|=\frac12(q^2+1)(q-s+1)$.


Theorem B in Section 5 adds restrictions on three further kinds of collineation (Singer type on a plane, homologies of odd order, Baer involutions). For $q=25$ the main new result is the following; its proof (Section 6) reduces the problem to an invariant plane section and then to a quotient of a Singer group on which the line conditions, read modulo $5$, determine $16$ of $31$ coordinates from the others.

Proposition 13 below states that no set of type $(8,13)$ with respect to lines in $\mathrm{PG}(3,25)$ admits a collineation of order $7$.

The elements of prime order of $\mathrm{P}\Gamma\mathrm{L}(4,25)$ that remain are listed in Section 6. For $q=9$ we re-derive the plane-section classification and prove:

**Theorem C.** Up to $\mathrm{P}\Gamma\mathrm{L}(3,9)$, $\mathrm{PG}(2,9)$ contains exactly three sets of type $(2,5)$ of size $26$, with stabilisers of orders $26$, $16$ and $80$, and exactly seven of size $35$, with stabilisers of orders $2$, $16$, $16$, $32$, $32$, $40$ and $64$. In total there are $9\,634\,464$ sets of type $(2,5)$ of size $26$ and $61\,827\,948$ of size $35$.


**Theorem D.** Let $K$ be a non-trivial two-intersection set with respect to lines in $\mathrm{PG}(3,9)$. Then the stabiliser of $K$ in $\mathrm{P}\Gamma\mathrm{L}(4,9)$ is trivial.


Theorem C is a recomputation of the classification of Penttila and Royle [14, Tables 6--7]; it agrees with [14] as compared in Marshall's `LITERATURE-CHECK.md` for [12]. Theorem D is implied by the non-existence result of [12]; our proof of it is independent of that work and uses different reductions, so it checks the part of [12] that concerns symmetric configurations. For $q=9$ part (2) of Theorem A also gives a short proof for the class 5a of elements of order $5$, which Computation A settled by computer.

**How the results for $q=9$ were obtained.**
Theorem D is computer-assisted. It was proved twice, by two computations with separate geometry and solver code (Section 9): each has its own field and incidence implementation (`computation_A/geom.py`, `code/pg9.py`).
Computation A uses three different encodings and three solvers (CaDiCaL, CP-SAT, Glucose) and has DRAT certificates for its smaller runs.
Computation B is a re-implementation with different reductions, among them exact table constraint problems for the involutions and a planar argument for elements of order $7$, decided by CP-SAT and by CaDiCaL.
The two computations meet at a non-trivial point: Computation A enumerated directly the plane sections invariant under an involutory homology and under a Baer involution ($24012$ and $7452$ sets, in $19$ and $6$ orbits of the centraliser). Theorem C, obtained independently, reproduces these four numbers exactly (Proposition 16).
The computations and the first version of the text were prepared with the assistance of Claude (Anthropic). All code, data and logs are in the supplementary material.

### 1.2 What is formalised in Lean

The arithmetic content of the paper is formalised in Lean 4 (Section 10): for general odd square $q$ the closed forms of the two sizes and the two plane-section sizes, the residue $m\equiv n\equiv\frac12\pmod p$ behind Theorem A(1), the spread computations of Theorem A(2), and the divisibility argument of Theorem A(3); for $q=9$ the parameter enumeration of Proposition 3, the quadratics, Table 2, the congruences of Lemma 22, the size formulas of Lemmas 25--26, the Baer counting identity, and the orbit--stabiliser arithmetic of Proposition 16 and Theorem C, with the group order $|\mathrm{P}\Gamma\mathrm{L}(3,9)|=84\,913\,920$ itself checked from $2\cdot9^3(9^2-1)(9^3-1)$ and the incidence counts $91\cdot81=7371$, $|\mathrm{P}\Gamma\mathrm{L}|/11232=7560$. The tree is pinned and reports only Lean's three standard axioms. The geometric reductions are not formalised; Section 10 says exactly what is and is not checked.

### 1.3 What is not claimed

The sizes and plane sections are Tallini Scafati's, not new here; the plane-section classification is Penttila and Royle's, and we only recompute it; non-existence at $q=9$, and with it the triviality of the stabiliser, is Marshall's, and Theorem D is an independent check of its symmetric part. What is new is the restriction on collineations (Theorems A and B) and the exclusions of order $7$ at $q=25$ and order $43$ at $q=49$. For $q=25$ the orders $2$, $3$, $13$ and $31$ remain open. The computations at $q=9$ rest on solver runs; the DRAT certificates for the smaller Computation A runs were checked and then deleted, and not every run has one. The Lean tree checks arithmetic, not geometry.

## 2. Setting and statements

Throughout, $q=s^2$ with $s$ odd, $p=\operatorname{char}\mathbb{F}_q$, and $K$ is a non-trivial set of type $(m,m+s)$ with respect to lines in $\mathrm{PG}(3,q)$, where
$$m=\tfrac12(s-1)^2,\qquad n=m+s=\tfrac12(q+1).$$
We write
$$K_+=\tfrac12(q^2+1)(q-s+1),\qquad K_-=\tfrac12(s-1)^2(q+1)(q+s+1)$$
for the two admissible sizes, and $h_m=m(q+s+1)$, $h_n=n(q-s+1)$ for the two plane-section sizes. A *homology* is a non-identity collineation fixing a hyperplane pointwise and a point outside it; a *Baer involution* is a collineation of order $2$ whose fixed points form a subgeometry $\mathrm{PG}(3,s)$; the *Singer group* of $\mathrm{PG}(2,q)$ is the image of $\mathbb{F}_{q^3}^{\times}$ acting on the points of the plane, and a *Singer cycle* is a generator of it; an element is of *spread type* if it fixes every line of a Desarguesian spread and fixes no point.

The main statements are Theorem A above, Theorem B in Section 5, Proposition 13 and Remark 14 in Section 6, Theorem C in Section 7, and Theorem D in Section 9. Table 1 lists the numerical parameters at the three orders treated in detail; every entry is a specialisation of the formulas above.


                                       $q=9$          $q=25$            $q=49$
  ---------------------------- ------------- --------------- -----------------
  $s$                                    $3$             $5$               $7$
  $(m,n)$                            $(2,5)$        $(8,13)$         $(18,25)$
  $(K_-,K_+)$                    $(260,287)$   $(6448,6573)$   $(51300,51643)$
  $(h_m,h_n)$                      $(26,35)$     $(248,273)$     $(1026,1075)$
  Cameron--Liebler parameter         $32,41$       $288,313$       $1152,1201$

  : Parameters of a hypothetical set of type $(m,m+s)$ at $q=9,25,49$. The parameter of the Cameron--Liebler class of $n$-lines is $\frac12(q-1)^2$ when $|K|=K_-$ and $\frac12(q^2+1)$ when $|K|=K_+$.


## 3. Parameters for $q=9$

Throughout $q=9$. $\mathrm{PG}(3,9)$ has $820$ points, $7462$ lines and $820$ planes; a line has $10$ points, a point lies on $91$ lines, a plane has $91$ points and $91$ lines, and a point lies on $91$ planes.

**Lemma 1** (Standard equations). *Let $K$ be a $k$-set of type $(m,n)$ with respect to lines in $\mathrm{PG}(3,9)$, and let $A$ and $B$ be the numbers of $m$-lines and $n$-lines. Then
$$\label{eq:std}
A+B=7462,\qquad mA+nB=91k,\qquad m(m-1)A+n(n-1)B=k(k-1).$$
The number of $n$-lines through a point $P$ is $t_{\mathrm{in}}=\frac{k-1-91(m-1)}{n-m}$ if $P\in K$ and $t_{\mathrm{out}}=\frac{k-91m}{n-m}$ if $P\notin K$; both are integers in $[0,91]$.*


*Proof.* Count incidences, pairs of points of $K$ on lines, and the points of $K\setminus\{P\}$ on the $91$ lines through $P$. ◻


**Lemma 2** (Plane sections). *Let $K$ be as in Lemma 1. For every plane $\pi$, either all lines of $\pi$ meet $K$ in the same number $c\in\{0,10\}$, or $K\cap\pi$ is a set of type $(m,n)$ in $\pi\cong\mathrm{PG}(2,9)$. In the second case $(n-m)\mid 9$ and $x=|K\cap\pi|$ is a root of
$$\label{eq:planar}
x^2-x\bigl(n+m+9(n+m-1)\bigr)+91mn=0 .$$
At least one plane is of the second kind.*


*Proof.* If all lines of $\pi$ meet $K$ in $c$ points then $91c=10|K\cap\pi|$, so $10\mid c$. Otherwise write $x=|K\cap\pi|$; counting through a point of $K\cap\pi$ gives $x=1+10(m-1)+r(n-m)$ and through a point of $\pi\setminus K$ gives $x=10m+r'(n-m)$, so $9\equiv0\pmod{n-m}$; eq:planar is the planar analogue of eq:std (Tallini Scafati [15]). If every plane were of the first kind, a plane contained in $K$ and a plane disjoint from $K$ would meet in a line; so $K$ would be empty or everything. ◻


**Proposition 3**. *Let $K$ be a non-trivial set of type $(m,n)$ with respect to lines in $\mathrm{PG}(3,9)$. Then $(m,n,|K|)$ is one of $(2,5,260)$, $(2,5,287)$, $(5,8,560)$, $(5,8,533)$, the last two being the complements of the first two. In the $(2,5)$ case every plane meets $K$ in a set of type $(2,5)$ of size $26$ or $35$. The remaining invariants are listed in Table 2.*


*Proof.* Enumerate $0\le m<n\le 10$ and $1\le k\le 819$ satisfying eq:std with $A,B>0$ integral and $t_{\mathrm{in}},t_{\mathrm{out}}$ integral in $[0,91]$. Equivalently, the discriminant of $k^2+90k-91k(m+n)+7462mn$ is a square only for the listed types. The finite check leaves the trivial types $(0,1),(1,10),(0,9),(9,10)$; the types $(0,2),(0,5),(0,6),(4,10),(5,10),(8,10)$, excluded by $(n-m)\mid 9$; type $(0,3)$ with $k=183$ and its complement $(7,10)$ with $k=637$; and the four cases of the statement. For type $(0,3)$, Lemma 2 gives a plane meeting $K$ in a set of type $(0,3)$ of size $21$, a maximal arc of degree $3$ in $\mathrm{PG}(2,9)$, which does not exist (Cossu [5]; Ball, Blokhuis and Mazzocca [2]). For type $(2,5)$, eq:planar reads $x^2-61x+910=0$, with roots $26$ and $35$, and a plane of the first kind would need $c\in\{2,5\}\cap\{0,10\}=\emptyset$. ◻


From now on $K$ is a set of type $(2,5)$. A line is a *$k$-line* if it meets $K$ in $k$ points, a plane is a *$k$-plane* if it meets $K$ in $k$ points, and $n_P$ is the number of $5$-lines through a point $P$.


                                                        $|K|=260$                    $|K|=287$
  -------------------------------------------- ---------------------------- ----------------------------
  $5$-lines / $2$-lines                              $2912$ / $4550$              $3731$ / $3731$
  $n_P$ for $P\in K$ / $P\notin K$                     $56$ / $26$                  $65$ / $35$
  $35$-planes through $P\in K$ / $P\notin K$           $35$ / $26$                  $65$ / $56$
  $35$-planes in total                                    $260$                        $533$
  $5$-lines in a $26$-plane / $35$-plane               $26$ / $56$                  $26$ / $56$
  two-weight code $[n,4]_9$, weights            $[260,4]_9$, $\{225,234\}$   $[287,4]_9$, $\{252,261\}$
  strongly regular graph                          $(6561,2080,679,650)$        $(6561,2296,787,812)$
  Cameron--Liebler parameter $x$                           $32$                         $41$

  : Invariants of a hypothetical set $K$ of type $(2,5)$ in $\mathrm{PG}(3,9)$.


**Corollary 4**. *A set $K$ of type $(2,5)$ with respect to lines in $\mathrm{PG}(3,9)$ is a two-intersection set with respect to planes, with intersection numbers $26$ and $35$; equivalently a projective two-weight code with the parameters of Table 2. The Cayley graph on $\mathbb{F}_9^4$ with connection set $\{\lambda v:\langle v\rangle\in K,\ \lambda\in\mathbb{F}_9^*\}$ is strongly regular with restricted eigenvalues $9h-|K|$, $h\in\{26,35\}$ (and valency $8|K|$).*


*Proof.* The character sum over the connection set at $u\neq0$ is $\sum_{\langle v\rangle\in K}(9[u\cdot v=0]-1)=9|K\cap u^\perp|-|K|$; see Calderbank and Kantor [4]. ◻


**Lemma 5** (Cameron--Liebler class). *The set $\mathcal L$ of $5$-lines is a Cameron--Liebler line class with parameter $32$ if $|K|=260$ and $41$ if $|K|=287$, and its point characters $|\mathrm{star}(P)\cap\mathcal L|=n_P$ take only two values.*


*Proof.* $\chi_{\mathcal L}(\ell)=\frac13(|K\cap\ell|-2)=\sum_{P\in\ell}\frac13(\chi_K(P)-\frac15)$, so $\chi_{\mathcal L}$ lies in the row space of the point--line incidence matrix, which characterises Cameron--Liebler line classes [13]. ◻


The modular equality of Gavrilyuk and Metsch [6], $\binom x2+n(n-x)\equiv0\pmod{q+1}$ for every point character $n$, holds for $(x;n)=(32;26,56)$ and $(41;35,65)$, so it does not exclude either case.

**Lemma 6** (Duality). *If $|K|=260$, the $35$-planes form a set of type $(2,5)$ of size $260$ in the dual space, and a line is a $5$-line of $K$ if and only if it lies in five $35$-planes. If $|K|=287$, the $26$-planes form a set of type $(2,5)$ of size $287$ in the dual space, and a line is a $5$-line of $K$ if and only if it lies in two $26$-planes.*


*Proof.* For a line $\ell$, $\sum_{\pi\supset\ell}|K\cap\pi|=|K|+9|K\cap\ell|$. If $a$ of the ten planes through $\ell$ are $35$-planes, then $260+9a=|K|+9|K\cap\ell|$, so $a=|K\cap\ell|$ if $|K|=260$ and $a=3+|K\cap\ell|$ if $|K|=287$. ◻


**Lemma 7** (mod $3$). *Every line meets $K$ in $2\pmod 3$ points. Hence $\chi_K+\mathbf 1$ is a word of full weight in the kernel of the transposed point--line incidence matrix of $\mathrm{PG}(3,9)$ over $\mathbb{F}_3$, a code of dimension $820-590=230$.*


The $3$-rank $590$ was computed directly; for $\mathrm{PG}(2,9)$ the same computation gives $37$, in agreement with Hamada's formula.

## 4. Sizes and plane sections for general odd square order

In this section $q=s^2$ with $s$ odd, $p$ is the characteristic, and $K$ is a non-trivial set of type $(m,n)$ with respect to lines in $\mathrm{PG}(3,q)$, with $m=\frac12(s-1)^2$ and $n=m+s=\frac12(q+1)$ (by [16], up to complementation; note that $m$ is even and $n$ is odd).

**Lemma 8**. *Let $g$ be a collineation of prime order $p$ fixing $K$ and $U$ a $g$-invariant set of points. Then $|U\cap K|\equiv|U\cap K\cap\mathrm{Fix}(g)|\pmod p$.*


*Proof.* $(U\cap K)\setminus\mathrm{Fix}(g)$ is a union of $\langle g\rangle$-orbits of length $p$. ◻


**Lemma 9**.

1.  *$|K|$ is $K_+=\frac12(q^2+1)(q-s+1)$ or $K_-=\frac12(s-1)^2(q+1)(q+s+1)$; these are the values $\frac12\bigl(1+(q^2+q+1)(q-s)\pm s^3\bigr)$ of [16].*

2.  *Every plane meets $K$ in $m(q+s+1)$ or $n(q-s+1)$ points.*

3.  *The $n$-lines form a Cameron--Liebler line class with parameter $\frac12(q^2+1)$ if $|K|=K_+$ and $\frac12(q-1)^2$ if $|K|=K_-$. The number of $n$-lines through a point $P$ is
    $$\begin{array}{c|cc}
     & P\in K & P\notin K\\ \hline
    |K|=K_+ & \tfrac12(q+1)(q+s+1) & \tfrac12(q+1)(q-s+1)\rule{0pt}{2.6ex}\\[0.5ex]
    |K|=K_- & \tfrac12(s+1)^2(q-s+1) & \tfrac12(s-1)^2(q+s+1)
    \end{array}$$
    (for $q=9$: $65$, $35$ and $56$, $26$).*


*Proof.* Substitute in the standard equations of Lemma 1 and in the planar equation eq:planar, written for general $q$; the identities are polynomial in $s$ and were checked symbolically and in Lean (`Kp2_eq`, `Km2_eq`, `standard_eq`, `planar_sizes`). Part (3) follows as in Lemma 5. ◻


For $q=9$ these are $287$, $260$; $26$, $35$; and the parameters $41$, $32$. For $q=25$ they are $6573$, $6448$; $248$, $273$; and $313$, $288$.


*Remark 10* (The smaller plane sections exist). The subgroup of order $q+s+1$ of a Singer cycle of $\mathrm{PG}(2,q)$ has $q-s+1$ orbits, which are Baer subplanes partitioning the plane, and every line meets exactly one member of the partition in a Baer subline. So a union of $k$ of them is a set of type $(k,k+s)$ of size $k(q+s+1)$; with $k=m$ this is a planar set of type $(m,m+s)$ of the smaller size $m(q+s+1)$. For $q=9$ this is the class $26_0$. For $q=25$ the sets of size $248$ invariant under the subgroup of order $31$ are the $\binom{21}{8}=203490$ unions of eight orbits, and all of them are of type $(8,13)$.


*Proof of Theorem A.* The sizes are Lemma 9.
(1) Let $g\in\mathrm{PGL}(4,q)$ have order $p$; lift it to $A$ with $A^p=\lambda I$, and rescale by an element whose $p$-th power is $\lambda^{-1}$ (the $p$-th power map is bijective on $\mathbb{F}_q^\times$) to get $A^p=I$; then $(A-I)^p=0$, so $A=I+N$ with $N\neq0$ nilpotent and choose $v$ with $Nv\neq0=N^2v$. The line $\langle v,Nv\rangle$ is invariant with the single fixed point $\langle Nv\rangle$, so by Lemma 8 it meets $K$ in $0$ or $1$ points mod $p$. But $2m=(s-1)^2\equiv1\pmod p$ and $n\equiv m$, so $m,n\equiv\frac12\not\equiv0,1\pmod p$ (Lean: `char_p`).
(2) Let $g$ have prime order $r\mid q+1$, fix every line of a Desarguesian spread and fix no point. Every spread line meets $K$ in a multiple of $r$ points. If $r=2$, every spread line is an $m$-line, since $m$ is even and $n$ is odd; so $|K|=(q^2+1)m$. If $r$ is odd, then $r\mid n=\frac12(q+1)$ and $r\nmid m$ (otherwise $r$ divides $n-m=s$ and $s^2+1$), so $|K|=(q^2+1)n$. But
$$2(q^2+1)m=2K_+-s(q^2+1)=2K_--s(q-1)^2,\qquad 2(q^2+1)n=2K_++s(q^2+1)=2K_-+s(q+1)^2,$$
so neither is a possible size (Lean: `spread_odd`, `spread_contradiction`). A fixed-point-free involution of $\mathrm{PGL}(4,q)$ lifts to $A$ with $A^2=\lambda I$, $\lambda$ a non-square, so it is multiplication by a scalar of $\mathbb{F}_{q^2}\setminus\mathbb{F}_q$ on $\mathbb{F}_q^4=\mathbb{F}_{q^2}^2$ and fixes every line of the Desarguesian spread.
(3) Let $g$ have odd prime order $r\mid q^2+1$. Since $\gcd(q^2+1,q^2-1)=2$, the order of $q$ modulo $r$ is $4$, so after rescaling to $A^r=I$ (possible because $r\nmid q-1$) the characteristic polynomial is a product of irreducible quartics, hence $g$ acts irreducibly on $\mathbb{F}_q^4$ and has no fixed points; hence $r\mid|K|$. Now $r$ divides $2K_+=(q^2+1)(q-s+1)$. It divides none of the factors of $2K_-=(s-1)^2(q+1)(q+s+1)=(s-1)^2(s^2+1)(s^2+s+1)$: if $r\mid s-1$ or $r\mid s+1$, then $s\equiv\pm1\pmod r$ and $s^4+1\equiv2\pmod r$, so $r\mid2$, impossible; if $r\mid s^2+1$, then $s^4+1=(s^2+1)(s^2-1)+2$ gives $r\mid2$; and if $r\mid s^2+s+1$, then $s^4+1=(s^2+s+1)(s^2-s)+(s+1)$ gives $r\mid s+1$, and $s^2+s+1=s(s+1)+1$ then gives $r\mid1$. So $r\nmid 2K_-$, and $|K|=K_+$ (Lean: `singer`). ◻



*Remark 11* (Field automorphisms). Parts (1) and (3) concern elements of $\mathrm{PGL}(4,q)$, since the proofs use a matrix lift. An element of prime order $r$ of
$\mathrm{P}\Gamma\mathrm{L}(4,q)\setminus\mathrm{PGL}(4,q)$ has a field-automorphism part of order $r$, so $r$ divides $[\mathbb{F}_q:\mathbb{F}_p]=2e$, where
$q=p^{2e}$. For $r=p$ this needs $p\mid 2e$, which first happens for $q=3^6$; for an odd prime $r\mid q^2+1$ it needs
$r\mid 2e$ as well. So for $q\in\{9,25,49,81,121,169\}$ every collineation of order $p$, and every collineation of odd prime
order dividing $q^2+1$, lies in $\mathrm{PGL}(4,q)$, and (1) and (3) hold for all collineations of these orders. For general $q$
the semilinear elements of these orders would need a separate argument, for instance through their fixed subgeometry
as in Theorem B(4).


## 5. Further restrictions: Theorem B

We keep the notation of Section 4: $q=s^2$, $s$ odd, $K$ of type $(m,n)$ with $m=\frac12(s-1)^2$, $n=m+s$, $|K|\in\{K_+,K_-\}$, and $h_m=m(q+s+1)$, $h_n=n(q-s+1)$ are the two plane-section sizes. Recall $K_+-K_-=s^3$ and $h_n-h_m=q$.


**Theorem B.** Let $g$ be a collineation of prime order $r$ fixing $K$.

1.  *(Singer type on a plane.)* Suppose $g$ fixes a point $P_0$ and a plane $\pi_0\not\ni P_0$ and acts on $\pi_0$ without fixed points, so $r\mid q^2+q+1=(s^2+s+1)(s^2-s+1)$. If $r\mid s^2+s+1$, then $|K\cap\pi_0|=h_m$, and $P_0\in K$ if and only if $|K|=K_+$. If $r\mid s^2-s+1$, then $|K\cap\pi_0|=h_n$, and $P_0\in K$ if and only if $|K|=K_-$.

2.  *(The Baer subplane case.)* If moreover $r=s^2+s+1$, then $r$ exceeds $[\mathbb{F}_q:\mathbb{F}_p]=2e$, so $g$ is projectively linear; a fixed-point-free element of order $r$ on the plane $\pi_0$ lies in a Singer cycle of $\mathrm{PG}(2,q)$, and $K\cap\pi_0$ is the union of $m$ of the $s^2-s+1$ Baer subplanes that are the $\langle g\rangle$-orbits on $\pi_0$; all lines through $P_0$ whose feet lie in the same Baer subplane $B_j$ meet $K$ in the same number $\lambda_j\in\{m,n\}$; and exactly $m+s\,[P_0\in K]$ of the $\lambda_j$ equal $n$.

3.  *(Homologies.)* Suppose $g$ is a homology with centre $C$ and axis $\alpha$, of odd order $r\mid q-1$. If $r\mid s-1$ then $C\notin K$, and if $r\mid s+1$ then $C\in K$; in both cases a line $CQ$, $Q\in\alpha$, is an $n$-line if and only if $[Q\in K]\ne[C\in K]$.

4.  *(Baer involutions, $s\ge5$.)* Suppose $g$ is a Baer involution with fixed subgeometry $B\cong\mathrm{PG}(3,s)$, and let $X=K\cap B$, $b=|X|$. A line of $B$ meeting $X$ in $c$ points is an $m$-line if $c$ is even and an $n$-line if $c$ is odd, and the pair count on a single line excludes no value of $c\in\{0,\dots,s+1\}$; we do not claim that every value is realised by a global $K$. Let $N_{\rm odd}$ be the number of lines of $B$ meeting $X$ in an odd number of points, and for a plane $\pi$ of $B$ let $N_{\rm odd}(\pi)$ be the number of lines of $\pi$ with this property and $x_\pi=|X\cap\pi|$. Then
    $$|K|=K_-+s\,N_{\rm odd}-s(s+1)\,b,\qquad |K\cap\bar\pi|=h_m+s\bigl(N_{\rm odd}(\pi)-x_\pi\bigr),$$
    where $\bar\pi$ is the extension of $\pi$. Hence $N_{\rm odd}=(s+1)b$ if $|K|=K_-$ and $N_{\rm odd}=(s+1)b+s^2$ if $|K|=K_+$, and $N_{\rm odd}(\pi)-x_\pi\in\{0,s\}$ for every plane $\pi$ of $B$.


*Proof.* (1) A further fixed point $Q\notin\{P_0\}\cup\pi_0$ would make $P_0Q$ invariant; that line meets $\pi_0$ in a point fixed by $g$, contrary to the fixed-point-free action on $\pi_0$. So the points of $\mathrm{PG}(3,q)$ other than $P_0$ and those of $\pi_0$ lie in orbits of length $r$, so by Lemma 8, $|K\cap\pi_0|\equiv0$ and $|K|\equiv[P_0\in K]\pmod r$. If $r\mid s^2+s+1=q+s+1$, then $r\nmid h_n$: indeed $\gcd(s^2+s+1,s^2-s+1)=1$, and $r\mid n$ would give $r\mid s^2+1$ and hence $r\mid s$; so $|K\cap\pi_0|=h_m$; and with $q\equiv-s-1$, $s^2+s\equiv-1\pmod r$ one finds $2K_+=(q^2+1)(q-s+1)\equiv(s+1)(-2s)\equiv2$ and $K_-\equiv0$. If $r\mid s^2-s+1=q-s+1$, then $r\nmid h_m$ (as $r\mid s-1$ would give $r\mid 1$), so $|K\cap\pi_0|=h_n$; now $q\equiv s-1$, $s^2-s\equiv-1$ and $s^3\equiv-1\pmod r$ give $K_+\equiv0$ and $K_-\equiv\frac12(s-1)^2\cdot s\cdot2s\equiv(s-1)^3\equiv1$.

\(2\) The $\langle g\rangle$-orbits on $\pi_0$ are the Baer subplanes of Remark 10, so $K\cap\pi_0$ is a union of $h_m/r=m$ of them, and the line orbits through $P_0$ correspond to these subplanes. A plane $\sigma$ through $P_0$ meets $\pi_0$ in a line that is a Baer subline of one subplane $B_{j_0}$, meeting it in $s+1$ points and each of the other $s^2-s$ subplanes in one point; summing over the $q+1$ lines through $P_0$ in $\sigma$,
$$|K\cap\sigma|=s\lambda_{j_0}+\Lambda-q[P_0\in K],\qquad\Lambda=\sum_j\lambda_j .$$
Since every subplane has Baer sublines, every $j$ occurs as $j_0$. If all $\lambda_j$ were equal, every plane through $P_0$ would have the same size $(s^2+1)\lambda-q[P_0\in K]$: for $\lambda=m$ this is $h_m-sm-q[P_0\in K]$, below $h_m$; for $\lambda=n$ it is $h_n+sn-q[P_0\in K]$, larger than $h_n$; so both values occur, and as $s(n-m)=q=h_n-h_m$ we get $\Lambda-q[P_0\in K]=h_m-sm=m(q+1)$. With $\Lambda=(s^2-s+1)m+s\,\#\{j:\lambda_j=n\}$ this gives the count.

\(3\) The line $CQ$ is invariant with fixed points $C$ and $Q$ and the other $q-1$ points in orbits of length $r$, so $|K\cap CQ|\equiv[C\in K]+[Q\in K]\pmod r$. If $r\mid s-1$ then $m\equiv0$ and $n\equiv1\pmod r$; if $C\in K$, a point $Q\in K\cap\alpha$ (which exists, $K\cap\alpha$ being a plane section) gives $|K\cap CQ|\equiv2$, impossible as $r\ge3$. If $r\mid s+1$ then $m\equiv2$ and $n\equiv1$; if $C\notin K$, a point $Q\in\alpha\setminus K$ gives $|K\cap CQ|\equiv0$, impossible. The last statement is then read off from the residues.

\(4\) As in Lemma 27: a $g$-invariant line is an extended line of $B$; it carries $(q-s)/2$ conjugate pairs outside $B$, and if it meets $X$ in $c$ points and $K$ in $j$ pairs then $c+2j\in\{m,n\}$; as $m$ is even and $n$ odd the parity of $c$ decides, and $c\le s+1\le m$ for $s\ge5$, so no value of $c$ is excluded. Every point outside $B$ lies on exactly one extended line, so with $n_c$ lines of $B$ meeting $X$ in $c$ points,
$$|K|=b+\sum_c\bigl(v(c)-c\bigr)n_c,\qquad v(c)=m\ (c\text{ even}),\ n\ (c\text{ odd}),$$
and $\sum_cn_c=(s^2+1)(s^2+s+1)$, $\sum_c c\,n_c=(s^2+s+1)b$; since $K_-=m(s^2+1)(s^2+s+1)$ this is the first formula. The planar formula is the same computation in $\mathrm{PG}(2,s)$, using $h_m=m(s^2+s+1)$. Equating with $K_\pm$ and with $h_m,h_n$, and using $K_+-K_-=s^3$, $h_n-h_m=s^2$, gives the rest. ◻


*Remark 12*. For $s=3$ part (4) is Lemma 27 (there $m=2<s+1$, which forbids $c=4$). For $s=5$ the conditions of (4) are met, for instance, by the elliptic quadric $X$ of $B$ ($b=26$, every plane section a conic or a point) with $|K|=K_-$, and by $X$ a single point with $|K|=K_+$; so unlike $s=3$ the necessary conditions alone leave both size branches open at $s=5$; they do not reduce the Baer case to a few configurations.


## 6. The case $q=25$

Granted [12], the first open case is $\mathrm{PG}(3,25)$: sets of type $(8,13)$ of size $6573$ or $6448$ whose plane sections have $248$ or $273$ points. The primes dividing $|\mathrm{P}\Gamma\mathrm{L}(4,25)|$ are $2,3,5,7,13,31,313$. We built $\mathrm{PG}(3,25)$ ($16276$ points, $407526$ lines) with the same tools as for $q=9$ and checked it on the Hermitian surface $x_0^6+x_1^6+x_2^6+x_3^6=0$ ($3276$ points, line intersections $1,6,26$).

-   Order $5$ (the characteristic), fixed-point-free involutions and elements of order $13$ of spread type are excluded by Theorem A.

-   Order $313$ (Singer type): by Theorem A(3), $|K|=6573=21\cdot313$; the orbit model ($52$ point orbits; the $1302$ line orbits, all of length $313$, give $990$ distinct line conditions; the deduplicated matrix and its generator are in `q25/sym25.py`) is infeasible (CP-SAT, $4$ s). Control: with line values $\{0,1,2\}$ and $626$ points the same model is solved at once (an elliptic quadric).

-   Orders $31$ and $7$ (an irreducible cubic block plus a fixed point $P_0$ and an invariant plane $\pi_0$). Here $31=s^2+s+1$ and $7\mid s^2-s+1=21$, so Theorem B(1) applies.

    -   For $r=31$: $K\cap\pi_0$ is a union of eight of the $21$ Baer subplanes (all $\binom{21}8=203490$ such unions are sets of type $(8,13)$, Remark 10); $P_0\in K$ if and only if $|K|=6573$; and by Theorem B(2) exactly $8+5[P_0\in K]$ of the $21$ classes of lines through $P_0$ are $13$-lines. The normaliser of $\langle g\rangle$ in $\mathrm{PGL}(4,25)$ induces on the $21$ subplanes the group $\mathbb{Z}_{21}\rtimes\langle4\rangle$ of order $63$, which has $3240$ orbits on the possible sections. The full normaliser in $\mathrm{P}\Gamma\mathrm{L}(4,25)$ is larger: in a model $V=\mathbb{F}_{q^3}\oplus\mathbb{F}_q$ in which $g$ is $(v,t)\mapsto(\omega v,t)$, the semilinear map $(v,t)\mapsto(v^5,t^5)$ conjugates $g$ to $g^5$ and acts on the subplanes as multiplication by $5$, so the induced group is $\mathbb{Z}_{21}\rtimes\langle5\rangle$ of order $126$, with $1656$ orbits on the $8$-subsets; the computations below were run with the $3240$ classes. For each of them the remaining problem has $505$ orbit variables outside $\pi_0$ ($504$ free once the size, and with it membership of $P_0$, is fixed) and $13146$ line orbits; CP-SAT did not decide the first case within $300$ s, even with the redundant plane conditions ($526$ plane orbits) added, nor within $600$ s with the parametrisation of the solutions modulo $5$ (see the remark after Proposition 13) added. This case remains open.

    -   For $r=7$: $K\cap\pi_0$ is a $273$-set of type $(8,13)$ invariant under the subgroup of order $7$ of a Singer group of $\mathrm{PG}(2,25)$, and $P_0\in K$ if and only if $|K|=6448$. By Proposition 13 below there is no such planar set, so no element of order $7$ stabilises $K$.

-   Order $13$: up to conjugacy in $\mathrm{P}\Gamma\mathrm{L}(4,25)$ the subgroups of order $13$ fall in five classes: the spread type (excluded by Theorem A(2)), $Q\oplus1\oplus1$, and $Q_1\oplus Q_b$ for $b=2,3,5$ (fixed-point-free, not of spread type; $Q_1,Q_b$ $2\times2$ blocks of order $13$). Only the type $Q\oplus1\oplus1$ is analysed here; the three types $Q_1\oplus Q_b$ ($b=2,3,5$) are not excluded and remain open.

-   Order $13$, type $Q\oplus1\oplus1$ ($Q$ a $2\times2$ block of order $13$). The element fixes a line $\ell_0$ pointwise and a line $m_0$ without fixed points, and every point off $m_0$ lies in exactly one of the $26$ invariant planes $\sigma_R=\langle m_0,R\rangle$, $R\in\ell_0$, on which $g$ acts as the planar collineation $Q\oplus1$. By Lemma 8, $m_0$ is a $13$-line and $K\cap m_0$ is one of its two $g$-orbits, $\sigma_R$ is a $248$-plane if $R\in K$ and a $273$-plane otherwise, and $|K|=6573$ or $6448$ according as $|K\cap\ell_0|=8$ or $13$. We determined all planar sections: there are exactly $1464$ sets of type $(8,13)$ and size $248$ in $\mathrm{PG}(2,25)$ that are invariant under $Q\oplus1$ and contain its fixed point ($732$ for each choice of the orbit on $m_0$), and $636$ of size $273$ that do not contain it. So $K$ is given by $26$ such sections agreeing on $m_0$, and the only further conditions come from the $25^4$ lines skew to $m_0$ ($30049$ orbits). In coordinates where the skew lines are the graphs $\{(Ly,y)\}$ of the $2\times2$ matrices $L$, these say that $L\mapsto\sum_{R}\mathbf 1_{S_R}(Lr_R)$ takes only the values $8$ and $13$, where $S_R\subseteq\mathbb{F}_{25}^2$ is the affine part of the section of $\sigma_R$ and $r_R$ a representative of $R$. Using the centraliser we may fix the orbit on $m_0$, three points of $\ell_0$ in $K$, and the section of one plane up to a group of order $24$ ($82$ cases). CP-SAT with table constraints did not decide the first of these cases within two hours; this case also remains open.

-   Order $3$: homologies have their centre in $K$ by Theorem B(3), since $3\mid s+1=6$. Involutions: Theorem B(4) applies to Baer involutions; the elliptic quadric of the Baer subgeometry and a single point satisfy its counting conditions, so they do not exclude this case.

**Proposition 13**. *No set of type $(8,13)$ and size $273$ in $\mathrm{PG}(2,25)$ is invariant under a collineation of order $7$. Consequently, no set of type $(8,13)$ with respect to lines in $\mathrm{PG}(3,25)$ admits a collineation of order $7$.*


*Proof.* Since $7\nmid 2$, an element $g$ of order $7$ of $\mathrm{P}\Gamma\mathrm{L}(4,25)$ lies in $\mathrm{PGL}(4,25)$, and since $25$ has order $3$ modulo $7$ its matrix is the sum of an irreducible cubic block and a $1\times1$ block. So $g$ fixes a point $P_0$ and a plane $\pi_0$, on which it acts as an element of order $7$; by Theorem B(1), $K\cap\pi_0$ is a set of type $(8,13)$ with $273$ points. The Sylow $7$-subgroups of $\mathrm{PGL}(3,25)$ have order $7$, so every subgroup of order $7$ of $\mathrm{P}\Gamma\mathrm{L}(3,25)$ is conjugate to the subgroup $H$ of order $7$ of a fixed Singer group. The second statement therefore follows from the first, and it suffices to consider $H$.

Identify the points of $\mathrm{PG}(2,25)$ with $\mathbb{Z}_{651}$ by a Singer cycle, so that the lines are the translates of a Singer difference set $D$, $|D|=26$, and $H=93\mathbb{Z}_{651}$. An $H$-invariant set is $K=\{x: x\bmod 93\in S\}$ with $S\subseteq\mathbb{Z}_{93}$, $|S|=39$, and $K$ has type $(8,13)$ if and only if
$$N(u)=\#\{d\in D:\ (d\bmod 93)+u\in S\}\in\{8,13\}\quad\text{for all }u\in\mathbb{Z}_{93}.$$
Put $n_k=|S\cap(k+31\mathbb{Z}_{93})|\in\{0,1,2,3\}$ for $k\in\mathbb{Z}_{31}$. Adding the conditions for the three $u$ with $u\equiv t\pmod{31}$ gives
$$\textstyle\sum_k n_k=39,\qquad (An)_t=\sum_{d\in D}n_{(d+t)\bmod 31}\in\{24,29,34,39\}\quad(t\in\mathbb{Z}_{31}),$$
where $A$ is the $31\times31$ circulant whose first row counts the elements of $D$ in each residue class modulo $31$. In particular $An\equiv4\cdot\mathbf 1\pmod 5$. Over $\mathbb{F}_5$ the matrix $A$ has rank $16$, so $n\bmod5$ is determined by its $15$ coordinates outside a set of pivot columns, and as $0\le n_k\le3<5$, so is $n$. Running over the $4^{15}$ choices of these coordinates gives exactly $199299$ vectors $n$ that satisfy all conditions. The maps $k\mapsto mk+t$ with $m\in\{1,5,25\}$ and $t\in\mathbb{Z}_{31}$ are induced by translations and by the multiplier $5$ of $D$, which normalise $H$; they preserve the conditions and leave $2163$ orbits. For each orbit representative, choosing $n_k$ of the three classes $k,k+31,k+62$ of $\mathbb{Z}_{93}$ so that all $N(u)\in\{8,13\}$ is infeasible: CP-SAT proves this in at most $0.03$ s per case, and CaDiCaL with a totaliser encoding confirms all $2163$ cases (seven minutes in total). ◻


The enumeration was repeated by an independent vectorised program with a different choice of pivots, with the same $199299$ vectors. As a positive control, the same programs with intersection numbers $\{1,6\}$ and $126$ points find, in one of the $66$ classes, a set of type $(1,6)$ (a unital) invariant under $H$, which was checked directly in $\mathbb{Z}_{651}$. Without the reduction modulo $5$, the $93$-variable problem was not decided by CP-SAT in $1800$ s, by CaDiCaL in $48$ minutes, or by local search. The same reduction gives nothing comparable in three dimensions: for the order-$31$ model the orbit--line incidence matrix has $\mathbb{F}_5$-rank $380$ on $526$ orbits, leaving a space of dimension $146$.


*Remark 14* (Other orders). The argument applies to any odd square $q=s^2$ and prime $r\mid s^2-s+1$ with $q$ of order $3$ modulo $r$, provided the projected conditions, which hold modulo $s$, determine the projected vector. For $q=49$ (sets of type $(18,25)$, plane sections of size $1026$ or $1075$) and $r=43$, an invariant plane section has $1075=25\cdot43$ points, so it is given by $S\subseteq\mathbb{Z}_{57}$ with $|S|=25$. The projection to $\mathbb{Z}_{19}$ (rank $10$ modulo $7$) has $95$ solutions in $3$ classes under $k\mapsto mk+t$, $m\in\{1,7,11\}$, and none of them lifts (CP-SAT for the class representatives, and CaDiCaL for all $95$ solutions; the enumeration was repeated with a different choice of pivots); the same programs find the unitals (sets of type $(1,8)$ with $344$ points) invariant under the subgroup of order $43$. As $43\nmid2$, $49$ has order $3$ modulo $43$ and the Sylow $43$-subgroups of $\mathrm{PGL}(3,49)$ have order $43$, the proof of Proposition 13 shows that no set of type $(18,25)$ with respect to lines in $\mathrm{PG}(3,49)$ admits a collineation of order $43$. Without the projection, CP-SAT did not decide the $57$-variable problem in $120$ s. For $q=81$ and $r=73$ the projection to $\mathbb{Z}_{13}$, solved modulo $9$, leaves $12090$ vectors in $314$ classes, and the first lift was not decided in ten minutes; for $q=121$ and $r=37$ the projected systems leave too many free coordinates. A program written for general $q$ reproduces the numbers for $q=25$ ($199299$ vectors, $2163$ classes, no lift).


## 7. The case $q=9$: plane sections

**Theorem C.** Theorem C holds; this is a recomputation of Penttila and Royle [14, Tables 6--7]. The ten classes, with the number of non-trivial stabiliser elements of each order and number of fixed points, are listed in Table 3.



   class    $|\mathrm{Stab}|$  non-trivial elements (order, fixed points): number
  -------- ------------------- --------------------------------------------------------------------------------------------------
   $26_0$         $26$         $(2,13){:}1$, $(13,0){:}12$, $(26,0){:}12$
   $26_1$         $16$         $(2,11){:}5$, $(2,13){:}4$, $(4,3){:}2$, $(8,1){:}4$
   $26_2$         $80$         $(2,11){:}11$, $(4,3){:}10$, $(4,5){:}40$, $(4,11){:}2$, $(5,1){:}4$, $(10,1){:}4$, $(20,1){:}8$
   $35_0$          $2$         $(2,11){:}1$
   $35_1$         $16$         $(2,11){:}5$, $(4,3){:}2$, $(4,5){:}4$, $(8,1){:}4$
   $35_2$         $16$         $(2,11){:}1$, $(4,3){:}2$, $(8,3){:}4$, $(16,1){:}8$
   $35_3$         $40$         $(2,11){:}11$, $(4,5){:}20$, $(5,1){:}4$, $(10,1){:}4$
   $35_4$         $32$         $(2,11){:}5$, $(2,13){:}6$, $(4,3){:}6$, $(4,5){:}6$, $(8,1){:}4$, $(8,3){:}4$
   $35_5$         $32$         same numbers as $35_4$
   $35_6$         $64$         $(2,11){:}11$, $(4,3){:}10$, $(4,5){:}16$, $(4,11){:}2$, $(8,3){:}8$, $(16,1){:}16$

  : The sets of type $(2,5)$ in $\mathrm{PG}(2,9)$. Involutions with $11$ fixed points are homologies, those with $13$ are Baer involutions. The two orbits of the element of order $13$ in $26_0$ are Baer subplanes. Coordinates are in the supplement.


*Method.* Every set $S$ of type $(2,5)$ in $\mathrm{PG}(2,9)$ has a $5$-line, and $\mathrm{A}\Gamma\mathrm{L}(2,9)$ is transitive on affine points. So we may assume that the line $\ell_0:x_0=0$ is a $5$-line, that $S\cap\ell_0=T$ is one of the two representatives of the $\mathrm{P}\Gamma\mathrm{L}(2,9)$-orbits on $5$-subsets of $\ell_0$ (of lengths $180$ and $72$), and that $O=(1,0,0)\in S$.
We encode "every line meets $S$ in $2$ or $5$ points" together with the redundant dual conditions (a point lies on $5$, resp. $2$, $5$-lines if it is in, resp. outside, a $26$-set, and on $8$, resp. $5$, for a $35$-set) with totalizers, and solve with CaDiCaL.
Whenever a solution is found we compute *all* its images under $\mathrm{P}\Gamma\mathrm{L}(3,9)$ in the normal form: for every $5$-line $\ell$ of the right type and every $O'\in S\setminus\ell$, all collineations mapping $(\ell,S\cap\ell,O')$ to $(\ell_0,T,O)$; they form cosets of the stabiliser of $(\ell_0,T,O)$, of order $11520/|\mathrm{P}\Gamma\mathrm{L}(2,9):\mathrm{Stab}(T)|$. Each image is excluded by a blocking clause computed in the current instance (with its own target $T$ and split constraints); when the type of $T$ changes, the known classes are re-blocked under the new normal form, and the outputs are in any case deduplicated across instances. So every satisfiable call returns a new isomorphism class, and the final unsatisfiable call certifies that the list is complete.
For $|S|=35$ we split further by the two $2$-lines through $O$ (each point of a $35$-set lies on exactly two $2$-lines), whose directions form a $2$-subset of $\ell_0$ taken up to $\mathrm{Stab}(T)$; when one of these directions is not in $T$, the second point of $S$ on that $2$-line is fixed by a homothety with centre $O$, and all classes already known are blocked from the start.
Isomorphism classes and stabilisers are computed with nauty on the coloured point--line incidence graph, whose automorphism group is $\mathrm{P}\Gamma\mathrm{L}(3,9)$. The totals follow from the orbit--stabiliser theorem. ◻



*Remark 15* (Validation). For $|S|=26$ we also enumerated the normal-form solutions by plain SAT enumeration, without any symmetry reduction: there are $2940$ for the first and $2562$ for the second type of $T$, exactly the numbers of normal-form images of the three classes. Proposition 16 below gives four further independent checks.


For an involution $h$ of $\mathrm{PG}(2,9)$ let $\mathrm{Fix}_{25}(h)$ be the set of sets of type $(2,5)$ invariant under $h$, and let $C(h)$ be the centraliser of $h$ in $\mathrm{P}\Gamma\mathrm{L}(3,9)$. All involutory homologies are conjugate, and so are all Baer involutions; $|C(h)|=11520$ for a homology and $11232$ for a Baer involution.

**Proposition 16** (Invariant plane sections).

1.  *There are $24012$ sets of type $(2,5)$ invariant under the homology $\mathrm{diag}(-1,1,1)$. They form $19$ orbits under $C(h)$: of size $26$, three with the centre outside the set and $2$ axis points, two with the centre in the set and $5$ axis points; of size $35$, seven with the centre outside and $5$ axis points, and seven with the centre inside and $2$ axis points.*

2.  *There are $7452$ sets of type $(2,5)$ invariant under $x\mapsto x^3$. They form $6$ orbits under $C(h)$, with (size, number of points in $\mathrm{PG}(2,3)$) equal to $(26,0)$, $(26,6)$, $(35,1)$, $(35,3)$, $(35,7)$, $(35,9)$.*


*Proof.* Computation A obtained all four numbers and the orbit data by direct enumeration of invariant sets (Section 9.1). From Theorem C: the number of pairs $(S,h)$ with $S$ a set of type $(2,5)$ and $h$ a homology fixing $S$ is $\sum_S |\mathrm{P}\Gamma\mathrm{L}(3,9)|\,h(S)/|\mathrm{Stab}(S)|$, summed over the classes, where $h(S)$ is the number of homologies in $\mathrm{Stab}(S)$; dividing by the number $91\cdot81=7371$ of involutory homologies gives $11520\sum_S h(S)/|\mathrm{Stab}(S)|=24012$. For Baer involutions, of which there are $7560$, the same count gives $11232(\frac1{26}+\frac4{16}+\frac6{32}+\frac6{32})=7452$. The $C(h)$-orbits on $\mathrm{Fix}_{25}(h)$ correspond to pairs (class $S$, $\mathrm{Stab}(S)$-conjugacy class of homologies, resp. Baer involutions, in $\mathrm{Stab}(S)$), and counting these conjugacy classes in the stabilisers gives $19$ and $6$ with the stated data. ◻



**Corollary 17**. *No set of type $(2,5)$ in $\mathrm{PG}(2,9)$ has a collineation of order $3$, $7$ or $13$ other than the class $26_0$ for $13$; collineations of order $5$ occur only in $26_2$ and $35_3$, where they fix exactly one point.*


## 8. The case $q=9$: collineations of prime order

$|\mathrm{PGL}(4,9)|=9^6(9^2-1)(9^3-1)(9^4-1)=2^{12}\cdot3^{12}\cdot5^2\cdot7\cdot13\cdot41$ and $[\mathrm{P}\Gamma\mathrm{L}(4,9):\mathrm{PGL}(4,9)]=2$. Hence a collineation of prime order has order $p\in\{2,3,5,7,13,41\}$, and for odd $p$ it lies in $\mathrm{PGL}(4,9)$.

**Proposition 18**. *Up to conjugacy in $\mathrm{P}\Gamma\mathrm{L}(4,9)$ the subgroups of prime order are generated by the elements in Table 4. Here $C_d$ is a matrix of multiplicative order $d$ with irreducible characteristic polynomial, $Q_1$, $Q_2$ are $2\times2$ blocks with eigenvalues $\{\omega,\omega^4\}$ and $\{\omega^2,\omega^3\}$ for a primitive fifth root of unity $\omega\in\mathbb{F}_{81}$, and $\sigma:x\mapsto x^3$.*



  label   generator                                                fixed points   invariant lines   point orbits      line orbits
  ------- ------------------------------------------------------ -------------- ----------------- -------------- ----------------
  41      $C_{41}$ (Singer type)                                              0                 0             20              182
  13      $C_{13}\oplus1$                                                     1                 0             64              574
  7       $C_7\oplus1$                                                        1                 0            118             1066
  5a      $Q_1\oplus Q_1$                                                     0                82            164             1558
  5b      $Q_1\oplus Q_2$                                                     0                 2            164             1494
  5c      $Q_1\oplus I_2$                                                    10                 2            172             1494
  3       $I+N$, types $(2,1,1),(2,2),(3,1)$                           91/10/10         172/91/10    334/280/280   2602/2548/2494
  2a      $\mathrm{diag}(-1,1,1,1)$ (homology)                               92               182            456             3822
  2b      $\mathrm{diag}(-1,-1,1,1)$ (biaxial)                               20               102            420             3782
  2c      $J\oplus J$, $J^2=\lambda I$, $\lambda$ a non-square                0                82            410             3772
  2d      $\sigma$ (Baer involution)                                         40               130            430             3796

  : Subgroups of prime order of $\mathrm{P}\Gamma\mathrm{L}(4,9)$ up to conjugacy. Fixed points are pointwise fixed; the column headed invariant lines counts lines mapped to themselves setwise; the orbit columns count orbits on points and on lines. The three order-3 types are listed in the order $(2,1,1)$, $(2,2)$, $(3,1)$.


*Proof.* For $p\notin\{2,3\}$ lift $g$ to $A\in\mathrm{GL}(4,9)$ with $A^p=\lambda I$; as $x\mapsto x^p$ is a bijection of $\mathbb{F}_9^*$ we may take $A^p=I$. Then $A$ is semisimple and determined up to conjugacy by its characteristic polynomial, a product of factors $x-1$ and of irreducible factors of $x^p-1$, of degree $\mathrm{ord}_p(9)=4,3,3,2$ for $p=41,13,7,5$. For $p=41$ this is one quartic; for $p=7,13$ a cubic times $x-1$, and the cubics are permuted transitively by $A\mapsto A^j$ (equivalently, $41,13,7$ divide $|\mathrm{PGL}(4,9)|$ exactly once, so these subgroups are Sylow subgroups). For $p=5$ the possibilities $Q_1^2$, $Q_1Q_2$ and $Q_1(x-1)^2$ give 5a, 5b, 5c ($A\mapsto A^2$ swaps $Q_1$ and $Q_2$).
For $p=3$, cubing is bijective on $\mathbb{F}_9^*$, so $A^3=I$ and $N=A-I$ satisfies $N^3=0$; the three Jordan types remain, and $A$, $A^2$ have the same type.
For $p=2$ and $g\in\mathrm{PGL}(4,9)$, lift to $A$ with $A^2=\lambda I$. If $\lambda$ is a square we may take $A^2=I$, which gives 2a and 2b. Otherwise $A$ has eigenvalues $\pm\sqrt\lambda\notin\mathbb{F}_9$ and $\mathbb{F}_9[A]\cong\mathbb{F}_{81}$ makes $\mathbb{F}_9^4$ a $2$-dimensional $\mathbb{F}_{81}$-space; this class is unique. If $g\notin\mathrm{PGL}(4,9)$ then $g:x\mapsto Ax^\sigma$ with $AA^\sigma=\lambda I$, $\lambda\in\mathbb{F}_3^*$, and after rescaling by an element of norm $\lambda^{-1}$, $AA^\sigma=I$. By Hilbert's Theorem 90 for $\mathrm{GL}_4$, $A=B^{-1}B^\sigma$, so $g$ is conjugate to $\sigma$. ◻


**Proposition 19** (Order $3$). *No collineation of order $3$ fixes $K$.*


*Proof.* Lift to $A=I+N$ as above. Choose $v$ with $Nv\neq0$ and $N^2v=0$ (any $v\notin\ker N$ if $N^2=0$, otherwise $v=Nu$ with $N^2u\neq0$). The line $\ell=\langle v,Nv\rangle$ is invariant, $A$ maps $v+cNv$ to $v+(c+1)Nv$, and $\langle Nv\rangle$ is its only fixed point. By Lemma 8, $|\ell\cap K|\equiv0$ or $1\pmod3$; but $2\equiv5\equiv2\pmod 3$. ◻


*Remark 20*. The argument works for any set of type $(m,m+\sqrt q)$ in $\mathrm{PG}(r,q)$, $r\ge3$, $q=p^{2e}$ odd: by [16], $m\equiv(\sqrt q-1)^2/2\equiv 1/2\pmod p$ (also for the complement), and $1/2\not\equiv0,1\pmod p$. So no element of order $p$ of $\mathrm{PGL}(r+1,q)$ fixes such a set.


**Proposition 21** (Spread-type elements). *Neither an involution of type 2c nor an element of type 5a fixes $K$. (This is Theorem A(2) for $q=9$.)*


*Proof.* Both act as multiplication by a scalar of $\mathbb{F}_{81}\setminus\mathbb{F}_9$ on $\mathbb{F}_9^4=\mathbb{F}_{81}^2$, so they fix each of the $82$ lines of the Desarguesian spread of $1$-dimensional $\mathbb{F}_{81}$-subspaces, and have no fixed points. By Lemma 8 every spread line meets $K$ in a multiple of $p$: $2$ points for $p=2$, $5$ for $p=5$. As the spread partitions the points, $|K|=164$ or $410$. ◻


**Lemma 22** (Orders $41$, $13$, $7$). *Let $g$ fix $K$. If $g$ has order $41$ then $|K|=287$. If $g=C_{13}\oplus1$, with fixed point $P_0$ and invariant plane $\pi_0$, then $K\cap\pi_0$ is a $26$-set with a fixed-point-free collineation of order $13$, and $P_0\in K$ if and only if $|K|=287$. If $g=C_7\oplus1$ then $K\cap\pi_0$ is a $35$-set with a fixed-point-free collineation of order $7$.*


*Proof.* Lemma 8 with $U$ the whole space and $U=\pi_0$: $260\equiv14$, $287\equiv0\pmod{41}$; $26\equiv0$, $35\not\equiv0$, $260\equiv0$, $287\equiv1\pmod{13}$; $35\equiv0$, $26\not\equiv0\pmod 7$. ◻


**Corollary 23**. *No collineation of order $7$ fixes $K$.*


*Proof.* By Theorem C (Table 3) no $35$-set of type $(2,5)$ has a collineation of order $7$. Independently, a direct check of the $\binom{13}{5}=1287$ unions of five orbits of $C_7$ on $\pi_0$ finds no set of type $(2,5)$ of size $35$ (there are $13$ orbits of size $7$). ◻


**Lemma 24** (Order $5$). *If $g=Q_1\oplus I_2$ (5c) fixes $K$, with fixed line $\ell$ and invariant line $m$ without fixed points, then $m$ is a $5$-line, the ten planes $\langle m,P\rangle$, $P\in\ell$, are invariant with the single fixed point $P$, and $\langle m,P\rangle$ is a $26$-plane if $P\in K$ and a $35$-plane otherwise. If $g=Q_1\oplus Q_2$ (5b) fixes $K$, with invariant lines $W_1,W_2$, then $W_1$ and $W_2$ are $5$-lines and $|K|=260$.*


*Proof.* The invariant subspaces of 5c are $U\oplus W'$ with $U$ inside the fixed $2$-space and $W'\in\{0,W\}$, $W$ the $Q_1$-block. Apply Lemma 8 to $m$ and to $\langle m,P\rangle$ ($26\equiv1$, $35\equiv0\pmod5$). For 5b there are no fixed points, $W_1,W_2$ are invariant, and $5\mid|K|$. ◻


**Lemma 25** (Homologies, 2a). *Let $g$ be an involutory homology with centre $C$ and axis $\alpha$ fixing $K$, and $A=K\cap\alpha$. For $Q\in\alpha$ the line $CQ$ is invariant with fixed points $C,Q$; the other eight points form four $g$-orbits, and it is $K\cap CQ$, not the whole line, that the cases below describe.*

1.  *If $C\in K$: $CQ$ is the $2$-line $\{C,Q\}$ for $Q\in A$, and a $5$-line consisting of $C$ and two orbits for $Q\notin A$; $|K|=365-3|A|$.*

2.  *If $C\notin K$: $CQ$ consists of $Q$ and two orbits for $Q\in A$ (a $5$-line), and of one orbit for $Q\notin A$ (a $2$-line); $|K|=182+3|A|$.*

*Every line not through $C$ lies in exactly one plane through $C$, and $g$ induces a planar homology on each such plane.*


*Proof.* $|K\cap CQ|\equiv[C\in K]+[Q\in A]\pmod 2$ and $|K\cap CQ|\in\{2,5\}$ fix the number of orbits; the lines $CQ$ partition the points other than $C$. ◻


So $K$ is determined by $A$, by $[C\in K]$ and by the choice of orbits on the $91$ lines $CQ$, and $K$ is of type $(2,5)$ if and only if each of the $91$ planes through $C$ meets $K$ in a set of type $(2,5)$.

**Lemma 26** (Biaxial involutions, 2b). *Let $g$ fix the skew lines $\ell_1,\ell_2$ pointwise and fix $K$; put $a_i=|K\cap\ell_i|$. For $P\in\ell_1$, $Q\in\ell_2$ the transversal $PQ$ contains, besides $P,Q$, four non-fixed pairs; of these $K\cap PQ$ contains one $g$-orbit of size two if $P,Q\notin K$, two if exactly one of them is in $K$, and none if both are. Hence $|K|=a_1+a_2+4(a_1(10-a_2)+a_2(10-a_1))+2(10-a_1)(10-a_2)$, which is $260,287,260$ for $(a_1,a_2)=(2,2),(2,5),(5,5)$. For $Q\in\ell_2$ the plane $\langle\ell_1,Q\rangle$ is invariant and $g$ induces on it the homology with axis $\ell_1$ and centre $Q$.*


**Lemma 27** (Baer involutions, 2d). *Let $K$ be invariant under a Baer involution with fixed subgeometry $B\cong\mathrm{PG}(3,3)$, $X=K\cap B$ and $b=|X|$. Every point outside $B$ lies on exactly one extended line of $B$, which carries three conjugate pairs outside $B$. No line of $B$ lies in $X$; a line of $B$ with $c$ points of $X$ carries $1,2,0,1$ pairs of $K$ for $c=0,1,2,3$ and is a $2$-line for even $c$ and a $5$-line for odd $c$. With $n_c$ the number of lines of $B$ meeting $X$ in $c$ points and $N_{\mathrm{odd}}=n_1+n_3$,
$$|K|=260+3N_{\mathrm{odd}}-12b=260+30b-3b^2+12n_3 .$$
So $b(b-10)=4n_3$ if $|K|=260$ and $(b-1)(b-9)=4n_3$ if $|K|=287$; in particular $b\in\{0,1\}$ or $b\ge9$. Similarly an extended plane $\pi$ of $B$ meets $K$ in $26+3N_{\mathrm{odd}}(\pi)-3x=26+12x-3x^2+12n_3(\pi)$ points, $x=|X\cap\pi|$.*


*Proof.* A $\sigma$-invariant line is defined over $\mathbb{F}_3$, so it is an extended line of $B$; two distinct extended lines, if they meet, meet in a fixed point, hence in $B$ (they may also be skew); and $40+130\cdot6=820$ shows that the extended lines cover the points outside $B$. If a line of $B$ has $c$ points of $X$ and $j$ pairs of $K$, then $c+2j\in\{2,5\}$ forces $(c,j)\in\{(0,1),(1,2),(2,0),(3,1)\}$. So $|K|=b+2n_0+4n_1+2n_3$; combine with $\sum n_c=130$, $\sum cn_c=13b$, $\sum c(c-1)n_c=b(b-1)$. The planar identity is proved in the same way in $\mathrm{PG}(2,3)$. ◻


**Proposition 28**. *Up to $\mathrm{PGL}(4,3)$ there are exactly nine sets $X\subseteq\mathrm{PG}(3,3)$ that satisfy the conditions of Lemma 27 (no line of $B$ in $X$; every plane of $B$ with $x$ even and $N_{\mathrm{odd}}(\pi)=x$, or $x$ odd and $N_{\mathrm{odd}}(\pi)=x+3$; and the global identity): $b\in\{0,10,18,20,26\}$ for $|K|=260$ and $b\in\{1,9,19,27\}$ for $|K|=287$.*


*Computation.* "No full line" and "at most nine points in a plane" are inherited by subsets, so all candidates arise from an orderly generation of such subsets of $\mathrm{PG}(3,3)$, with isomorph rejection by nauty. Each candidate is then filtered by the plane condition (every plane of $B$ with $x=|X\cap\pi|$ even has $N_{\mathrm{odd}}(\pi)=x$, and with $x$ odd has $N_{\mathrm{odd}}(\pi)=x+3$; the parity dichotomy is forced because every point of $\mathrm{PG}(2,3)$ lies on four lines, so $N_{\mathrm{odd}}(\pi)$ is even) and by the global identity; the survivors are the nine sets listed. The numbers of classes before filtering, for $b=0,\dots,27$, are 1, 1, 1, 2, 3, 5, 10, 18, 35, 69, 133, 231, 365, 490, 543, 483, 330, 191, 96, 47, 20, 11, 5, 3, 2, 1, 1, 1, and there are none with $b\ge 28$ (the complement would be a blocking set with fewer than $13$ points). ◻


## 9. The case $q=9$: the computations

Both computations represent $\mathrm{PG}(3,9)$ over $\mathbb{F}_9=\mathbb{F}_3[i]/(i^2+1)$ and use *orbit models*: for a group $H$, an $H$-invariant set is a union of $H$-orbits on points; there is one Boolean variable $x_O$ per point orbit and, for every line orbit with representative $\ell$, the condition $\sum_O|O\cap\ell|\,x_O\in\{2,5\}$. By Proposition 3 no size constraint is needed. Unit clauses fixing some orbit variables encode the without-loss-of-generality reductions described below. The two computations were written separately and share no code: each has its own field and incidence implementation (`computation_A/geom.py`, `code/pg9.py`), its own orbit models and its own solver drivers; what they share is the standard encoding $a+3b$ of $\mathbb{F}_9$ and the mathematical reductions stated in the paper.

### 9.1 Computation A

Three encodings were used: (E1) a CNF of the line conditions with a layered partial-sum automaton, solved with CaDiCaL 1.5.3; (E2) a CP-SAT model with the plane conditions and all identities of Table 2 (OR-Tools 9.15); (E3) an auxiliary-free CNF that, per line, blocks every inclusion-minimal set of selected orbits forcing a weight above $5$ and every exact assignment of weight in $\{0,1,3,4\}$ (the clauses carry negative literals for the selected orbits and positive literals for the other orbits on the line), solved with Glucose 4. (E1) is primary; every class with $p\ge5$ was settled by (E1) and (E3), and for 5b the (E3) run used no without-loss-of-generality assumptions. For the smaller runs CaDiCaL emitted DRAT proofs, checked with drat-trim [18]; the proof files (48--133 MB each) were deleted after checking and are not in the supplement, but `sat_inv.py` regenerates and re-checks them. Not every run has a DRAT certificate: the dagger in Table 5 marks the runs that do.
For the involutions the centraliser was used to fix points: for 2a a frame of the axis; for 2b two or three points on each fixed line (the three runs are indexed by $(a_1,a_2)=(2,2),(2,5),(5,5)$; on a $5$-line three points of $K\cap\ell_i$ are fixed and the remaining points are free, which is exhaustive by the $3$-transitivity of $\mathrm{PGL}(2,9)$); for 2d the cases $b=0$, $b=1$ and $b\ge2$ with two fixed points of $X$, split by the number $c\in\{2,3\}$ of points of $X$ on the line joining them.
For 2a and 2d these normalisations were not enough, and the final runs split by invariant plane sections (Proposition 16, obtained by direct enumeration): for 2a the plane $\langle C,m\rangle$, $m$ a $5$-line of $A$ if $C\in K$ and a $2$-line if $C\notin K$, meets $K$ in a $26$-set from the five orbits of marked sections of that kind (the three isomorphism classes of $26$-sets, split by $C\in K$ and by the choice of the distinguished line), and a second invariant plane through the line $\langle e_0,e_1\rangle$ is fixed modulo the remaining centraliser, giving $27$ subcases for $C\in K$ and $35$ for $C\notin K$; for 2d an extended plane of $B$ through a point of $X$ is fixed to one of the classes with $x>0$, and for $X=\emptyset$ two $B$-planes are fixed. The $X\ne\emptyset$ splits ($b=1$, and $b\ge2$ with $c\in\{2,3\}$) give $5$ runs and the $X=\emptyset$ case $8$; $11$ of the $13$ carry a DRAT certificate, and the $b=1$ case was also run separately ($129$ s).
Positive controls: with the group of order $7$, line values $\{1,4,10\}$ and plane values $\{28,37\}$ the solvers find a set of $280$ points with the line distribution $1680/5670/112$ of the Hermitian surface $H(3,9)$; in $\mathrm{PG}(2,9)$ all three encodings find sets of type $(2,5)$ of both sizes; for $p=41$ all $\binom{20}{7}=77520$ unions of seven orbits were checked directly, which is a direct exclusion check rather than a positive control.

### 9.2 Computation B

The orbit models are decided by CP-SAT (lines $\sum x=2+3b_\ell$, planes $\sum x=26+9c_\pi$) and, independently, by CaDiCaL on a totalizer encoding that also contains the star conditions $\sum_{\ell\ni P}b_\ell=26+9z+30x_P$ ($z=1$ iff $|K|=287$). The reductions are different from Computation A:

-   41 and 13: the plain orbit models; for 13 also each of the $21$ invariant $26$-sets in $\pi_0$ fixed.

-   7: Corollary 23, without a three-dimensional search.

-   5c: by Lemma 24 the ten planes $\langle m,P\rangle$ cover all points and pairwise meet in $m$; their sections are $g$-invariant planar sets containing a fixed $g$-orbit of $m$. Brute force over orbit unions gives $2$ possible sections when $P\in K$ and $4$ when $P\notin K$. Choosing one per plane, subject to the lines skew to $m$, is infeasible for $K\cap\ell$ a $2$-set and for both $\mathrm{PGL}(2,9)$-classes of $5$-sets.

-   5b: the plane $\tau=\langle W_1,R\rangle$ with $R\in K\cap W_2$ meets $K$ in a planar $(2,5)$-set with $5$-line $W_1$ through a fixed $g$-orbit and containing $R$. From Theorem C there are $2562$ such sections of size $26$ and $69120$ of size $35$; modulo the $40$ centraliser elements preserving the configuration, $65$ and $1728$ representatives. Each orbit model with $\tau$ fixed is infeasible.

-   2a: by Lemma 25, for each class of $A$ (Theorem C) and each value of $[C\in K]$, an exact constraint problem with one variable per line $CQ$ (the choice of orbits) and one table constraint per plane through $C$ (the choices giving a $(2,5)$-section); tables of $2$ to $104$ rows. All $20$ problems are infeasible.

-   2b: $K\cap\ell_1$ and $K\cap\ell_2$ up to $\mathrm{PGL}(2,9)$ (one class of $2$-sets, two of $5$-sets), and the section of $\langle\ell_1,Q_0\rangle$, $Q_0\in\ell_2\setminus K$, among the homology-invariant sections with the given axis section ($188$, $44$, $106$ of them, enumerated by SAT), modulo $\mathrm{diag}(B,\mu)$ with $B$ fixing $K\cap\ell_1$: $32$ subcases.

-   2d: the nine sets $X$ of Proposition 28. For six of them some extended plane of $B$ has no $\sigma$-invariant $(2,5)$-section with the required fixed part. The other three ($b=0,1,27$) give infeasible constraint problems with one variable per extended line of $B$ (the choice of pairs), all $7462$ line conditions and one table per extended plane of $B$. The tables were recounted for every plane and every $X$ by an independent planar SAT enumeration.

Positive controls: replacing $\{2,5\}$ by $\{1,4,10\}$ and requiring $280$ points, the orbit models are feasible for 7, 5b, the three classes of order $3$, 2b and 2d (found in $1$--$73$ s; each solution has line intersections $\{1,4,10\}$), all of which meet $\mathrm{P}\Gamma\mathrm{U}(4,3)$, and infeasible for 41, 13, 5a and 5c, which do not. For 2a no solution was found within $300$ s; but the standard Hermitian surface $x_0^4+x_1^4+x_2^4+x_3^4=0$ is invariant under the representatives of 2a, 2b and 2d, and fixing half of the orbit variables to it gives a feasible model at once.

### 9.3 Results

Table 5 lists every class and the route that excludes it. Where a computational route is used, every run reported unsatisfiability; the classes $7$, $5a$, $2c$ and $3$ are excluded by the propositions named in the table, and $2d$ partly by plane tables.


  class   Computation A                                                                                                  Computation B
  ------- -------------------------------------------------------------------------------------------------------------- ---------------------------------------------------------------------------------
  41      (E1) [unsat]{.sans-serif} $0.01$ s$^\dagger$; (E2), (E3) [unsat]{.sans-serif}; all $77520$ unions enumerated   CP-SAT $0.2$ s; CaDiCaL $<1$ s
  13      (E1) $1.85$ s$^\dagger$; (E2) $11.6$, $25.5$ s; (E3) $0.77$ s                                                  CP-SAT $12$ s; CaDiCaL $17$ s; $21$ fixed sections
  7       (E1) $0.06$ s$^\dagger$; (E2) for $|K|=260$, $21$ s; (E3) $0.01$ s                                             Corollary 23 (planar)
  5a      (E1) $23.4$ s; (E3) $9.6$ s                                                                                    Proposition 21
  5b      (E1) $1178$ s; (E3), no WLOG, $921$ s                                                                          $65+1728$ sections, CP-SAT; $8$ re-checked by CaDiCaL
  5c      (E1) $33.5$ s; (E3) $188.8$ s                                                                                  plane gluing ($<1$ s); CaDiCaL $23$--$33$ s
  3       Proposition 19; (E1) sanity runs$^\dagger$         Proposition 19
  2a      $27+35$ two-plane subcases, (E1), max $492$ s                                                                  $20$ table problems; each also CaDiCaL ($13$--$640$ s)
  2b      $(2,2)$: $133$ s; $(2,5)$: $97$ s; $(5,5)$: $105$ s                                                            $32$ subcases; CP-SAT $0.1$--$320$ s; CaDiCaL $13$--$600$ s
  2c      Proposition 21                                   Proposition 21
  2d      plane splits $5+8$ subcases, $11$ with DRAT$^\dagger$; $b=1$ separately $129$ s                                $9$ sets $X$; $6$ by plane tables, $3$ table problems ($12$--$129$ s)

  : All classes of subgroups of prime order of $\mathrm{P}\Gamma\mathrm{L}(4,9)$; every run reported unsatisfiability. Times are single-thread wall-clock times on a shared $2$-core machine. $^\dagger$: DRAT proof checked with drat-trim.


**Theorem D.** Theorem D holds.


*Proof.* A non-trivial stabiliser contains an element of prime order. By Proposition 3 we may assume that $K$ has type $(2,5)$, and by Proposition 18 the subgroup it generates is conjugate to one in Table 4. Each class is excluded by Propositions 19, 21 and Corollary 23, or by the computations of Table 5. Marshall [12] proves the stronger statement (no such set at all); this proof is independent of it and is what checks the symmetric part. ◻


## 10. What the Lean tree checks

The arithmetic content of the paper is formalised in Lean 4 in the tree `lean/` of the repository <https://github.com/jpbald93/two-intersection-sets-pg3q-symmetries>, pinned at commit `6ee71c9` (Lean 4.33.1, Mathlib `0df444a360`). The file `TIV4/Basic.lean` contains 23 declarations and `TIV4/Axioms.lean` prints their axioms.

For general odd square $q$ it checks: the closed forms of Lemma 9 ($K_\pm^2$ against Tallini Scafati's expression), the standard line equations after eliminating the number of $n$-lines, the factorisation that gives the two plane-section sizes, the residue $m\equiv n\equiv\frac12\pmod p$ used in Theorem A(1), the spread contradiction of Theorem A(2) for $r=2$ and for odd $r\mid q+1$, and the divisibility argument of Theorem A(3) for primes $r\mid q^2+1$ (including the cases $r\mid s\pm1$). For $q=9$ it checks the finite enumeration behind Proposition 3 (all $(m,n,k)$ with $0\le m<n\le10$, $1\le k\le819$, satisfying the standard equations and the integrality conditions), the size and planar quadratics, the numbers in Table 2 and the modular equality, the congruences of Lemma 22, the sizes in Lemmas 25 and 26, the Baer counting identity and its consequence, and the orbit--stabiliser arithmetic of Proposition 16 and Theorem C. It also records the parameters of Table 1 at $q=9,25,49$.

Every declaration is proved: there is no `sorry`, `admit` or `native_decide`. `lake build` completes 8 708 jobs with exit code 0, and `#print axioms` reports only `propext`, `Quot.sound` and `Classical.choice`; the finite enumerations (`survivors_eq`, `size_quadratic`, `planar_quadratic`, `table1`, `congruences_q9`, `involution_sizes`, `invariant_counts`, `q9_incidence_numbers`) depend on no axiom. The geometric reductions themselves --- invariant lines and planes, spreads, fixed points, the classification of prime-order collineations, the SAT computations --- are not formalised. What is checked is the arithmetic they reduce to, and the verification section says so again.

## 11. Verification

The paper was checked in layers; the records listed here are in the deposit.

*Prior art.* `SCOUT.md` records the nine-source search of 4 December 2026 (arXiv, zbMATH, Crossref, Semantic Scholar, Zenodo, Hexagon, GitHub authenticated code search, the atlas-lean tree and Mathlib at the pin, and general web search), with a verdict row per claim. `GATE.md` freezes 20 claim rows before the first Lean file and records the decision `REFRAME`: the sizes and plane sections are Tallini Scafati's, the planar classification is Penttila--Royle's, and non-existence at $q=9$ is Marshall's, so the paper claims only the collineation restrictions and the $q=25$, $q=49$ exclusions.

*Review.* Three models of different families (a GPT-class, a Claude-class and a Gemini-class model) pre-reviewed the manuscript in eight parts each; the 24 raw reports are in `reviews/`, and `REVIEW_TRIAGE.md` dispositions every finding. No mathematical blocker was found; this is an automated pre-review, not peer review. The corrections applied include the attribution of Theorem A's sizes, the divisibility argument of Theorem A(3), the scope of "every value of $c$ occurs" in Theorem B(4), the missing order-3 row of Table 4 (the ten subgroup classes), the independence wording in Section 9, and the DRAT retention statement.

*Lean.* Pin `6ee71c9`: 23 declarations, 8 708 jobs, exit 0, no forbidden construct, the three standard axioms. Beyond the build, the tree was put through the house layers: a tamper suite (five planted defects, all rejected), an axiom audit, a definition-bridge inventory, name and line anchors, a statement-by-statement reading of the prose against the code (39 statements), a blind re-statement of the arithmetic by a model that saw neither the Lean nor the reviews, an independent restatement audit of 37 declarations against the prose by a second model, and a claim-by-claim comparison with the literature (17 claims, with the evidence level of each). Records: `STATEMENT_SHEET.md`, `LAYER13_COMPARISON.md`, `LAYER14_RESTATEMENT_AUDIT.md`, `LAYER15_CLAIMS.md`, `VERIFICATION.md`. The supplement's file (Lean 4.25, core only) is reproduced in `supplement/`; the pinned tree is its port to Lean 4.33.1 with Mathlib, the only changes being `import Mathlib` and one `simp only` replaced by explicit rewrites, plus the numerical parameters, the two group-order bridges and the axiom audit.

*Recomputation.* The following were re-run on this occasion, from the supplement:

-   Table 4: all ten classes, with fixed points, fixed lines, point orbits and line orbits, reproduced (the order-3 entries 172/91/10 fixed lines and 2 602/2 548/2 494 line orbits are the ones added to the table);

-   the $3$-ranks: $590$ for $\mathrm{PG}(3,9)$ and $37$ for $\mathrm{PG}(2,9)$, nullity $230$ (101 s);

-   the order-$41$ enumeration: all $\binom{20}{7}=77\,520$ unions of seven orbits, none valid;

-   Proposition 13 at $q=25$: rank $16$ over $\mathbb{F}_5$, $199\,299$ projected vectors (two independent enumerations, identical), $2\,163$ classes, all $2\,163$ lifts infeasible by CP-SAT, and the CaDiCaL check of all $2\,163$ cases; the unital control is found;

-   the orbit--stabiliser totals $24\,012$ and $7\,452$ and the class totals $9\,634\,464$ and $61\,827\,948$ (also kernel-checked).

*Not re-run.* The full Computation A and Computation B suites were not repeated end to end on this machine: the solver versions and the $\mathrm{PG}(3,9)$ models are as supplied, and only the runs listed above were repeated. The DRAT certificates for the smaller Computation A runs were checked in the original session and then deleted; they are regenerable by `sat_inv.py` but are not in the deposit. The order-$31$ and order-$13$ models at $q=25$ were not re-run; they are undecided in any case. The $q=49$ enumeration was re-checked with the supplement's independent pivot order (95 projected solutions, all 95 lifts UNSAT by CaDiCaL), but the full $q=49$ model was not rebuilt here. Apart from the runs marked with a dagger in Table 5, the exclusions that rest on a solver are *computational and uncertified* in the sense that no proof object is deposited for them: Theorem D, the order-$43$ exclusion at $q=49$ and the order-$313$ model at $q=25$ rest on solver verdicts, mitigated by the second computation where one exists.

## 12. Prior art and what is new

The search is recorded in `SCOUT.md`; this is its summary. The queries and hit counts are there, with the sources read. The outcome:

-   *Sizes and plane sections.* Tallini Scafati [16, 17] proves $q=s^2$, $n-m=s$ and the two sizes; the standard parameters are worked out in Innamorati and Zuanni [10] (Result 2.1 and Remark 3.3) and in Zuanni [19], and the line--plane link used for the plane sections is Section 4 of [10]. These are not new here.

-   *Planar classification.* Penttila and Royle [14, Tables 6--7] classify the sets of type $(2,5)$ in $\mathrm{PG}(2,9)$: three classes of size $26$ with stabilisers $80,26,16$ and seven of size $35$ with $64,40,32,32,16,16,2$. Theorem C is a recomputation; the element and fixed-point data of Table 3 are the form we need and were obtained independently.

-   *Non-existence at $q=9$.* Marshall [12] proves it by certified SAT, with $1\,224$ checked refutations; it is not yet refereed. Theorem D is implied by it and is an independent check of the symmetric part.

-   *Cameron--Liebler parameter.* The observation that the $5$-secants form a Cameron--Liebler class with parameter $32$ or $41$ and two point characters is Gavrilyuk and Matkin [7]; we use it; the general-$q$ form of the count in Lemma 9(3) is a routine extension of their observation, not claimed as new mathematics.

-   *Symmetries.* No earlier work on collineation groups of two-intersection sets in $\mathrm{PG}(3,q)$ was found: zbMATH queries for two-intersection with collineation, symmetry or group return nothing on this object; arXiv has no paper on sets of type $(8,13)$ or on the $q=25$ case; Hexagon has no hit; GitHub code search finds no Lean, Coq or Isabelle formalisation; the atlas-lean wanted list has no finite-geometry entry. What is new is Theorem A(1)--(3), Theorem B(1)--(4), Proposition 13 and Remark 14.

To our knowledge the collineation restrictions of Theorems A and B, and the exclusions of order $7$ at $q=25$ and order $43$ at $q=49$, are new. The size and plane-section formulas are Tallini Scafati's, and Theorem C recomputes Penttila and Royle's classification; we claim no priority over those.

## 13. Limits and open cases

*Relation to [12].* Marshall's proof normalises at a point of $K$: the $2$-secants through a point of $K$ form a set of type $(2,5)$ in the quotient plane, so one of the ten classes of Theorem C, and the remaining search is split into $1\,224$ SAT problems whose refutations are certified. Our Theorem D is a consequence of that result, obtained with other normal forms, encodings and solvers; it covers every configuration with a non-trivial symmetry. Theorem C agrees with [14] as compared in Marshall's `LITERATURE-CHECK.md`. The search without symmetry outlined below is a proposed third route, not a completed one.

*General $q$.* For $q\ge25$ the problem is open. For $q=25$, the elements of prime order that are not yet excluded have order $2$, $3$, $13$ (types $Q\oplus1\oplus1$ and $Q_1\oplus Q_b$, $b=2,3,5$) or $31$. The reduction modulo $p$ used for order $7$ applies whenever an element acts on an invariant plane through a subgroup of a Singer group: modulo $p$ the line conditions on a quotient by a larger subgroup of the Singer group determine part of the coordinates from the others (here $16$ of $31$), which can make an exhaustive search on the quotient possible. Theorem A and Lemma 9 hold in general, and the $n$-lines of a hypothetical example form a Cameron--Liebler line class with parameter $\frac12(q^2+1)$ or $\frac12(q-1)^2$ with only two point characters. For $|K|=K_+$ this is the parameter $\frac12(q^2+1)$ of the Bruen--Drudge family [3]; a hypothetical example would give a Cameron--Liebler class with this parameter and only two point characters.

*Higher dimensions.* A set $A$ of type $(m,n)$ with respect to lines in $\mathrm{PG}(4,q)$ has the property that its $n$-secants form a Cameron--Liebler line class of $\mathrm{PG}(4,q)$ whose point weights take two values. Conversely, a Cameron--Liebler line class of $\mathrm{PG}(4,q)$ whose restrictions to the solids take at most two parameters has point weights taking at most two values, and so is trivial or comes from such a set [1, Thm. C]. So the existence question in dimension $4$ is the special case of the classification of Cameron--Liebler line classes of $\mathrm{PG}(4,q)$, $q$ an odd square, in which only two solid parameters occur; for $q=9$, a hypothetical set would have solid sections of type $(2,5)$ in $\mathrm{PG}(3,9)$, which [12] excludes. This does not classify arbitrary Cameron--Liebler classes in dimension four.

*A search without symmetry.* Theorem C makes a direct search possible. We record the normal form that we use for it.

**Proposition 29**. *Every set $K$ of type $(2,5)$ in $\mathrm{PG}(3,9)$ is equivalent under $\mathrm{P}\Gamma\mathrm{L}(4,9)$ to one in which*

1.  *the plane $\pi_0:x_3=0$ is a $26$-plane whose section is one of $26_0,26_1,26_2$;*

2.  *a fixed $5$-line $\ell\subset\pi_0$ of that section is chosen up to its stabiliser ($1$, $4$ and $3$ choices for $26_0,26_1,26_2$);*

3.  *the plane $\pi_1=\langle\ell,(0,0,0,1)\rangle$ is a $26$-plane, and its section is one of $69$ explicit sets in total, over all choices in (1) and (2).*


*Proof.* Every $K$ has $26$-planes (Table 2), and the stabiliser of $\pi_0$ induces $\mathrm{P}\Gamma\mathrm{L}(3,9)$ on it, which gives (1); (2) uses the stabiliser of the section. Through the $5$-line $\ell$ there are five $35$-planes if $|K|=260$ and eight if $|K|=287$ (Lemma 6), so at least one $26$-plane other than $\pi_0$. The maps $x\mapsto\lambda x+t$ of $\mathrm{AG}(3,9)=\mathrm{PG}(3,9)\setminus\pi_0$ fix $\pi_0$ pointwise and are transitive on the nine planes through $\ell$ other than $\pi_0$, so this plane may be taken to be $\pi_1$. Its section is a $26$-set of type $(2,5)$ with $K\cap\ell$ prescribed: there are $11\,340$ or $9\,882$ of them in $\pi_1$, according to the type of $K\cap\ell$, obtained from Theorem C. Modulo the translations preserving $\pi_1$, the homotheties with centre $(0,0,0,1)$ and the lifts of the stabiliser of $\ell$ in the stabiliser of the section of $\pi_0$, these fall into $18$ ($26_0$), $11+10+11+5$ ($26_1$) and $5+6+3$ ($26_2$) orbits. ◻


So the existence problem reduces to $69$ problems, each with the $172$ points of $\pi_0\cup\pi_1$ fixed and $648$ free points. Over $\mathbb{F}_3$, Lemma 7 gives a modular relaxation that is either empty or an affine space of dimension $131$ (the $648$ free coordinates carry $517$ independent conditions); the binary part is not solved. A first SAT experiment did not settle one such problem within $28$ minutes, so this route needs a finer split and more computation; we leave it, together with DRAT or LRAT certificates for all SAT runs of Section 9 and for the $2\,163$ lifts in the proof of Proposition 13, to future work.

*Comparison with Penttila and Royle.* [14] enumerated sets of type $(m,n)$ in all four planes of order nine; our Theorem C for $\mathrm{PG}(2,9)$ was obtained independently of their tables, and agrees with them (three classes of size $26$ and seven of size $35$, with the same stabiliser orders).

## Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts, to run the prior-art searches, the numerical checks and the verification battery, and to draft this paper. The research idea, the choice of problem and the direction of the work were the author's, and the assistant worked under the author's direction throughout. The author reviewed the paper and takes responsibility for all content. Every formalised statement is checked by the Lean kernel; where a numbered result has no Lean formalisation, the paper says so in its verification section.


99

## References

* J. Bald, Cameron--Liebler line classes of $\mathrm{PG}(n,7)$, $n\ge4$, are trivial, preprint (2026).
* S. Ball, A. Blokhuis, F. Mazzocca, Maximal arcs in Desarguesian planes of odd order do not exist, *Combinatorica* 17 (1997) 31--41.
* A. A. Bruen, K. Drudge, The construction of Cameron--Liebler line classes in $\mathrm{PG}(3,q)$, *Finite Fields Appl.* 5 (1999) 35--45.
* R. Calderbank, W. M. Kantor, The geometry of two-weight codes, *Bull. London Math. Soc.* 18 (1986) 97--122.
* A. Cossu, Su alcune proprietà dei $\{k,n\}$-archi di un piano proiettivo sopra un corpo finito, *Rend. Mat. e Appl.* (5) 20 (1961) 271--277.
* A. L. Gavrilyuk, K. Metsch, A modular equality for Cameron--Liebler line classes, *J. Combin. Theory Ser. A* 127 (2014) 224--242.
* A. L. Gavrilyuk, I. Matkin, Cameron--Liebler line classes in $\mathrm{PG}(3,5)$, *J. Combin. Des.* 26 (2018) 563--580; arXiv:1803.10442.
* F. Ihringer, The classification of Boolean degree $1$ functions in high-dimensional finite vector spaces, arXiv:2312.03975.
* F. Ihringer, A survey of Cameron--Liebler sets and low degree Boolean functions in Grassmann graphs, arXiv:2411.16288.
* S. Innamorati, F. Zuanni, On the parameters of two-intersection sets in $\mathrm{PG}(3,q)$, *Atti Accad. Peloritana Pericolanti Cl. Sci. Fis. Mat. Natur.* 96 (2018) A7.
* S. Kurz, I. Landjev, F. Pavese, A. Rousseva, The geometry of $(t \bmod q)$-arcs, *Des. Codes Cryptogr.* 93 (2025) 359--372; arXiv:2211.16793.
* L. Marshall, No set of type $(2,5)$ with respect to lines in $\mathrm{PG}(3,9)$: computer-assisted proof with checkers, software and certificates, 2026, <https://github.com/LeeMarshall1113/pg39-type25>, doi:10.5281/zenodo.24451165 (not peer reviewed).
* T. Penttila, Cameron--Liebler line classes in $\mathrm{PG}(3,q)$, *Geom. Dedicata* 37 (1991) 245--252.
* T. Penttila, G. F. Royle, Sets of type $(m,n)$ in the affine and projective planes of order nine, *Des. Codes Cryptogr.* 6 (1995) 229--245.
* M. Tallini Scafati, $\{k,n\}$-archi di un piano grafico finito, con particolare riguardo a quelli con due caratteri, *Atti Accad. Naz. Lincei Rend.* (8) 40 (1966) 812--818, 1020--1025.
* M. Tallini Scafati, Calotte di tipo $(m,n)$ in uno spazio di Galois $S_{r,q}$, *Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur.* (8) 53 (1972) 71--81.
* M. Tallini Scafati, Sui $k$-insiemi di uno spazio di Galois $S_{r,q}$ a due soli caratteri nella dimensione $d$, *Atti Accad. Peloritana* 60 (1976) 782--788.
* N. Wetzler, M. J. H. Heule, W. A. Hunt Jr., DRAT-trim: efficient checking and trimming using expressive clausal proofs, SAT 2014, LNCS 8561, 422--429.
* F. Zuanni, On sets of type $(m,m+q)_2$ in $\mathrm{PG}(3,q)$, *J. Geom.* 108 (2017) 1137--1155.
