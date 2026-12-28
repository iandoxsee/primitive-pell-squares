"""Optional checks for pell-reciprocal.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from math import isqrt
from sys import argv

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def reciprocal(q):
    """Assume q is an odd prime. Return whether the theorem applies."""
    n = (q-1)//((q-1)&(1-q))
    x = 1%n
    while True:
        if x==(-1)%n:
            return True
        x = 2*x%n
        if x==1:
            return False

def constants():
    # Rational bounds for q > 10^7. No floating point is used.
    L,H = F(314,100),F(22,7)
    a,b = L/16,H/16
    c_low = (1-b*b/2)/b
    c_high = (1-a*a/2+a**4/24)/(a-a**3/6)
    lo,hi,other = F(45,100),F(46,100),F(36,100)
    assert lo < 2*c_low/(7*H) and 2*c_high/(7*L)<hi
    assert 32/(15*L**2)<other and 7*hi/9<other
    eps,minimum = F(6,1000),F(998,1000)
    assert 56*(F(1,3162*3)+F(1,10**7))<eps
    assert 1-H**2*100**2/(6*10**7)>minimum
    for dim,threshold in [(1,F(40,100)),(2,F(18,100))]:
        assert lo**dim-eps>threshold
        assert (other*hi**(dim-1)+eps)/minimum<threshold
        assert (hi**dim/10+eps)/(2/H)**dim<threshold
    assert L**2/(2*32**4)>F(16,10**7)
    print("Rational estimates checked")

def checks(limit):
    primes = bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if primes[p]:
            for n in range(p*p,limit+1,p):
                primes[n] = 0
    counts = [0,0]
    # Instead of walking all powers of 2 for each q, classify the prime
    # divisors of odd n by the valuation of the order of 2.
    types = [set() for _ in range(limit//2+1)]
    for p in range(3,len(types),2):
        if not primes[p]:
            continue
        v = 0
        x = pow(2,(p-1)//((p-1)&(1-p)),p)
        while x!=1:
            v += 1
            x = x*x%p
        for n in range(p,len(types),p):
            types[n].add(v)
    for q in range(11,limit+1,2):
        if not primes[q]:
            continue
        n = (q-1)//((q-1)&(1-q))
        ok = len(types[n])<=1 and 0 not in types[n]
        if q<2000:
            assert ok==reciprocal(q)
        counts[int(ok)] += 1
    print("Reciprocal condition through",limit,counts[1],"of",sum(counts))

if __name__=="__main__":
    if len(argv)==1:
        constants()
        checks(100000)
    else:
        for arg in argv[1:]:
            print(arg,reciprocal(int(arg)))
