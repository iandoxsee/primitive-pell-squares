"""Independent arithmetic checks for even-review.md. Python 3.10+, standard library."""
from fractions import Fraction as Q
from functools import cache
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def exceptional_pair():
    for p, period, sign, tests in (
        (13, 14, -1, {3: 7, 5: 11}),
        (71, 70, 1, {15: 28}),
        (83, 84, -1, {57: 19}),
    ):
        assert all(p % d for d in range(2, isqrt(p) + 1))
        x = [1, 1]
        for _ in range(max(period, max(tests) * 15)):
            x.append((2*x[-1] + x[-2]) % p)
        assert x[period:period+2] == [sign % p]*2
        squares = {a*a % p for a in range(p)}
        for w, value in tests.items():
            row = [x[k*w] for k in (1, 3, 5, 15)]
            assert prod(row) % p == value and value not in squares
            print("p, w, factors, product:", p, w, row, value)
    assert [t for t in range(70) if t % 2 and t % 5 == 0 and t % 7 == 1] == [15]
    assert [t for t in range(6) if 3**t % 7 in (1, 6)] == [0, 3]
    assert (-27) % 84 == 57**2 % 84 == 57
    x = [1, 1]
    for _ in range(14):
        x.append(2*x[-1] + x[-2])
    assert x[15] == 31**2 * x[3] * x[5]


def jacobi(a, n):
    assert n > 0 and n % 2
    result = 1
    while n > 1:
        a %= n
        assert a
        while not a % 2:
            a //= 2
            if n % 8 in (3, 5):
                result *= -1
        if a % 4 == n % 4 == 3:
            result *= -1
        a, n = n, a
    return result


def signed(m):
    return m if m % 4 == 1 else -m


@cache
def pell(k):
    """Return X_k and P_k by multiplication in Z[sqrt(2)]."""
    if k < 0:
        x, p = pell(-k)
        factor = (-1)**(-k)
        return factor*x, -factor*p
    if k == 0:
        return 1, 0
    x, p = pell(k//2)
    x, p = x*x + 2*p*p, 2*x*p
    return (x+2*p, x+p) if k % 2 else (x, p)


def symbol(m, t, v):
    """Test alpha^A_m - zeta^v against alpha^(8t) - zeta in the real quadratic subfield."""
    x, _ = pell(8*t)
    n = 2*x*x - 1
    base = 1 + 2*x
    return jacobi(pow(base, signed(m), n) - pow(base, 8*t*v, n), n)


def reduced(x):
    return x.numerator * pow(x.denominator, -1, 4) % 4


@cache
def s(x, m):
    """Defining finite sum, with zero sawtooth at an integer."""
    return Q(sum((2*i-m)*(2*(x*i % m)-m) for i in range(1, m) if x*i % m), 4*m*m)


def ordinary_signs():
    total = 0
    for m in range(1, 80, 2):
        for t in range(-12, 13):
            j = signed(m)
            companion = symbol(m, t, 0)
            both = symbol(m, t, j) * symbol(m, -t, j)
            assert companion == symbol(abs(j+16*t), t, 2)
            for a in (-7, -3, 1, 5, 2-j):
                assert both == symbol(abs(j+8*a*t), t, 2) * symbol(abs(j-8*a*t), -t, 2)
            g = gcd(t, m)
            r, y = m//g, t//signed(g)
            e = int(r % 8 in (3, 5))
            correction = Q(r*r-1, 24) - e
            assert reduced(correction) == 2*(signed(r)//8) % 4
            u = [s((4*y*2**i) % r, r) for i in range(4)]
            assert 1-companion == reduced(r*(u[3]-u[2]+u[1]-u[0]) + correction)
            assert 1-both == reduced(r*(u[2]-u[0]))
            total += 1
    print("Companion and opposite-position cases:", total)


def high_signs():
    total = nonunits = 0
    for b in range(3, 74, 2):
        modulus = pell(b)[1]
        u = (signed(b)-1)//2
        imag = -pell(u+1)[1]*pow(pell(u)[1], -1, modulus) % modulus
        assert (imag*imag+1) % modulus == 0
        for j in range(-43, 46, 4):
            for h in (2, 4, 8, 32):
                e = (-1)**int(j % 8 == 5)
                y = e * (-1 if h == 2 else 1) * h*j*pow(8, -1, b) % b
                actual = jacobi(1+e*2*imag*pell(h*j)[1], modulus)
                assert actual == symbol(b, y, 2)
                delta = (-1)**int((b//gcd(j,b)) % 8 in (3, 5))
                assert symbol(b, -y, 2) == actual*delta
                total += 1
                nonunits += gcd(j, b) > 1
    print("Higher-power signs:", total, "including nonunits:", nonunits)


def reciprocity(x, m):
    """Dedekind sum at a possibly nonunit numerator."""
    g = gcd(x, m)
    x, m = (x//g) % (m//g), m//g
    acc = Q()
    sign = 1
    while x:
        acc += sign * Q(x*x + m*m + 1 - 3*x*m, 12*x*m)
        x, m = m % x, x
        sign = -sign
    return acc


def paired_lifts():
    total = nonunits = 0
    for primes in ((3,5), (3,7), (5,7), (3,5,7)):
        n = prod(primes)
        divisors = [(m, (-1)**sum(m % p != 0 for p in primes))
                    for m in range(1, n+1) if n % m == 0]
        units = [i for i in range(n) if gcd(i, n) == 1]
        D = [Q(sum((2*(i*t % n)-n)*(2*i-n) for i in units if i*t % n), 4*n)
             for t in range(n)]
        for t in range(n):
            second = 2*D[t]-D[2*t % n]-D[t*pow(2, -1, n) % n]
            for a in range(3, 7):
                precision = 2**(a+4)
                accum = Q()
                bits = 0
                for y in range(1, 2**(a-1), 2):
                    b = y + precision*((t-y)*pow(precision, -1, n) % n)
                    bp = -y + precision*(1+((t+y)*pow(precision, -1, n) - 1) % n)
                    assert (b+bp) % precision == 0 and b % n == bp % n == t
                    for m, mu in divisors:
                        g = gcd(m, t)
                        X = 2**(a-3)*(m//g)
                        pair = Q()
                        correction = Q()
                        for z in (b, bp):
                            r = z//g
                            pair += reciprocity(z, 8*X*g)-reciprocity(z, X*g)
                            correction += Q(7,12)*(Q(X,r)-Q(r*r+1, 8*X*r))
                        assert reduced(correction) == 0
                        # An independent direct crossing count for a sample of small lifts.
                        if bp < 600 and b < 600:
                            crossing = 0
                            for z in (b, bp):
                                r = z//g
                                for factor, sign in ((1,1),(8,-1)):
                                    crossing += sign * sum((factor*X*i % r) > r//2
                                                           for i in range(1, r//2+1))
                            assert reduced(pair) == crossing % 4
                        assert reduced(pair) in (0, 2)
                        bits ^= reduced(pair)//2
                        accum += mu*pair
                assert 7*second == n*accum
                assert reduced(second) == 2*bits
                total += 1
                nonunits += gcd(t, n) > 1
    print("Paired-lift aggregates:", total, "including nonunits:", nonunits)


if __name__ == "__main__":
    exceptional_pair()
    ordinary_signs()
    high_signs()
    paired_lifts()
