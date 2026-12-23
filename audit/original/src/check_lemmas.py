import sys, os, json, numpy as np, mpmath as mp
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(__file__))
from note_formulas import Phi, Psi_eq9, B
out = {}
# ---- Lemma 3: max_w Phi_N(w)(3 - w/e) < 4 for N <= 30
w = np.concatenate([np.linspace(0, 5, 2_000_001), np.logspace(np.log10(5), 8, 20000)])
def L3(N):
    e = (1 - w) ** 2 + 4 * w / N
    v = Phi(N, w) * (3 - w / e); i = np.argmax(v); return v[i], w[i]
res = {}
for N in [1.01, 2, 4, 8, 16, 22, 25, 28, 29, 30, 30.5, 31, 32, 34, 36, 40, 50]:
    m, wm = L3(N); res[N] = (m, wm); print(f"Lemma3 N={N:6.2f}: max Phi(3-w/e) = {m:.6f} at w={wm:.4f}  margin={4-m:.5f}")
Nfail = brentq(lambda N: L3(N)[0] - 4, 30, 60); print("Lemma 3 first fails at N =", Nfail)
out["lemma3"] = dict(res={str(k): v for k, v in res.items()}, Nfail=Nfail)
# polynomial claims inside the proof
x = np.linspace(0, 1, 100001); print("cubic 4x^3-3x^2-x+1 min on [0,1]:", (4*x**3-3*x**2-x+1).min())
y = np.linspace(0, 50, 2000001)
poly = 4*y**4 + 61/15*y**3 + 121/225*y**2 - 103/225*y + 16/225
print("quartic min (y>=0):", poly.min(), " reduced quadratic disc:", 0.1833**2 - 4*0.5377*0.0436)
# check the reduction: 4e^2+3ye-y-y^2 at a=2/15 equals the quartic
a = 2/15; e = y**2 + a*(1+y); print("quartic identity err:", np.abs(4*e**2+3*y*e-y-y**2 - poly).max())
print("tangent claim y^3 >= 0.0675y - 0.00675 :", (y**3 - (0.0675*y - 0.00675)).min(), " (tangent at .15: slope", 3*.15**2, "icpt", .15**3-3*.15**2*.15, ")")
rest = 61/15*(0.0675*y-0.00675) + 121/225*y**2 - 103/225*y + 16/225
print("rest coefficients check: y^2", 121/225, " y", 61/15*0.0675-103/225, " c", -61/15*0.00675+16/225, " min", rest.min())
# ---- Prop 6 table
N = 22; u0 = np.sqrt(1 - 2/np.sqrt(22)); T = np.pi/(3*u0); print("u0, T:", u0, T)
u = np.linspace(0, 1, 1_000_001); tot = Phi(N, u**2) + 0.33*B(T*u)
print("Prop6: max over u in [0,1] of Phi22 + 0.33 B(Tu) =", tot.max(), "at u =", u[np.argmax(tot)], " margin vs 4/3:", 4/3 - tot.max())
for lo, hi in [(0, .5), (.5, .68), (.68, .83), (.83, 1)]:
    sel = (u >= lo) & (u <= hi)
    print(f"  [{lo},{hi}] maxPhi={Phi(N,u[sel]**2).max():.4f} max0.33B={(0.33*B(T*u[sel])).max():.4f} maxSum={tot[sel].max():.4f}")
out["prop6"] = dict(max=float(tot.max()), margin=float(4/3 - tot.max()))
# best multiplier for the Lemma-5 certificate at each N: min over lambda,T of max_u [Phi + lambda B(T u)], u>=1 part: lambda*4 <= 4/3
def cert(N, lam, T):
    u = np.linspace(0, 1, 20001); return max((Phi(N, u**2) + lam*B(T*u)).max(), 4*lam)
from scipy.optimize import minimize
def best_cert(N):
    best = 9
    for lam0 in [0.2, 0.3, 0.33]:
        for T0 in [1.0, 1.3, 1.6, 2.0]:
            r = minimize(lambda p: cert(N, p[0], p[1]), [lam0, T0], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-9))
            best = min(best, r.fun)
    return best
for NN in [22, 23, 24, 25, 26]:
    print(f"best single-m Lemma-5 certificate at N={NN}: {best_cert(NN):.5f} (need < 1.33333)")
# ---- Prop 7
for P, al in [(29, 3.86), (30, 3.848)]:
    print(f"Psi(P={P}, alpha={al}) = {Psi_eq9(P, al):.4f}  T = {al/np.sqrt(P):.4f}")
al = 3.86; print("coefficient alpha(1+cos)+6 sin =", al*(1+np.cos(al)) + 6*np.sin(al))
Ps = np.linspace(29, 2000, 200000); ps = Psi_eq9(Ps, 3.86); print("Psi(alpha=3.86) max over P in [29,2000]:", ps.max(), " monotone dec:", np.all(np.diff(ps) < 0))
# square-wave threshold from (9): smallest P with min_alpha Psi < 0
def minPsi(P):
    al = np.linspace(2.5, 5, 200001); return Psi_eq9(P, al).min()
Pq = brentq(minPsi, 25, 29.5, xtol=1e-10); print("square-wave threshold via (9):", Pq)
out["prop7"] = dict(Psi29=float(Psi_eq9(29, 3.86)), Psq=Pq)
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", "lemmas.json"), "w"), indent=1, default=float)
