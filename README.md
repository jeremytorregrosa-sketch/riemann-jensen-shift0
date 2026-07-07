# RH and the shift-zero Jensen polynomials for infinitely many degrees

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21242286.svg)](https://doi.org/10.5281/zenodo.21242286)

A short, self-contained note recording an elementary sharpening of Pólya's
Jensen-polynomial criterion for the Riemann hypothesis (RH), together with
fully reproducible numerics.

> **Statement.** Let `J_d` be the degree-`d` Jensen polynomial of the Riemann
> ξ-function at its centre of symmetry (shift `n = 0`). Pólya (1927) proved
> that RH is equivalent to hyperbolicity of `J_d` for **every** `d`. This note
> records that hyperbolicity for **infinitely many** `d` already implies RH —
> hence RH ⇔ `J_d` hyperbolic for infinitely many `d`. The proof is a short
> normal-families / Hurwitz argument via the rescaled limit `J_d(x/d) → F(x)`,
> where `ξ(1/2 + z) = F(z²)`.

## ⚠️ Non-claims (read first)

- This is **not** a proof of, nor progress toward, RH. It is a *reformulation*:
  it relocates RH as the exact "infinitely many degrees" gap of the shift-zero
  Jensen program (one more entry in the long list of RH equivalences).
- The finite hyperbolicity computed here (`d ≤ 40`) is a **sanity check, not
  evidence** for RH.
- The mathematics is classical (Hadamard factorisation, Pólya–Schur multiplier
  sequences, Hurwitz's theorem). The only contribution is the boundary
  implication `(infinitely many hyperbolic shift-0 degrees) ⇒ RH` and its
  framing.
- **Open question.** We did not find this precise implication stated in the
  literature. Is it known, folklore, or new? Corrections and references are
  welcome (open an issue).

## Contents

```
release_propB/
├── README.md                 – this file
├── CITATION.cff              – citation metadata
├── .zenodo.json              – Zenodo deposit metadata (DOI)
├── mathoverflow_question.md  – draft question for first expert contact
├── paper/
│   ├── propB.tex             – the note (LaTeX source)
│   └── propB.pdf             – the note (compiled, 6 pp.)
└── code/
    └── reproduce_pilot.py    – regenerates every number in the paper
```

## Reproducing the numerics

Requirements: Python 3 and [`mpmath`](https://mpmath.org) (`pip install mpmath`).

```bash
python3 code/reproduce_pilot.py                 # dps=60, dmax=40 (as in the paper)
python3 code/reproduce_pilot.py --dps 40 --dmax 12   # faster smoke test
```

The script performs **two independent** computations of the coefficients
`a_m = ξ^{(2m)}(1/2)/(2m)!`:

1. a Cauchy contour integral for the Taylor coefficients of `ξ(1/2 + z)`, and
2. the classical integral representation
   `a_m = (4/(2m)!) ∫₀^∞ Φ(u) u^{2m} du`,

checks that they agree (to working precision), verifies the degree-2 Turán
inequality, and checks hyperbolicity of `J_d` for `2 ≤ d ≤ dmax`. Expected
output (excerpt):

```
a_0 = xi(1/2) = 0.497120778188314109912773739685...
Turan gamma_1^2 - gamma_0 gamma_2 = 9.1864298204670899e-6  >0
[cross-check] PASS
[hyperbolicity] worst max|Im(root)| over d=2..40: 0.0   failures: none
```

(Fixed-radius contour reconstruction of `a_m` becomes ill-conditioned for
`d ≳ 45`; that is a numerical artefact, not a counterexample.)

## Building the PDF

```bash
cd paper && pdflatex propB.tex && pdflatex propB.tex
```

## Methodology (full disclosure)

This note originated in an AI-assisted exploration. Two AI systems — Anthropic's
Claude and OpenAI's Codex — generated candidate ideas, proposed and refined the
proof strategy, and carried out the symbolic and numerical computations, in an
iterative loop in which the author set the direction, chose which lines to pursue,
and verified and takes final responsibility for every statement and proof.
Following current publishing standards, under which an author must be a person who
can take responsibility for the work, the AI systems are credited here as tools
rather than as authors. The mathematics is classical and the one possibly-new
point is elementary; every step is checkable by hand and the numerics are
reproducible from `code/reproduce_pilot.py`. The note is released precisely to
invite independent human scrutiny.

## Citing

Archived on Zenodo: [10.5281/zenodo.21242286](https://doi.org/10.5281/zenodo.21242286). See also `CITATION.cff`.

## License

- Text and figures (`paper/`, `README.md`): **CC BY 4.0**.
- Code (`code/`): **MIT**.
