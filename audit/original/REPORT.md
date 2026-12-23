# Referee report: "Balanced evidence and the order of arguments" (V6 companion note)

Audit date 2026-12-23. Subject: `balanced-blocks-note.md` (sha256 49e3dc74…). Supplementary: `relational-dynamics-v6.md`
(450fd430…). The HTML copies carry identical TeX. That was checked for all 369 math items in the note and all 1229 in V6.
This was not a blind review; prior exposure is listed in PROTOCOL.md.

## Summary verdict
The note's mathematics survived every check I ran. I reproduced the exact formulas (5)–(7) to machine precision with
independent code. The O(l^2) uniformity of (8), Lemmas 1, 3 and 5, Propositions 4, 6 and 7, and the §8 timing law all
check out. I confirmed the second-order law in the original 6-dimensional equations with three separately coded solvers.
**The weakness is in interpretation, not in the proofs.** Theorem B is a double-limit statement (l -> 0, then delta -> 0).
The uniqueness of the threshold does not carry over to any fixed block length I tested. The prose in the note, in V6 and
in the response to review 5 says that it does.

## 1. Strongest objection: the "one threshold" is a property of the l -> 0 limit only
At fixed block half-length l, the couplings where some order defeats the lead do not form a half-line.
* **l = 0.2.** P = 25 and 28, both below the claimed P_*, have a losing periodic order, (+,−,−,+) repeated. I confirmed
  this in the original equations: drift rate −1.6185e-4 against −1.6206e-4 predicted. In an end-to-end run with
  delta = 0.04, a lead of L = 1 falls to L ≈ 0.059 over t = 2.4e7. The same pulses in identical order drive L to 274.
* **The same l = 0.2, at P = 40, 45, 50.** Here min_theta S(theta) > 0, so every order provably wins by the note's own
  Theorem A argument. Raising the coupling restores immunity, contrary to response-5 §8: "raising the memory strength
  never makes the system immune again."
* **l = 0.25.** Every order wins for all P in [24, 40], including P > 29.
* **l = 0.39.** The alternating order defeats the lead at P = 20, below the proved bound 21 (L: 1 -> 0.016).
* **Empirical upper bounds on the non-explicit l0(P):** 0.385 at P = 20, 0.19 at P = 25, 0.09 at P = 28.
  The "threshold" picture only emerges for l ≲ 0.05 memory times (figures/phase_map.png).

None of this contradicts Theorem B as stated, because l0(P) is unspecified. It does contradict these sentences:
"Below the threshold the order of the arguments cannot matter for the outcome. Above it, order alone decides…"
(note §1, and V6 Theorem 20). **Required change:** state the result explicitly as a short-block limit, report l0 as
unknown, and add that at fixed l the threshold need not be unique. Give l = 0.2 as the example.

## 2. Minor mathematical issues
1. **Lemma 2(2) / Theorem B.2 quantifier order.** The statement says one periodic order works for every epsilon. The
   proof picks the word length after epsilon. A one-line repair works: junction cross terms are O(1) per copy, so a single
   base word works for all epsilon.
2. **Equation (6) typesetting.** `\sin\,h^4(y/2)` and `\sin\,h^2y` should read sinh. As printed it reads "sin·h", and h
   is a state variable. I verified the sinh reading numerically.
3. **Lemma 3 range.** Lemma 3 fails for N > 33.6. The N <= 30 restriction is therefore essential, not cosmetic. State this.
4. **The random-order part of Theorem B.2.** It is a supermartingale/ruin argument, not Hoeffding, and it should be
   written out. It is plausible.
5. **Prepared memory is load-bearing.** A 0.5 rad memory tilt reverses a 60/40 lead at delta = 0.05. Add this to
   "Not covered".
6. **The model.** Note (1) is the g = 0 case of V6 (6). Say so.

## 3. What I measured (original equations, q = l = 1, 60/40 -> 99/1)
| delta | t_first·δ² identical | t_first·δ² alternating | ratio | ratio limit |
|---|---|---|---|---|
| 0.08 | 64.06 | 17.29 | 3.7055 | 3.7889 |
| 0.04 | 65.13 | 17.38 | 3.7475 | |
| 0.02 | 65.68 | 17.43 | 3.7680 | |
| 0.01 | 65.96 | 17.46 | 3.7783 | |
| 0.005 | 66.10 | 17.47 | 3.7836 | |
| 0.0025 | 66.18 | 17.48 | 3.7862 | |
| prediction | 66.25 | 17.48 | | |

Solver error: step-halving changes times by less than 1e-6 relative. The relative deviation from the prediction is about
0.43·delta (identical) and 0.14·delta (alternating). The quantity is deterministic, so there is no sampling error.
First crossing, first block-end crossing and last up-crossing differ by less than 0.5%, and no run fell back below 99/1
within 1.25× the passage time. With instantaneous memory (m = n), z is exactly constant.

## 4. Prior art (short pass, abstracts only; see PRIOR_ART.md)
The model is the LLMS spin. The drift is a second-order average. The every-order question is a binary Toeplitz /
Ising ground-state problem; Giuliani–Lebowitz–Lieb (PRB 2006) is the natural tool for the square-wave conjecture.
Lemma 5 is Leggett–Garg. I found no prior computation of this specific kernel and threshold, but I cannot exclude one.

## 5. Recommendation
Release as a provisional theorem note **after narrowing the prose** (§1 above) and fixing items 2.1–2.2. Proposed
headline: *"For a two-state spin with exponential self-memory and exactly balanced short evidence blocks, every order
favours the initial leader when q² < P_*, and some order defeats it when q² > P_*, with 21 < P_* < 29 in the
short-block limit. At fixed block length this threshold need not be unique."*

## 6. Not checked
I did not check V6 §§0–8, §§9.2–9.6, the stochastic theory of §9.8 (Theorems 14–17, SDE), the many-mode and fourth-order
claims, the full texts of the cited sources, or Theorem 19 beyond its kernel bound. I ran no long-time random-order
simulations.
