"""Direct integration of the governing equations

    n' = -(q m + b z) x n,   m' = n - m,   m(0) = n(0),

without using any formula from the analysis.  b is piecewise constant; every
integrator step ends exactly at each switch.  n is never renormalised.
"""
import numpy as np
import numba as nb
from scipy.integrate import solve_ivp


@nb.njit(cache=True)
def log_odds(y):
    r2 = y[0] ** 2 + y[1] ** 2
    a = np.sqrt(r2 + y[2] ** 2) + abs(y[2])      # no cancellation near the poles
    v = np.log(a * a / r2)
    return v if y[2] >= 0 else -v


@nb.njit(cache=True)
def _rhs(y, q, b, o):
    X, Y, Z = q * y[3], q * y[4], q * y[5] + b
    o[0] = y[1] * Z - y[2] * Y
    o[1] = y[2] * X - y[0] * Z
    o[2] = y[0] * Y - y[1] * X
    o[3], o[4], o[5] = y[0] - y[3], y[1] - y[4], y[2] - y[5]


@nb.njit(cache=True)
def _step(y, q, b, h, k1, k2, k3, k4, w):
    _rhs(y, q, b, k1)
    for i in range(6): w[i] = y[i] + 0.5 * h * k1[i]
    _rhs(w, q, b, k2)
    for i in range(6): w[i] = y[i] + 0.5 * h * k2[i]
    _rhs(w, q, b, k3)
    for i in range(6): w[i] = y[i] + h * k3[i]
    _rhs(w, q, b, k4)
    for i in range(6): y[i] += h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])


def start(L0, tilt=0.0):
    """Prepared state (m = n) at log-odds L0; `tilt` rotates m away from n by that angle."""
    a = np.arccos(np.tanh(L0 / 2))
    n = np.array([np.sin(a), 0.0, np.cos(a)])
    m = np.array([np.sin(a + tilt), 0.0, np.cos(a + tilt)])
    return np.concatenate([n, m])


@nb.njit(cache=True)
def first_passage(y0, q, word, ell, delta, steps, target, tmax):
    """First time L reaches target.  Returns (time, state, largest | |n|-1 |)."""
    y = y0.copy()
    k1, k2, k3, k4, w = np.empty(6), np.empty(6), np.empty(6), np.empty(6), np.empty(6)
    h = ell / steps
    count = 0
    err = 0.0
    L = log_odds(y)
    j = 0
    while count * h < tmax:
        for half in range(2):
            b = word[j % len(word)] * (delta if half == 0 else -delta)
            for _ in range(steps):
                _step(y, q, b, h, k1, k2, k3, k4, w)
                count += 1
                new = log_odds(y)
                if new >= target:
                    return (count - 1 + (target - L) / (new - L)) * h, y, err
                L = new
        err = max(err, abs(np.sqrt(y[0] ** 2 + y[1] ** 2 + y[2] ** 2) - 1))
        j += 1
    return np.nan, y, err


@nb.njit(cache=True)
def trajectory(y0, q, word, ell, delta, steps, periods, every):
    """L at the end of every `every`-th repetition of the word."""
    y = y0.copy()
    k1, k2, k3, k4, w = np.empty(6), np.empty(6), np.empty(6), np.empty(6), np.empty(6)
    h = ell / steps
    m = periods // every
    out = np.empty(m + 1)
    out[0] = log_odds(y)
    for p in range(m * every):
        for s in word:
            for half in range(2):
                b = s * (delta if half == 0 else -delta)
                for _ in range(steps):
                    _step(y, q, b, h, k1, k2, k3, k4, w)
        if (p + 1) % every == 0:
            out[(p + 1) // every] = log_odds(y)
    return out, y


def adaptive(y0, q, word, ell, delta, repeats, tol=1e-12):
    """Independent check: SciPy DOP853 restarted at every switch; L at each word end."""
    def rhs(t, y, b):
        return np.concatenate([-np.cross(q * y[3:] + [0, 0, b], y[:3]), y[:3] - y[3:]])
    y, out = y0.copy(), [log_odds(y0)]
    for _ in range(repeats):
        for s in word:
            for b in (s * delta, -s * delta):
                y = solve_ivp(rhs, (0, ell), y, method="DOP853", rtol=tol, atol=tol, args=(b,)).y[:, -1]
        out.append(log_odds(y))
    return np.array(out)
