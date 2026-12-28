"""Optional arithmetic checks for pell-high.md, Python 3.10+, no dependencies."""
from fractions import Fraction
from functools import lru_cache
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

def signed(x):
    return x if x%4==1 else -x

def floor_sum(n,m,a):
    # Sum floor(a*i/m), 0<=i<n, by Euclidean division.
    result=b=0
    while n:
        result+=n*(n-1)//2*(a//m)+n*(b//m)
        a%=m
        b%=m
        n,b=divmod(a*n+b,m)
        m,a=a,m
    return result

def crossings(m,x):
    x%=m
    c=(m+1)//2
    return floor_sum(c,m,2*x)-2*floor_sum(c,m,x)

def bit(b,h,m):
    # Reduce the sign at h*A_m/8 modulo b to a unit position.
    g=gcd(b,m)
    r=b//g
    t=h*signed(m//g)*pow(8,-1,r)%r
    v=crossings(r,4*t)-crossings(r,32*t)+2*(r%8==3)-(r%8 in (3,5))
    assert v%2==0
    return v//2%2

@lru_cache(100000)
def ded(x,m):
    if x==0:
        return Fraction(0)
    if x>=m:
        return ded(x%m,m)
    g=gcd(x,m)
    if g>1:
        return ded(x//g,m//g)
    return Fraction(x*x+m*m+1-3*x*m,12*x*m)-ded(m%x,x)

def mod4(x):
    return x.numerator*pow(x.denominator,-1,4)%4

def check(primes,a):
    n=prod(primes)
    w=primes[0]**2*primes[-1]
    ds=[(m,(-1)**sum((n//m)%p==0 for p in primes))
        for m in range(1,n+1) if n%m==0]
    h=1<<(a-2)
    units=[j for j in range(1,n) if gcd(j,n)==1]
    saw=[0]+[2*i-n for i in range(1,n)]
    D=[Fraction(sum(saw[i]*saw[t*i%n] for i in units),4*n) for t in range(n)]
    changes=0
    precision=1<<(a+4)
    def lift(t,u):
        return t+n*((u-t)*pow(n,-1,precision)%precision)
    for t in range(n):
        total=0
        for u in range(1,1<<(a-1),2):
            b1,b2=lift(t,u),lift(t,-u)
            bits=0
            transfer=Fraction(0)
            for m,mu in ds:
                for b in [b1,b2]:
                    val=bit(b,h,m)
                    assert val==bit(w*b,h,w*m)
                    bits^=val
                    transfer+=mu*(ded(b,m<<(a-3))-ded(b,m<<a))
            assert mod4(transfer)==2*bits
            total^=bits
        assert mod4(2*D[t]-D[2*t%n]-D[t*pow(2,-1,n)%n])==2*total
        changes+=total
    return changes

if __name__=='__main__':
    for ps in [(3,5),(3,7),(5,7),(3,5,7),(3,5,7,11)]:
        changes=[check(ps,a) for a in range(3,8 if len(ps)<4 else 5)]
        assert len(set(changes))==1
        print(prod(ps),"exponents tested",len(changes),"changes",changes[0])
