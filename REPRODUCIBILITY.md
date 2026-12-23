# Reproducibility

## Environment

Python 3.12 and the exact packages in `requirements.txt`, which records a hash for every file. `requirements.in` lists the direct dependencies. Setup is in the [README](README.md). With [uv](https://docs.astral.sh/uv/) the equivalent is:

```
uv venv --python 3.12
uv pip install --require-hashes -r requirements.txt
```

The results in this repository were computed on Windows 11, x86-64, CPU only. The lock file covers other platforms, but we have not run it there.

## Commands

Run them from the repository root with the Python of the environment. Times are for a desktop processor.

| Command | Produces | Time |
|---|---|---|
| `python tests/test_all.py` | 10 tests of the identities, bounds and solvers | 20 s |
| `python scripts/certify.py` | `results/certificates.json`: every interval-arithmetic claim | 10 s |
| `python scripts/timing.py` | `results/timing.json`: Table 2, Figure 3 | 2 min |
| `python scripts/fixed_length.py` | `results/fixed_length.json`: Table 3, Figures 2 and 4, the tilted-memory runs | 5 min |
| `python scripts/figures.py` | `figures/` and `paper/generated/`, from `results/` | 10 s |
| `python scripts/build_paper.py` | the PDF and the web edition | 30 s |

The first two are the smoke test. `certify.py` stops with an error if any claim cannot be proved.

The paper build needs two more programs on the path, or their locations in the environment variables `TECTONIC` and `PANDOC`: [Tectonic](https://tectonic-typesetting.github.io/) 0.17.0 and [Pandoc](https://pandoc.org/) 3.13. Tectonic downloads its TeX files on first use, so the first build needs a network connection. The build stops if a reference is undefined, a glyph is missing or a line is badly overfull. The web edition takes its equation and theorem numbers from the PDF build.

## Which script supports which statement

| Statement | Evidence | Where |
|---|---|---|
| Lemma 3, the exact moving frame | symbolic check | `test_moving_frame_equations_exact` |
| Proposition 10, three forms of the quadratic form | numerical comparison with the definition | `test_word_formulas_agree`, `test_folded_symbol` |
| Lemma 6, repetition bound | numerical check of the inequality | `test_boundary_interaction_bound` |
| Lemma 11, short-block limit | observed quadratic error | `test_short_block_limit_error_is_quadratic` |
| Lemma 14, pointwise inequality | exact polynomial algebra | `test_pointwise_inequality_polynomials` |
| `P* > 21`, `P* < 29`, `P* < 28.834` | interval arithmetic for the numerical steps | `scripts/certify.py` |
| Proposition 2, fixed pulse duration | interval arithmetic | `scripts/certify.py` |
| Tables 2 and 3, Figures 2 to 4 | direct integration and floating-point search | `scripts/timing.py`, `scripts/fixed_length.py` |

Tests of a formula at sample points are evidence, not proof. The proofs are in the paper. The interval arithmetic relies on the Arb library through `python-flint`.

## Expected differences

Floating-point results may differ in the last digits between machines. The conclusions printed by `certify.py` should not. The number of subintervals it reports may.
