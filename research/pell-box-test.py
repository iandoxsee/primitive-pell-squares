"""Small exact regressions for the Pell box argument. Python 3.10+, no dependencies."""
from itertools import product
from math import gcd, prod
from fractions import Fraction


def prime(p):
    return p >= 2 and all(p % j for j in range(2, int(p**0.5) + 1))


def periods():
    for ell in range(17, 600, 8):
        if not prime(ell):
            continue
        root = next(z for z in range(ell) if z*z % ell == 2)
        alpha = 1 + root
        for R in range(5, ell):
            s, rem = divmod(ell-1, R)
            if not rem and prime(R) and R**5 > ell**3 and pow(alpha, s, ell) != 1:
                yield ell, s, R, root


def check(ell, s, R, root, a, r):
    alpha = 1 + root
    zeta = pow(alpha, s*pow(s, -1, R), ell)
    gamma = alpha*pow(zeta, -1, ell) % ell
    assert zeta != 1 and pow(zeta, R, ell) == pow(gamma, s, ell) == 1
    T = next(t for t in range(3, R, 2) if prime(t) and gcd(t, s*a) == 1)
    ds = [a//d for d in range(1, a+1) if a % d == 0 and
          all(d % (p*p) for p in range(2, d+1))]
    pair = [0, 1]
    for _ in range(ell-1):
        pair.append((pair[-2]+2*pair[-1]) % ell)
    assert pair[-2:] == [0, 1]
    signs = [pow(v, (ell-1)//2, ell) for v in pair[:-2]]

    def local(h, x):
        indices = [1]
        for u, v in zip(h, x):
            n = u+s*((v-u)*pow(s, -1, R) % R)
            indices += [j*n % (ell-1) for j in indices]
        return prod(signs[d*j % (ell-1)] for d in ds for j in indices) % ell

    def target(h, z):
        A = pow(gamma, prod(h), ell)
        b = (-1)**prod(h)
        ans = 1
        for mask in product((1, T), repeat=r):
            t = A*pow(zeta, z*prod(mask), ell) % ell
            for d in ds:
                v = (pow(t, d, ell) - b**d*pow(t, -d, ell))*pow(2*root, -1, ell)
                ans *= pow(v, (ell-1)//2, ell)
        return ans % ell

    tests = 0
    for h in product(range(s), repeat=r):
        f = {x: local(h, x) for x in product(range(1, R), repeat=r)}
        target_sign = {z: target(h, z) for z in range(1, R)}
        assert set(f.values()) <= {1, ell-1}
        for x in f:
            shifted = prod(f[tuple(u*v % R for u, v in zip(x, mask))]
                           for mask in product((1, T), repeat=r))
            assert shifted % ell == target_sign[prod(x) % R]
            tests += 1
        negatives = sum(v != 1 for v in target_sign.values())
        # A constant sign multiplier cancels from the shifted product.
        for sign in (1, ell-1):
            bad = sum(v != sign for v in f.values())
            assert Fraction(bad, len(f))*2**r >= Fraction(negatives, R-1)
    return tests


def main():
    # Extra three-variable identity below the asymptotic period threshold.
    tests, rows = check(41, 8, 5, 17, 2, 3), 1
    for ell, s, R, root in periods():
        if R <= 12:
            continue
        for a in (1, 2, 6, 9, 12):
            for r in (1, 2, 3):
                if (ell-1)**r > 160000:
                    continue
                tests += check(ell, s, R, root, a, r)
                rows += 1
    print(rows, "cases,", tests, "residue tuples")


if __name__ == "__main__":
    main()
