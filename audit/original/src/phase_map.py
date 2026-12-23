"""Map, at fixed l, the set of P for which SOME periodic word (exhaustive period<=NMAX, plus
square words m<=200) has negative per-block drift.  Also l-scan per P."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from note_formulas import S_eq6
NMAX = 14
# precompute all word spectra for n<=NMAX
spec = []
for n in range(1, NMAX + 1):
    idx = np.arange(2 ** (n - 1)); bits = ((idx[:, None] >> np.arange(n - 1)) & 1)
    W = np.concatenate([np.ones((len(idx), 1)), 1 - 2 * bits], axis=1)
    spec.append((n, W, np.abs(np.fft.fft(W, axis=1)) ** 2 / n ** 2))
def minword(P, ell, msq=200):
    best = (np.inf, None)
    for n, W, F in spec:
        v = F @ S_eq6(P, ell, 2 * np.pi * np.arange(n) / n); i = int(np.argmin(v))
        if v[i] < best[0]: best = (float(v[i]), W[i].astype(int).tolist())
    for m in range(1, msq + 1):
        n = 2 * m; w = np.array([1] * m + [-1] * m, float)
        v = float((np.abs(np.fft.fft(w)) ** 2 / n ** 2) @ S_eq6(P, ell, 2 * np.pi * np.arange(n) / n))
        if v < best[0]: best = (v, [1] * m + [-1] * m)
    return best
def main():
    out = {}
    Ps = np.round(np.arange(3.5, 60.01, 0.5), 3)
    for ell in [0.3, 0.25, 0.2, 0.15, 0.1, 0.075, 0.05]:
        signs = []
        for P in Ps:
            v, w = minword(P, ell); signs.append(v < 0)
        # summarise intervals of P where a losing word exists
        iv = []; cur = None
        for P, s in zip(Ps, signs):
            if s and cur is None: cur = [P, P]
            elif s: cur[1] = P
            elif cur is not None: iv.append(cur); cur = None
        if cur is not None: iv.append(cur)
        out[str(ell)] = iv
        print(f"l={ell}: P-intervals (grid 0.5) with a losing periodic word: {iv}", flush=True)
    # below-21 cases: smallest l with a losing word for P in a few values
    print("smallest-P examples below 21 with a losing word, scanning l in [0.05, 1.5]:")
    ex = {}
    for P in [5.0, 8.0, 10.0, 12.0, 15.0, 18.0, 20.0]:
        hit = None
        for ell in np.round(np.arange(0.05, 1.501, 0.01), 3):
            v, w = minword(P, ell, msq=60)
            if v < 0: hit = (float(ell), v / ell ** 3, w); break
        ex[P] = hit; print(f"  P={P}: first l with a losing word = {hit}", flush=True)
    out["below21"] = {str(k): v for k, v in ex.items()}
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", "phase_map.json"), "w"), indent=1)


if __name__ == '__main__':
    main()
