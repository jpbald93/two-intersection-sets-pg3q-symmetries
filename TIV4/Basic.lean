import Mathlib
/-
  Arithmetic core of
  "Symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square"
  (draft v4; numbering below refers to that version).

  Lean 4.25 core only (no Mathlib).  Everything here is checked by the kernel; the
  finite enumerations use `decide`.  What is formalised:

  Part A (general odd square q = s^2, sets of type (m, m+s) with m = (s-1)^2/2):
    A1  closed forms of the two Tallini Scafati sizes and of the two planar sizes;
    A2  the characteristic-p argument (m ≡ n ≡ 1/2 mod p, so neither is 0 or 1 mod p);
    A3  the spread argument for involutions and for odd primes r ∣ q+1;
    A4  the Singer-type argument for odd primes r ∣ q^2+1 (forces the larger size).
  Part B (q = 9):
    B1  the parameter analysis (Proposition 2.3) as a finite enumeration;
    B2  the size and planar-size quadratics, Table 1 numbers, the spread instances;
    B3  the Baer counting identity and its consequence b ∈ {0,1} or b ≥ 9;
    B4  the orbit–stabiliser counts of Proposition 6.3 from the stabiliser data of Theorem C.

  The geometric reductions (invariant lines, spreads, fixed points) are proved on paper;
  this file checks the arithmetic they reduce to.
-/

namespace TwoInt

/-! ## Part A: general odd square `q = s^2` -/

/-- twice the smaller intersection number: `2m = (s-1)^2` -/
def m2 (s : Int) : Int := (s - 1) ^ 2
/-- twice the larger intersection number: `2n = 2m + 2s = s^2 + 1 = q + 1` -/
def n2 (s : Int) : Int := s ^ 2 + 1
/-- twice the larger size `|K₊|` -/
def Kp2 (s : Int) : Int := (s ^ 4 + 1) * (s ^ 2 - s + 1)
/-- twice the smaller size `|K₋|` -/
def Km2 (s : Int) : Int := (s - 1) ^ 2 * (s ^ 2 + 1) * (s ^ 2 + s + 1)

/-- A1: the sizes of Tallini Scafati, `2|K±| = 1 + (q^2+q+1)(q-s) ± s^3`. -/
theorem Kp2_eq (s : Int) : Kp2 s = 1 + (s ^ 4 + s ^ 2 + 1) * (s ^ 2 - s) + s ^ 3 := by
  unfold Kp2; grind

theorem Km2_eq (s : Int) : Km2 s = 1 + (s ^ 4 + s ^ 2 + 1) * (s ^ 2 - s) - s ^ 3 := by
  unfold Km2; grind

theorem n2_sub_m2 (s : Int) : n2 s - m2 s = 2 * s := by
  unfold n2 m2; grind

/-- A1: the standard equations of Lemma 2.1 hold for both sizes (with `N = 2·|K|`):
with `L = (q^2+1)(q^2+q+1)` lines and `τ_n` the number of `n`-lines,
`(n-m) τ_n = (q^2+q+1)|K| - L m` and `m(m-1)τ_m + n(n-1)τ_n = |K|(|K|-1)`.
We check the second equation after eliminating `τ_m = L - τ_n`, multiplied by `16 s`. -/
theorem standard_eq (s N : Int) (hN : N = Kp2 s ∨ N = Km2 s) :
    let q := s ^ 2
    let L := (q ^ 2 + 1) * (q ^ 2 + q + 1)
    let m := m2 s; let n := n2 s
    -- 2s·τ_n·4 = 4·((q^2+q+1)N/2 - L·m/2)·... written without division:
    -- T := 4 s τ_n = 2(q^2+q+1) N - 2 L m   (all quantities doubled)
    let T := 2 * (q ^ 2 + q + 1) * N - 2 * L * m
    -- 16 s [ m(m-1)(L - τ_n) + n(n-1) τ_n - |K|(|K|-1) ] = 0, with m,n,|K| doubled
    4 * s * m * (m - 2) * L - m * (m - 2) * T + n * (n - 2) * T - 4 * s * N * (N - 2) = 0 := by
  rcases hN with h | h <;> subst h <;> simp only [Kp2, Km2, m2, n2] <;> grind

/-- A1: the two planar sizes, doubled: `X = 2x` is a root of
`X^2 - X((n2+m2) + q(n2+m2-2)) + (q^2+q+1) m2 n2` exactly for
`X = m2 (s^2+s+1)` and `X = n2 (s^2-s+1)`. -/
theorem planar_sizes (s X : Int) :
    X ^ 2 - X * ((n2 s + m2 s) + s ^ 2 * (n2 s + m2 s - 2)) + (s ^ 4 + s ^ 2 + 1) * m2 s * n2 s
      = (X - m2 s * (s ^ 2 + s + 1)) * (X - n2 s * (s ^ 2 - s + 1)) := by
  unfold m2 n2; grind

/-! ### A2: the characteristic `p` -/

/-- If `p ≥ 3`, `p ∣ s` (here `s = p u`) and `2m = (s-1)^2` (written `2m + 2s = s^2 + 1`), then
`m` is neither `0` nor `1` mod `p`, and the same holds for `n = m + s`.
This is the arithmetic of Theorem A(1). -/
theorem char_p (p u m : Nat) (hp : 3 ≤ p) (hm : 2 * m + 2 * (p * u) = (p * u) * (p * u) + 1) :
    m % p ≠ 0 ∧ m % p ≠ 1 ∧ (m + p * u) % p ≠ 0 ∧ (m + p * u) % p ≠ 1 := by
  have r1 : p * (2 * u) = 2 * (p * u) := by rw [Nat.mul_left_comm]
  have r2 : p * (u * (p * u)) = (p * u) * (p * u) := by rw [← Nat.mul_assoc]
  have e1 : 2 * m + p * (2 * u) = p * (u * (p * u)) + 1 := by rw [r1, r2]; exact hm
  have h2m : (2 * m) % p = 1 := by
    have h := congrArg (· % p) e1
    rw [Nat.add_mul_mod_self_left, Nat.mul_add_mod,
        Nat.mod_eq_of_lt (show 1 < p by omega)] at h
    exact h
  have hmod : ∀ x, x % p = 0 ∨ x % p = 1 → (2 * x) % p ≠ 1 := by
    intro x hx
    rw [Nat.mul_mod]
    rcases hx with h | h <;> rw [h]
    · simp
    · rw [Nat.mod_eq_of_lt (show 2 < p by omega), Nat.mul_one, Nat.mod_eq_of_lt (show 2 < p by omega)]
      omega
  have hn : (2 * (m + p * u)) % p = 1 := by
    rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm 2 p, Nat.mul_assoc, Nat.add_mul_mod_self_left, h2m]
  exact ⟨fun h => hmod m (Or.inl h) h2m, fun h => hmod m (Or.inr h) h2m,
         fun h => hmod _ (Or.inl h) hn, fun h => hmod _ (Or.inr h) hn⟩

/-! ### A3: spread-type elements (Theorem A(2), general `q`) -/

/-- If every one of the `q^2+1` spread lines met `K` in `m` points, then `2|K| = (q^2+1)·2m`,
which is strictly smaller than both `2|K₊|` and `2|K₋|` (for `s ≥ 2`). -/
theorem spread_m_identities (s : Int) :
    (s ^ 4 + 1) * m2 s = Kp2 s - s * (s ^ 4 + 1) ∧
    (s ^ 4 + 1) * m2 s = Km2 s - s * (s - 1) ^ 2 * (s + 1) ^ 2 := by
  unfold m2 Kp2 Km2; constructor <;> grind

/-- If every spread line met `K` in `n` points, then `2|K| = (q^2+1)·2n`, which is strictly
larger than both sizes. -/
theorem spread_n_identities (s : Int) :
    (s ^ 4 + 1) * n2 s = Kp2 s + s * (s ^ 4 + 1) ∧
    (s ^ 4 + 1) * n2 s = Km2 s + s * (s ^ 2 + 1) ^ 2 := by
  unfold n2 Kp2 Km2; constructor <;> grind

theorem sq_pos' (x : Int) (hx : 0 < x) : 0 < x ^ 2 := by
  have : x ^ 2 = x * x := by grind
  rw [this]; exact Int.mul_pos hx hx

theorem pos4 (s : Int) (hs : 2 ≤ s) : 0 < s ^ 4 + 1 := by
  have h : 0 < s ^ 4 := by
    have : s ^ 4 = (s ^ 2) ^ 2 := by grind
    rw [this]; exact sq_pos' _ (sq_pos' s (by omega))
  omega

theorem spread_contradiction (s : Int) (hs : 2 ≤ s) :
    (s ^ 4 + 1) * m2 s ≠ Kp2 s ∧ (s ^ 4 + 1) * m2 s ≠ Km2 s ∧
    (s ^ 4 + 1) * n2 s ≠ Kp2 s ∧ (s ^ 4 + 1) * n2 s ≠ Km2 s := by
  obtain ⟨h1, h2⟩ := spread_m_identities s
  obtain ⟨h3, h4⟩ := spread_n_identities s
  have a : 0 < s * (s ^ 4 + 1) := Int.mul_pos (by omega) (pos4 s hs)
  have b : 0 < s * (s - 1) ^ 2 * (s + 1) ^ 2 := by
    have x : 0 < (s - 1) ^ 2 := sq_pos' _ (by omega)
    have y : 0 < (s + 1) ^ 2 := sq_pos' _ (by omega)
    exact Int.mul_pos (Int.mul_pos (by omega) x) y
  have c : 0 < s * (s ^ 2 + 1) ^ 2 := by
    have y : 0 < (s ^ 2 + 1) ^ 2 := by
      have : 0 < s ^ 2 := sq_pos' s (by omega)
      exact sq_pos' _ (by omega)
    exact Int.mul_pos (by omega) y
  omega

/-- Parity: `m` is even and `n` is odd when `s` is odd (so a fixed-point-free involution forces
every spread line to be an `m`-line). Here `s = 2t+1`, `m = 2t^2`, `n = 2t^2+2t+1`. -/
theorem parity (t : Nat) :
    (2 * t + 1 - 1) ^ 2 = 2 * (2 * t ^ 2) ∧ (2 * t + 1) ^ 2 + 1 = 2 * (2 * t ^ 2 + 2 * t + 1) := by
  constructor
  · simp [Nat.pow_two]; grind
  · simp [Nat.pow_two]; grind

/-- For an odd `r ≥ 3` dividing `q+1 = s^2+1`, with `n = m + s` and `2n = s^2+1`:
`r ∣ n` and `r ∤ m`, so every spread line is an `n`-line. -/
theorem spread_odd (r s m n : Nat) (hr : 3 ≤ r) (hodd : r % 2 = 1)
    (hn : 2 * n = s * s + 1) (hmn : n = m + s) (hrq : r ∣ s * s + 1) :
    r ∣ n ∧ ¬ r ∣ m := by
  have cop : Nat.Coprime r 2 := by
    unfold Nat.Coprime
    have hd : Nat.gcd r 2 ∣ 2 := Nat.gcd_dvd_right r 2
    have hd' : Nat.gcd r 2 ∣ r := Nat.gcd_dvd_left r 2
    have : Nat.gcd r 2 ≤ 2 := Nat.le_of_dvd (by omega) hd
    rcases (show Nat.gcd r 2 = 0 ∨ Nat.gcd r 2 = 1 ∨ Nat.gcd r 2 = 2 by omega) with h | h | h
    · rw [h] at hd; simp at hd
    · exact h
    · rw [h] at hd'; omega
  have hrn : r ∣ n := Nat.Coprime.dvd_of_dvd_mul_left cop (hn ▸ hrq)
  refine ⟨hrn, fun hrm => ?_⟩
  have hs : r ∣ s := by
    have := Nat.dvd_sub hrn hrm
    rw [hmn, Nat.add_sub_cancel_left] at this; exact this
  have hss : r ∣ s * s := Nat.dvd_mul_right_of_dvd hs s
  have h1 : r ∣ 1 := by
    have := Nat.dvd_sub hrq hss
    rwa [Nat.add_sub_cancel_left] at this
  have := Nat.le_of_dvd (by omega) h1
  omega

/-! ### A4: Singer-type elements (odd prime `r ∣ q^2+1`) -/

/-- A prime, defined without Mathlib. -/
def IsPrime (p : Nat) : Prop := 2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

theorem euclid {p a b : Nat} (hp : IsPrime p) (h : p ∣ a * b) : p ∣ a ∨ p ∣ b := by
  rcases hp.2 (Nat.gcd p a) (Nat.gcd_dvd_left p a) with h1 | h1
  · exact Or.inr (Nat.Coprime.dvd_of_dvd_mul_left h1 h)
  · exact Or.inl (h1 ▸ Nat.gcd_dvd_right p a)

/-- `2|K₊| = (s^4+1)(s^2-s+1)` is divisible by every `r ∣ s^4+1`, while an odd prime
`r ∣ s^4+1` divides none of the factors of `2|K₋| = (s-1)^2 (s^2+1)(s^2+s+1)`.
Written with `s = a + 1` to avoid truncated subtraction: `s - 1 = a`. -/
theorem singer (r a : Nat) (hr : IsPrime r) (hodd : r % 2 = 1)
    (h : r ∣ (a + 1) ^ 4 + 1) :
    ¬ r ∣ a ^ 2 * ((a + 1) ^ 2 + 1) * ((a + 1) ^ 2 + (a + 1) + 1) := by
  have r2 : ¬ r ∣ 2 := by
    intro h2; have := Nat.le_of_dvd (by omega) h2
    have := hr.1; omega
  intro hd
  rcases euclid hr hd with hd | hd
  · rcases euclid hr hd with hd | hd
    · -- r ∣ a^2 → r ∣ a; (a+1)^4 + 1 = a * (a^3 + 4a^2 + 6a + 4) + 2
      rw [Nat.pow_two] at hd
      have ha : r ∣ a := (euclid hr hd).elim id id
      have e : (a + 1) ^ 4 + 1 = a * (a ^ 3 + 4 * a ^ 2 + 6 * a + 4) + 2 := by grind
      rw [e] at h
      exact r2 ((Nat.dvd_add_right (Nat.dvd_mul_right_of_dvd ha _)).mp h)
    · -- r ∣ s^2+1 : s^4 + 1 = (s^2+1)(s^2-1) + 2 ; with s = a+1: s^2 - 1 = a^2 + 2a
      have e : (a + 1) ^ 4 + 1 = ((a + 1) ^ 2 + 1) * (a ^ 2 + 2 * a) + 2 := by grind
      rw [e] at h
      exact r2 ((Nat.dvd_add_right (Nat.dvd_mul_right_of_dvd hd _)).mp h)
  · -- r ∣ s^2+s+1 : s^4 + 1 = (s^2+s+1)(s^2-s) + (s+1), and s^2+s+1 = s(s+1) + 1
    have e : (a + 1) ^ 4 + 1 = ((a + 1) ^ 2 + (a + 1) + 1) * ((a + 1) * a) + (a + 2) := by grind
    rw [e] at h
    have h1 : r ∣ a + 2 := (Nat.dvd_add_right (Nat.dvd_mul_right_of_dvd hd _)).mp h
    have e2 : (a + 1) ^ 2 + (a + 1) + 1 = (a + 1) * (a + 2) + 1 := by grind
    rw [e2] at hd
    have h3 : r ∣ 1 := (Nat.dvd_add_right (Nat.dvd_mul_left_of_dvd h1 _)).mp hd
    have := Nat.le_of_dvd (by omega) h3
    have := hr.1; omega

theorem singer_plus (r s : Int) (h : r ∣ s ^ 4 + 1) : r ∣ Kp2 s := by
  unfold Kp2; exact Int.dvd_trans h (Int.dvd_mul_right _ _)

/-! ## Part B: `q = 9` -/

/-- One candidate `(m, n, k)` for a set of type `(m,n)` w.r.t. lines in `PG(3,9)` passes the
standard equations of Lemma 2.1 (with `A, B > 0`) and the integrality conditions on
`t_in`, `t_out`. -/
def passes (m n k : Nat) : Bool :=
  let d := n - m
  -- B = (91k - 7462 m)/(n - m), A = 7462 - B
  if 91 * k < 7462 * m then false else
  let num := 91 * k - 7462 * m
  if num % d ≠ 0 then false else
  let B := num / d
  if B = 0 ∨ B ≥ 7462 then false else
  let A := 7462 - B
  if m * (m - 1) * A + n * (n - 1) * B ≠ k * (k - 1) then false else
  -- t_in = (k - 1 - 91(m-1))/(n-m) for points of K, t_out = (k - 91m)/(n-m)
  (k + 90 ≥ 91 * m) && (k + 90 - 91 * m) % d = 0 && (k + 90 - 91 * m) / d ≤ 91 &&
  (k ≥ 91 * m) && (k - 91 * m) % d = 0 && (k - 91 * m) / d ≤ 91

/-- All triples surviving the standard equations, for `0 ≤ m < n ≤ 10`, `1 ≤ k ≤ 819`. -/
def survivors : List (Nat × Nat × Nat) :=
  (List.range 11).flatMap fun m =>
  (List.range 11).flatMap fun n =>
  if m < n then
    ((List.range 820).filter fun k => 1 ≤ k && passes m n k).map fun k => (m, n, k)
  else []

set_option maxRecDepth 100000 in
/-- B1 (Proposition 2.3, the finite check). -/
theorem survivors_eq : survivors =
    [(0, 1, 1), (0, 2, 92), (0, 3, 183), (0, 5, 365), (0, 6, 456), (0, 9, 729),
     (1, 10, 91), (2, 5, 260), (2, 5, 287), (4, 10, 364), (5, 8, 533), (5, 8, 560),
     (5, 10, 455), (7, 10, 637), (8, 10, 728), (9, 10, 819)] := by
  decide +kernel

/-- The size quadratic for type `(2,5)`: `k^2 - 547 k + 74620 = 0`. -/
theorem size_quadratic : ∀ k : Nat, k < 1000 → (k * k + 74620 = 547 * k ↔ k = 260 ∨ k = 287) := by
  decide +kernel

/-- The planar quadratic for type `(2,5)` in `PG(2,9)`: `x^2 - 61 x + 910 = 0`. -/
theorem planar_quadratic : ∀ x : Nat, x < 100 → (x * x + 910 = 61 * x ↔ x = 26 ∨ x = 35) := by
  decide +kernel

/-- Table 1: numbers of 5-lines, point characters, number of 35-planes, and the
Cameron–Liebler parameters. -/
theorem table1 :
    -- 5-lines: (91 k - 7462·2)/3
    (91 * 260 - 7462 * 2) / 3 = 2912 ∧ (91 * 287 - 7462 * 2) / 3 = 3731 ∧
    2912 = 32 * 91 ∧ 3731 = 41 * 91 ∧
    -- n_P for P in K / not in K: (k - 1 - 91)/3, (k - 182)/3
    (260 - 92) / 3 = 56 ∧ (260 - 182) / 3 = 26 ∧ (287 - 92) / 3 = 65 ∧ (287 - 182) / 3 = 35 ∧
    -- 35-planes: (91 k - 26·820)/9
    (91 * 260 - 26 * 820) / 9 = 260 ∧ (91 * 287 - 26 * 820) / 9 = 533 ∧
    -- modular equality of Gavrilyuk–Metsch: C(x,2) + n(n - x) ≡ 0 mod 10
    ((32 * 31 / 2 : Int) + 26 * (26 - 32)) % 10 = 0 ∧ ((32 * 31 / 2 : Int) + 56 * (56 - 32)) % 10 = 0 ∧
    ((41 * 40 / 2 : Int) + 35 * (35 - 41)) % 10 = 0 ∧ ((41 * 40 / 2 : Int) + 65 * (65 - 41)) % 10 = 0 := by
  decide

/-- Instances of the spread argument (Proposition 7.4): 82 spread lines of 2 or 5 points. -/
theorem spread_q9 : 82 * 2 ≠ 260 ∧ 82 * 2 ≠ 287 ∧ 82 * 5 ≠ 260 ∧ 82 * 5 ≠ 287 := by decide

/-- Lemma 7.5 congruences. -/
theorem congruences_q9 :
    260 % 41 ≠ 0 ∧ 287 % 41 = 0 ∧ 26 % 13 = 0 ∧ 35 % 13 ≠ 0 ∧ 260 % 13 = 0 ∧ 287 % 13 = 1 ∧
    35 % 7 = 0 ∧ 26 % 7 ≠ 0 ∧ 26 % 5 = 1 ∧ 35 % 5 = 0 ∧ 287 % 5 ≠ 0 := by decide

/-- Lemma 7.8 (homology): `|K| = 365 - 3|A|` or `182 + 3|A|`; Lemma 7.9 (biaxial). -/
theorem involution_sizes :
    365 - 3 * 26 = 287 ∧ 365 - 3 * 35 = 260 ∧ 182 + 3 * 26 = 260 ∧ 182 + 3 * 35 = 287 ∧
    (∀ a b : Nat, (a = 2 ∨ a = 5) → (b = 2 ∨ b = 5) →
      a + b + 4 * (a * (10 - b) + b * (10 - a)) + 2 * (10 - a) * (10 - b) = (if a = b then 260 else 287)) := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro a b ha hb
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> decide

/-- B3: the Baer counting identity (Lemma 7.10). `n c` = lines of `PG(3,3)` meeting `X` in `c` points. -/
theorem baer_identity (b n0 n1 n2 n3 : Int)
    (h0 : n0 + n1 + n2 + n3 = 130) (h1 : n1 + 2 * n2 + 3 * n3 = 13 * b)
    (h2 : 2 * n2 + 6 * n3 = b * (b - 1)) :
    b + 2 * n0 + 4 * n1 + 2 * n3 = 260 + 30 * b - 3 * b ^ 2 + 12 * n3 := by
  grind

theorem baer_consequence (b n3 : Nat) :
    (260 + 30 * b + 12 * n3 = 260 + 3 * (b * b) → b = 0 ∨ b ≥ 10) ∧
    (260 + 30 * b + 12 * n3 = 287 + 3 * (b * b) → b ≤ 1 ∨ b ≥ 9) := by
  constructor
  · intro h
    rcases Nat.lt_or_ge b 10 with hb | hb
    · left
      have : b * b ≤ 9 * b := Nat.mul_le_mul_right b (by omega)
      have : 30 * b + 12 * n3 = 3 * (b * b) := by omega
      rcases (show b = 0 ∨ 1 ≤ b by omega) with h0 | h0
      · exact h0
      · have : 3 * (b * b) < 30 * b := by
          have : b * b < 10 * b := Nat.mul_lt_mul_of_pos_right hb (by omega)
          omega
        omega
    · right; exact hb
  · intro h
    rcases Nat.lt_or_ge b 9 with hb | hb
    · left
      rcases (show b ≤ 1 ∨ 2 ≤ b by omega) with h1 | h1
      · exact h1
      · exfalso
        -- 3b^2 - 30b + 27 = 3(b-1)(b-9) < 0 for 2 ≤ b ≤ 8
        have : b * b + 9 < 10 * b := by
          have e : ∀ c : Nat, c < 9 → 2 ≤ c → c * c + 9 < 10 * c := by decide
          exact e b (by omega) h1
        omega
    · right; exact hb

/-- B4: orbit–stabiliser counts of Proposition 6.3 and the totals of Theorem C, from the
stabiliser orders and element counts of Table 2 (`h` = homologies, `β` = Baer involutions). -/
theorem invariant_counts :
    -- |PΓL(3,9)| / 7371 = 11520,  |PΓL(3,9)| / 7560 = 11232
    84913920 / 7371 = 11520 ∧ 84913920 % 7371 = 0 ∧ 84913920 / 7560 = 11232 ∧ 84913920 % 7560 = 0 ∧
    -- homology-invariant sets: 11520 · (5/16 + 11/80 + 1/2 + 5/16 + 1/16 + 11/40 + 5/32 + 5/32 + 11/64) = 24012
    11520 * 5 / 16 + 11520 * 11 / 80 + 11520 * 1 / 2 + 11520 * 5 / 16 + 11520 * 1 / 16 +
      11520 * 11 / 40 + 11520 * 5 / 32 + 11520 * 5 / 32 + 11520 * 11 / 64 = 24012 ∧
    -- Baer-invariant sets: 11232 · (1/26 + 4/16 + 6/32 + 6/32) = 7452
    11232 / 26 + 11232 * 4 / 16 + 11232 * 6 / 32 + 11232 * 6 / 32 = 7452 ∧
    -- totals of Theorem C
    84913920 / 26 + 84913920 / 16 + 84913920 / 80 = 9634464 ∧
    84913920 / 2 + 84913920 / 16 + 84913920 / 16 + 84913920 / 40 + 84913920 / 32 +
      84913920 / 32 + 84913920 / 64 = 61827948 := by
  decide

/-! ## Part B': the explicit numbers for q = 9, 25, 49 -/

/-- q = 9 (s = 3): the two sizes and the two plane-section sizes, all doubled. -/
theorem q9_numbers :
    m2 3 = 4 ∧ n2 3 = 10 ∧ Kp2 3 = 574 ∧ Km2 3 = 520 ∧
    m2 3 * (3 ^ 2 + 3 + 1) = 52 ∧ n2 3 * (3 ^ 2 - 3 + 1) = 70 := by
  decide

/-- q = 25 (s = 5): m = 8, n = 13; |K+| = 6573, |K-| = 6448; plane sections 248 and 273;
Cameron-Liebler parameters 313 and 288. -/
theorem q25_numbers :
    m2 5 = 16 ∧ n2 5 = 26 ∧ Kp2 5 = 13146 ∧ Km2 5 = 12896 ∧
    m2 5 * (5 ^ 2 + 5 + 1) = 496 ∧ n2 5 * (5 ^ 2 - 5 + 1) = 546 ∧
    (5 ^ 4 + 1) / 2 = 313 ∧ (5 ^ 2 - 1) ^ 2 / 2 = 288 := by
  decide

/-- q = 49 (s = 7): m = 18, n = 25; |K+| = 51643, |K-| = 51300; plane sections 1026 and 1075. -/
theorem q49_numbers :
    m2 7 = 36 ∧ n2 7 = 50 ∧ Kp2 7 = 103286 ∧ Km2 7 = 102600 ∧
    m2 7 * (7 ^ 2 + 7 + 1) = 2052 ∧ n2 7 * (7 ^ 2 - 7 + 1) = 2150 := by
  decide

/-- The doubling used throughout is injective, so a doubled identity is the paper's identity. -/
theorem double_injective (x y : Int) (h : 2 * x = 2 * y) : x = y := by omega

/-- |PGammaL(3,9)| = 2 * 9^3 * (9^2-1) * (9^3-1) = 84913920. -/
theorem pgammaL39_order : 2 * (9 ^ 3 * (9 ^ 2 - 1) * (9 ^ 3 - 1)) = 84913920 := by
  decide

/-- Incidence counts used in Proposition 6.3: 91*81 = 7371 homologies, and the two centraliser
orders 11520 and 11232 give 7371 and 7560 as quotients of |PGammaL(3,9)|. -/
theorem q9_incidence_numbers :
    91 * 81 = 7371 ∧ 84913920 / 11520 = 7371 ∧ 84913920 / 11232 = 7560 := by
  decide

end TwoInt
