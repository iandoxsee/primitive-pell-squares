"""Independent finite checks for the associated Pell quotient proof.

Run with python3 check-sparse.py for the original ranges, or append
--short for the reduced proof in sparse-review.md. Standard library only.
No imports from the project. All exclusions use prime fields and Euler's
criterion or explicitly tabulated squares. Periods are checked on the
sequences used, with no assumption that the period guesses are valid.
"""
from argparse import ArgumentParser
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def sieve(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[0] = prime[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((limit-p*p)//p + 1)
    return prime


def period_table(p):
    a, b = 1, 1
    terms = []
    while True:
        terms.append(a)
        a, b = b, (2*b+a) % p
        if (a, b) == (1, 1):
            break
    squares = {i*i % p for i in range(p//2+1)}
    return [0 if t == 0 else 1 if t in squares else -1 for t in terms]


def direct(prime):
    tables = [period_table(p) for p in range(3, 158, 2) if prime[p]]
    count = 0
    for v in range(64, 1023):
        for q in range(v+1+v%2, 1024, 2):
            assert any(c[v % len(c)]*c[v*q % len(c)] == -1 for c in tables)
            count += 1
    assert count == 230400
    print(count, "direct cases passed", flush=True)


def start(prime, vmax):
    B = 55440
    mod = {v: 13860 if v == 16 else 27720 for v in range(1, vmax+1)}
    active = {v: [q for q in range(1, B, 2)
                  if q % m != 1 and (v % 2 or q % m != m-1)]
              for v, m in mod.items()}
    for p in range(3, 200000, 2):
        if not active:
            break
        # Only a search heuristic. The actual period D is checked below.
        if not prime[p] or not any(B*v % (p-1) == 0 or B*v % (p+1) == 0
                                   for v in active):
            continue
        c = period_table(p)
        D = len(c)
        for v in list(active):
            if B*v % D or c[v % D] == 0:
                continue
            active[v] = [q for q in active[v] if c[v*q % D] != -c[v % D]]
            if not active[v]:
                del active[v]
    assert not active, active.keys()
    print(len(mod), "starting implications passed", flush=True)
    return mod


def lift(prime, mod, rmax):
    # X_n + sqrt(2) P_n = (1+sqrt(2))^n, computed exactly up to n=5000.
    X, P = [1], [0]
    for n in range(5000):
        X.append(X[n]+2*P[n])
        P.append(X[n]+P[n])
    stages = 0
    for r in range(13, rmax+1, 2):
        if not prime[r]:
            continue
        assert all(M % r for M in mod.values())
        live = {v: set(range(1, r)) for v in mod}
        for k in range(2, 5000, 2):
            if not live:
                break
            if not any(mod[v] % k == 0 for v in live):
                continue
            assert k % r
            for h in ([k*r, k*r*r] if r <= 63 else [k*r]):
                for p in [h-1, h+1, 2*h+1]:
                    if not prime[p]:
                        continue
                    # Compute X_(kv), P_(kv) for successive v in F_p.
                    a, b = X[k] % p, P[k] % p
                    u, w = 1, 0
                    for v in mod:
                        u, w = (a*u+2*b*w) % p, (b*u+a*w) % p
                        if v not in live or mod[v] % k:
                            continue
                        # t -> X_(v+vkt). The step vk is even.
                        first = X[v] % p
                        if not first:
                            continue
                        second = (X[v]*u+2*P[v]*w) % p
                        seq = [first, second]
                        for _ in range(r):
                            seq.append((2*u*seq[-1]-seq[-2]) % p)
                        if seq[-2:] != seq[:2] and not (
                                p % 4 == 1 and seq[-2:] == [-first % p, -second % p]):
                            continue
                        # The certified (signed) period r also holds backwards.
                        inv = pow(k, -1, r)
                        live[v] = {d for d in live[v] if
                                   pow(first*seq[d*inv % r], (p-1)//2, p) != p-1}
                        if not live[v]:
                            del live[v]
        assert not live, (r, live.keys())
        mod = {v: M*r for v, M in mod.items()}
        stages += len(mod)
    assert (stages, min(mod.values()).bit_length()) in [(9387, 1244), (1326, 354)]
    assert min(mod.values()) > 2**(350 if rmax == 263 else 1200)
    print(stages, "lifting stages passed")
    print("Least modulus has", min(mod.values()).bit_length(), "bits")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--short", action="store_true", help="use the reduced proof")
    short = parser.parse_args().short
    prime = sieve(40000000)
    if short:
        lift(prime, start(prime, 26), 263)
    else:
        direct(prime)
        lift(prime, start(prime, 63), 900)
