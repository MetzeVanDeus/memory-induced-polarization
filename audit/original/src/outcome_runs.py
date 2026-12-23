"""End-to-end outcomes in the original equations (G3 RK4, aligned steps).
Each case: same evidence pulses, two orders; L0 = 1 (odds e:1)."""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from longrun import trajectory_kernel
from direct import initial_state
from note_formulas import S_eq6
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
spp = int(os.environ.get("SPP", "10"))
cases = [
  # name, P, ell, delta, losing word, comparison word, total time
  ("P25_l0.2", 25.0, 0.2, 0.04, [1, -1, -1, 1], [1, 1, 1, 1], 2.4e7),
  ("P20_l0.39", 20.0, 0.39, 0.04, [1, -1], [1, 1], 1.0e6),
]
out = {}
fig, axs = plt.subplots(1, len(cases), figsize=(11, 4))
for ax, (name, P, ell, dl, wl, wc, Ttot) in zip(axs, cases):
    q = np.sqrt(P); n0, m0 = initial_state(1.0); y0 = np.concatenate([n0, m0])
    res = {}
    for lab, w in [("losing", wl), ("comparison", wc)]:
        per = 2 * ell * len(w); nper = int(Ttot / per); se = max(1, nper // 2000)
        t0 = time.time()
        ts, Ls, y = trajectory_kernel(y0, q, np.array(w, float), ell, dl, spp, nper, se)
        res[lab] = dict(word=w, t=ts[::10].tolist(), L=Ls[::10].tolist(), L_end=float(Ls[-1]), L_min=float(Ls.min()),
                        norm_end=float(abs(np.linalg.norm(y[:3]) - 1)), wall=time.time() - t0)
        print(f"{name} {lab:10s} word={w} L: {Ls[0]:.4f} -> {Ls[-1]:.4f} (min {Ls.min():.4f}) over t={ts[-1]:.3e}  [{time.time()-t0:.1f}s]", flush=True)
        ax.plot(ts, Ls, label=f"{lab} {''.join('+' if s > 0 else '-' for s in w)}")
    ax.set_title(f"P={P:g}, l={ell:g}, delta={dl:g}"); ax.set_xlabel("time (memory times)"); ax.set_ylabel("log-odds L"); ax.legend()
    out[name] = res
plt.tight_layout(); plt.savefig(os.path.join(os.path.dirname(__file__), "..", "figures", f"outcome_runs_spp{spp}.png"), dpi=120)
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", f"outcome_runs_spp{spp}.json"), "w"))
