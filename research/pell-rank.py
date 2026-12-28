"""Optional checks of pell-rank.md, Python 3.10+, no dependencies.
The equality of the Pell signs and the floor sum is a separate input.
Run without -O. An optional argument changes the prime bound.
"""
from math import gcd, isqrt
import sys

if not __debug__:
    raise RuntimeError("Run without -O")

def primes(bound):
    ok = bytearray([1])*(bound+1)
    for p in range(2,bound+1):
        if ok[p]:
            yield p
            if p*p<=bound:
                ok[p*p::p] = bytes((bound-p*p)//p+1)

def generator(p):
    n = p-1
    factors = []
    for r in range(2,isqrt(n)+1):
        if n%r==0:
            factors.append(r)
            while n%r==0:
                n //= r
    if n>1:
        factors.append(n)
    return next(g for g in range(2,p)
                if all(pow(g,(p-1)//r,p)!=1 for r in factors))

def degree_gcd(a,b):
    # Polynomials over F_2 as bit strings, coefficient of 1 at bit zero.
    while b:
        if a.bit_length()<b.bit_length():
            a,b = b,a
            continue
        a ^= b<<(a.bit_length()-b.bit_length())
    return a.bit_length()-1

def data(p):
    m = (p-1)//2
    g = generator(p)
    x = 1
    bits = bytearray((m+7)//8)
    for i in range(m):
        if x<=m:
            bits[i//8] |= 1<<(i%8)
        if x==2 or x==p-2:
            h = gcd(m,3*i)
        x = x*g%p
    assert x==p-1
    c = int.from_bytes(bits,'little')
    # Last bit of the full C is the complement of bit m-1.
    d = ((c^(c<<1))&((1<<m)-1)) ^ (1^(c>>(m-1)))
    assert d.bit_count()%2
    delta = degree_gcd(d,(1<<m)+1)
    return g,d,delta,h

def short_check(p,g,d,delta,h):
    m = (p-1)//2
    def floor_sign(t):
        return sum(1+32*i*t//p+64*i*t//p+128*i*t//p
                   for i in range(p//8+1,3*p//8+1))%2
    # Literal vectors in the full group G, ordered by powers of g.
    a = [pow(g,i,p) for i in range(2*m)]
    c = [int(x<=m) for x in a]
    f = [floor_sign(t) for t in a]
    assert all((f[i]^f[i+m])==int(p%8 in (3,5)) for i in range(m))
    e = [f[i]^f[i-2] for i in range(m)]
    assert e==[f[i+m]^f[i+m-2] for i in range(m)]
    v = [c[i]^c[i-1] for i in range(m)]
    assert d==sum(t<<i for i,t in enumerate(v))
    w = [sum(v[j]*v[j-i] for j in range(m))%2 for i in range(m)]
    k = a.index(2)
    assert h==gcd(m,3*k)
    assert all(e[i]==w[(i-1+2*k)%m]^w[(i-1+5*k)%m] for i in range(m))
    rank = m-degree_gcd(sum(t<<i for i,t in enumerate(e)),(1<<m)+1)
    assert rank>=m-2*delta-h

def run(bound):
    count = deficient = direct = 0
    missed = []
    largest = (0,0)
    for p in primes(bound):
        if p<=7:
            continue
        g,d,delta,h = data(p)
        m = (p-1)//2
        if p<=199:
            short_check(p,g,d,delta,h)
            direct += 1
        count += 1
        deficient += delta!=0
        largest = max(largest,(delta,p))
        r = 2 if p%8==1 else 3
        if r*(m-2*delta-h)<=m:
            missed.append(p)
    print("Primes above 7 through",bound,"tested",count)
    print("Literal small vector checks",direct)
    print("Positive signature deficiency",deficient)
    print("Largest (deficiency, prime)",largest)
    print("Unresolved by the rank inequality",missed)

if __name__=="__main__":
    run(int(sys.argv[1]) if len(sys.argv)>1 else 10000)
