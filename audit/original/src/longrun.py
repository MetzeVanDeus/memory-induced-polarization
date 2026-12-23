"""G3: numba fixed-step RK4 on the 6-dim vector form, steps aligned with every switch,
for long first-passage runs.  Validated against G1 (tests) and by step halving.

timing(): time from L0 to L1 for a periodic word, reporting
  t_first  : first continuous-time crossing L >= L1 (linear interpolation inside the step)
  t_block  : first block end with L >= L1
  t_last   : last downward-to-upward crossing seen before the horizon (sustained measure)
"""
import numpy as np
import numba as nb


@nb.njit(cache=True, fastmath=False)
def _rhs(y, q, b, out):
    nx, ny, nz, mx, my, mz = y[0], y[1], y[2], y[3], y[4], y[5]
    ox, oy, oz = q * mx, q * my, q * mz + b
    # n' = -(Omega x n) = n x Omega
    out[0] = ny * oz - nz * oy
    out[1] = nz * ox - nx * oz
    out[2] = nx * oy - ny * ox
    out[3] = nx - mx
    out[4] = ny - my
    out[5] = nz - mz


@nb.njit(cache=True)
def _L(y):
    x, yy, z = y[0], y[1], y[2]
    r2 = x * x + yy * yy
    nn = np.sqrt(r2 + z * z)
    if z >= 0:
        return np.log((nn + z) * (nn + z) / r2)
    else:
        return np.log(r2 / ((nn - z) * (nn - z)))


@nb.njit(cache=True)
def timing_kernel(y0, q, word, ell, delta, steps_per_pulse, L1, tmax):
    y = y0.copy()
    k1 = np.empty(6); k2 = np.empty(6); k3 = np.empty(6); k4 = np.empty(6); tmp = np.empty(6)
    h = ell / steps_per_pulse
    t = 0.0
    Lprev = _L(y)
    t_first = -1.0
    t_block = -1.0
    t_last_up = -1.0
    above = Lprev >= L1
    nw = word.shape[0]
    j = 0
    maxnorm = 0.0
    while t < tmax:
        s = word[j % nw]
        for half in range(2):
            b = s * delta if half == 0 else -s * delta
            for _ in range(steps_per_pulse):
                _rhs(y, q, b, k1)
                for i in range(6): tmp[i] = y[i] + 0.5 * h * k1[i]
                _rhs(tmp, q, b, k2)
                for i in range(6): tmp[i] = y[i] + 0.5 * h * k2[i]
                _rhs(tmp, q, b, k3)
                for i in range(6): tmp[i] = y[i] + h * k3[i]
                _rhs(tmp, q, b, k4)
                for i in range(6): y[i] += (h / 6.0) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
                t += h
                Lc = _L(y)
                if (not above) and Lc >= L1:
                    tc = t - h + h * (L1 - Lprev) / (Lc - Lprev)
                    if t_first < 0: t_first = tc
                    t_last_up = tc
                    above = True
                elif above and Lc < L1:
                    above = False
                Lprev = Lc
        j += 1
        nrm = abs(np.sqrt(y[0] ** 2 + y[1] ** 2 + y[2] ** 2) - 1.0)
        if nrm > maxnorm: maxnorm = nrm
        if t_block < 0 and Lprev >= L1:
            t_block = t
        if t_block > 0 and t > 1.25 * t_block + 50.0:
            break
    return t_first, t_block, t_last_up, above, t, maxnorm, _L(y)


@nb.njit(cache=True)
def trajectory_kernel(y0, q, word, ell, delta, steps_per_pulse, nperiods, sample_every):
    """Integrate nperiods repetitions of word; sample L at period ends every sample_every periods."""
    y = y0.copy()
    k1 = np.empty(6); k2 = np.empty(6); k3 = np.empty(6); k4 = np.empty(6); tmp = np.empty(6)
    h = ell / steps_per_pulse
    nw = word.shape[0]
    ns = nperiods // sample_every + 1
    Ls = np.empty(ns); ts = np.empty(ns)
    Ls[0] = _L(y); ts[0] = 0.0
    t = 0.0; c = 1
    for p in range(nperiods):
        for j in range(nw):
            s = word[j]
            for half in range(2):
                b = s * delta if half == 0 else -s * delta
                for _ in range(steps_per_pulse):
                    _rhs(y, q, b, k1)
                    for i in range(6): tmp[i] = y[i] + 0.5 * h * k1[i]
                    _rhs(tmp, q, b, k2)
                    for i in range(6): tmp[i] = y[i] + 0.5 * h * k2[i]
                    _rhs(tmp, q, b, k3)
                    for i in range(6): tmp[i] = y[i] + h * k3[i]
                    _rhs(tmp, q, b, k4)
                    for i in range(6): y[i] += (h / 6.0) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
                    t += h
        if (p + 1) % sample_every == 0 and c < ns:
            Ls[c] = _L(y); ts[c] = t; c += 1
    return ts[:c], Ls[:c], y
