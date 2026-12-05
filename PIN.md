# Pin

- Repository: <https://github.com/jpbald93/two-intersection-sets-pg3q-symmetries>; the pinned tree is
  at the repository root (the same files appear under `lean/` in the deposit).
- Commit: `6ee71c98c0d77cfc30fd74b5911736664f47024a` (short `6ee71c9`).
- Toolchain: Lean 4.33.1 (`leanprover/lean4:v4.33.1`).
- Mathlib: `0df444a360eaa60ab8c11dca51a86af692955474`.
- Build: `lake build` → 8 708 jobs, exit 0 (`BUILD.log`).
- Axioms: `lake env lean TIV4/Axioms.lean` (`AXIOMS.log`): 23 declarations; 8 on
  `[propext, Classical.choice, Quot.sound]`, 4 on `[propext, Quot.sound]`, 3 on `[propext]`,
  8 on none.
- No `sorry`, `admit` or `native_decide` in the tree.

To reproduce: put this directory (with `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`) in a
Lake workspace with Mathlib at the pin, then `lake build` and `lake env lean TIV4/Axioms.lean`.

## Statement numbering in the docstrings

The docstrings number statements by the **draft v4** of the paper, not by the final text. The
mapping, for a reader of the tree:

| docstring says | final paper |
|---|---|
| "Lemma 2.1" (standard equations) | Lemma 1 |
| "Proposition 2.3" (the q = 9 parameter check) | Proposition 3 |
| "Proposition 6.3" (invariant plane sections) | Proposition 16 |
| "Table 1" (5-lines, characters, 35-planes) | Table 2 |
| "Table 2" (stabiliser orders, element counts) | Table 3 |
| "Lemmas 7.8–7.9", "Lemma 7.10" | Lemmas 25–26, Lemma 27 |

The paper cites declarations by name, so no anchor depends on these numbers; the mapping is
recorded here rather than edited into the tree, because the tree is pinned and its content is its
identity (see `RECEIPT.txt`). Found by layer 14 (finding L14-F1).
