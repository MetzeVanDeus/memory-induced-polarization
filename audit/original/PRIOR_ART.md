# Prior-art investigation (2026-12-23)

**Access and limits.** Web searches only (general web index; arXiv results). I read search extracts and abstracts,
**not** full texts, for everything below. So nothing here establishes priority or absence. This is a short pass,
not the full survey the brief asks for. That survey is still open.

## Search log
| # | Query (abridged) | Useful hits |
|---|---|---|
| 1 | inertial magnetization dynamics, longitudinal ac field, rectification, memory kernel | inertial-LLG review (Mondal, Rózsa et al., arXiv:2303.15251); arXiv:2211.11515 (longitudinal correlations, inertial); 2504.17769 (non-Markovian LLG) |
| 2 | Miyazaki–Seki, memory kernel Landau–Lifshitz | arXiv:1805.01776 (LLMS = LLG + OU memory, appendix reproduces Miyazaki–Seki); arXiv:1512.03511 |
| 3 | min of binary quadratic form, oscillatory Toeplitz kernel, Ising stripes | Giuliani–Seiringer arXiv:1509.00057; Giuliani–Lebowitz–Lieb cond-mat/0604668 |
| 4 | Giuliani–Lebowitz–Lieb 1D periodic block ground states | PRB 74, 064420 (2006): 1D blocks of equal size are ground states, via reflection positivity |
| 5 | Kapitza / effective potential, spin, high-frequency longitudinal field | Floquet review arXiv:2508.01783; Kapitza trapping of molecular-magnet spin arXiv:1508.04499 |
| 6 | Lachièze-Rey realisable binary covariances | arXiv:1301.4402 (convex class of realisable unit covariances) |
| 7 | non-Markovian spin, oscillating longitudinal field, zero-average drive | nutational switching arXiv:2207.08566; Hicke–Dykman arXiv:0802.2304; retarded relaxation arXiv:2609.21623 |

## Crosswalk
* **Governing equation.** Note (1) = deterministic LLMS (Atxitia et al. arXiv:0809.4595 Eq. 3 as quoted in V6; Miyazaki & Seki,
  J. Chem. Phys. 108, 7052 (1998)) with gamma = 1, eta = q m, tau_c = 1 after rescaling. In the fast-memory limit,
  m ~ n - n', so the memory torque becomes a Gilbert-like term of strength q. Relation: **shared governing equation**
  (the authors already say so).
* **Second-order drift / symbol.** My symbol sigma(w) = 2K(w) with K as in note (7)/V6 (13). It is the standard result of
  second-order averaging of a linearly filtered periodic drive. A Floquet exponent at order delta^2 is the same object.
  Relation: **known technique applied to a new case**. I found no source that computes this kernel for LLMS under
  longitudinal zero-mean drive, from extracts only.
* **Mechanism.** Kapitza-type effective potentials and "dynamic anisotropy" from fast drives are textbook. Here, though,
  the drive is longitudinal and the rectification needs the lag. With instantaneous (LLG) damping, z depends only on
  int b, and that is exactly reversible. My T5 and the note's §8 control agree. Relation: **loose analogy**.
* **Binary-word optimisation.** Minimising a Toeplitz quadratic form with a damped-oscillatory kernel over ±1 sequences is
  an Ising ground-state problem with oscillating couplings. Periodic block ground states (GLL 2006) are proved for
  reflection-positive kernels. The kernel here, e^{-|t|} cos(qt + phi), is generally not reflection positive. So the
  square-wave conjecture is a natural open question in that literature, and GLL is the right starting point for proving it.
  Relation: **closely related technique, unresolved**.
* **Lemma 5.** Lemma 5 is the three-time Leggett–Garg / triangle inequality for sign agreement (the note cites this).
  Realisable binary covariances: McMillan, Shepp, Lachièze-Rey. Relation: **identical known inequality**.
* **Uniqueness via damping monotonicity (Prop 4).** I found no direct prior. The method is elementary.

## Cited sources (verification status)
| Source | Status in this audit |
|---|---|
| Atxitia et al. arXiv:0809.4595 | not opened; LLMS form corroborated by arXiv:1805.01776 extract |
| Miyazaki & Seki 1998 | not opened |
| Friedenberger & Lutz arXiv:1610.07626 | not opened |
| Lachièze-Rey arXiv:1301.4402 | title and abstract only; matches the citation |
| Tavanfar et al. Eq. 133, Allahverdyan–Hu, Takahata–Ishii–Matsuda, Huerta-Sánchez et al., Melbourne–Stuart | **not checked** (V6 stochastic material, outside priority scope) |

## Strongest case against novelty
The model is LLMS. The drift is a second-order average with a standard Lorentzian-type kernel. The every-order question
is a binary Toeplitz/Ising ground-state problem. Lemma 5 is Leggett–Garg. On this reading the contribution is an
application of known techniques.

**What survives** (in the extracts I saw): the explicit finite-word identity (5)–(7) for balanced blocks. Also the exact
sign range P <= 3 for all block lengths, the uniqueness argument of Prop 4, and the bracket 21 < P_* < 29. I would frame
these as **a theorem note: an application with a self-contained proof**, not a new mechanism. Priority is undetermined.
