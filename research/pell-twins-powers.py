"""A separate twin-prime check with repeated prime factors. Python 3.10+, no packages."""
from math import gcd


def primes(limit):
    sieve = bytearray([1]) * (limit+1)
    for p in range(2, limit+1):
        if sieve[p]:
            yield p
            for j in range(p*p, limit+1, p):
                sieve[j] = 0


def period(ell):
    return ell-1 if ell % 8 in (1, 7) else 2*(ell+1)


def table(ell):
    a, b = 0, 1
    row = []
    for _ in range(period(ell)):
        row.append(a)
        a, b = b, (a+2*b) % ell
    assert (a, b) == (0, 1)
    return row


def negative(n, v, ell, row):
    p, q = n-1, n+1
    h = len(row)
    z = row[v % h]*row[v*p % h]*row[v*q % h]*row[v*p*q % h]
    return pow(z, ell//2, ell) == ell-1


def survivors(candidates, ell):
    row = table(ell)
    return [(n, repeat) for n, repeat in candidates
            if not negative(n, n-1 if repeat else 1, ell, row)]


def main():
    limit = 2417
    ps = list(primes(3000000))[1:]
    small = set(primes(limit+2))
    tests = 0
    for p in sorted(small):
        q = p+2
        if p > limit or q not in small:
            continue
        # All first/second exponent tests plus all v<64.
        values = {1, p, q}
        i = 1
        while i < 64:
            v = i
            while v < 64:
                values.add(v)
                v *= q
            i *= p
        for v in values:
            assert any(negative(p+1, v, ell, table(ell)) for ell in ps[:100])
            tests += 1
    print(tests, "small tests")

    M = 55440
    T = 4*M
    pairs = [(n, e) for n in range(0, T, 6) if gcd(n*n-1, T) == 1 for e in (0, 1)]
    for ell in ps:
        if T % period(ell) == 0:
            pairs = survivors(pairs, ell)
    assert pairs == [(n, e) for n in range(0, T, M) for e in (0, 1)]
    print(len(pairs), "base survivors")

    count = 0
    for r in ps:
        if r <= 11:
            continue
        if r > limit:
            break
        pairs = [(n, e) for n in range(0, M*r, M) if (n*n-1) % r for e in (0, 1)]
        for ell in ps:
            h = period(ell)
            if h % r or (M*r) % h:
                continue
            pairs = survivors(pairs, ell)
            count += 1
            if len(pairs) == 2:
                break
        assert pairs == [(0, 0), (0, 1)], (r, pairs[:5])
        M *= r
    print(count, "lift tables")
    print("modulus digits", len(str(M)))
    assert M > 10**1000 + 1


if __name__ == "__main__":
    main()
