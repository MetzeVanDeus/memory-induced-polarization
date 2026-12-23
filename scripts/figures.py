"""Draw every figure (PDF for the paper, SVG for the web) and every numeric table from results/*.json."""
from _common import load, ROOT
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator

BLUE, RED, GREEN, INK, GREY = "#0072B2", "#D55E00", "#009E73", "#191919", "#666666"
plt.rcParams.update({"font.family": "serif", "font.serif": ["STIXGeneral"], "mathtext.fontset": "stix", "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": GREY, "ytick.color": GREY, "lines.linewidth": 1.6,
                     "legend.frameon": False, "svg.hashsalt": "mip", "svg.fonttype": "path"})


def finish(fig, name):
    fig.savefig(os.path.join(ROOT, "figures", name + ".pdf"), bbox_inches="tight", metadata={"CreationDate": None})
    fig.savefig(os.path.join(ROOT, "figures", name + ".svg"), bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print("figure", name)


# --- 1. the two pulse trains --------------------------------------------------
fig, axes = plt.subplots(2, 1, figsize=(6.2, 2.7), sharex=True)
for ax, word, colour, title in [(axes[0], [1, 1, 1, 1], BLUE, "identical orientations  (+, +, +, +)"),
                                (axes[1], [1, -1, -1, 1], RED, "orientations  (+, −, −, +)")]:
    t, b = [0], [0]
    for j, s in enumerate(word):
        for k, v in enumerate((s, -s)):
            t += [2 * j + k, 2 * j + k + 1]; b += [v, v]
        ax.text(2 * j + 1, 1.28, "+" if s > 0 else "−", ha="center", color=INK)
    t.append(8); b.append(0)
    ax.axhline(0, color=GREY, lw=.6)
    ax.fill_between(t, b, color=colour, alpha=.15, lw=0)
    ax.plot(t, b, color=colour)
    for x in range(0, 9, 2):
        ax.axvline(x, color=GREY, lw=.6, ls=":")
    ax.set(ylim=(-1.2, 1.7), yticks=[-1, 0, 1], yticklabels=["−δ", "0", "+δ"], xlim=(-.05, 8.05), ylabel="field $b$")
    ax.set_title(title, fontsize=9, loc="left", pad=8)
axes[1].set(xticks=range(9), xticklabels=["0", "ℓ", "2ℓ", "3ℓ", "4ℓ", "5ℓ", "6ℓ", "7ℓ", "8ℓ"], xlabel="time (one block lasts 2ℓ)")
fig.tight_layout()
finish(fig, "fig1_pulses")

# --- 2. timing -----------------------------------------------------------------
T = load("timing.json")
dl = np.array([r["delta"] for r in T["rows"]])
fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.7))
ax = axes[0]
for name, colour, mark, ls in [("identical", BLUE, "o", "-"), ("alternating", RED, "s", "--")]:
    ax.plot(dl, [r[name]["scaled"] for r in T["rows"]], mark, color=colour, ms=5)
    lim = T["rows"][0][name]["theory"] * dl[0] ** 2
    ax.axhline(lim, color=colour, ls=ls, lw=1.2)
    ax.text(.0023, lim + 2, f"{name}: limit {lim:.2f}", color=INK, fontsize=8)
ax.set(xscale="log", ylim=(0, 80), xlabel="amplitude δ", ylabel="time from 60/40 to 99/1, × δ²")
ax = axes[1]
ax.plot(dl, [r["ratio"] for r in T["rows"]], "o", color=INK, ms=5)
ax.axhline(T["limit_ratio"], color=INK, ls="--", lw=1.2)
ax.text(.0023, T["limit_ratio"] + .004, f"limit {T['limit_ratio']:.4f}", fontsize=8)
ax.set(xscale="log", ylim=(3.69, 3.81), xlabel="amplitude δ", ylabel="identical time / alternating time")
for ax in axes:
    ax.xaxis.set_major_locator(FixedLocator(dl)); ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels([f"{d:g}" for d in dl], rotation=45); ax.grid(axis="y", lw=.4, color="#dddddd")
fig.tight_layout()
finish(fig, "fig2_timing")

# --- 3. loss and recovery at fixed pulse length ---------------------------------
F = load("fixed_length.json")
C = load("certificates.json")["certificates"]
assert all(C[k]["proved"] for k in ("window_low", "window_fail", "window_recovered", "fail_again"))
P = np.array([r["P"] for r in F["curve"]])
scale = 1e3
smin = scale * np.array([r["S_min"] for r in F["curve"]])
best = scale * np.array([r["best"] for r in F["curve"]])
fig, ax = plt.subplots(figsize=(6.4, 3.3))
lo, hi = -.75, 1.5
for a, b, colour, hatch in [(0, 23.5, BLUE, None), (39.1, 64.7, BLUE, None), (24.5, 29.1, RED, "////")]:
    ax.axvspan(a, b, facecolor=colour, alpha=.13, lw=0)
    if hatch:
        ax.axvspan(a, b, facecolor="none", edgecolor=colour, hatch=hatch, alpha=.45, lw=0)
ax.axhline(0, color=INK, lw=.8)
ax.plot(P, best, color=RED, ls="--", label="lowest mean over all periodic words of period ≤ 14 (search)")
ax.plot(P, smin, color=BLUE, label=r"$\min_\theta S(\theta)$ (positive: every order protects the lead)")
ax.set(xlim=(0, 70), ylim=(lo, hi), xlabel="squared coupling $P=q^2$", ylabel="mean drift symbol per block, × 10³")
for x, s in [(11.7, "every order protects\n(proved)"), (26.8, "(+, −, −, +)\ndefeats (proved)"), (52, "every order protects\n(proved)")]:
    ax.text(x, hi + .06, s, ha="center", va="bottom", fontsize=8)
ax.text(34.2, 1.3, "not proved\n(search only)", ha="center", va="center", fontsize=8, color=GREY)
ax.text(64.2, -.62, "(+, −) defeats\n(proved at 65)", ha="right", va="center", fontsize=8)
ax.plot([65], [scale * float(C["fail_again"]["detail"].split()[0].strip("["))], "s", color=RED, ms=5, clip_on=False)
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.18), fontsize=8, handlelength=3)
finish(fig, "fig3_recovery")

# --- 4. trajectories ---------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.6), sharey=True)
top = np.log(99)
for ax, Pv in zip(axes, (25, 40)):
    for r in F["runs"]:
        if r["P"] != Pv:
            continue
        same = min(r["word"]) > 0
        t, L = np.array(r["t"]), np.array(r["L"])
        keep = L <= 5.2
        ax.plot(t[keep], L[keep], color=BLUE if same else RED, ls="-" if same else "--",
                label="(+, +, +, +)" if same else "(+, −, −, +)")
    ax.axhline(0, color=INK, lw=.6)
    ax.axhline(top, color=GREY, lw=.8, ls=":")
    ax.set(xscale="log", xlabel="time (memory times)", ylim=(-.1, 5.3), xlim=(2e3, 3e7))
    ax.set_title(f"$P={Pv}$, ℓ = 0.2, δ = 0.04", fontsize=9, loc="left")
axes[0].set_ylabel("log-odds $L$"); axes[0].text(2.4e3, top + .12, "99/1", fontsize=8, color=GREY)
axes[0].legend(fontsize=8, loc="center left", handlelength=3)
fig.tight_layout()
finish(fig, "fig4_trajectories")

# --- tables ---------------------------------------------------------------------------
gen = os.path.join(ROOT, "paper", "generated")
os.makedirs(gen, exist_ok=True)


def write(name, lines):
    with open(os.path.join(gen, name), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by scripts/figures.py\n" + "\n".join(lines) + "\n\\bottomrule\n")


def sci(x, digits=2):
    m, e = f"{x:.{digits}e}".split("e")
    return rf"{m}\cdot10^{{{int(e)}}}"


write("timing_table.tex", [
    rf"${r['delta']:g}$ & ${r['identical']['scaled']:.2f}$ & ${100*r['identical']['relative_error']:+.2f}\%$ & "
    rf"${r['alternating']['scaled']:.2f}$ & ${100*r['alternating']['relative_error']:+.2f}\%$ & ${r['ratio']:.4f}$ & "
    rf"${sci(max(r['identical']['step_change'], r['alternating']['step_change']), 0)}$ \\" for r in T["rows"]] + [
    rf"limit & ${T['rows'][0]['identical']['theory']*.0064:.2f}$ & & ${T['rows'][0]['alternating']['theory']*.0064:.2f}$ & & ${T['limit_ratio']:.4f}$ & \\"])
write("drift_table.tex", [
    rf"${r['P']}$ & ${r['ell']:g}$ & $({','.join('+' if s > 0 else '-' for s in r['word'])})$ & ${sci(r['mean_S'])}$ & "
    + " & ".join(f"${x['ratio']:.4f}$" for x in r["runs"]) + r" \\" for r in F["local"]])
print("tables written")
