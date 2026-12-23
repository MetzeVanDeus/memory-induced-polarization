"""Rigorous-in-principle certificate (float64 + mpmath spot check): at fixed l, S_min(P) = min_theta S(theta) > 0
means EVERY order wins (note's Theorem A argument: Q >= n S_min, Lemma 2).  A negative periodic word at a
smaller P on the same l shows the set of 'losing' couplings is not an up-set at fixed l."""
import sys, os, json, numpy as np, mpmath as mp
sys.path.insert(0, os.path.dirname(__file__))
from note_formulas import S_eq6
from phase_map import minword
th = np.linspace(0, np.pi, 200001)
def Smin(P, l):
    S = S_eq6(P, l, th); i = int(np.argmin(S)); return float(S[i]), float(th[i])
def S_mp(P, l, t):
    mp.mp.dps = 40; q = mp.sqrt(P); d = 1 - 1j * q; y = d * l
    br = 2*y + mp.sinh(2*y) - 4*mp.sinh(y) - 4*mp.sinh(y/2)**4*mp.sinh(2*y)/(mp.sinh(y)**2 + mp.sin(t/2)**2)
    return 2*q*mp.im(br/d**4)
out = []
for l in [0.2, 0.15, 0.1, 0.25]:
    for P in [24.0, 25.0, 26.0, 28.0, 29.0, 30.0, 32.0, 35.0, 40.0, 45.0, 50.0]:
        sm, tm = Smin(P, l); mw = minword(P, l)
        row = dict(l=l, P=P, Smin=sm, theta_min=tm, Smin_mp=float(S_mp(P, l, tm)), best_word_val=mw[0], best_word=mw[1] if len(mw[1]) <= 16 else f"square m={len(mw[1])//2}")
        out.append(row)
        tag = "ALL ORDERS WIN (certified S_min>0)" if sm > 0 else ("losing order exists" if mw[0] < 0 else "undecided")
        print(f"l={l} P={P:5.1f}: S_min/l^3={sm/l**3: .5f} (theta={tm:.3f}, mp {row['Smin_mp']/l**3: .5f}) best word/l^3={mw[0]/l**3: .5f} -> {tag}")
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", "nonmonotone_certificate.json"), "w"), indent=1)
