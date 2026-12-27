"""Evaluate the three-cell formulas in Section 3.4 on the five published priors.
Run with Python and SciPy. All five examples have mu=1 and b>1/2.
"""

from math import exp, expm1, log
from scipy.integrate import quad
from scipy.optimize import brentq


def switching_rule(q):
    """Return a, B and the pointwise mean time in the original mu=1 clock."""
    def t(v):
        return q * (v + 1)

    def d(v):
        return (q - 1) * v + q

    def J(v):
        return (2 + (q + 1) / v) / (2 * q * v * (v + 1))

    # Invert the scalar time change s = integral_v^r 2/d(u) du.
    def flow(v, s):
        return v + d(v) * expm1((q - 1) * s / 2) / (q - 1)

    def average(v, direction, length):
        def integrand(s):
            return exp(-s) * J(flow(v, direction * s))

        return quad(integrand, 0, length, epsabs=2e-15, epsrel=5e-14)[0]

    def Q(v):
        # The omitted tail is at most J(v) * exp(-36).
        return average(v, 1, 36)

    def P(v):
        length = 2 * q * log(d(v) / d(1)) / (q - 1)
        return -0.5 * exp(-length) + average(v, -1 / q, length)

    upper = 1.0
    while P(upper) < Q(upper):
        upper *= 1.35
    a = brentq(lambda v: P(v) - Q(v), 1.0, upper, xtol=1e-14)
    B = t(a)

    def G(x, y):
        return (x - y) * log(x / y) - log(x * y)

    def g_prime(v):
        return ((q - 1) * log(t(v) / v)
                + d(v) * (1 / (v + 1) - 1 / v) - 1 / (v + 1) - 1 / v)

    def leader_slope(v):
        return (g_prime(v) - d(v) * P(v)) / (q + 1)

    def second_slope(v):
        return (g_prime(v) + q * d(v) * Q(v)) / (q + 1)

    def mean_time(x, y):
        if x >= t(y):
            return 0.0, "stop"
        if y <= a:
            h = G(t(y), y) + (x - t(y)) * leader_slope(y)
            action = "leader"
        elif x >= B:
            v = x / q - 1
            h = G(x, v) + (y - v) * second_slope(v)
            action = "runner-up"
        else:
            h = (G(B, a) + (x - B) * leader_slope(a)
                 + (y - a) * second_slope(a) + Q(a) * (x - B) * (y - a))
            action = "either"
        return 2 * (h - G(x, y)) / (x + y + 1), action

    return a, B, mean_time


if __name__ == "__main__":
    # Ernst, Rogers and Zhou (2020), Table 1, log weights (u, v, 0).
    examples = [(0.40, 2, 1.4), (0.30, 2.7, 1.7), (0.20, 4.05, 2.6),
                (0.10, 6.2, 4), (0.05, 10.3, 7.4)]
    print("error          a            B       x/B     100 E[tau]    action")
    for error, u, v in examples:
        a, B, mean_time = switching_rule((1 - error) / error)
        x, y = exp(u), exp(v)
        time, action = mean_time(x, y)
        print(f"{error:5.2f} {a:10.4f} {B:12.4f} {x/B:9.3f} {100*time:14.5f}    {action}")
