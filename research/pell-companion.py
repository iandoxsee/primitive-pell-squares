"""Finite proof for the small v branch of pell-companion.md. Python 3.10+."""
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def primes(limit):
    sieve = bytearray([1])*(limit+1)
    for i in range(2, isqrt(limit)+1):
        if sieve[i]:
            for j in range(i*i, limit+1, i):
                sieve[j] = 0
    return [i for i in range(3, limit+1, 2) if sieve[i]]


odd_primes = primes(200000)


def prime(p):
    assert 2 < p < 40000000 and p%2
    for d in odd_primes:
        if d*d > p:
            return True
        if p%d == 0:
            return False
    raise AssertionError("Incomplete prime list")


def x_mod(n, p):
    """Track X_j, X_(j+1), (-1)^j by doubling."""
    a,b,e = 1,1,1
    for bit in bin(n)[2:]:
        m = (2*a*b-e)%p
        if bit == '0':
            a,b,e = (2*a*a-e)%p, m, 1
        else:
            a,b,e = m, (2*b*b+e)%p, -1
    return a


def period(p):
    return p-1 if p%8 in (1,7) else 2*(p+1)


def initial(v):
    M = 55440
    N = 13860 if v==16 else 27720
    allowed = {1} if v%2 else {1,N-1}
    candidates = list(range(1,M,2))
    for p in odd_primes:
        if M*v%period(p):
            continue
        a = x_mod(v,p)
        if not a:
            continue
        candidates = [t for t in candidates
                      if pow(a*x_mod(v*t,p),(p-1)//2,p)!=p-1]
        if all(t%N in allowed for t in candidates):
            assert 1 in candidates
            return N
    raise AssertionError(("Initial failure", v, candidates[:10]))


def lift(r, moduli):
    # Track nonzero differences q-1 modulo r for each v.
    alive = {v:list(range(1,r)) for v in moduli}
    for k in range(2,5000,2):
        if not any(moduli[v]%k==0 for v in alive):
            continue
        assert k%r
        inv = pow(k,-1,r)
        periods = [k*r]
        if r<=63:
            periods.append(k*r*r)
        for y in periods:
            for p in [y+1,y-1,2*y+1]:
                if not prime(p):
                    continue
                for v in list(alive):
                    if moduli[v]%k:
                        continue
                    factor = 2 if p%8==1 else 1
                    if factor*v*k*r%period(p):
                        continue
                    a = x_mod(v,p)
                    if not a:
                        continue
                    kept = []
                    for delta in alive[v]:
                        j = 1+k*(delta*inv%r)
                        if pow(a*x_mod(v*j,p),(p-1)//2,p)!=p-1:
                            kept.append(delta)
                    if kept:
                        alive[v] = kept
                    else:
                        del alive[v]
        if not alive:
            return
    raise AssertionError(("Lift failure", r, list(alive)[:10]))


def verify():
    moduli = {v:initial(v) for v in range(1,64)}
    print("Initial moduli", sorted(set(moduli.values())), flush=True)
    count = 0
    for r in odd_primes:
        if r<13:
            continue
        if r>900:
            break
        assert all(m%r for m in moduli.values())
        lift(r,moduli)
        moduli = {v:m*r for v,m in moduli.items()}
        count += 1
    assert min(moduli.values()) > 2**1200
    print("Lifting primes", count)
    print("Minimum final bit length", min(moduli.values()).bit_length())


if __name__=="__main__":
    verify()
