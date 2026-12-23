"""One-command smoke test (~30 s): solver sanity tests + headline numbers from saved and recomputed data."""
import os, sys, json, subprocess, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "src"))
subprocess.run([sys.executable, os.path.join(here, "tests", "test_direct.py")], check=True)
from note_formulas import S_eq6, Psi_eq9
from predict import p1_rate, segments_from_word
from batch1_direct import measure
assert abs(S_eq6(1, 1, 0.0) - 0.19220708936794) < 1e-12 and abs(S_eq6(1, 1, np.pi) - 0.72824741468049) < 1e-12
assert abs(Psi_eq9(29, 3.86) + 0.5229) < 1e-3
r = measure(25.0, 0.2, [1, -1, -1, 1], 0.01, T0=20, Tm=60)
pred = p1_rate(25.0, segments_from_word([1, -1, -1, 1], 0.2))
assert r["rate"] < 0 and abs(r["rate"] / pred - 1) < 0.01, (r["rate"], pred)
assert S_eq6(40.0, 0.2, np.linspace(0, np.pi, 20001)).min() > 0
d = json.load(open(os.path.join(here, "results", "timing_spp50_0.08_0.04_0.02_0.01_0.005_0.0025.json")))
print("headline timing table (saved raw results):")
for row in d["runs"]:
    print(f"  delta={row['delta']:<7} t*d^2 identical={row['identical']['scaled_first']:.2f} alternating={row['alternating']['scaled_first']:.2f} ratio={row['time_ratio']:.4f}")
print(f"P=25,l=0.2 (+--+) direct rate {r['rate']:.4e} vs prediction {pred:.4e}; P=40,l=0.2 S_min>0  -> SMOKE OK")
