"""Rigorous enclosures with Arb ball arithmetic (python-flint).

For fixed P and ell, put s = sin(theta/2)**2.  Then

    S(theta) * |sinh(y)**2 + s|**2 = c2 s**2 + c1 s + c0,

a real quadratic in s.  So S > 0 for EVERY theta is a statement about three
numbers, and no grid in theta is needed.  P may itself be a ball, which proves
the statement for a whole interval of couplings.
"""
from fractions import Fraction
from flint import arb, acb, ctx

ctx.prec = 200


def rat(x):
    f = Fraction(str(x)) if not isinstance(x, Fraction) else x
    return arb(f.numerator) / f.denominator


def ball(lo, hi):
    """Ball containing the interval [lo, hi] of exact rationals."""
    return rat(lo).union(rat(hi))


def parts(P, ell):
    q = P.sqrt()
    d = acb(1, -q)
    y = d * ell
    pre = 2 * q
    head = (2 * y + (2 * y).sinh() - 4 * y.sinh()) / d ** 4
    g = 4 * (y / 2).sinh() ** 4 * (2 * y).sinh() / d ** 4
    return pre, head.imag, g, y.sinh() ** 2


def quadratic(P, ell):
    pre, a, g, D = parts(P, ell)
    c2 = pre * a
    c1 = pre * (2 * a * D.real - g.imag)
    c0 = pre * (a * (D.real ** 2 + D.imag ** 2) - (g * D.conjugate()).imag)
    return c0, c1, c2


def symbol(P, ell, s):
    """Enclosure of S at sin(theta/2)**2 = s."""
    c0, c1, c2 = quadratic(P, ell)
    _, _, _, D = parts(P, ell)
    return (c0 + s * (c1 + s * c2)) / ((D.real + s) ** 2 + D.imag ** 2)


def positive_everywhere(P, ell):
    """True only if S(theta) > 0 is proved for all theta (and all P in the ball)."""
    c0, c1, c2 = quadratic(P, ell)
    if not (c0 > 0 and c0 + c1 + c2 > 0):
        return False
    # on [0,1] a quadratic with positive ends is positive if it is concave, if its
    # vertex lies outside the interval, or if its discriminant is negative
    return bool(c2 <= 0 or c1 >= 0 or c1 + 2 * c2 <= 0 or 4 * c0 * c2 - c1 ** 2 > 0)


def cover(test, lo, hi, depth=24):
    """Prove `test` on the whole interval [lo, hi] by bisection.  Returns the number of
    subintervals used, or None if some piece could not be proved."""
    lo, hi = Fraction(str(lo)), Fraction(str(hi))
    if test(ball(lo, hi)):
        return 1
    if depth == 0:
        return None
    mid = (lo + hi) / 2
    a = cover(test, lo, mid, depth - 1)
    b = cover(test, mid, hi, depth - 1) if a else None
    return a + b if b else None
