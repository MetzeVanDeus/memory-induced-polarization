import sys, os, json, numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.dirname(__file__))
from direct import initial_state, run_g1, block_schedule, logodds, h_variable, _rhs
from predict import p1_finite_word, segments_from_word
out = {}
def blocks(y, q, word, ell, dl):
    t, s = run_g1(y[:3], y[3:], q, block_schedule(word, ell, dl), rtol=1e-12, atol=1e-12)
    return s[-1]
def Mvar(y, q):
    d = 1 - 1j * q; return logodds(y[:3]) + 2 * q * (h_variable(y[:3], y[3:]) / d).real
# 1. greedy adaptive opponent (one-block lookahead, minimises M at block end), P=1, l=1
P, ell, dl = 1.0, 1.0, 0.05; q = np.sqrt(P)
n0, m0 = initial_state(np.log(1.5)); y = np.concatenate([n0, m0]); L = [logodds(n0)]; choices = []
for k in range(1500):
    cand = [blocks(y, q, [s], ell, dl) for s in (1, -1)]
    i = int(np.argmin([Mvar(c, q) for c in cand])); y = cand[i]; L.append(logodds(y[:3])); choices.append([1, -1][i])
L = np.array(L); T = 2 * ell * np.arange(len(L)); z = np.tanh(L / 2)
rate = np.polyfit(T[500:], L[500:], 1)[0] / (dl ** 2 * z[500:].mean())
from note_formulas import S_eq6
th = np.linspace(-np.pi, np.pi, 4001); Smin = S_eq6(P, ell, th).min()
print(f"greedy adversary P=1 l=1 d=0.05: L {L[0]:.3f}->{L[-1]:.3f}; late rate/(z d^2)={rate:.4f} vs S_min/(2l)={Smin/2/ell:.4f}; frac(+)={np.mean(np.array(choices)>0):.2f}")
out["greedy"] = dict(L_start=L[0], L_end=L[-1], rate=rate, Smin_over_2l=Smin / 2 / ell)
# 2. tiny lead vs adversary (outside theorem): L0 = 0.02, d = 0.05, choose orientation to minimise L at block end
for L0 in [0.02, 0.05, 0.2]:
    n0, m0 = initial_state(L0); y = np.concatenate([n0, m0]); Ls = [L0]
    for k in range(300):
        cand = [blocks(y, q, [s], ell, dl) for s in (1, -1)]
        i = int(np.argmin([logodds(c[:3]) for c in cand])); y = cand[i]; Ls.append(logodds(y[:3]))
    print(f"tiny lead L0={L0}: min L over 300 adversarial blocks = {min(Ls):.4f}, final {Ls[-1]:.4f}  (theorem needs d <= L0/8 = {L0/8:.4f}; here d=0.05)")
    out[f"tinylead_{L0}"] = dict(minL=min(Ls), final=Ls[-1])
# 3. non-prepared memory: m(0) = n(0) tilted by angle a toward the other pole (|m| kept 1)
for a in [0.0, 0.1, 0.5, 1.0]:
    n0, _ = initial_state(np.log(1.5)); th0 = np.arccos(n0[2]); m0 = np.array([np.sin(th0 + a), 0, np.cos(th0 + a)])
    y = np.concatenate([n0, m0]); y = blocks(y, q, [1] * 20, ell, dl)
    print(f"non-prepared memory tilt {a}: L after 20 identical blocks = {logodds(y[:3]):.4f} (start {np.log(1.5):.4f})")
    out[f"nonprepared_{a}"] = float(logodds(y[:3]))
# 4. initial azimuth invariance
vals = [logodds(blocks(np.concatenate(initial_state(0.4, ph)), q, [1, -1, -1], ell, 0.1)[:3]) for ph in (0, 1, 2.5)]
print("azimuth invariance spread:", np.ptp(vals)); out["azimuth_spread"] = float(np.ptp(vals))
# 5. Lemma 1 bound check: random windows started in the box mid-run, P=30 l=0.05 and P=1 l=1
rng = np.random.default_rng(11); rows = []
for P, ell, dl, n in [(30.0, 0.05, 2e-3, 60), (1.0, 1.0, 0.02, 30), (25.0, 0.2, 0.01, 40)]:
    q = np.sqrt(P); beta = 1 + 2 * q
    y = np.concatenate(initial_state(1.0)); y = blocks(y, q, list(rng.choice([-1, 1], 15)), ell, dl)
    worst = 0
    for k in range(8):
        w = list(rng.choice([-1, 1], n)); zs = y[2]
        M0 = Mvar(y, q); y2 = blocks(y, q, w, ell, dl); M1 = Mvar(y2, q)
        Q = p1_finite_word(P, segments_from_word(w, ell)); err = abs((M1 - M0) - dl ** 2 * zs * Q)
        worst = max(worst, err / (9 * beta * dl ** 2)); y = y2
    u = dl * 2 * n * ell; print(f"Lemma1 P={P} l={ell} d={dl} n={n}: u(22b+l)={u*(22*beta+ell):.3f} (<=3 required); max |dM - d^2 z Q|/(9 beta d^2) = {worst:.4f}")
    rows.append(dict(P=P, ell=ell, delta=dl, n=n, cond=u * (22 * beta + ell), worst_frac=worst))
out["lemma1"] = rows
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "results", "sensitivity.json"), "w"), indent=1, default=float)
