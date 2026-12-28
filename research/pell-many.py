"""Arithmetic checks for pell-many.md. Python 3.10+, no dependencies.
Assertions are required. Direct cotangent comparisons are floating-point
sanity checks. All congruences use exact integer or rational arithmetic.
"""
from fractions import Fraction
from functools import cache
from math import fsum, gcd, pi, prod, tan

@cache
def dedekind(t,m):
    # The argument t is reduced and prime to m. The empty sum gives s(0,1).
    return Fraction(sum((2*i-m)*(2*(i*t%m)-m) for i in range(1,m)),4*m*m)

@cache
def sign(m,t):
    # Literal floor formula on units, independent of the Dedekind sums.
    assert gcd(m,t)==1
    return sum(1+32*i*t//m+64*i*t//m+128*i*t//m
               for i in range(m//8+1,3*m//8+1))%2

def signed(a):
    return a if a%4==1 else -a

@cache
def divisors(n):
    return tuple(i for i in range(1,n+1) if n%i==0)

def mod4(x):
    return x.numerator*pow(x.denominator,-1,4)%4

def check(primes):
    n = prod(primes)
    def mu(d):
        return (-1)**sum(d%p==0 for p in primes)
    units = [x for x in range(n) if gcd(x,n)==1]
    f = len(units)
    saw = [0]+[2*x-n for x in range(1,n)]
    cot = [0.0]+[1/tan(pi*x/n) for x in range(1,n)]

    # Canonical representatives (a*u,b) indexed by (a,b,u).
    def key(c,d):
        a,b = gcd(c,n),gcd(d,n)
        assert gcd(a,b)==1
        w = n//(a*b)
        return a,b,c//a*pow(d//b,-1,w)%w
    D,T = {},{}
    for a in divisors(n):
        for b in divisors(n//a):
            w = n//(a*b)
            for u in range(w):
                if gcd(u,w)!=1:continue
                h = (a,b,u)
                # When w=1 the representative u=0 must be lifted.
                U = next(x for x in range(u,n+1,w) if gcd(x,n)==1)
                c,d = a*U,b
                assert key(c,d)==h
                D[h] = Fraction(sum(saw[c*x%n]*saw[d*x%n] for x in units),4*n)
                cot_value = (f+fsum(cot[c*x%n]*cot[d*x%n] for x in units))/4
                dsum,tsum = Fraction(),Fraction(f,4)
                for A in divisors(a):
                    for B in divisors(b):
                        for m in divisors(w):
                            t = a//A*U*pow(b//B,-1,m)%m
                            term = mu(n//(A*B*m))*dedekind(t,m)
                            dsum += n*term
                            tsum += A*B*m*term
                assert D[h]==dsum
                assert abs(float(tsum)-cot_value)<1e-6
                T[h] = tsum
                assert D[h].denominator%2 and T[h].denominator%2

    assert len(D)==prod(p+1 for p in primes)
    def j(c,d):
        return mod4(D[key(c,d)]-D[key(c,2*d)])//2
    assert j(1,1)==0
    assert D[key(1,1)]-D[key(1,2)]==Fraction(f*(n-mu(n)),24)
    changes = 0
    for a,b,u in D:
        w = n//(a*b)
        U = next(x for x in range(u,n+1,w) if gcd(x,n)==1)
        c,d = a*U,b
        h = key(c,d)
        y = U*pow(b,-1,w)%w
        assert D[h]==mu(b)*D[key(a*b*y,1)]
        doubled = key(c,2*d)
        assert mod4(D[h]-D[doubled])==mod4(T[h]-T[doubled])==2*j(c,d)
        assert j(c,d)==j(a*b*y,1)
        if c%n and d%n:
            if (c-d)%n:
                assert (j(c,d)^j(d,c)^j(c-d,d)^j(c-d,c))==0
        if b==1:
            # The signed sum would vanish under the square hypothesis.
            bit = 0
            for A in divisors(a):
                for m in divisors(w):
                    bit ^= sign(m,signed(a//A)*U*pow(4,-1,m)%m)
            assert mod4(D[key(8*c,d)]-D[h])==2*bit
            changes += bit
    assert changes
    return len(D),changes

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    total = 0
    for ps in [(3,5,7),(3,5,11),(3,7,11),(5,7,11),(7,11,13),(3,5,7,11)]:
        size,changes = check(ps)
        print(prod(ps),'positions',size,'chart changes under eight',changes)
        total+=size
    print('Total projective positions:',total)
