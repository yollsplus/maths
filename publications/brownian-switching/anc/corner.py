from math import exp, log
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

def corner(n, q, u):
    """Third curvature of the constrained lift at (B,a), with equal lower weights."""
    w = 1-u
    start = w/(n-3)
    def J(v):
        return (2*v+q+1)/(2*q*v*v*(1+v))
    def Q(v):
        # The integration variable is log(d(s)/d(v)).
        scale = q/(q-1)
        def integrand(r):
            s = (v+scale)*exp(r)-scale
            return exp(-2*r/(q-1))*J(s)
        return 2*quad(integrand, 0, 40, epsabs=1e-14)[0]/(q-1)
    def rhs(log_s, state, h, mass):
        s = exp(log_s)
        total = h*s+mass
        D = q*total-s
        L, e = state
        k = (1+s/total)**2
        return [s*(k*mass/s**2-((2*q+1)*h-1)*L)/D,
                s*(-k*total/s**2-L-h*(q+1)*e)/D]
    def step(h, mass, lo, hi, initial):
        return solve_ivp(rhs, (log(lo),log(hi)), initial, args=(h,mass),
                         dense_output=True, method="DOP853", rtol=2e-12, atol=1e-14).sol
    initial = step(2, w, start, u, [0,0])(log(u))[0]
    tail = step(1, 1, u, 3, [initial,0])
    def gap(v):
        return tail(log(v))[0]-1/(v*(1+v))-Q(v)
    a = brentq(gap, u, 3, xtol=1e-14)
    T = 1+a
    B = q*T
    L, e = tail(log(a))
    C = 2*(J(a)-Q(a))
    r = -1/T**2 - ((1+a/T)**2/a + q*L+(q+1)*(L+e))/(B-a)
    derivative = (a-(B-a)*(r+Q(a))/C)/(q+1)
    curvature = (q+1)*T/u**2-2+2*q*a*T*Q(a)+q*C*(T**2-(1+derivative)**2)
    return a, B, derivative, curvature*u*u/(q*T)

if __name__ == "__main__":
    print("n           q             a                B           dA/dz3      scaled curvature")
    for n in (1000, 10000, 100000, 1000000):
        q = n/5
        a, B, derivative, score = corner(n, q, 0.6)
        print(f"{n:7d}  {q:7.0f}   {a:13.10f}   {B:14.6f}    {derivative:11.8f}   {score:12.9f}")
