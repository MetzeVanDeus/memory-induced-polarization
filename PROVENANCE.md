# Provenance

## Roles

**Metehan Eşel** is the author. The author initiated and directed the investigation, decided what to pursue, coordinated the research between separate AI sessions, and took the decision to publish.

The initial conception and the mathematics were developed in exchange between two AI research assistants:

- **Claude Opus 5.6 (Anthropic)** produced the derivations, proofs, code, figures and text, in sessions directed by the author.
- **Astra (OpenAI ChatGPT)** was responsible for independent mathematical derivations and iterative adversarial review. The author relayed its contributions and identified it for this statement. Among them are the theorem that every order protects the lead for `P ≤ 3`, the idea of using the constraint on correlations of signs to pass the purely spectral bound `P < 15`, and an explicit defeating order at `P = 30`.

A third AI system had no part in the conception and did two checking tasks in separate sessions:

- **Claude Opus 5.5 (Anthropic)** carried out the numerical audit in `audit/` with its own code. It found the loss and recovery of the guarantee at fixed pulse duration, the gap in the order of quantifiers, and the overstated prose. It also made the prior-art search that shaped Section 2 of the paper. The sources cited there were also opened directly where they were accessible.

None of these systems is an author, and none is an independent scientific peer reviewer. The names of the two Claude models come from session metadata.

## Stages, all in December 2026

| Stage | What was done | What changed as a result |
|---|---|---|
| 1. Exploration | A general model of a state coupled to its own memory, by hand, without simulation | After the first round of criticism the two-state case was identified as a known spin model without its noise |
| 2. Zero-mean fields | Second-order drift under periodic axial fields | A sign change of the drift at `P = 3 + ω²` |
| 3. Balanced random fields | Noise cancels for exactly balanced blocks while the drift remains | One claimed unique transition was rejected by a counterexample |
| 4. Every order | Astra's theorem for `P ≤ 3`. Exact quadratic form in the orientations | At large coupling one specific order was shown to defeat the lead |
| 5. Short blocks | Sign constraint, uniqueness of the threshold, bounds 21 and 29 | The scope was frozen and a short note was written |
| 6. Numerical audit | Independent code, frozen protocol, direct integration | The corrections in [CORRECTIONS.md](CORRECTIONS.md) |
| 7. This paper | Repaired proofs, interval arithmetic, fresh numerics, literature check | This repository |

Stages 1 to 5 used no numerical computation. The number 28.8338 was first found by hand to two decimals and later confirmed.

## What counts as evidence here

- **Proof:** the arguments in the paper. For the statements marked as computer-assisted, also the interval arithmetic in `scripts/certify.py`.
- **Check by a separate AI session:** the audit. It had been shown the theorem statements first, as its `PROTOCOL.md` discloses.
- **Our own reruns:** everything in `results/`. The new integrator was written for this repository and shares no code with the audit. It was written by the same AI system that wrote the proofs.
- **Missing:** verification by an independent human.

Raw conversations are not included. They contain unrelated material.
