"""Adversarial search over periodic binary signals with 2m switches per period."""
import sys, os, json, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(__file__))
from predict import kfun
rng = np.random.default_rng(20261223)
NM = 1200
def F_from_params(P, x, m):
    # x = log-durations of 2m alternating-sign intervals
    durs = np.exp(x); T = durs.sum()
    n = np.arange(1, NM+1); w = 2*np.pi*n/T
    t = np.concatenate([[0.], np.cumsum(durs)])
    sgn = np.array([1., -1.]*m)
    # r_n = (1/T) sum_j s_j int e^{-iwt}
    E = np.exp(-1j*np.outer(w, t))
    rn = ((E[:, 1:] - E[:, :-1]) / (-1j*w[:, None]*T)) @ sgn
    r0 = (sgn*durs).sum()/T
    N = 1+P
    return 4/(3*N) + kfun(P, 0.0)*r0**2 + 2*np.sum(kfun(P, w)*np.abs(rn)**2)
def search(P, m, starts=60):
    best = (np.inf, None)
    for _ in range(starts):
        x0 = np.log(rng.uniform(0.05, 1.5, 2*m))
        r = minimize(lambda x: F_from_params(P, x, m), x0, method="Nelder-Mead",
                     options=dict(maxiter=4000*m, xatol=1e-9, fatol=1e-12))
        if r.fun < best[0]: best = (r.fun, np.exp(r.x))
    return best
if __name__ == "__main__":
    out = {}
    for P in [float(a) for a in sys.argv[1:]]:
        for m in [1, 2, 3, 4]:
            f, d = search(P, m)
            print(f"P={P} m={m} F={f:.6e} durs={np.round(d,4).tolist()}", flush=True)
            out[f"{P}_{m}"] = dict(F=f, durs=d.tolist())
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", f"multiswitch_{'_'.join(sys.argv[1:])}.json"), "w"), indent=1)
