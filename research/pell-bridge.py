"""Optional checks for pell-bridge.md, Python 3.10+. No dependencies."""
from math import gcd, isqrt
from functools import lru_cache
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")


def subgroup(n):
    a, values = 1, set()
    while a not in values:
        values.update([a, n-a])
        a = 8*a % n
    return values


def criterion(n):
    group = subgroup(n)
    return min((u for u in group if (1-u)%n in group), default=None)


def check_sums(p,q):
    n = p*q
    units = [i for i in range(n) if gcd(i,n)==1]

    def saw(i):
        a = i%n
        return 2*a-n if a else 0

    # Normalize the two pairs separately modulo each prime. The sentinel
    # r denotes infinity on the projective line modulo r.
    def pair(x,y):
        return ((x if x<p else 1)*q*pow(q,-1,p) +
                (y if y<q else 1)*p*pow(p,-1,q))%n, (
                 (x<p)*q*pow(q,-1,p) + (y<q)*p*pow(p,-1,q))%n

    @lru_cache(None)
    def D(x,y):
        a,b = pair(x,y)
        s = sum(saw(i*a)*saw(i*b) for i in units)
        assert s%(4*n)==0
        return s//(4*n)

    def proj(a,b,r):
        assert a%r or b%r
        return a*pow(b,-1,r)%r if b%r else r

    def d(a,b):
        return D(proj(a,b,p),proj(a,b,q))

    def j(a,b):
        z = d(a,b)-d(a,2*b)
        assert z%2==0
        return z//2%2

    change = False
    for x in range(p+1):
        for y in range(q+1):
            a,b = pair(x,y)
            change |= bool(j(a,b))
            assert j(a,b)==j(-a,b)
            assert j(b,a)==j(2*a,b)
            if a and b and a!=b:
                assert j(a,b)^j(b,a)^j(a-b,b)^j(a-b,a)==0
    assert change


def nullity(p,q):
    # Test the abstract homogeneous equations. On the full projective
    # product they need no knowledge of the actual sawtooth sums.
    basis = {}

    def add(row):
        while row:
            k = row.bit_length()
            if k not in basis:
                basis[k] = row
                return
            row ^= basis[k]

    def inverse(t,r):
        return r if t==0 else 0 if t==r else pow(t,-1,r)

    def shift(t,r,a,b):
        return r if t==r else (a*t+b)%r

    for x in range(p+1):
        for y in range(q+1):
            def bit(a=1,b=0,inv=False):
                i = inverse(x,p) if inv else x
                k = inverse(y,q) if inv else y
                return 1 << (shift(i,p,a,b)*(q+1)+shift(k,q,a,b))
            add(bit() ^ bit(-1))
            add(bit() ^ bit(2) ^ bit(4))
            add(bit(2) ^ bit(inv=True))
            if (x,y) in [(0,0),(p,q),(0,q),(p,0)]:
                add(bit())
            if (x,y) not in [(0,0),(p,q),(1,1)]:
                add(bit() ^ bit(inv=True) ^ bit(b=-1) ^ bit(b=-1,inv=True))
    return (p+1)*(q+1)-len(basis)


def check_three(q):
    # Section 5. Test the inhomogeneous identities on actual T values,
    # without assuming a hypothetical square. The actual error bit is
    # computed from T, so it need not equal the proposed unit indicator.
    n = 3*q

    @lru_cache(None)
    def B(m,t):
        return Fraction(sum((2*i-m)*(2*(i*t%m)-m) for i in range(1,m)),4*m)+Fraction(m-1,4)

    def reduce4(x):
        return x.numerator*pow(x.denominator,-1,4)%4

    def val(a,b):
        if not a%n or not b%n:
            return 0
        if gcd(b,n)!=1:
            if gcd(a,n)!=1:
                return (q-1)//2
            return val(b,a)
        t = a*pow(b,-1,n)%n
        for p in (3,q):
            if t%p==0:
                return reduce4(p*B(n//p,t//p)-B(n//p,t))
        return reduce4(B(n,t)-B(3,t)-B(q,t))

    def j(a,b=1):
        d = val(a,b)-val(a,2*b)
        assert d%2==0
        return d//2%2

    def error(a,b=1):
        return j(a,2*b)^j(a,b)^j(2*a,b)

    assert j(1)==j(2)==0
    assert sum(j(t-1)^j(t+1)^j(t,2) for t in range(1,n,3))%2==0
    for t in range(1,n,3):
        assert (j(t-1)^j(t+1)^j(t,2))==(
            error(t)^error(t+1)^error(t-1)^error(t+1,t)^error(t-1,t))
        u = lambda a: int(gcd(a,n)==1)
        assert (u(t)^(1^u(t))*(u(t+1)^u(t-1)))==1


if __name__=="__main__":
    for q in [5,11,13,19,29,37,43,53,59,61,83,101]:
        check_three(q)
    print("Section 5 checks passed")
    for p,q,u in [(17,73,9),(23,73,65),(73,89,None)]:
        assert criterion(p*q)==u
    for p,q in [(7,17),(7,23),(17,41),(23,31),(17,73)]:
        check_sums(p,q)
    print("Five direct sum tests passed")
    primes = [p for p in range(7,105) if p%8 in (1,7)
              and all(p%i for i in range(2,isqrt(p)+1))]
    count = 0
    for p in primes:
        for q in primes:
            if p<q and criterion(p*q) is None:
                k = nullity(p,q)
                assert k==0
                count += 1
    print("Pairs outside the complementary-pair test",count)
