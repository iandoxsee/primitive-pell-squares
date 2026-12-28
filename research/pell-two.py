"""Standalone finite check and optional operator tests for pell-two.md."""
from fractions import Fraction
from math import comb, isqrt

if not __debug__:
    raise RuntimeError("Run without -O")


def primes(bound):
    return [p for p in range(3, bound, 2)
            if all(p % d for d in range(3, isqrt(p)+1, 2))]


def x_mod(n, p):
    x, y = 1, 0
    for bit in bin(n)[2:]:
        x, y = (x*x+2*y*y) % p, 2*x*y % p
        if bit == "1":
            x, y = (x+2*y) % p, (x+y) % p
    return x


def check_small():
    tests = primes(1024)
    count, peak = 0, 0
    for q in tests:
        v = 1
        while v < max(64, q):
            j = v
            while j < max(64, q):
                for p in tests:
                    if pow(x_mod(j, p)*x_mod(q*j, p), (p-1)//2, p) == p-1:
                        break
                else:
                    raise AssertionError((q, j))
                peak = max(peak, p)
                count += 1
                j *= q
            v *= 2
    print("Small (q, v) checked", count, "largest test prime", peak)


def check_general_quotients():
    tests = primes(4096)
    count = peak = 0
    for q in range(65, 1024, 2):
        for v in range(64, q):
            for p in tests:
                if pow(x_mod(v, p)*x_mod(q*v, p), (p-1)//2, p)==p-1:
                    break
            else:
                raise AssertionError((q, v))
            count += 1
            peak = max(peak, p)
    print("General quotient cases", count, "largest test prime", peak)


def check_multiplier_base():
    # Recheck the bounded odd primes for the six small multipliers.
    tests = primes(1024)
    count = 0
    for q in primes(50001):
        for v in [1, 2, 4, 8, 16, 32]:
            assert any(pow(x_mod(v, p)*x_mod(q*v, p), (p-1)//2, p)==p-1
                       for p in tests)
            count += 1
    print("Small multiplier base cases", count)


def binom(u, j):
    val = 1
    for i in range(1, j+1):
        val *= Fraction(u-i+1, i)
    return val


def power_coeff(t, j):
    return binom(t, j) if j >= 0 else 0


def check_operator():
    # Compare the proposed row action with P(mu) [x^(n-mu)] F^(S-1/2).
    count = 0
    half = Fraction(1, 2)
    for h in range(1, 6):
        S, n = 4*h, 12*h + 5
        def P(x):
            return binom(x+2*h, 3*h)*binom(2*h-x, h)
        diffs = [P(x) for x in range(S+1)]
        row = [Fraction(0) for _ in range(S+1)]
        for i in range(S+1):
            for j in range(i+1):
                for b in range(S-j+1):
                    d = b+j
                    row[d] += (diffs[0]*binom(half, j)*comb(S-j, b)
                               *comb(n-d, i-j))
            diffs = [v-u for u, v in zip(diffs, diffs[1:])]
        assert all((4**S*a).denominator == 1 for a in row)
        for mu in range(-2*h-1, 2*h+2):
            if abs(mu) <= 2*h:
                assert P(mu) == int(mu == h)
            for eps in (1, -1):
                # Sign substitution x -> eps*x conjugates the operator.
                s = sum(a*eps**d*power_coeff(-half, n-d-mu)*eps**(n-d-mu)
                        for d, a in enumerate(row))
                assert s == P(mu)*power_coeff(S-half, n-mu)*eps**(n-mu)
                count += 1
    print("Operator sample identities", count)


if __name__ == "__main__":
    check_small()
    check_multiplier_base()
    check_general_quotients()
    check_operator()
