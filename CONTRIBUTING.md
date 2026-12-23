# Contributing

The aim of this release is to have the proofs tested. Reports of errors matter more than improvements. Please open an issue, one per problem. If the author accepts an objection, it is recorded in [CORRECTIONS.md](CORRECTIONS.md) with credit to whoever raised it, unless they prefer otherwise.

## Where to look first

1. **Lemma 5 and Appendix A.** The error over a window must not grow with the number of blocks. Everything else rests on this.
2. **Lemma 6 and Lemma 7(ii).** One periodic order has to work for every tolerance.
3. **Lemma 14 and Proposition 15.** This inequality gives the uniqueness of the threshold.
4. **Lemma 12 and Appendix C.** The passage from sign sequences to signals in continuous time.
5. **Proposition 17.** The margin is thin: the largest sum is 1.332 against 1.3333.
6. **Section 2.** An earlier source that contains one of the results.

## What to include

**For a gap in a proof:** the version, the number of the statement, the first step that fails, and why. A concrete case in which the step fails is ideal.

**For a counterexample to Theorem A, Theorem B or Proposition 2:**

- `P`, `ℓ`, the initial log-odds `L(0)`, the orientations, and the list of amplitudes. Spin and memory must start equal.
- The output of `scripts/check_word.py`, for example
  `python scripts/check_word.py --P 25 --ell 0.2 --word=+--+`
- Results for at least three amplitudes, each half the previous one, and at least two step sizes.

One finite amplitude cannot refute a statement about sufficiently weak pulses, but a trend that does not go away as the amplitude decreases can. For the short-block theorem, please also decrease `ℓ`. A failure at one fixed `ℓ` is expected (see Proposition 2).

**For earlier work:** the full reference, the equation or page, and how its variables correspond to ours.

**For the open question about square waves:** any signal with values ±1 whose average of `Φ_N` exceeds that of the best square wave settles it in the negative.

## Code

Keep changes small. Run `python tests/test_all.py` and `python scripts/certify.py` first. Do not edit files in `audit/original/`. Do not edit files in `results/`, `figures/` or `paper/generated/` by hand. Regenerate them.
