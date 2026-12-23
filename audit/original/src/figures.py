import os, sys, json, glob, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(__file__))
from phase_map import minword
R = os.path.join(os.path.dirname(__file__), "..", "results"); F = os.path.join(os.path.dirname(__file__), "..", "figures")
d = json.load(open(os.path.join(R, "timing_spp50_0.08_0.04_0.02_0.01_0.005_0.0025.json")))
dl = np.array([r["delta"] for r in d["runs"]])
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for k, c in [("identical", "C0"), ("alternating", "C1")]:
    ax[0].plot(dl, [r[k]["ratio_to_pred"] for r in d["runs"]], "o-", color=c, label=k)
ax[0].axhline(1, color="k", lw=.8); ax[0].set_xscale("log"); ax[0].set_xlabel("delta"); ax[0].set_ylabel("first-passage time / leading-order prediction"); ax[0].legend()
ax[0].set_title("q=l=1, 60/40 -> 99/1 (original equations)")
ax[1].plot(dl, [r["time_ratio"] for r in d["runs"]], "o-"); ax[1].axhline(d["Spi"] / d["S0"], color="k", lw=.8, label="S(pi)/S(0)")
ax[1].set_xscale("log"); ax[1].set_xlabel("delta"); ax[1].set_ylabel("t_identical / t_alternating"); ax[1].legend()
plt.tight_layout(); plt.savefig(os.path.join(F, "timing_ladder.png"), dpi=120)
# phase map: sign of min-over-words drift in (P, l)
Ps = np.arange(4, 60.1, 1.0); Ls = np.array([0.04, 0.05, 0.06, 0.08, 0.1, 0.125, 0.15, 0.175, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5])
G = np.zeros((len(Ls), len(Ps)))
for i, l in enumerate(Ls):
    for j, P in enumerate(Ps):
        G[i, j] = minword(P, l, msq=int(2 / l) + 2)[0] < 0
np.save(os.path.join(R, "phase_grid.npy"), G)
plt.figure(figsize=(7, 4.5)); plt.pcolormesh(Ps, Ls, G, cmap="Greys", shading="nearest")
plt.axvline(28.834, color="r", ls="--", label="square-wave limit 28.83"); plt.axvline(21, color="b", ls=":", label="proved lower bound 21")
plt.xlabel("P = q^2"); plt.ylabel("block half-length l (memory times)"); plt.title("black: some periodic order defeats the lead (finite l)")
plt.legend(loc="upper right"); plt.tight_layout(); plt.savefig(os.path.join(F, "phase_map.png"), dpi=120)
print("ok")
