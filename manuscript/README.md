# Sign laws for VSP's Pascal minors extending McIlwain's refutation

Build with Tectonic 0.17.0 (`tectonic note.tex`) or run `pdflatex note.tex`
twice. The bibliography is embedded.

Run `python3 verify.py` to check the six signed products in the determinant
expansion and the five integer inequalities used for the bound
`D(1/10) < -30/1000000`.

Theorem 1 gives the unique simple positive zero and the signs on either side
for every separated Pascal minor of order three. Corollary 2 bounds the zero
for rows `(3, 4, 5)` and columns `(0, 1, 2)`. Both conclusions follow from
written proofs. In the pinned Lean file, `result` proves the negation of VSP's
universal positivity assertion and `witness_det_negative` proves that the
specified determinant is negative at `r = 1/10`.
<https://github.com/the-omega-institute/trureturing/blob/a57d0f0dc55c7676892db8bb4c850af334cbd317/D5/S3/Combinatorics/BinomialBases/PascalHadamardPositivityRefutation.lean>

Proposition 3 is a written proof using the Le Roy product. It gives strict
positivity at `r >= 2` whenever each row index is at least its corresponding
column index. McIlwain's `OMA.solution` proves `OMA.S_mo_515594.main`.
The four lemmas `part1` through `part4` give a negative witness
at `r = 1/8` and a zero in `(1/8, 1)` for the same minor, order-three
positivity at `r >= 1`, and eventual positivity for each fixed separated minor.
<https://github.com/lefttosolve2/open-math-agents/blob/3955b96ad8578df653661527aed98d9c286ff5d5/proofs/mo-515594.lean>

The note is licensed under Creative Commons Attribution 4.0 International.
<https://creativecommons.org/licenses/by/4.0/>
