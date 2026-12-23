"""Timing test at q = ell = 1: 60/40 to 99/1, from the governing equations.  About 1 min."""
from _common import save
import numpy as np
from mip import dynamics as dy, formulas as f

L0, L1 = np.log(1.5), np.log(99.0)
WORDS = dict(identical=[1.0], alternating=[1.0, -1.0])
S = dict(identical=float(f.symbol(1, 1, 0)), alternating=float(f.symbol(1, 1, np.pi)))
rows = []
for delta in (0.08, 0.04, 0.02, 0.01, 0.005, 0.0025):
    row = dict(delta=delta)
    for name, word in WORDS.items():
        pred = float(f.passage_time(1, 1, S[name], delta, L0, L1))
        t = {}
        for steps in (25, 50, 100):
            t[steps], _, err = dy.first_passage(dy.start(L0), 1.0, np.array(word), 1.0, delta, steps, L1, 3 * pred)
        row[name] = dict(time={str(k): v for k, v in t.items()}, scaled=t[100] * delta ** 2, theory=pred,
                         relative_error=t[100] / pred - 1, step_change=abs(t[50] / t[100] - 1), norm_error=err)
    row["ratio"] = row["identical"]["time"]["100"] / row["alternating"]["time"]["100"]
    rows.append(row)
    print(delta, *(f"{n}: {row[n]['scaled']:.4f} err {row[n]['relative_error']:+.5f} step {row[n]['step_change']:.1e}" for n in WORDS),
          f"ratio {row['ratio']:.4f}", flush=True)

# independent integrator on a short stretch
word = np.array([1.0, -1.0, -1.0, 1.0, 1.0])
a = dy.adaptive(dy.start(L0), 1.0, word, 1.0, 0.08, 20)
b, _ = dy.trajectory(dy.start(L0), 1.0, word, 1.0, 0.08, 100, 20, 1)
gap = float(np.abs(a - b).max())
print("DOP853 against RK4, largest difference in L over 200 time units:", gap)
save("timing.json", dict(S=S, limit_ratio=S["alternating"] / S["identical"], rows=rows, solver_gap=gap))
