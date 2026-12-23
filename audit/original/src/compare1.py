import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from predict import p1_rate, p1f_rate, p2_rate, segments_from_word
R = json.load(open(os.path.join(os.path.dirname(__file__), "..", "results", "batch1_direct.json")))["runs"]
rows = []
for r in R:
    segs = segments_from_word(r["word"], r["ell"])
    p1 = p1_rate(r["P"], segs); p1f = p1f_rate(r["P"], segs)
    p2 = p2_rate(r["P"], r["ell"], r["word"]) if r["ell"] <= 0.1 else float("nan")
    rows.append(dict(r, p1=p1, p1f=p1f, p2=p2, ratio=r["rate"]/p1))
    print(f"P={r['P']:4.1f} l={r['ell']:.2f} w={''.join('+' if x>0 else '-' for x in r['word']):12s} d={r['delta']:.4f} "
          f"direct={r['rate']: .5e} P1={p1: .5e} P1F={p1f: .5e} P2={p2: .4e} direct/P1-1={r['rate']/p1-1: .2e}")
json.dump(rows, open(os.path.join(os.path.dirname(__file__), "..", "results", "compare1.json"), "w"), indent=1)
