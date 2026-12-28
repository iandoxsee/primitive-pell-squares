"""Small exact checks and numerical samples for pell-radical.md."""
from math import prod, log, gcd


def divisors(a):
    return [i for i in range(1, a+1) if not a % i]


def primes(a):
    return [i for i in divisors(a) if len(divisors(i)) == 2]


def phi(a):
    return sum(gcd(i, a) == 1 for i in range(a))


def check_polynomial(a, R):
    # Phi_a(X) = Phi_R(X^e). Compare exact coefficients.
    from sympy import Poly, symbols, cyclotomic_poly
    x = symbols("x")
    assert Poly(cyclotomic_poly(a, x), x) == Poly(cyclotomic_poly(R, x**(a//R)), x)


def main():
    from sympy import symbols, cyclotomic_poly, Poly
    x = symbols("x")
    A = [0, 1]
    for _ in range(5000):
        A.append(A[-2]+2*A[-1])
    L = {1: 1}
    for i in range(2, len(A)):
        t = prod(L[d] for d in divisors(i)[:-1])
        assert A[i] % t == 0
        L[i] = A[i]//t
    checks = 0
    for a in range(3, 1001):
        R = prod(primes(a))
        if R == 2:
            R = 4
        e = a//R
        assert R*e == a and phi(a) == e*phi(R)
        if a <= 100:
            check_polynomial(a, R)
        D = 4*phi(R)
        l = log(8*a)
        r, m = D//2-1, D//2+1
        for z in (0, log(L[a]), log(L[a])+100000):
            t = z+D*l
            S = z+9*D*l+(0 if z <= log(L[a]) else D*log(1+z))
            H = S+2*log(4*S)+1
            assert 4+(3*m+2)*log(44*D)+2*log(D)+r*log(D)+t+D*log(2*t) <= S
            assert 10*D*log(32*D) <= S*S
            assert H <= z+10*D*l+(0 if z <= log(L[a]) else (D+2)*log(1+z))
        for q in (5, 7, 11, 13, 29, 43):
            if q <= a or a*q >= len(A):
                continue
            # Evaluate the homogeneous product in Z[sqrt(2)].
            def mul(u, v):
                return (u[0]*v[0]+2*u[1]*v[1], u[0]*v[1]+u[1]*v[0])
            def power(u, n):
                y = (1, 0)
                while n:
                    if n % 2:
                        y = mul(y, u)
                    u = mul(u, u)
                    n //= 2
                return y
            M = e*q
            terms = Poly(cyclotomic_poly(R, x), x).all_coeffs()
            y = [0, 0]
            for i, c in enumerate(terms):
                term = mul(power((1, 1), (len(terms)-1-i)*M), power((1, -1), i*M))
                for j in (0, 1):
                    y[j] += int(c)*term[j]
            assert y == [L[a]*L[a*q], 0]
            checks += 1
    print("998 multipliers, 98 polynomial identities,", checks, "Pell products")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
