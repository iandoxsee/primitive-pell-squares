"""Optional checks for pell-doubling.md. Python 3.10+, no dependencies."""
from math import gcd
from fractions import Fraction
from functools import lru_cache
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def saw(x,m):
    """2m times the sawtooth."""
    a=x%m
    return 2*a-m if a else 0

@lru_cache(None)
def ded(a,m):
    return Fraction(sum(saw(x,m)*saw(a*x,m) for x in range(1,m)),4*m*m)

def path(a,c):
    result=[]
    while c>1:
        result.append((a,c))
        v=(-pow(a,-1,c))%c
        a,c=(a*v+1)//c,v
    return [(1,0),(a,c)]+result[::-1]

def refine(P):
    result=[P[0]]
    for (a,c),(b,d) in zip(P,P[1:]):
        if a%2==b%2==1:
            result.append((a+b,c+d))
        result.append((b,d))
    return result

def halve(P):
    return [(a,2*c) if a%2 else (a//2,c) for a,c in P]

def check(*primes):
    n,f = 1,1
    terms = [(1,(-1)**len(primes))]
    for p in primes:
        n *= p
        f *= p-1
        terms += [(r*p,-sign) for r,sign in terms]
    units=[x for x in range(n) if gcd(x,n)==1]
    @lru_cache(None)
    def D(c,d):
        return Fraction(sum(saw(c*x,n)*saw(d*x,n) for x in units),4*n)
    def Y(P):
        assert P[0]==(1,0)
        assert all(a*d-c*b==1 for (a,c),(b,d) in zip(P,P[1:]))
        return sum(D(c%n,d%n) for (a,c),(b,d) in zip(P,P[1:]))
    def R(a,c):
        return -12*(sum(sign*ded(a,c//r) for r,sign in terms)-f*ded(a,c))
    count=0
    for c in [n,2*n]:
        for a in range(1,22,2):
            if gcd(a,c)>1:
                continue
            raw=path(a,c)
            P=refine(raw)
            H=halve(P)
            for E in [raw,P,H]:
                b,d=E[-1]
                y=Y(E)
                r=R(b,d)
                assert d%n==r%1==0 and y.denominator%2
                # 12 times the path congruence in the 2-local rationals.
                # Values y may have denominator 3. After multiplying by 12
                # use 16, since 3 is invertible in this ring.
                assert (12*y+n*r-3*n*f*(len(E)-2))%16==0
                count+=1
            assert (12*(Y(P)-Y(H))+n*(R(a,c)-R(a,2*c)))%16==0
    # Directly locate a changed value at doubling for these examples.
    assert any((D(t,1)-D(2*t,1))%4 for t in range(1,n))
    return count

if __name__=="__main__":
    pairs=[(7,23),(7,17),(17,41),(7,31),(17,31),(23,31)]
    extras=[(3,5,7),(3,5,11),(3,5,7,11)]
    print("Additional path checks",sum(check(*factors) for factors in extras))
    print("Pairs",len(pairs),"path checks",sum(check(*pair) for pair in pairs))
