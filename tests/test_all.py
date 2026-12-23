"""Run with  python tests/test_all.py  (or pytest).  About 20 s."""
import os, sys
import numpy as np
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from mip import certify as c, dynamics as dy, formulas as f


def test_moving_frame_equations_exact():
    """The three moving-frame equations follow from the governing equations, symbolically."""
    ct, st, q, b, tz, tp, w = sp.symbols("c s q b zeta_t zeta_p w", real=True)   # c = cos, s = sin
    def zero(expr):
        top = sp.expand(sp.fraction(sp.together(sp.expand(expr)))[0])
        parts = (top.subs(sp.I, 0), sp.expand(top - top.subs(sp.I, 0)) / sp.I)
        return all(sp.rem(sp.expand(p), ct ** 2 + st ** 2 - 1, ct) == 0 for p in parts)
    n = sp.Matrix([st, 0, ct]); et = sp.Matrix([ct, 0, -st]); ep = sp.Matrix([0, 1, 0]); z = sp.Matrix([0, 0, 1])
    zeta = w * n + tz * et + tp * ep
    dn = -(q * (n - zeta) + b * z).cross(n)
    th, ph = dn.dot(et), dn.dot(ep) / st                     # polar angular velocities
    dzeta = dn - zeta
    # frame rotation: e_t' = -th n + ph cos e_p,  e_p' = -ph (sin n + cos e_t)
    dtz = dzeta.dot(et) + zeta.dot(-th * n + ph * ct * ep)
    dtp = dzeta.dot(ep) + zeta.dot(-ph * (st * n + ct * et))
    dw = dzeta.dot(n) + zeta.dot(dn)
    h = (tz - sp.I * tp) / (sp.I * st)
    dh = (dtz - sp.I * dtp) / (sp.I * st) - h * ct / st * th
    F = b + sp.I * q * h
    d = 1 - sp.I * q
    reh = -tp / st
    assert zero(2 * dn[2] / st ** 2 - 2 * q * reh)
    assert zero(dh - (-d * h + b - w * F - sp.I * ct * h * F))
    assert zero(dw - (-w + st ** 2 * b * reh))
    assert not zero(dh - (-d * h + b - w * F))       # the check can fail


def test_word_formulas_agree():
    rng = np.random.default_rng(1)
    for P, ell in [(1, 1), (2.5, 3), (30, .1), (.3, .05), (10, .7)]:
        for n in (1, 2, 9, 40):
            s = rng.choice([-1.0, 1.0], n)
            a, b = f.Q_word(P, ell, s), f.Q_filter(P, ell, s)
            th = 2 * np.pi * np.arange(4096) / 4096
            power = np.abs(np.exp(1j * np.outer(th, np.arange(n))) @ s) ** 2
            e = float(np.mean(power * f.symbol(P, ell, th)))
            assert abs(a - b) < 1e-10 * n and abs(a - e) < 1e-10 * n


def test_folded_symbol():
    for P, ell, th in [(1, 1, .3), (30, .1, 1.7), (2.5, 3, np.pi)]:
        assert abs(f.symbol(P, ell, th) - f.symbol_folded(P, ell, th)) < 1e-6


def test_boundary_interaction_bound():
    """|Q(w repeated R times) - R n Sbar(w)| <= J, Lemma 6, used in Lemma 7(ii)."""
    rng = np.random.default_rng(2)
    for P, ell in [(25, .2), (1, 1), (30, .05)]:
        for n in (1, 4, 7):
            w = rng.choice([-1.0, 1.0], n)
            for R in (1, 3, 20):
                gap = f.Q_word(P, ell, np.tile(w, R)) - R * n * f.periodic_mean(P, ell, w)
                assert abs(gap) <= f.cross_bound(P, ell) + 1e-12


def test_short_block_limit_error_is_quadratic():
    th = np.linspace(0, np.pi, 4001)
    for P in (3.5, 22, 30, 60):
        N, err = 1 + P, []
        for ell in (.05, .025, .0125):
            lead = P / N * (4 / 3 - f.Phi(N, np.sin(th / 2) ** 2 / (N * ell ** 2)))
            err.append(np.abs(f.symbol(P, ell, th) / ell ** 3 - lead).max())
        assert 3.5 < err[0] / err[1] < 4.5 and 3.5 < err[1] / err[2] < 4.5


def test_sign_constraint():
    rng = np.random.default_rng(3)
    for _ in range(200):
        s = np.zeros(120); n = rng.integers(1, 40); s[40:40 + n] = rng.choice([-1, 1], n)
        m = int(rng.integers(1, 40))
        ac = lambda k: float(s[:len(s) - k] @ s[k:])
        assert ac(0) - 2 * ac(m) + ac(2 * m) >= 0


def test_pointwise_inequality_polynomials():
    x, y, e = sp.symbols("x y e", real=True)
    a = sp.Rational(2, 15)
    ex = y ** 2 + a * (1 + y)
    quartic = sp.expand(4 * ex ** 2 + 3 * y * ex - y - y ** 2)
    assert quartic == sp.expand(4 * y ** 4 + sp.Rational(61, 15) * y ** 3 + sp.Rational(121, 225) * y ** 2
                                - sp.Rational(103, 225) * y + sp.Rational(16, 225))
    assert sp.factor(sp.discriminant(4 * e ** 2 - 3 * x * e + x * (1 - x), e)) == x * (25 * x - 16)
    assert not [r for r in sp.Poly(quartic, y).nroots() if abs(sp.im(r)) < 1e-12 and sp.re(r) > 0]


def test_solvers_agree():
    w = np.array([1.0, 1, -1, 1, -1])
    a = dy.adaptive(dy.start(1.0), 2.0, w, .5, .05, 4)
    b, _ = dy.trajectory(dy.start(1.0), 2.0, w, .5, .05, 200, 4, 1)
    assert np.abs(a - b).max() < 1e-9


def test_certificate_matches_float():
    for P, ell, s in [(25, "0.2", "0.5"), (40, "0.2", "0.02"), (20, "0.39", "1")]:
        e = c.symbol(c.rat(P), c.rat(ell), c.rat(s))
        assert abs(float(e.mid()) - f.symbol(P, float(ell), 2 * np.arcsin(np.sqrt(float(s))))) < 1e-12


def test_square_wave_criterion():
    """Psi has the sign of the short-block mean of a square wave, computed from its harmonics."""
    k = np.arange(1, 4001, 2)
    for P, al in [(29, 3.86), (28, 3.86), (30, 3.848), (10, 3.0)]:
        w = (np.pi * k * np.sqrt(P) / al) ** 2 / (1 + P)
        mean = np.sum(8 / (np.pi * k) ** 2 * f.Phi(1 + P, w))
        assert np.sign(4 / 3 - mean) == np.sign(f.Psi(P, al))


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print("ok  ", name[5:])
