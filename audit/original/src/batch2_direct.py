"""Batch 2: direct (G1) verification of finite-l counterexamples to the fixed-l reading of Theorem B."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from batch1_direct import measure
from predict import p1_rate, segments_from_word
cases = [
  ("P25_l0.2_(+--+)", 25.0, 0.2, [1, -1, -1, 1], [0.02, 0.01, 0.005]),
  ("P28_l0.2_(+--+)", 28.0, 0.2, [1, -1, -1, 1], [0.02, 0.01, 0.005]),
  ("P30_l0.2_(+--+)", 30.0, 0.2, [1, -1, -1, 1], [0.02, 0.01, 0.005]),
  ("P40_l0.2_(+-+)", 40.0, 0.2, [1, -1, 1], [0.02, 0.01, 0.005]),
  ("P20_l0.39_(+-)", 20.0, 0.39, [1, -1], [0.04, 0.02, 0.01]),
  ("P15_l0.46_(+-)", 15.0, 0.46, [1, -1], [0.04, 0.02, 0.01]),
  ("P30_l0.05_sq7", 30.0, 0.05, [1]*7 + [-1]*7, [1e-3, 5e-4, 2.5e-4]),
  ("P28_l0.05_sq7", 28.0, 0.05, [1]*7 + [-1]*7, [1e-3, 5e-4, 2.5e-4]),
]
res = []
for name, P, ell, w, ds in cases:
    pred = p1_rate(P, segments_from_word(w, ell))
    for d in ds:
        r = measure(P, ell, w, d, T0=20.0, Tm=120.0)
        r.update(name=name, pred=pred); res.append(r)
        print(f"{name:18s} d={d:.2e} direct rate={r['rate']: .5e}  prediction={pred: .5e}  rel.err={r['rate']/pred-1: .2e}", flush=True)
json.dump(res, open(os.path.join(os.path.dirname(__file__), "..", "results", "batch2_direct.json"), "w"), indent=1)
