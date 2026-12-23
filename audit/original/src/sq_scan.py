import sys, os, numpy as np
from scipy.optimize import minimize_scalar, brentq
sys.path.insert(0, os.path.dirname(__file__))
from predict import short_block_F
def sqF(P, T): return short_block_F(P, [0.0, T/2], T, nmax=3000)
def best_sq(P):
    Ts = np.linspace(0.3, 6, 400); v = [sqF(P, T) for T in Ts]; i = int(np.argmin(v))
    r = minimize_scalar(lambda T: sqF(P, T), bracket=(Ts[max(i-1,0)], Ts[i], Ts[min(i+1,399)]))
    return r.fun, r.x
for P in [15, 18, 20, 21, 22, 24, 26, 28, 29, 30, 35, 50]:
    f, T = best_sq(P); print(P, f, T)
Psq = brentq(lambda P: best_sq(P)[0], 20, 50, xtol=1e-6); print("square-wave threshold", Psq, best_sq(Psq))
