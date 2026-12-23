"""Finite-l behaviour: min over periodic words of per-block drift S-bar = sum_k S(2pi k/n)|s^_k|^2/n^2.
(a) exhaustive over all periodic words of period n <= NMAX (via FFT), (b) 'square words' m+,m-."""
import sys, os, json, itertools, numpy as np
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(__file__))
from note_formulas import S_eq6
NMAX = int(os.environ.get("NMAX", "18"))
def exhaustive_min(P, ell, nmax=NMAX):
    best = (np.inf, None)
    for n in range(1, nmax + 1):
        th = 2 * np.pi * np.arange(n) / n
        Sv = S_eq6(P, ell, th)
        # all words with s_0 = +1 (global sign irrelevant)
        idx = np.arange(2 ** (n - 1))
        bits = ((idx[:, None] >> np.arange(n - 1)) & 1)
        W = np.concatenate([np.ones((len(idx), 1)), 1 - 2 * bits], axis=1)
        F = np.abs(np.fft.fft(W, axis=1)) ** 2 / n ** 2
        v = F @ Sv
        i = int(np.argmin(v))
        if v[i] < best[0]: best = (float(v[i]), W[i].astype(int).tolist())
    return best
def square_min(P, ell, mmax=200):
    best = (np.inf, None)
    for m in range(1, mmax + 1):
        n = 2 * m; th = 2 * np.pi * np.arange(n) / n
        w = np.array([1] * m + [-1] * m, float)
        v = float((np.abs(np.fft.fft(w)) ** 2 / n ** 2) @ S_eq6(P, ell, th))
        if v < best[0]: best = (v, m)
    return best
if __name__ == "__main__":
    out = {}
    for P in [25.0, 28.0, 30.0, 40.0]:
        for ell in [0.2, 0.1, 0.05, 0.025, 0.0125]:
            sq = square_min(P, ell)
            ex = exhaustive_min(P, ell) if ell >= 0.05 else (None, None)
            print(f"P={P} l={ell}: square-word min S/l^3={sq[0]/ell**3: .5f} (m={sq[1]})  exhaustive(n<={NMAX}) min S/l^3={'' if ex[0] is None else f'{ex[0]/ell**3: .5f}'} word={ex[1]}", flush=True)
            out[f"{P}_{ell}"] = dict(square=sq, exhaustive=ex)
    # finite-l square-word threshold
    thr = {}
    for ell in [0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625]:
        f = lambda P: square_min(P, ell, mmax=int(3 / ell))[0]
        try: thr[ell] = brentq(f, 20, 400, xtol=1e-6)
        except ValueError: thr[ell] = None
        print(f"l={ell}: smallest P with a negative square word = {thr[ell]}", flush=True)
    out["square_threshold_vs_ell"] = thr
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", "finite_ell.json"), "w"), indent=1)
