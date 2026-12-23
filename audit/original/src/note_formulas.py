"""The note's own formulas, transcribed separately (P3).  Interpretation note:
in (6) the markdown source writes '\\sin\\,h^4(y/2)' and '\\sin\\,h^2y'; these are read
as sinh^4(y/2) and sinh^2(y) (the literal reading 'sin(.) * h' is meaningless: h is the
state variable of §2).  This reading is tested against independent code."""
import numpy as np


def consts(P):
    q = np.sqrt(P); N = 1 + P; d = 1 - 1j * q
    return q, N, d


def Q_eq5(P, ell, s):
    q, N, d = consts(P)
    s = np.asarray(s, float); n = len(s)
    x = np.exp(-d * ell)
    pair = 0.0 + 0j
    # sum_{j<k} s_j s_k x^{2(k-j-1)}
    for k in range(1, n):
        j = np.arange(k)
        pair += s[k] * np.sum(s[j] * x ** (2 * (k - j - 1)))
    val = n * (2 * ell / d ** 3 - (1 - x) * (3 - x) / d ** 4) - (1 - x) ** 4 / d ** 4 * pair
    return float(2 * q * val.imag)


def S_eq6(P, ell, theta):
    q, N, d = consts(P)
    y = d * ell
    th = np.asarray(theta, float)
    br = (2 * y + np.sinh(2 * y) - 4 * np.sinh(y)
          - 4 * np.sinh(y / 2) ** 4 * np.sinh(2 * y) / (np.sinh(y) ** 2 + np.sin(th / 2) ** 2))
    return 2 * q * np.imag(br / d ** 4)


def K_eq7(P, w):
    N = 1 + P
    return P * (3 + w ** 2 - P) / (N * ((1 + w ** 2 - P) ** 2 + 4 * P))


def S_eq7(P, ell, theta, M=20000):
    th = np.atleast_1d(np.asarray(theta, float))
    m = np.arange(-M, M + 1)
    out = []
    for t in th:
        w = (t + 2 * np.pi * m) / (2 * ell)
        with np.errstate(divide="ignore", invalid="ignore"):
            p = (1 - np.exp(-1j * ell * w)) ** 2 / (1j * w)
        p[w == 0] = 0.0
        out.append(np.sum(K_eq7(P, w) * np.abs(p) ** 2) / ell)
    return np.array(out)


def Q_via_nu(P, ell, s, ngrid=1 << 14):
    """Q = n int S dnu_s, quadrature over theta (S smooth & periodic -> trapezoid exact-ish)."""
    s = np.asarray(s, float); n = len(s)
    th = np.linspace(-np.pi, np.pi, ngrid, endpoint=False)
    F = np.abs(np.exp(1j * np.outer(th, np.arange(n))) @ s) ** 2
    return float(np.mean(S_eq6(P, ell, th) * F))  # n * (1/2pi n) int |..|^2 S


def Phi(N, w):
    return (1 - w) / ((1 - w) ** 2 + 4 * w / N)


def S8_lead(P, ell, theta):
    N = 1 + P
    w = np.sin(np.asarray(theta) / 2) ** 2 / (N * ell ** 2)
    return ell ** 3 * (P / N) * (4 / 3 - Phi(N, w))


def Psi_eq9(P, alpha):
    q = np.sqrt(P); N = 1 + P; T = alpha / q
    return N * alpha * (np.cosh(T) + np.cos(alpha)) + 12 * q * np.sinh(T) + 6 * (P - 1) * np.sin(alpha)


def B(t):
    return 1 - 2 * np.cos(t) + np.cos(2 * t)
