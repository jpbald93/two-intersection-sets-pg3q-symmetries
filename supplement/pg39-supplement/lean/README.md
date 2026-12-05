# Lean formalisation (arithmetic core)

`TwoIntersection.lean` checks the arithmetic behind the hand proofs (Section 9 of the paper, draft v4).
Lean 4.25.0, core library only (no Mathlib).

    lean TwoIntersection.lean                      # about 15 s, no output means success
    lean -o TwoIntersection.olean TwoIntersection.lean && LEAN_PATH=. lean Axioms.lean

`Axioms.lean` prints the axioms of the main theorems: only propext, Quot.sound and Classical.choice;
the finite enumerations (`decide +kernel`) use none.
