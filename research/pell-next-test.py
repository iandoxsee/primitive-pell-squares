"""Exact checks of the paired trace calculation in pell-next.md.

Uses Python 3 and SymPy. Small test inputs need not meet the asymptotic cutoff.
"""
from fractions import Fraction as Q
from math import comb, prod
from sympy import cyclotomic_poly, Poly, symbols

X = symbols("X")


def coeffs(r, tau):
    return [int(c) for c in Poly(cyclotomic_poly(r, tau*X), X).all_coeffs()[::-1]]


def series(poly, t, last):
    # F G' = t F' G, G(0) = 1.
    g = [Q(1)]
    terms = [(i, poly[i]) for i in range(1, len(poly)) if poly[i]]
    for n in range(1, last+1):
        u = sum((((t+1)*i-n)*c*g[n-i] for i, c in terms if i <= n), Q(0))
        g.append(u/n)
    return g


def choose(n, k):
    return comb(n, k) if n >= 0 else (-1)**k * comb(k-1-n, k)


def test(r, p, tau):
    F = coeffs(r, tau)
    f = len(F)-1
    J = f*(p-1)//4
    L = (p-1)//(2*(f+10))
    h = L-L//12
    S = (f+2)*L-1
    D = f*S-f//2
    z = Q(1, 7)
    # Independent input coefficients from the full cyclotomic polynomial.
    c = series(coeffs(r*p, tau), Q(1, 2), 2*J+L)
    b = series(F, Q(1, 2), f*S+3)
    g = series(F, S-Q(1, 2), f*S+3)
    shift = [sum((c[i+l]-(c[i-l] if i >= l else 0))*z**l
                 for l in range(1, L+1)) for i in range(2*J+1)]

    def check(j):
        n = p*j-h
        assert f*S <= n <= 2*J
        intervals = [(p*k-L, L) for k in range(f//2+1) if k != j]
        intervals += [(p*k+1, L) for k in range(f//2+1)]
        intervals += [(p*j-L, L-h), (p*j-h+1, h-1)]
        assert sum(m for a,m in intervals) == S

        def P(x):
            return prod(choose(x-a, m) for a, m in intervals)

        scale = 4**S*P(n)*z**h
        assert scale
        # Direct convolution around zero, including three entries beyond support.
        col = [4**S*g[i]*P(n-i) for i in range(f*S+4)]
        row = [sum(col[j]*b[i-j] for j in range(i+1)) for i in range(f*S+4)]
        assert row[-3:] == [0, 0, 0]
        row = row[:-3]
        assert all(x.denominator == 1 for x in row)
        first = sum(x*shift[n-i] for i,x in enumerate(row))
        second = sum(x*shift[2*J-n+i] for i,x in enumerate(row))
        assert first == scale*b[j]
        assert second == -scale*b[f//2-j]*g[D]
        return (first+second)/scale

    j = (2*J+f*S+2*h)//(2*p)
    k = j+1
    det = b[j]*b[f//2-k]-b[k]*b[f//2-j]
    assert det and check(j)*b[f//2-k]-check(k)*b[f//2-j] == det
    print(r, p, tau, L, h, S, j, k)


if __name__ == "__main__":
    print("r p tau L h S j k")
    for r, p in [(5, 61), (7, 97), (10, 61), (15, 79), (5, 347)]:
        for tau in (-1, 1):
            test(r, p, tau)
