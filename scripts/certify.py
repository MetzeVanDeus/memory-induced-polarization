"""Rigorous (ball-arithmetic) certificates used in the paper.  About 10 s."""
from _common import save
from fractions import Fraction
from flint import arb
from mip import certify as c

out = {}


def record(key, claim, value):
    ok = value is not None and value is not False
    out[key] = dict(claim=claim, proved=ok, detail=value if isinstance(value, (int, str)) and not isinstance(value, bool) else None)
    print("PROVED " if ok else "FAILED ", claim, "" if out[key]["detail"] is None else f"[{value}]")


def negative(P, ell, s, key, claim):
    v = c.symbol(c.rat(P), c.rat(ell), c.rat(s))
    record(key, claim, v.str(6) if v < 0 else False)


# --- fixed pulse length -----------------------------------------------------
fifth = c.rat("0.2")
for P in (25, 28):
    negative(P, "0.2", "0.5", f"witness_{P}", f"ell=0.2, P={P}: S(pi/2) < 0, so (+,-,-,+) repeated defeats the lead")
negative(20, "0.39", "1", "witness_20", "ell=0.39, P=20: S(pi) < 0, so alternating orientations defeat the lead")
for P in (40, 45, 50):
    record(f"all_orders_{P}", f"ell=0.2, P={P}: S(theta) > 0 for every theta", c.positive_everywhere(c.rat(P), fifth))
record("window_low", "ell=0.2: S > 0 for every theta and every P in [1, 23.5] (subintervals)",
       c.cover(lambda P: c.positive_everywhere(P, fifth), 1, "23.5"))
record("window_fail", "ell=0.2: S(pi/2) < 0 for every P in [24.5, 29.1] (subintervals)",
       c.cover(lambda P: bool(c.symbol(P, fifth, c.rat("0.5")) < 0), "24.5", "29.1"))
record("window_recovered", "ell=0.2: S > 0 for every theta and every P in [39.1, 64.7] (subintervals)",
       c.cover(lambda P: c.positive_everywhere(P, fifth), "39.1", "64.7"))
negative(65, "0.2", "1", "fail_again", "ell=0.2, P=65: S(pi) < 0, so alternating orientations defeat the lead")

# --- lower bound 21 (N = 22) -------------------------------------------------
N = arb(22)
T = arb.pi() / (3 * (1 - 2 / N.sqrt()).sqrt())


def below(u):
    w = u * u
    phi = (1 - w) / ((1 - w) ** 2 + 4 * w / N)
    co = (T * u).cos()
    return bool(phi + arb(33) / 100 * 2 * co * (co - 1) < arb(4) / 3)


record("lower_bound", "Phi_22(u^2) + 0.33 B(Tu) < 4/3 for every u in [0,1] (subintervals)", c.cover(below, 0, 1))

# --- upper bound 29 ------------------------------------------------------------


def psi(P, a):
    q = P.sqrt(); t = a / q
    return (1 + P) * a * (t.cosh() + a.cos()) + 12 * q * t.sinh() + 6 * (P - 1) * a.sin()


a = c.rat("3.86")
v = psi(c.rat(29), a)
record("upper_bound", "Psi(29, 3.86) < 0", v.str(6) if v < 0 else False)
k = a * (1 + a.cos()) + 6 * a.sin()
record("upper_slope", "3.86 (1 + cos 3.86) + 6 sin 3.86 < 0", k.str(6) if k < 0 else False)
b = c.rat("3.87")
v = psi(c.rat("28.834"), b)
record("square_candidate", "Psi(28.834, 3.87) < 0, so P* < 28.834", v.str(6) if v < 0 else False)
k = b * (1 + b.cos()) + 6 * b.sin()
record("square_candidate_slope", "the same slope condition at alpha = 3.87", k.str(6) if k < 0 else False)

save("certificates.json", dict(certificates=out))
assert all(r["proved"] for r in out.values())
