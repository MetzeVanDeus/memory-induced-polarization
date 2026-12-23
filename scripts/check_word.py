"""Test one repeated word of block orientations: the tool to use before reporting a counterexample.

Example:  python scripts/check_word.py --P 25 --ell 0.2 --word=+--+
"""
import argparse
from _common import ROOT  # noqa: F401  (sets the import path)
import numpy as np
from mip import certify as c, dynamics as dy, formulas as f

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--P", required=True, help="squared coupling q^2")
ap.add_argument("--ell", required=True, help="duration of one pulse, in memory times")
ap.add_argument("--word", required=True, help="orientations, for example +--+")
ap.add_argument("--L", type=float, default=1.0, help="initial log-odds")
ap.add_argument("--deltas", type=float, nargs="+", default=[0.04, 0.02, 0.01])
a = ap.parse_args()
if not a.word or set(a.word) - {"+", "-"}:
    ap.error("--word may contain only + and -")
P, ell, q = float(a.P), float(a.ell), float(a.P) ** 0.5
if not (P > 0 and ell > 0):
    ap.error("--P and --ell must be positive")
w = np.array([1.0 if ch == "+" else -1.0 for ch in a.word])
n = len(w)

J, R = f.cross_bound(P, ell), 40
mean = f.periodic_mean(P, ell, w)
direct = (f.Q_filter(P, ell, np.tile(w, 2 * R)) - f.Q_filter(P, ell, np.tile(w, R))) / (R * n)
print(f"mean of S per block      {mean:+.8e}   (symbol)")
print(f"                         {direct:+.8e}   (from the definition of Q)")
print("all orders at this P,ell", "protect the lead: S > 0 for every angle (ball arithmetic)"
      if c.positive_everywhere(c.rat(a.P), c.rat(a.ell)) else "not certified by the symbol test")
print("weak-pulse prediction    this word", "defeats" if mean < 0 else "protects", "the lead")
print("delta      measured dL/dtau   predicted        ratio    step change")
steps = max(50, int(np.ceil(100 * ell * max(1.0, q))))
settle = max(1, int(np.ceil(20 / (2 * ell * n))))      # 20 memory times of transient
for delta in a.deltas:
    rate = {}
    for k in (steps // 2, steps):
        _, y = dy.trajectory(dy.start(a.L), q, w, ell, delta, k, settle, settle)
        L, _ = dy.trajectory(y, q, w, ell, delta, k, 4 * settle, 4 * settle)
        rate[k] = (L[1] - L[0]) / (4 * settle * 2 * ell * n)
    pred = f.drift(P, ell, mean, delta, L.mean())
    print(f"{delta:<9g} {rate[steps]:+.6e}     {pred:+.6e}   {rate[steps] / pred:.4f}   {abs(rate[steps // 2] / rate[steps] - 1):.1e}")
