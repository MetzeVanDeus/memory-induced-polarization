# Corrections

This paper replaces an unpublished draft, the note *Balanced evidence and the order of arguments* of 23 December 2026 (SHA-256 `49e3dc74b54a98683d900f1942666b4b2276bf37dc5b8b341ee9bf2d169c70b6`), and an earlier unpublished manuscript on which that note was based. The draft is not part of this repository. The audit in `audit/original/` refers to it, so the differences are listed here.

## Changes that matter

1. **The threshold is a limit statement.** The draft said that below the threshold "the order … cannot matter for the outcome" and that above it order alone decides. An accompanying document said that raising the memory strength never restores immunity. At a fixed pulse duration both sentences are false. At `ℓ = 0.2` the guarantee fails near `P = 25` and holds again at `P = 40`. At `ℓ = 0.39` it already fails at `P = 20`. The theorem itself was correct, because it leaves the cutoff `ℓ₀(P)` unspecified. The prose was wrong. Found by the numerical audit. Proposition 2 now states the fixed-duration facts and proves them for whole ranges of `P`.
2. **A gap in the order of quantifiers.** The draft claimed one periodic order that works for every tolerance `ε`, but its proof chose the order after `ε`. Found by the audit. The claim is true. Lemma 6 bounds the interaction across a boundary between repetitions, and Lemma 7(ii) uses it.
3. **Random orders.** The draft gave one sentence invoking Hoeffding's inequality. The paper now contains a full supermartingale proof (Lemma 8).
4. **Meaning of the outcomes.** "Protects" and "defeats the lead down to ε" are now defined. Defeat does not mean that the other side wins.
5. **Prepared memory.** The draft did not list this hypothesis among its limitations. Tilting the initial memory by 0.5 radians can reverse a 60/40 lead.
6. **Known work.** The draft did not mention Winter et al. (2022), who derive a second-order drift with the same angular dependence for a spin with inertia in a sinusoidal axial field. The paper now says that the effect as such should not be regarded as new. Section 2 also names two settings in which the open question about square waves has been studied: ground states of one-dimensional interactions, and the largest output power of a linear filter.

## Smaller changes

- Equation for the symbol: the draft printed `sin h⁴(y/2)` and `sin h²y` where `sinh⁴(y/2)` and `sinh²y` were meant.
- The pointwise inequality (Lemma 14) is now stated only for `N ≤ 30`, with a note that it fails for `N > 33.6`.
- The passage to the short-block limit, previously a sketch, is proved in Appendix C.
- The time law is now a proposition with a proof (Proposition 9).
- Positivity over all angles is reduced to a quadratic polynomial and certified with interval arithmetic. The draft had no such certificate. The audit called its own values "certified", but they rest on a grid of 200001 angles in floating-point arithmetic, which is strong evidence and not a proof.
- Stochastic, many-component and fourth-order results of the earlier manuscript are left out. They have not been audited, and nothing here depends on them.
- The wording about "evidence", "options" and "arguments" is gone. The paper is about a spin.

## Corrections after release

None yet. New entries will name the version, the statement, the error and the person or tool that found it.
