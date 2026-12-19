# Sign laws for VSP's Pascal minors extending McIlwain's refutation

**Authors:** Haobo Ma, Wenlin Zhang

We extend McIlwain's negative answer (November 29, 2026) to VSP's question (MathOverflow 515594, revision 1) on strict positivity of separated Pascal minors under positive real Hadamard powers. In order three, every separated minor has a unique simple zero at an exponent in (0, 1). Its determinant is negative for positive exponents below that value and positive above it. Secant slopes give the two signs, and a zero count for exponential sums gives uniqueness. The minor on rows (3, 4, 5) and columns (0, 1, 2) has its zero in (1/9, 1/5), and an exact integer certificate gives a negative determinant at r = 1/10. In every order, the Le Roy product gives strict positivity for r >= 2.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25424450](https://doi.org/10.5281/zenodo.25424450)
- Concept DOI: [https://doi.org/10.5281/zenodo.25424449](https://doi.org/10.5281/zenodo.25424449)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [mo515594-original-pascal-hadamard-positivity](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mo515594-original-pascal-hadamard-positivity?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sign laws for VSP's Pascal minors extending McIlwain's refutation. Mathesis, version 3. https://doi.org/10.5281/zenodo.25424450

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a57d0f0dc55c7676892db8bb4c850af334cbd317/D5/S3/Combinatorics/BinomialBases/PascalHadamardPositivityRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a57d0f0dc55c7676892db8bb4c850af334cbd317/D5/S3/Combinatorics/BinomialBases/PascalHadamardPositivityRefutation.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a57d0f0dc55c7676892db8bb4c850af334cbd317/D5/S3/Combinatorics/BinomialBases/PascalHadamardPositivityRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
