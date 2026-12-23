# Claim ledger: balanced-blocks-note.md (primary), relational-dynamics-v6.md (supplementary)

Columns: **Math** = mathematical validity; **Num** = numerical evidence; **Orig** = originality (see PRIOR_ART.md);
**Prac** = practical relevance. Scrutiny: H = line-by-line proof check + independent numerics; M = numerics + proof read; L = spot check.

## Note

| ID | Where | Claim (quantifiers) | Math | Num | Scrutiny | Evidence |
|---|---|---|---|---|---|---|
| N-eq2 | §2 (2) | exact moving-frame equations; L' = 2q Re h | linear part re-derived independently; nonlinear terms verified indirectly | numerically consistent | M | Direct drift / prediction - 1 = O(delta) for 80 runs (results/compare1.json), errors halve with delta |
| N-box | §2 Box | 4q delta + 2 delta^2 <= 1 => abs(h) <= 2 delta, abs(w) <= 2 delta^2 for all time | verified under stated assumptions (term qzh^2 correctly treated as non-rotating) | not separately tested | H | hand check, CLAIMS derivation below |
| N-L1 | §3 Lemma 1 | window error <= 9 beta delta^2 if u(22 beta + l) <= 3 | verified (arithmetic re-done, incl. cancellation 8 beta u(1+3q) - ... giving 12beta^2+8beta+l beta) | bound is loose: observed error <= 0.9% of bound | H | results/sensitivity.json |
| N-L2.1 | §3 Lemma 2(1) | Q >= cn for all words => every order, delta <= delta_0 explicit | verified | consistent | H | greedy adaptive opponent cannot beat S_min (rate 0.0951 vs 0.0961) |
| N-L2.2 | §3 Lemma 2(2) / Thm B.2 | "some periodic order ... for all L(0) > eps" | **quantifier gap (minor)**: proof chooses word length after eps (exists-order depends on eps); statement reads exists-order for-all-eps. Repairable: junction cross terms are O(1) per copy, so one long enough base word works for all eps | n/a | H | — |
| N-eq5 | §4 (5) | exact finite-word quadratic form incl. tail | verified | agrees with my filter code to 1e-15 (25 words, 5 parameter sets) | H | results/identities.json |
| N-eq6/7 | §4 (6),(7) | closed form and folded symbol | verified (after reading `\sin\,h` as sinh: **typesetting error** in both MD and HTML) | agree to 1e-13 with direct periodic steady state | H | identities.json |
| N-ThmA | §1, §4 | 0 < P <= 3, any l: every order wins for delta <= delta_0; P <= 3 largest for all l | verified under stated assumptions; "explicit" delta_0 needs S_min, computable not closed-form | P=1,2.5 positive; P=4, l=6 negative (H4) in original equations | H | batch1, compare1 |
| N-eq8 | §5 (8) | S/l^3 = (P/N)[4/3 - Phi_N(w)] + O(l^2) uniformly in theta | verified; equals my independent short-block functional (Nk = -Phi_N) | sup-error ratio -> 4.00 per halving for P in {3.5..60} | H | identities.json `unif8` |
| N-lim | §5 | V = lim V_l exists | argument plausible (not fully written) | square-word optimum converges (-0.0259, -0.0212, -0.0201 at l=.05,.025,.0125) | M | finite_ell.json |
| N-L3 | §6 Lemma 3 | Phi_N(3 - w/e) < 4 for N <= 30 | verified (all polynomial sub-claims re-checked); **fails for N > 33.6**, so the N<=30 restriction is necessary | max = 3.249 at N=30 | H | results/lemmas.json |
| N-P4 | §6 Prop 4 | V(N1) >= 4/3, N1 < N2 <= 30 => V(N2) > 4/3 | verified as a statement about the l->0 limit V | consistent with square-wave scan | H | — |
| N-L5 | §7.1 Lemma 5 | int B(m theta) d nu_s >= 0 | verified (identity + case split) | — | H | — |
| N-P6 | §7.1 Prop 6 | V(22) < 4/3 (P_* > 21) | verified; true margin 0.0080 | table entries reproduced to 4 digits; a single-m certificate fails already at N=23 (best 1.3465) so 21 is near the limit of this method | H | lemmas.json |
| N-P7 | §7.2 Prop 7, (9) | square wave fails for all P >= 29 | verified; Psi(29,3.86) = -0.5229, monotone in P on [29,2000] | square-wave threshold 28.83383 reproduced by two independent codes (mine: Fourier sum; theirs: (9)) | H | lemmas.json, sq_scan |
| N-ThmB | §1, §7 | unique P_* in (21,29); B.1 / B.2 for l <= l0(P), small delta | **verified as a double-limit statement** (l -> 0 then delta -> 0). **Does not hold at fixed l** (see F1) | P=30, l=0.05 square word negative in original eqs (-3.236e-5 vs pred -3.236e-5) | H | batch2 |
| N-conj | §7 end | P_* = 28.83 if square waves optimal | conjecture, flagged as such | numerically consistent: Nelder-Mead over 2m <= 8 switches (60 starts) and exhaustive period <= 18 at l=0.05 return square waves | M | multiswitch json, finite_ell |
| N-rand | Thm B.2 random | fair random orders win w.p. -> 1 | proof sketch ("Hoeffding") is really a supermartingale/ruin bound; plausible, not written out | not tested long-time | L | — |
| N-§8 | §8 | S(0)=0.192, S(pi)=0.728; tau ~ 66/delta^2, 17.5/delta^2; ratio -> 3.8 as delta->0 | verified | **numerically consistent**: first passage / prediction = 0.9989 (identical), 0.9996 (alt) at delta=0.0025, error ~0.43 delta; ratio 3.7862 -> 3.7889; step-converged to 7 digits | H | results/timing_*.json, figures/timing_ladder.png |
| N-prose | §1 "Below the threshold the order ... cannot matter ... Above it, order alone decides" | **over-claims** (omits l <= l0(P) and delta -> 0); false at l = 0.2 (F1) | | | | |

## V6 (supplementary; only what the note needs, plus two side claims)

| ID | Claim | Verdict |
|---|---|---|
| V-9.1 | two-mode reduction of (6) to LLMS with q = kappa P/eps, g = 0 in §9.7 | consistent with note (1); g diag(R) term is set to zero in §9.7–9.8 — note should say its (1) is the g = 0 case |
| V-T18 | = Theorem A, with "q=l=1: theta = 0, pi are worst/best, random 0.442" | verified (S monotone in theta; mean 0.44241) |
| V-T18 K bound | K >= P w^2/(N(N+w^2)^2) for P <= 3 | verified numerically (min difference >= 0) |
| V-T19 | balanced switching, min dwell, bounded integral | proof sketch plausible; ideal term is O(delta B), handled only implicitly through delta_0(B); untested beyond Theorem A cases |
| V-T20 | = Theorem B; "Above the threshold, order alone decides" | same over-claim as note prose |
| R5 §8 | "Raising the memory strength never makes the system immune again" | **refuted at fixed l** (F1); true only for the l -> 0 limit functional |
| V-13 (14) | periodic cos forcing law gamma = K(Omega) delta^2 | consistent with my symbol sigma = 2K (not separately tested in time domain) |
| V other sections (0–8, 9.2–9.6, 9.8 stochastic, 10–16) | **untested** in this audit |

## F1 — the strongest finding (fixed block length)

At fixed l the set of couplings for which some order defeats the lead is not a half-line.
* l = 0.2, P = 25, word (+,-,-,+) repeated: per-block drift S/l^3 = -0.0081 (exact formula); original equations: rate = -1.6185e-4 vs predicted -1.6206e-4 at delta=0.005 (error O(delta)). End-to-end, delta = 0.04, L(0)=1: L falls to 0.059 at t = 2.4e7 (3 step levels: 0.0412, 0.0574, 0.0589), while the same pulses in identical order drive L to 274.
* l = 0.2, P = 40, 45, 50: min_theta S(theta) > 0 (S_min/l^3 = 0.0083, 0.072, 0.172; float64 and 40-digit mpmath agree) so **every** order wins by the note's own Theorem A argument.
* l = 0.25: S_min > 0 for every P in [24, 40], including P = 29–40 > P_*. l = 0.39: alternating order defeats the lead at P = 20 < 21 (confirmed in original equations; L: 1 -> 0.016).
* Empirical upper bounds on l0(P): 1.2 (P=5), 0.6 (10), 0.46 (15), 0.385 (20), 0.19 (25), 0.09 (28), 0.06 (28.5).

This does not contradict Theorem B (l0(P) is not explicit) but contradicts the prose in §1 of the note, the V6 summary sentence, and response-5 §8 when read at a fixed block length. Narrowest correction: state Theorem B and its interpretation as an l -> 0 limit; add "at fixed l the threshold need not be unique (e.g. l = 0.2)".

## Other findings
* F2 Typesetting: eq (6) `\sin\,h^4(y/2)`, `\sin\,h^2y` should be `\sinh^4(y/2)`, `\sinh^2 y` (same in response-5).
* F3 Quantifier gap in Lemma 2(2)/B.2 (above); minor, repairable.
* F4 Prepared memory is load-bearing: at P=1, l=1, delta=0.05, tilting m(0) by 0.5 rad reverses a 60/40 lead within 20 blocks. Outside the theorem's hypothesis, but not listed in §9 "Not covered".
* F5 Practical scope: proven delta_0 ~ 1.2e-5 (q=l=1, 60/40), yet the leading-order law is accurate to 3% at delta = 0.08. Near the end of a defeat run (L ~ 1.5 delta) the second-order law is off by ~20%, as expected for leads of order delta.
