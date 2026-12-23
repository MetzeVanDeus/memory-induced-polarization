# Independent audit: balanced-blocks note (V6)

Start with REPORT.md (referee report), then CLAIMS.md (claim ledger), PRIOR_ART.md, and PROTOCOL.md (freeze, hashes,
prior exposure, deviations). HANDOFF.md records the final state.

## Setup (Windows, PowerShell or Git Bash)
```
uv venv .venv --python 3.12
uv pip install -p .venv -r requirements.txt
```
Tested on an i5-13400, Windows 11, CPU only, float64.

## Smoke test (about 30 s)
```
.venv/Scripts/python smoke_test.py
```
This runs the solver tests T1–T5, re-verifies the finite-l counterexample in the original equations, and prints the
headline timing table from saved raw results.

## Full reproduction (in order; approximate runtimes)
| Command | Output | Time |
|---|---|---|
| `python src/batch1_direct.py` | results/batch1_direct.json (frozen raw batch) | 25 s |
| `python src/compare1.py` | results/compare1.json | 5 s |
| `python src/sq_scan.py` ; `python src/multi_switch.py 18 21 25 28` | square-wave and multi-switch threshold search | 1 min ; 15 min |
| `python src/check_identities.py` | results/identities.json | 1 min |
| `python src/check_lemmas.py` | results/lemmas.json | 2 min |
| `SPP=50 python src/timing_ladder.py 0.08 0.04 0.02 0.01 0.005 0.0025` (also SPP=25/100) | results/timing_*.json | 30 s |
| `python src/finite_ell.py` ; `python src/phase_map.py` ; `python src/v6_side.py` ; `python src/certify_nonmonotone.py` | finite-l results | 3–8 min each |
| `python src/batch2_direct.py` | results/batch2_direct.json | 1 min |
| `SPP=10/20/40 python src/outcome_runs.py` | results/outcome_runs_*.json, figures/outcome_runs_*.png | 1/2/4 min |
| `python src/sensitivity.py` ; `python src/figures.py` | sensitivity, figures | 2 min ; 5 min |

Use `.venv/Scripts/python` in place of `python`.

## Code map
- `src/direct.py`: G1 (scipy DOP853, 6-dim vector) and G2 (numba RK4 on 2x2 density matrices). These are the ground truth.
- `src/longrun.py`: G3 (numba RK4, vector form) for long first-passage runs.
- `src/predict.py`: my independent second-order predictions (time-domain P1, Fourier P1F, short-block P2).
- `src/note_formulas.py`: the note's own formulas, transcribed separately (P3).
