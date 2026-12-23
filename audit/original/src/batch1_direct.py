"""First raw batch: direct-solver (G1) drift measurements, saved BEFORE any
prediction code exists.  Output: results/batch1_direct.json

Measured quantity: after a transient of T0 time units (whole periods), the
least-squares slope of L at period ends over Tm time units, divided by
mean(z) * delta^2.  Called 'rate'.
"""
import os, sys, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from direct import initial_state, run_g1, block_schedule, L_series


def measure(P, ell, word, delta, L0=1.0, T0=20.0, Tm=40.0, rtol=1e-13, phi0=0.0):
    q = np.sqrt(P)
    per = 2 * ell * len(word)
    k0 = int(np.ceil(T0 / per))
    km = max(3, int(np.ceil(Tm / per)))
    sch = block_schedule(list(word) * (k0 + km), ell, delta)
    n0, m0 = initial_state(L0, phi0)
    t, s = run_g1(n0, m0, q, sch, rtol=rtol, atol=rtol)
    L = L_series(s)
    idx = np.arange(k0, k0 + km + 1) * 2 * len(word)
    tt, LL = t[idx], L[idx]
    z = np.tanh(LL / 2)
    slope = np.polyfit(tt, LL, 1)[0]
    nrm = np.abs(np.linalg.norm(s[:, :3], axis=1) - 1).max()
    return dict(P=P, ell=ell, word=list(map(int, word)), delta=delta, L0=L0, T0=float(tt[0]),
                Tend=float(tt[-1]), slope=float(slope), zbar=float(z.mean()),
                rate=float(slope / (z.mean() * delta ** 2)), normdrift=float(nrm),
                L_first=float(LL[0]), L_last=float(LL[-1]))


def cases():
    out = []
    for d in [0.04, 0.02, 0.01, 0.005]:
        for w in ([1], [1, -1]):
            out.append((1.0, 1.0, w, d))
    for d in [0.02, 0.01, 0.005]:
        for w in ([1], [1, -1], [1, 1, -1]):
            out.append((2.5, 3.0, w, d))
        out.append((4.0, 6.0, [1], d))
    for P in [18.0, 25.0, 30.0]:
        for d in [2e-3, 1e-3, 5e-4]:
            for k in range(1, 7):
                out.append((P, 0.1, [1] * k + [-1] * k, d))
            out.append((P, 0.1, [1], d))
    return out


if __name__ == "__main__":
    res = []
    t0 = time.time()
    for (P, ell, w, d) in cases():
        r = measure(P, ell, w, d)
        res.append(r)
        print(f"P={P:5.1f} l={ell:4.2f} word={''.join('+' if x>0 else '-' for x in w):12s} "
              f"d={d:7.4f} rate={r['rate']: .6e} norm={r['normdrift']:.1e}  [{time.time()-t0:6.1f}s]",
              flush=True)
    os.makedirs(os.path.join(os.path.dirname(__file__), "..", "results"), exist_ok=True)
    with open(os.path.join(os.path.dirname(__file__), "..", "results", "batch1_direct.json"), "w") as f:
        json.dump(dict(created="2026-12-23", solver="G1 DOP853 rtol=atol=1e-13", runs=res), f, indent=1)
