"""Finite-word quadratic identity four (five) ways + (6)/(7) + (8) uniformity."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from predict import p1_finite_word, segments_from_word, p1_rate
from note_formulas import Q_eq5, S_eq6, S_eq7, Q_via_nu, S8_lead, Phi
rng = np.random.default_rng(7)
out = {}
print("== finite words: (a) my exact filter+tail, (b) eq5 pair sum, (c) eq6 over nu_s")
rows = []
for P, ell in [(1.0, 1.0), (2.5, 3.0), (30.0, 0.1), (0.3, 0.05), (10.0, 0.7)]:
    for s in ([1], [1, -1], [1, 1], list(rng.choice([-1, 1], 9)), list(rng.choice([-1, 1], 40))):
        a = p1_finite_word(P, segments_from_word(s, ell)); b = Q_eq5(P, ell, s); c = Q_via_nu(P, ell, s)
        rows.append(dict(P=P, ell=ell, n=len(s), a=a, b=b, c=c))
        print(f"P={P:5.2f} l={ell:4.2f} n={len(s):3d}  filter={a: .12e} eq5={b: .12e} eq6/nu={c: .12e}  maxrel={max(abs(a-b),abs(a-c))/abs(a):.1e}")
out["finite_words"] = rows
print("== periodic: eq6 at theta=0,pi vs my periodic steady-state rate*2l, and eq7 folded sum")
for P, ell in [(1.0, 1.0), (30.0, 0.1), (2.5, 3.0)]:
    for th, w in [(0.0, [1]), (np.pi, [1, -1])]:
        mine = p1_rate(P, segments_from_word(w, ell)) * 2 * ell
        print(f"P={P} l={ell} theta={th:.3f}: eq6={S_eq6(P, ell, th): .12e} eq7={S_eq7(P, ell, th)[0]: .12e} mine={mine: .12e}")
print("== smallest test values S(0), S(pi) at q=l=1:", S_eq6(1, 1, 0.0), S_eq6(1, 1, np.pi))
print("== (8) uniformity: sup_theta |S/l^3 - lead| for shrinking l")
th = np.linspace(-np.pi, np.pi, 20001)
unif = {}
for P in [3.5, 15.0, 22.0, 28.83, 30.0, 60.0]:
    errs = []
    for ell in [0.2, 0.1, 0.05, 0.025, 0.0125]:
        e = np.max(np.abs(S_eq6(P, ell, th) - S8_lead(P, ell, th))) / ell ** 3
        errs.append(e)
    unif[P] = errs
    print(f"P={P:6.2f} err/l^3 for l=0.2..0.0125: " + " ".join(f"{e:.3e}" for e in errs),
          " ratios:", " ".join(f"{errs[i]/errs[i+1]:.2f}" for i in range(len(errs)-1)))
out["unif8"] = unif
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", "identities.json"), "w"), indent=1)
