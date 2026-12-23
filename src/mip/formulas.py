"""Closed forms from the paper, in float64.

Notation: P = q**2, N = 1 + P, d = 1 - i q, ell = duration of ONE pulse
(a block lasts 2*ell).  A word is a sequence of orientations +1 / -1.
"""
import numpy as np


def constants(P):
    q = np.sqrt(P)
    return q, 1.0 + P, 1.0 - 1j * q


def symbol(P, ell, theta):
    """S(theta): the per-block symbol, eq. (symbol)."""
    q, _, d = constants(P)
    y = d * ell
    s = np.sin(np.asarray(theta, float) / 2) ** 2
    head = 2 * y + np.sinh(2 * y) - 4 * np.sinh(y)
    tail = 4 * np.sinh(y / 2) ** 4 * np.sinh(2 * y) / (np.sinh(y) ** 2 + s)
    return 2 * q * np.imag((head - tail) / d ** 4)


def kernel(P, w):
    """K(omega), eq. (kernel)."""
    return P * (3 + w ** 2 - P) / ((1 + P) * ((1 + w ** 2 - P) ** 2 + 4 * P))


def symbol_folded(P, ell, theta, terms=20000):
    """The same symbol as a folded spectrum, eq. (folded); truncated sum."""
    w = (theta + 2 * np.pi * np.arange(-terms, terms + 1)) / (2 * ell)
    w = w[w != 0]
    pulse = np.abs((1 - np.exp(-1j * ell * w)) ** 2 / w) ** 2
    return float(np.sum(kernel(P, w) * pulse) / ell)


def Q_word(P, ell, word):
    """Q for a finite word, from the pair sum, eq. (pairs)."""
    q, _, d = constants(P)
    s = np.asarray(word, float)
    n = len(s)
    x = np.exp(-d * ell)
    pair = sum(s[k] * np.sum(s[:k] * x ** (2 * (k - np.arange(k) - 1))) for k in range(1, n))
    return float(2 * q * np.imag(n * (2 * ell / d ** 3 - (1 - x) * (3 - x) / d ** 4)
                                 - (1 - x) ** 4 / d ** 4 * pair))


def Q_filter(P, ell, word):
    """Q for a finite word straight from its definition: exact exponential filter plus tail."""
    q, _, d = constants(P)
    eta, total = 0j, 0j
    for s in word:
        for f in (s, -s):
            e = np.exp(-d * ell)
            c, u = f / d, eta - f / d
            total += c * c * ell + 2 * c * u * (1 - e) / d + u * u * (1 - e * e) / (2 * d)
            eta = c + u * e
    total += eta * eta / (2 * d)
    return float(2 * q * np.imag(total / d))


def periodic_mean(P, ell, word):
    """Mean of Q per block for the infinitely repeated word."""
    s = np.asarray(word, float)
    n = len(s)
    weight = np.abs(np.fft.fft(s)) ** 2 / n ** 2
    return float(weight @ symbol(P, ell, 2 * np.pi * np.arange(n) / n))


def cross_bound(P, ell):
    """J: bound on the interaction across one boundary between words, eq. (crossbound)."""
    q, N, d = constants(P)
    x = np.exp(-d * ell)
    return float(2 * q * abs(1 - x) ** 4 / N ** 2 / (1 - np.exp(-2 * ell)) ** 2)


def Phi(N, w):
    return (1 - w) / ((1 - w) ** 2 + 4 * w / N)


def Psi(P, alpha):
    """Square-wave criterion, eq. (square); negative means the square wave defeats the lead."""
    q, N, _ = constants(P)
    T = alpha / q
    return N * alpha * (np.cosh(T) + np.cos(alpha)) + 12 * q * np.sinh(T) + 6 * (P - 1) * np.sin(alpha)


def drift(P, ell, mean_S, delta, L):
    """Second-order prediction for dL/dtau."""
    return delta ** 2 * mean_S / (2 * ell) * np.tanh(L / 2)


def passage_time(P, ell, mean_S, delta, L0, L1):
    """Leading-order time from log-odds L0 to L1."""
    return 2 * np.log(np.sinh(L1 / 2) / np.sinh(L0 / 2)) * 2 * ell / (delta ** 2 * mean_S)
