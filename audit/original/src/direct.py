"""Ground-truth solvers for the original dynamics (note eq. 1):

    n' = -(q m + b zhat) x n,    m' = n - m,    m(0) = n(0).

b(t) is piecewise constant.  Every solver restarts exactly at every switch.

G1: 6-dim real vector ODE, scipy DOP853 (adaptive, rtol/atol user-set).
G2: 2x2 complex density-matrix form, own fixed-step classical RK4 (numba),
    steps aligned with every switch.  Written independently of G1.

No renormalisation, no clipping.  Observables computed without catastrophic
cancellation near the poles.
"""
import numpy as np
from scipy.integrate import solve_ivp
import numba as nb


# ---------------------------------------------------------------- schedules
def block_schedule(word, ell, delta):
    """Balanced blocks: orientation s=+1 -> (+delta, -delta), s=-1 -> (-delta,+delta).
    Returns list of (duration, b)."""
    sch = []
    for s in word:
        sch.append((ell, s * delta))
        sch.append((ell, -s * delta))
    return sch


# ---------------------------------------------------------------- observables
def logodds(n):
    """L = ln((1+z)/(1-z)) with 1-z computed as rho^2/(1+z) when z>0 (no cancellation)."""
    z = n[2]
    r2 = n[0] ** 2 + n[1] ** 2
    nn = np.sqrt(r2 + z * z)
    # use the actual norm to avoid treating |n|-1 drift as signal
    if z >= 0:
        onepz = nn + z
        onemz = r2 / (nn + z)
    else:
        onemz = nn - z
        onepz = r2 / (nn - z)
    return np.log(onepz / onemz)


def h_variable(n, m):
    """h = (zeta.e_theta - i zeta.e_phi)/(i rho) at n (note §2 definition)."""
    zeta = n - m
    x, y, z = n
    rho = np.hypot(x, y)
    cth = z / np.linalg.norm(n)
    cph, sph = x / rho, y / rho
    e_th = np.array([cth * cph, cth * sph, -rho / np.linalg.norm(n)])
    e_ph = np.array([-sph, cph, 0.0])
    return (zeta @ e_th - 1j * (zeta @ e_ph)) / (1j * rho)


def initial_state(L0, phi0=0.0, mem=None):
    z = np.tanh(L0 / 2)
    rho = np.sqrt((1 - z) * (1 + z))
    n = np.array([rho * np.cos(phi0), rho * np.sin(phi0), z])
    m = n.copy() if mem is None else np.asarray(mem, float)
    return n, m


# ---------------------------------------------------------------- G1
def _rhs(t, y, q, b):
    n = y[:3]
    m = y[3:]
    om = q * m
    om = om + np.array([0.0, 0.0, b])
    dn = -np.cross(om, n)
    return np.concatenate([dn, n - m])


def run_g1(n0, m0, q, schedule, rtol=1e-13, atol=1e-13, record_every=None):
    """Integrate through schedule; return array of states at every switch time."""
    y = np.concatenate([n0, m0]).astype(float)
    out = [y.copy()]
    t = 0.0
    times = [0.0]
    for dur, b in schedule:
        sol = solve_ivp(_rhs, (t, t + dur), y, method="DOP853", rtol=rtol, atol=atol,
                        args=(q, b))
        if not sol.success:
            raise RuntimeError(sol.message)
        y = sol.y[:, -1]
        t += dur
        out.append(y.copy())
        times.append(t)
    return np.array(times), np.array(out)


# ---------------------------------------------------------------- G2
@nb.njit(cache=True)
def _mat_rhs(R, Mu, q, b, sx, sy, sz):
    # n_k = tr(rho sigma_k), m_k = tr(mu sigma_k) ; rho=(I+n.s)/2
    mx = (Mu[0, 1] + Mu[1, 0]).real
    my = (1j * (Mu[0, 1] - Mu[1, 0])).real
    mz = (Mu[0, 0] - Mu[1, 1]).real
    ox = q * mx
    oy = q * my
    oz = q * mz + b
    H = -0.5 * (ox * sx + oy * sy + oz * sz)
    dR = -1j * (H @ R - R @ H)
    dMu = R - Mu
    return dR, dMu


@nb.njit(cache=True)
def _rk4_segment(R, Mu, q, b, dur, nsteps, sx, sy, sz):
    h = dur / nsteps
    for _ in range(nsteps):
        k1r, k1m = _mat_rhs(R, Mu, q, b, sx, sy, sz)
        k2r, k2m = _mat_rhs(R + 0.5 * h * k1r, Mu + 0.5 * h * k1m, q, b, sx, sy, sz)
        k3r, k3m = _mat_rhs(R + 0.5 * h * k2r, Mu + 0.5 * h * k2m, q, b, sx, sy, sz)
        k4r, k4m = _mat_rhs(R + h * k3r, Mu + h * k3m, q, b, sx, sy, sz)
        R = R + (h / 6.0) * (k1r + 2 * k2r + 2 * k3r + k4r)
        Mu = Mu + (h / 6.0) * (k1m + 2 * k2m + 2 * k3m + k4m)
    return R, Mu


SX = np.array([[0, 1], [1, 0]], dtype=np.complex128)
SY = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
SZ = np.array([[1, 0], [0, -1]], dtype=np.complex128)
I2 = np.eye(2, dtype=np.complex128)


def vec_to_mat(v):
    return 0.5 * (I2 + v[0] * SX + v[1] * SY + v[2] * SZ)


def mat_to_vec(R):
    return np.array([(R[0, 1] + R[1, 0]).real, (1j * (R[0, 1] - R[1, 0])).real,
                     (R[0, 0] - R[1, 1]).real])


def run_g2(n0, m0, q, schedule, hmax=0.01):
    R = vec_to_mat(n0)
    Mu = vec_to_mat(m0)
    out = [np.concatenate([n0, m0])]
    times = [0.0]
    t = 0.0
    herm = 0.0
    for dur, b in schedule:
        ns = max(1, int(np.ceil(dur / hmax - 1e-12)))
        R, Mu = _rk4_segment(R, Mu, q, float(b), dur, ns, SX, SY, SZ)
        t += dur
        herm = max(herm, np.abs(R - R.conj().T).max(), abs(np.trace(R) - 1))
        out.append(np.concatenate([mat_to_vec(R), mat_to_vec(Mu)]))
        times.append(t)
    return np.array(times), np.array(out), herm


def L_series(states):
    return np.array([logodds(s[:3]) for s in states])
