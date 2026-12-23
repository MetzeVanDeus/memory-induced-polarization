# Audit protocol (frozen 2026-12-23, before reading note §3 onward)

## Sources (read-only, never modified)

Directory: `<manuscripts>/` = the 2026-12-22 project scratch folder supplied by the author.

| File | SHA-256 | Role |
|---|---|---|
| balanced-blocks-note.md | 49e3dc74b54a98683d900f1942666b4b2276bf37dc5b8b341ee9bf2d169c70b6 | primary subject (used copy) |
| balanced-blocks-note.html | be75331c7c5b6be93dcbf5b0a7374eebb29d76786b0db971157db4cc3e0a08d4 | format comparison only |
| relational-dynamics-v6.md | 450fd430cb68b74ac6d5be2ec5b8daa29c643c80db061c15ac3fa789b2c8d7a0 | supplementary (used copy) |
| relational-dynamics-v6.html | 3bf7daadc37cd21137451fd50cb9c598d2f5f7ac06c805aa6284c0f5c23ad300 | format comparison only |
| response-to-review-5.md | c42b49762966a3ad2c98b0a7731df4dbd1607ee3b9f9091de9f79305b08aba09 | read last |

## Prior exposure at freeze (disclosed; this is NOT a blind review)

1. The full review brief.
2. Directory listing and the first ~200 characters of every file. This exposed the
   subtitle of response-to-review-5: "All three new claims hold, and the short-block
   threshold is unique", and the subtitles of responses 1-4 (e.g. "the pathwise theorem
   holds").
3. All section headings of the note and of V6.
4. Note §1-2 in full: equation (1), definitions, the statements of Theorem A
   (0<P<=3, all l, explicit delta_0), Theorem B (unique P_* in (21,29)), the provenance
   paragraph (spectral bound P<15, referee's failing order at P=30, earlier example at 36),
   exact variables (2), the boxed identity (3) and the "Box" estimate.

Nothing else (no numbers from §3-9, no reduced formulas beyond (2)-(3), no referee letters).

## Independent derivation done before reading further (summary; details in CLAIMS.md)

* Linearising (1) about n=m in the polar frame I re-derived h' = -d h + b and L' = 2q Re h
  independently (sign conventions: r x theta = phi).
* Second order, using the note's (3) only for the z h F term: averaged drift
  dM/dt ~ z * 2q Im(h F / d), F = b + i q h. With h = filter(b), for real balanced b the
  quadratic form Q[b] = int 2q Im(hF/d) dt has symbol
  sigma(w) = 2q^2 (3 - P + w^2) / ( N * ((w^2+1-P)^2 + 4P) )   (my derivation, convention
  int |b^|^2 dw/2pi; constant factor to be checked numerically).
  => sign-definite for all words iff P <= 3 (consistent with Theorem A's range).
* Short-block limit (my derivation): writing b = A', A = delta * r(t) * tri(t mod 2l),
  r = block orientation signal, sigma = c/w^2 + tau, the form per unit time is
  delta^2 l^2 q [ 1/(3N) + (1/4) <k, S_r> ],   k(w) = (w^2 - N)/((w^2+1-P)^2 + 4P),
  S_r = power spectrum of the +-1 signal r (unit total mass). Spectral relaxation gives
  min k = -1/(4(sqrt N - 1)), so positivity for all r if P <= 15. The binary threshold is
  P_* = boundary of { P : inf_{r binary} [4/(3N) + <k,S_r>] >= 0 }.

## Frozen design

### Ground truth
* G1: direct integration of (1) as 6-dim real ODE (n, m), scipy DOP853, rtol=atol=1e-13,
  integration restarted exactly at every pulse boundary.
* G2: separately coded matrix form: rho = (I + n.sigma)/2, mu = (I + m.sigma)/2,
  rho' = -i[H, rho], H = -(q m + b z).sigma/2, mu' = rho - mu; own fixed-step RK4 on
  complex 2x2 matrices, steps exactly aligned with pulse boundaries, 3 step levels.
* Observables: L(t) = ln((1+z)/(1-z)) computed as 2 atanh(z) and, near poles, from
  (1+z) and (1-z) via n_x^2+n_y^2 (no subtraction of nearly equal numbers);
  M = L + 2q Re(h/d) computed from the state (h built from zeta per §2 definitions);
  net drift per period after transient. No clipping or renormalisation; |n|-1 and
  |m| monitored.

### Prediction code (separate module, written after first raw batch saved)
* P1: exact quadratic form for piecewise-constant b via exact exponential filter.
* P2: short-block functional via Fourier sums of the periodic r.
* P3: (after reading) the note's own formulas, implemented separately.

### Tests / acceptance
* T1 unforced prepared equilibrium stays fixed to 1e-12.
* T2 label exchange (b -> -b, z -> -z) symmetry to 1e-12.
* T3 b constant, q=0: exact precession solution.
* T4 G1 vs G2 agree on Delta L over 10 blocks to < 1e-8 relative of the O(delta^2) drift.
* T5 instantaneous-memory comparator: with m = n identically the field term gives pure
  precession about z, z constant: zero drift. (q m x n = 0.)
* Agreement criterion prediction vs direct: measured drift / predicted drift -> 1
  with error O(delta) across a ladder delta in {0.04, 0.02, 0.01, 0.005}.
* Convergence: tolerance ladder 1e-9, 1e-11, 1e-13 and RK4 step ladder h, h/2, h/4.

### Holdouts chosen independently before reading the note's numbers
* H1: P = 18 (between spectral bound 15 and claimed 21): search for a binary signal with
  negative short-block functional. A hit would refute the lower bound 21.
* H2: P = 25: my own optimised failing word, integrated in the original equations.
* H3: P = 2.5, l = 3 (Theorem A range, long blocks): adversarial greedy/exhaustive words,
  direct integration; a sustained negative drift would refute Theorem A.
* H4: P = 4, long blocks (l = 6), constant orientation: predicted negative (Theorem A
  boundary claim "P<=3 largest for all l").

### Stopping rules
* Exhaustive word enumeration up to the largest length running < 10 min.
* Short-block optimiser: periodic binary signals with up to 8 switches per period plus
  discretised exhaustive search (grid h = T/n, n <= 24) per period; stop when best value
  stable to 1e-6 over two refinements.

## Deviations (append-only)

1. 2026-12-23, after batch 1 was saved (sha256 81d9dccc...52af) and before reading note §3+:
   prediction code P1/P1F/P2 written and compared (results/compare1.json).
   Square-wave short-block threshold computed independently: P = 28.8338 (results via src/sq_scan.py).
   Multi-switch search (H1) found no binary signal beating the square wave at P = 18, 21, 25, 28.
2. After freeze: read note §3-9, V6 §0, §9.1, §9.7, §9.8 (Theorems 18-20), then response-to-review-5 last.
   Earlier review rounds (responses 1-4) were NOT read beyond their subtitles.
3. Added (not in frozen plan): fixed-l phase map and S_min certificates (src/phase_map.py,
   src/certify_nonmonotone.py), prompted by the finite-l results in src/finite_ell.py.
4. G3 (numba RK4 vector form, src/longrun.py) added for long first-passage runs; validated by 3 step levels.
5. Exhaustive enumeration bound: periodic words of period <= 18 (finite_ell) / <= 14 (phase map), plus
   square words up to m = 200.  Stopping rule met (runtime < 10 min).
