"""Sanity tests T1-T5 of PROTOCOL.md.  Run: python -m pytest -q tests  (or python tests/test_direct.py)"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from direct import (initial_state, run_g1, run_g2, block_schedule, logodds, L_series)


def test_T1_equilibrium():
    n0, m0 = initial_state(0.7, 0.3)
    t, s = run_g1(n0, m0, 2.0, [(5.0, 0.0)])
    assert np.abs(s[-1] - s[0]).max() < 1e-12


def test_T2_label_exchange():
    q, ell, dl = 1.3, 0.7, 0.05
    word = [1, -1, -1, 1, 1]
    n0, m0 = initial_state(0.8, 0.0)
    _, s1 = run_g1(n0, m0, q, block_schedule(word, ell, dl))
    # mirror z -> -z  (reflection through xy plane is improper; combine with b->-b)
    # n' = -(qm + b z) x n is covariant under the reflection R=diag(1,1,-1) composed
    # with b -> -b?  derive: for reflection R, R(a x c) = -(Ra x Rc)  (det R = -1).
    # So n~ = R n obeys n~' = (q m~ + b R z) x n~ = (q m~ - b z) x n~  -> sign of whole
    # bracket flips: that is NOT the same law.  Use the proper rotation by pi about x
    # instead: Rx(pi) = diag(1,-1,-1), det +1, maps z -> -z, and b z -> -(b) z.
    R = np.diag([1.0, -1.0, -1.0])
    _, s2 = run_g1(R @ n0, R @ m0, q, block_schedule(word, ell, -dl))
    L1 = L_series(s1)
    L2 = L_series(s2)
    assert np.abs(L1 + L2).max() < 1e-10


def test_T3_q0_exact():
    q, b, T = 0.0, 0.37, 3.1
    n0, m0 = initial_state(0.5, 0.2)
    _, s = run_g1(n0, m0, q, [(T, b)])
    # n' = -b z x n : rotation about z by angle -b T
    c, sn = np.cos(-b * T), np.sin(-b * T)
    Rz = np.array([[c, -sn, 0], [sn, c, 0], [0, 0, 1]])
    assert np.abs(s[-1][:3] - Rz @ n0).max() < 1e-11


def test_T4_g1_vs_g2():
    q, ell, dl = 2.0, 0.5, 0.05
    word = [1, 1, -1, 1, -1, -1, 1, 1, 1, -1]
    n0, m0 = initial_state(1.0, 0.1)
    sch = block_schedule(word, ell, dl)
    _, s1 = run_g1(n0, m0, q, sch)
    _, s2, herm = run_g2(n0, m0, q, sch, hmax=0.005)
    dL1 = logodds(s1[-1][:3]) - logodds(s1[0][:3])
    dL2 = logodds(s2[-1][:3]) - logodds(s2[0][:3])
    assert herm < 1e-13
    assert abs(dL1 - dL2) < 1e-9, (dL1, dL2)


def test_T5_instant_memory():
    # if memory equals n identically, q m x n = 0 -> pure precession about z, z const.
    q = 0.0  # instantaneous-memory comparator == q-term vanishes
    n0, m0 = initial_state(1.2, 0.0)
    _, s = run_g1(n0, m0, q, block_schedule([1, -1, 1], 0.5, 0.2))
    assert abs(s[-1][2] - s[0][2]) < 1e-13


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f(); print(name, "ok")
