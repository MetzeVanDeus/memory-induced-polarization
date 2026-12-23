"""Prediction code (separate from the ground-truth solvers).

Second-order drift density (from the note's eq. 3, z h F term):
    dM/dt = z * D(t) + O(delta^3),  D = 2q Im( h F / d ),  F = b + i q h,
    h' = -d h + b   (linear part re-derived independently, see CLAIMS.md).

P1  : exact time-domain per-period average of D for periodic piecewise-constant b
      (steady-state h, closed-form exponential integrals).
P1F : the same through my Fourier symbol
      sigma(w) = 2P (3 - P + w^2) / ( N ((w^2 + 1 - P)^2 + 4P) )   (per unit time,
      rate = sum_k |b_k|^2 sigma(w_k), b(t) = sum_k b_k e^{i w_k t}).
P2  : short-block functional (my derivation)
      rate / delta^2 ~ 2 P l^2 [ 1/(3N) + (1/4) <k, S_r> ],
      k(w) = (w^2 - N)/((w^2 + 1 - P)^2 + 4P),  S_r = |r_n|^2 of the +-1 signal r.
"""
import numpy as np


def consts(P):
    q = np.sqrt(P)
    N = 1 + P
    d = 1 - 1j * q
    return q, N, d


# ------------------------------------------------------------------ P1
def segments_from_word(word, ell, delta=1.0):
    seg = []
    for s in word:
        seg += [(ell, s * delta), (ell, -s * delta)]
    return seg


def p1_rate(P, segs):
    """Average of D over one period of the periodic signal, steady state."""
    q, N, d = consts(P)
    T = sum(t for t, _ in segs)
    # steady state h0: propagate h -> e^{-d t} h + (1-e^{-d t}) b/d
    a, c = 1.0 + 0j, 0.0 + 0j        # h_end = a h0 + c
    for tau, b in segs:
        e = np.exp(-d * tau)
        a, c = e * a, e * c + (1 - e) * b / d
    h0 = c / (1 - a)
    tot = 0.0 + 0j
    h = h0
    for tau, b in segs:
        e = np.exp(-d * tau)
        u = h - b / d
        Ih = (b / d) * tau + u * (1 - e) / d
        Ih2 = (b / d) ** 2 * tau + 2 * (b / d) * u * (1 - e) / d + u * u * (1 - e * e) / (2 * d)
        tot += (b * Ih + 1j * q * Ih2) / d
        h = b / d + u * e
    return float(2 * q * tot.imag / T)


def p1_finite_word(P, segs):
    """Finite word started from h=0, integral of D over the word PLUS its tail
    (b=0 after the word, h decays); returns total, not average."""
    q, N, d = consts(P)
    tot = 0.0 + 0j
    h = 0.0 + 0j
    for tau, b in segs:
        e = np.exp(-d * tau)
        u = h - b / d
        Ih = (b / d) * tau + u * (1 - e) / d
        Ih2 = (b / d) ** 2 * tau + 2 * (b / d) * u * (1 - e) / d + u * u * (1 - e * e) / (2 * d)
        tot += (b * Ih + 1j * q * Ih2) / d
        h = b / d + u * e
    tot += 1j * q * h * h / (2 * d) / d      # tail: b=0, int h^2 = h^2/(2d)
    return float(2 * q * tot.imag)


# ------------------------------------------------------------------ P1F
def sigma(P, w):
    N = 1 + P
    return 2 * P * (3 - P + w ** 2) / (N * ((w ** 2 + 1 - P) ** 2 + 4 * P))


def fourier_coeffs_pc(segs, nmax):
    """Complex Fourier coefficients b_k, k=-nmax..nmax, of periodic piecewise-constant b."""
    T = sum(t for t, _ in segs)
    ks = np.arange(-nmax, nmax + 1)
    w = 2 * np.pi * ks / T
    bk = np.zeros(len(ks), complex)
    t0 = 0.0
    for tau, b in segs:
        t1 = t0 + tau
        with np.errstate(divide="ignore", invalid="ignore"):
            val = b * (np.exp(-1j * w * t1) - np.exp(-1j * w * t0)) / (-1j * w * T)
        val[ks == 0] = b * tau / T
        bk += val
        t0 = t1
    return w, bk


def p1f_rate(P, segs, nmax=20000):
    w, bk = fourier_coeffs_pc(segs, nmax)
    return float(np.sum(np.abs(bk) ** 2 * sigma(P, w)))


# ------------------------------------------------------------------ P2
def kfun(P, w):
    N = 1 + P
    return (w ** 2 - N) / ((w ** 2 + 1 - P) ** 2 + 4 * P)


def binary_spectrum(switch_times, T, nmax):
    """r(t) = +1 on [t0,t1), -1 on [t1,t2), ... periodic with period T, even number of
    switches.  Returns w_n, |r_n|^2 for n=-nmax..nmax."""
    st = np.sort(np.mod(switch_times, T))
    assert len(st) % 2 == 0
    segs = []
    bounds = np.concatenate([st, [st[0] + T]])
    for i in range(len(st)):
        segs.append((bounds[i + 1] - bounds[i], 1.0 if i % 2 == 0 else -1.0))
    w, rk = fourier_coeffs_pc(segs, nmax)
    return w, np.abs(rk) ** 2


def short_block_F(P, switch_times, T, nmax=4000):
    """F = 4/(3N) + <k, S_r>.  Sign of F = sign of short-block drift."""
    N = 1 + P
    w, S = binary_spectrum(switch_times, T, nmax)
    # tail correction: |r_n|^2 ~ C/n^2, k ~ 1/w^2 -> tail ~ n^-4, negligible at nmax=4000
    return 4 / (3 * N) + float(np.sum(kfun(P, w) * S))


def p2_rate(P, ell, word, nmax=4000):
    """Short-block prediction for rate/delta^2 of a periodic word."""
    N = 1 + P
    T = 2 * ell * len(word)
    # r(t) = s_j on block j (duration 2 ell)
    segs = [(2 * ell, float(s)) for s in word]
    w, rk = fourier_coeffs_pc(segs, nmax)
    val = 1 / (3 * N) + 0.25 * float(np.sum(kfun(P, w) * np.abs(rk) ** 2))
    return 2 * P * ell ** 2 * val
