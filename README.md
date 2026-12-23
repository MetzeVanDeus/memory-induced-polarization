# Memory-Induced Polarization Under Balanced Forcing

**Order dependence and a short-block threshold for a spin with exponential memory**

Metehan Eşel. Version 1.0.0, 23 December 2026. [doi:10.5281/zenodo.25553139](https://doi.org/10.5281/zenodo.25553139)

**Unreviewed research preprint**, made with substantial AI assistance (see [PROVENANCE.md](PROVENANCE.md)). To our knowledge no human mathematician has checked the proofs yet. Independent verification is invited.

**[Try the interactive simulation](https://metzevandeus.github.io/memory-induced-polarization/)**

Change the pulse order, duration and coupling to see how the spin responds.

- Paper: [PDF](paper/memory-induced-polarization.pdf) · [LaTeX source](paper/main.tex)
- Web edition: [HTML](paper/memory-induced-polarization.html), one self-contained file. GitHub shows its source, so download it and open it in a browser.

## The question

A spin is a unit vector in three dimensions. Here it precesses about a fading average of its own past (its memory) and about a weak field along a fixed axis. The field comes in blocks. Each block has one positive and one negative pulse of equal size and length, so it sums to exactly zero. Only the order of the two pulses is free.

If the memory had no lag, the component of the spin along the axis would return to its starting value after every block. With a lag it drifts. Does the drift always strengthen the side on which the spin started, or can the order of the pulses alone wear that lead away?

## The results

Let `P` be the squared strength of the coupling to the memory and `ℓ` the duration of one pulse, in units of the memory time. All statements assume that spin and memory start equal, that the initial lead is fixed and positive, and that the pulses are sufficiently weak.

| Setting | Result | Status |
|---|---|---|
| `0 < P ≤ 3`, any `ℓ` | Every order drives the spin to the side where it started | Proof (Theorem A) |
| `ℓ → 0` | One critical value `P*` with `21 < P* < 29`. Below it every order protects the lead. Above it some periodic order wears the lead down to any prescribed level, while random orders still protect it with probability tending to one | Proof (Theorem B) |
| `ℓ = 0.2` | Every order protects the lead for `P` up to 23.5 and from 39.1 to 64.7. Some order defeats it from 24.5 to 29.1 and at 65 | Computer-assisted proof (Proposition 2) |
| `P* ≈ 28.834`? | A square wave succeeds from about there. Whether it is the best signal is **open** | Upper bound only |

Theorem B is a limit statement. It is **not** a phase boundary at a fixed pulse duration, as the third row shows.

![Loss and recovery of the guarantee at pulse duration 0.2](figures/fig3_recovery.svg)

The model is known from the theory of coloured noise in magnetism, and a related drift is known for spins with inertia. We make no claim of priority. See Section 2 of the paper.

## Try it

Python 3.12 is required.

```
python -m venv .venv
.venv/bin/python -m pip install --require-hashes -r requirements.txt
.venv/bin/python tests/test_all.py
.venv/bin/python scripts/certify.py
```

On Windows use `.venv\Scripts\python` instead of `.venv/bin/python`. The tests take about 20 seconds and the certificates about 10. [REPRODUCIBILITY.md](REPRODUCIBILITY.md) covers everything else.

## Please try to break it

The most useful contribution is an error or a counterexample. You can test any repeated order of blocks against the formulas and against direct integration:

```
python scripts/check_word.py --P 25 --ell 0.2 --word=+--+
```

[CONTRIBUTING.md](CONTRIBUTING.md) lists the places where an error is most likely to hide and says what a report should contain.

## Contents

| Path | What it is |
|---|---|
| `paper/` | Paper, web edition, source, bibliography, generated tables |
| `src/mip/` | Formulas, integrators, interval arithmetic |
| `scripts/` | One script per result, plus the figure and paper builds |
| `tests/` | Symbolic and numerical tests |
| `results/` | Raw data behind every table and figure |
| `figures/` | Figures as PDF and SVG |
| `audit/` | A separate numerical audit of an earlier draft, unmodified |
| [CORRECTIONS.md](CORRECTIONS.md) | What changed since the earlier draft, and why |
| [LIMITATIONS.md](LIMITATIONS.md) | What is not proved, not covered or not checked |
| [PROVENANCE.md](PROVENANCE.md) | Who and what produced this work |
| [LICENSE.md](LICENSE.md) | CC BY 4.0 for text and figures, MIT for code, CC0 for data |

## How to cite

> Eşel, M. (2026). *Memory-Induced Polarization Under Balanced Forcing: Order dependence and a short-block threshold for a spin with exponential memory* (Version 1.0.0) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25553139

The same Zenodo record archives this repository. Machine-readable data are in [CITATION.cff](CITATION.cff).
