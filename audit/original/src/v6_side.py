import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from note_formulas import K_eq7, S_eq6
from phase_map import minword
out = {}
w = np.concatenate([np.linspace(0, 50, 500001), np.logspace(np.log10(50), 6, 10000)])
for P in [0.1, 0.5, 1, 2, 2.9, 3.0]:
    N = 1 + P; lb = P * w ** 2 / (N * (N + w ** 2) ** 2)
    r = (K_eq7(P, w) - lb).min(); out[f"Klb_{P}"] = float(r); print(f"V6 Thm18/19 bound K >= P w^2/(N(N+w^2)^2) at P={P}: min(K-lb) = {r:.3e}")
th = np.linspace(0, np.pi, 100001); S = S_eq6(1, 1, th)
print("q=l=1: argmin S at theta =", th[np.argmin(S)], " argmax at", th[np.argmax(S)], " monotone:", bool(np.all(np.diff(S) > 0)), " mean (random order) =", S.mean())
out["q1l1"] = dict(Smin=float(S.min()), Smax=float(S.max()), mean=float(S.mean()))
# empirical l0(P): smallest l (scanning up from 0.01) at which a losing periodic word appears
l0 = {}
for P in [5, 10, 15, 18, 20, 21, 22, 24, 25, 26, 27, 28, 28.5]:
    hit = None
    for ell in np.round(np.arange(0.01, 1.5, 0.005), 4):
        v, wd = minword(float(P), float(ell), msq=int(2 / ell) + 2)
        if v < 0: hit = (float(ell), wd if len(wd) <= 20 else f"square m={len(wd)//2}"); break
    l0[P] = hit; print(f"P={P}: smallest block length with a losing order = {hit}", flush=True)
out["l0_upper"] = {str(k): v for k, v in l0.items()}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", "v6_side_and_l0.json"), "w"), indent=1)
