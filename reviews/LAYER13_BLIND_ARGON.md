```lean
def q_val (s : Int) : Int := s ^ 2
def m2_val (s : Int) : Int := (s - 1) ^ 2
def n2_val (s : Int) : Int := m2_val s + 2 * s
def K_plus_2 (s : Int) : Int := (q_val s ^ 2 + 1) * (q_val s - s + 1)
def K_minus_2 (s : Int) : Int := (s - 1) ^ 2 * (q_val s + 1) * (q_val s + s + 1)
def hm_2 (s : Int) : Int := m2_val s * (q_val s + s + 1)
def hn_2 (s : Int) : Int := n2_val s * (q_val s - s + 1)
```

**L1.** `q_val`, `K_plus_2`, and `K_minus_2` represent $q = s^2$, $2K_+$, and $2K_-$ over `Int` to avoid division by 2.
```lean
theorem L1 (s : Int) :
    K_plus_2 s = 1 + (q_val s ^ 2 + q_val s + 1) * (q_val s - s) + s ^ 3 ∧
    K_minus_2 s = 1 + (q_val s ^ 2 + q_val s + 1) * (q_val s - s) - s ^ 3 := by
```

**L2.** `StdLineEqs9` encodes the three global counting equations for $A$ $m$-lines and $B$ $n$-lines in $\mathrm{PG}(3,9)$ and the local line-pencil equations for $u$ (through a point in $K$) and $v$ (through a point outside $K$).
```lean
def StdLineEqs9 (m n k A B u v : Int) : Prop :=
  A + B = 7462 ∧
  m * A + n * B = 91 * k ∧
  m * (m - 1) * A + n * (n - 1) * B = k * (k - 1) ∧
  91 * (m - 1) + u * (n - m) = k - 1 ∧
  91 * m + v * (n - m) = k

theorem L2 (m n k A B u v : Int) (hmn : m < n) (h : StdLineEqs9 m n k A B u v) :
    (n - m) * A = 7462 * n - 91 * k ∧
    (n - m) * B = 91 * k - 7462 * m ∧
    91 * k * (n + m - 1) - 7462 * m * n = k * (k - 1) ∧
    u * (n - m) = k - 1 - 91 * (m - 1) ∧
    v * (n - m) = k - 91 * m := by
```

**L3.** `m2_val`, `n2_val`, `hm_2`, and `hn_2` represent the doubled parameters $2m = (s-1)^2$, $2n = 2m+2s$, $2h_m = 2m(q+s+1)$, and $2h_n = 2n(q-s+1)$.
```lean
theorem L3 (s X : Int) :
    X ^ 2 - X * ((n2_val s + m2_val s) + s ^ 2 * (n2_val s + m2_val s - 2)) +
      (s ^ 4 + s ^ 2 + 1) * m2_val s * n2_val s =
    (X - hm_2 s) * (X - hn_2 s) := by
```

**L4.** Divisibility `p ∣ x` on `Int` expresses $x \equiv 0 \pmod p$, and `p ∣ (x - 1)` expresses $x \equiv 1 \pmod p$.
```lean
theorem L4 (p u s m : Int) (hp : p ≥ 3) (hs : s = p * u) (hm : 2 * m + 2 * s = s ^ 2 + 1) :
    ¬ (p ∣ m) ∧ ¬ (p ∣ (m - 1)) ∧ ¬ (p ∣ (m + s)) ∧ ¬ (p ∣ (m + s - 1)) := by
```

**L5.** `q_val`, `m2_val`, `n2_val`, `K_plus_2`, and `K_minus_2` give the doubled spread-size products $(q^2+1)(2m)$ and $(q^2+1)(2n)$ and the doubled target sizes $2K_\pm$.
```lean
theorem L5 (s : Int) (hs : s ≥ 2) :
    (q_val s ^ 2 + 1) * m2_val s ≠ K_plus_2 s ∧
    (q_val s ^ 2 + 1) * m2_val s ≠ K_minus_2 s ∧
    (q_val s ^ 2 + 1) * n2_val s ≠ K_plus_2 s ∧
    (q_val s ^ 2 + 1) * n2_val s ≠ K_minus_2 s := by
```

**L6.** `IsOddPrime` defines an odd prime in `Int` as an integer $r \ge 3$ whose only non-negative divisors are $1$ and $r$.
```lean
def IsOddPrime (r : Int) : Prop :=
  r ≥ 3 ∧ ∀ d : Int, 0 ≤ d → d ∣ r → d = 1 ∨ d = r

theorem L6 (r s : Int) (hr : IsOddPrime r) (hdiv : r ∣ (s ^ 4 + 1)) :
    ¬ (r ∣ (s - 1) ^ 2) ∧ ¬ (r ∣ (s ^ 2 + 1)) ∧ ¬ (r ∣ (s ^ 2 + s + 1)) := by
```

**L7.** `Feasible9` defines a valid parameter triple $(m,n,k)$ for $q=9$ by the bounds $0 \le m < n \le 10$, $1 \le k \le 819$, and the existence of non-negative integer line/pencil multiplicities, while `AllowedTriples9` lists the 16 solutions.
```lean
def Feasible9 (m n k : Int) : Prop :=
  0 ≤ m ∧ m < n ∧ n ≤ 10 ∧ 1 ≤ k ∧ k ≤ 819 ∧
  ∃ A B u v : Int, 0 ≤ A ∧ 0 ≤ B ∧ 0 ≤ u ∧ u ≤ 91 ∧ 0 ≤ v ∧ v ≤ 91 ∧
    StdLineEqs9 m n k A B u v

def AllowedTriples9 : List (Int × Int × Int) :=
  [(0,1,1), (0,2,92), (0,3,183), (0,5,365), (0,6,456), (0,9,729),
   (1,10,91), (2,5,260), (2,5,287), (4,10,364), (5,8,533), (5,8,560),
   (5,10,455), (7,10,637), (8,10,728), (9,10,819)]

theorem L7 (m n k : Int) :
    Feasible9 m n k ↔ (m, n, k) ∈ AllowedTriples9 := by
```

**L8.** `BaerEqs` encodes the three standard counting equations for $n_0, n_1, n_2, n_3$ of a $b$-point Baer subplane section.
```lean
def BaerEqs (b n0 n1 n2 n3 : Int) : Prop :=
  n0 + n1 + n2 + n3 = 130 ∧
  n1 + 2 * n2 + 3 * n3 = 13 * b ∧
  2 * n2 + 6 * n3 = b * (b - 1)

theorem L8 (b n0 n1 n2 n3 : Int) (h : BaerEqs b n0 n1 n2 n3) :
    b + 2 * n0 + 4 * n1 + 2 * n3 = 260 + 30 * b - 3 * b ^ 2 + 12 * n3 ∧
    (0 ≤ b ∧ 0 ≤ n0 ∧ 0 ≤ n1 ∧ 0 ≤ n2 ∧ 0 ≤ n3 →
      (b + 2 * n0 + 4 * n1 + 2 * n3 ≤ 260 → b = 0 ∨ b ≥ 10) ∧
      (b + 2 * n0 + 4 * n1 + 2 * n3 ≤ 287 → b ≤ 1 ∨ b ≥ 9)) := by
```

**L9.** `PGammaL3_9` is the group order $|\mathrm{P\Gamma L}(3,9)| = 84913920$, and integer divisions represent the exact rational orbit-stabiliser fractions since $64 \mid 11520$ and $832 \mid 11232$.
```lean
def PGammaL3_9 : Nat := 84913920

theorem L9 :
    PGammaL3_9 = 84913920 ∧
    PGammaL3_9 / 7371 = 11520 ∧
    PGammaL3_9 / 7560 = 11232 ∧
    11520 * 5 / 16 + 11520 * 11 / 80 + 11520 / 2 + 11520 * 5 / 16 +
      11520 / 16 + 11520 * 11 / 40 + 11520 * 5 / 32 + 11520 * 5 / 32 +
      11520 * 11 / 64 = 24012 ∧
    11232 / 26 + 11232 * 4 / 16 + 11232 * 6 / 32 + 11232 * 6 / 32 = 7452 ∧
    PGammaL3_9 / 26 + PGammaL3_9 / 16 + PGammaL3_9 / 80 = 9634464 ∧
    PGammaL3_9 / 2 + PGammaL3_9 / 16 + PGammaL3_9 / 16 + PGammaL3_9 / 40 +
      PGammaL3_9 / 32 + PGammaL3_9 / 32 + PGammaL3_9 / 64 = 61827948 := by
```