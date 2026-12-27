"""Evaluate the four-cell policy and mean in Theorem 1 (positive weights)."""

from math import exp, expm1, log, log1p, sqrt
from scipy.integrate import quad
from scipy.optimize import brentq


def integral(f, lo, hi):
    return quad(f, lo, hi, epsabs=2e-13, epsrel=2e-12, limit=200)[0]


def policy(weights, b, mu=sqrt(2)):
    """Return a region, the two leading labels (one-based), and the mean time."""
    labels = sorted(range(4), key=weights.__getitem__, reverse=True)
    X, Y, Z, W = (weights[i] for i in labels)
    if X >= b * (X + Y + Z + W):
        return dict(region="stop", winner=labels[0] + 1, mean=0.0)

    R = Z + W
    x, y, u, w = X/R, Y/R, Z/R, W/R
    q = b/(1-b)

    def t(v):
        return q*(v+1)

    def d(v):
        return q + (q-1)*v

    def J(v):
        return (2*v+q+1)/(2*q*v*v*(v+1))

    def flow(v, s):
        return v + d(v)*(s if q == 1 else expm1((q-1)*s)/(q-1))

    def Q(v):
        # Scale the forward flow to resolve the integral also at large q.
        def integrand(r):
            s = r/(q+1)
            return 2*exp(-2*s)*J(flow(v, s))/(q+1)
        return integral(integrand, 0, 48)

    # Integrating factor for the two capped entries. Integrate in log cap height.
    def cap_term(r):
        s = w*exp(r)
        D = (2*q-1)*s+q*w
        distance = ((u-s)/D if 2*q == 1 else
                    log1p((2*q-1)*(u-s)/D)/(2*q-1))
        ratio = (3*s+w)/(2*s+w)
        return exp(-(4*q+1)*distance)*w*ratio**2/(s*D)

    lam = integral(cap_term, 0, log(u/w))
    initial = lam - 1/(u*(1+u))

    def P(v):
        distance = ((v-u)/q if q == 1 else
                    log1p((q-1)*(v-u)/d(u))/(q-1))
        length = 2*q*distance
        return exp(-length)*initial + integral(
            lambda s: exp(-s)*J(flow(v, -s/(2*q))), 0, min(length, 48))

    def G(x0, y0):
        return (x0-y0)*log(x0/y0)-log(x0)-log(y0)

    def slope(v):
        return (q-1)*log(t(v)/v)-(d(v)+2*v+1)/(v*(v+1))

    def k(v):
        return (slope(v)-d(v)*P(v))/(q+1)

    def runner_slope(v):
        return (slope(v)+q*d(v)*Q(v))/(q+1)

    result = dict(top=[i+1 for i in labels[:2]])
    # No need to search for a potentially enormous crossing above y.
    if P(y) <= Q(y):
        result["region"] = "leader"
        h = G(t(y), y)+(x-t(y))*k(y)
    else:
        a = brentq(lambda v: P(v)-Q(v), u, y, xtol=2e-14)
        B = t(a)
        result.update(a=a, B=B)
        if x >= B:
            result["region"] = "runner"
            v = x/q-1
            h = G(x, v)+(y-v)*runner_slope(v)
        else:
            result["region"] = "either"
            h = (G(B, a)+(x-B)*k(a)+(y-a)*runner_slope(a)
                 +Q(a)*(x-B)*(y-a))
    result["mean"] = (h-G(x,y))/(x+y+1)*2/mu**2
    return result


if __name__ == "__main__":
    for weights in [(12, 9, 6, 4), (30, 25, 6, 4), (48, 25, 6, 4)]:
        print(weights, policy(weights, 0.6))
