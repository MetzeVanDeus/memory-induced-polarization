"""Fixed pulse length: symbol curves, word search, and trajectories.  About 5 min."""
from _common import save
import numpy as np
from mip import dynamics as dy, formulas as f

ELL = 0.2
PAIR = np.array([1.0, -1.0, -1.0, 1.0])
SAME = np.ones(4)
theta = np.linspace(0, np.pi, 4001)


def spectra(nmax):
    for n in range(1, nmax + 1):
        k = np.arange(2 ** (n - 1))
        W = np.concatenate([np.ones((len(k), 1)), 1 - 2 * ((k[:, None] >> np.arange(n - 1)) & 1)], axis=1)
        yield n, W, np.abs(np.fft.fft(W, axis=1)) ** 2 / n ** 2


SPECTRA = list(spectra(14))


def best_word(P):
    """Lowest per-block mean over ALL periodic words of period <= 14."""
    best, word = np.inf, None
    for n, W, F in SPECTRA:
        v = F @ f.symbol(P, ELL, 2 * np.pi * np.arange(n) / n)
        i = int(np.argmin(v))
        if v[i] < best - 1e-15:
            best, word = float(v[i]), W[i].astype(int).tolist()
    return best, word


# 1. curves in P at ell = 0.2
curve = []
for P in np.arange(1, 70.01, 0.25):
    v, w = best_word(P)
    curve.append(dict(P=float(P), S_min=float(f.symbol(P, ELL, theta).min()), best=v, word=w))

# 2. local drift, governing equations against theory
local = []
for P, ell, word in [(25, .2, PAIR), (28, .2, PAIR), (25, .2, SAME), (28, .2, SAME), (40, .2, PAIR), (40, .2, SAME),
                     (45, .2, PAIR), (50, .2, PAIR), (20, .39, np.array([1.0, -1.0])), (20, .39, np.ones(2))]:
    mean = f.periodic_mean(P, ell, word)
    rec = dict(P=P, ell=ell, word=word.astype(int).tolist(), mean_S=mean, runs=[])
    for delta in (0.04, 0.02, 0.01):
        rates = {}
        for steps in (25, 50):
            _, y = dy.trajectory(dy.start(1.0), np.sqrt(P), word, ell, delta, steps, 100, 100)
            L, _ = dy.trajectory(y, np.sqrt(P), word, ell, delta, steps, 400, 400)
            rates[steps] = (L[1] - L[0]) / (400 * 2 * ell * len(word))
        pred = f.drift(P, ell, mean, delta, (L[0] + L[1]) / 2)
        rec["runs"].append(dict(delta=delta, measured=rates[50], predicted=float(pred), ratio=float(rates[50] / pred),
                                step_change=abs(rates[25] / rates[50] - 1)))
    local.append(rec)
    print(P, ell, rec["word"], f"S {mean:+.3e}", [round(r["ratio"], 4) for r in rec["runs"]], [f"{r['step_change']:.0e}" for r in rec["runs"]], flush=True)

# 3. whole trajectories from L = 1 at delta = 0.04
runs = []
for P, word, total in [(25, PAIR, 2.4e7), (25, SAME, None), (40, PAIR, None), (40, SAME, None)]:
    mean = f.periodic_mean(P, ELL, word)
    total = total or 1.15 * f.passage_time(P, ELL, mean, 0.04, 1.0, np.log(99.0))
    per = 2 * ELL * len(word)
    every = max(1, int(total / per) // 400)
    n = int(total / per)
    traces = {}
    for steps in (20, 40):
        L, y = dy.trajectory(dy.start(1.0), np.sqrt(P), word, ELL, 0.04, steps, n, every)
        traces[steps] = L
    t = np.arange(len(L)) * every * per
    runs.append(dict(P=P, word=word.astype(int).tolist(), delta=0.04, t=t.tolist(), L=traces[40].tolist(),
                     end={str(k): float(v[-1]) for k, v in traces.items()}, norm_error=float(abs(np.linalg.norm(y[:3]) - 1))))
    print("trajectory", P, runs[-1]["word"], f"t={t[-1]:.3g}", runs[-1]["end"], runs[-1]["norm_error"], flush=True)

# 4. unprepared memory: the memory starts tilted away from the spin
tilt = []
for a in (-0.5, 0.0, 0.5):
    L, _ = dy.trajectory(dy.start(np.log(1.5), a), 1.0, np.array([1.0]), 1.0, 0.05, 100, 20, 20)
    tilt.append(dict(angle=a, L_start=float(L[0]), L_after_20_blocks=float(L[1])))
print(tilt)
save("fixed_length.json", dict(ell=ELL, curve=curve, local=local, runs=runs, tilt=tilt))
