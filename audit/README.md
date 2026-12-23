# Numerical audit of the earlier draft

`original/` holds the complete audit exactly as it was delivered on 23 December 2026. Nothing in it has been edited. `original/MANIFEST.md` lists the SHA-256 hash of every other file in it. To verify them:

```
cd audit/original
grep '\*' MANIFEST.md | sha256sum -c
```

**How to read it**

- Its subject is the draft that preceded this paper, not this paper. The draft (`balanced-blocks-note.md`), the older manuscript ("V6") and the "response to review 5" are unpublished. Its equation, lemma and theorem numbers are those of the draft. [CORRECTIONS.md](../CORRECTIONS.md) says how each finding was resolved.
- It was carried out by an AI system, Claude Opus 5.5 (Anthropic), in a separate session. The headings "referee report" and "independent audit" are its own. It is not peer review, and its protocol states that it was not blind.
- "Certified" in its scripts means evaluated on a fine grid of angles in floating-point arithmetic. The rigorous version is `scripts/certify.py` in this repository.
- Its literature notes are based on abstracts. Section 2 of the paper replaces them.
- Remarks on material outside the draft concern the older manuscript, and nothing in this paper relies on them.

**Our reruns** are kept apart in `results/`. We verified the hashes, ran the audit's smoke test in a fresh environment (it passed) and reproduced its timing table with new code:

| Amplitude | Ratio of times, audit | Ratio of times, rerun |
|---|---|---|
| 0.08 | 3.7055 | 3.7055 |
| 0.04 | 3.7475 | 3.7475 |
| 0.02 | 3.7680 | 3.7680 |
| 0.01 | 3.7783 | 3.7783 |
| 0.005 | 3.7836 | 3.7836 |
| 0.0025 | 3.7862 | 3.7862 |

The limit predicted by the theory is 3.7889.
