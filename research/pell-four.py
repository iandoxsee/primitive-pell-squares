"""Small exact arithmetic checks of pell-four.md. Python 3.10+, no dependencies."""
from fractions import Fraction
from functools import cache
from math import gcd,prod

@cache
def divisors(n):
    return tuple(i for i in range(1,n+1) if n%i==0)

@cache
def B(m,x):
    return Fraction(m*m-1,12)-Fraction(
        sum((i-i*x%m)**2 for i in range(1,m//2+1)),m)

def mod4(x):
    return x.numerator*pow(x.denominator,-1,4)%4

def signed(m):
    return m if m%4==1 else -m

@cache
def opposite_bits(m,t):
    # Remove common factors by scaling, then take a=1 in the shifted
    # ordinary floor formula of Section 2 in pell-four-sign.md.
    g = gcd(m,t)
    m //= g
    t = t//signed(g)%m
    bit = 0
    for s in (t,-t):
        d = abs(signed(m)+8*s)
        assert gcd(s,d)==1
        bit ^= sum(1+32*i*s//d+64*i*s//d+128*i*s//d
                   for i in range(d//8+1,3*d//8+1))%2
    return bit

def check(primes):
    n = prod(primes)
    def mu(m):
        return (-1)**sum(m%p==0 for p in primes)
    def correction(c,d):
        if len(primes)>2:
            return 0
        return sum(p%8 in (3,5) and q%4==3 and c*d%p!=0
                   for p,q in (primes,primes[::-1]))%2
    units = [x for x in range(n) if gcd(x,n)==1]
    saw = [0]+[2*x-n for x in range(1,n)]
    def key(c,d):
        a,b = gcd(c,n),gcd(d,n)
        assert gcd(a,b)==1
        w = n//(a*b)
        return (a,b,c//a*pow(d//b,-1,w)%w)
    D,T = {},{}
    for a in divisors(n):
        for b in divisors(n//a):
            w = n//(a*b)
            for u in range(w):
                if gcd(u,w)!=1:continue
                U = next(x for x in range(u,n+1,w) if gcd(x,n)==1)
                c,d = a*U,b
                k = key(c,d)
                D[k] = Fraction(sum(saw[c*x%n]*saw[d*x%n] for x in units),4*n)
                value = Fraction(len(units),4)
                for A in divisors(a):
                    for E in divisors(b):
                        for m in divisors(w):
                            y = a//A*U*pow(b//E,-1,m)%m
                            value+=mu(n//(A*E*m))*A*E*(B(m,y)-Fraction(m-1,4))
                T[k] = value
    assert len(D)==prod(p+1 for p in primes)
    def bit(V,c,d):
        r = mod4(V[key(c,d)]-V[key(c,2*d)])
        assert r%2==0
        return r//2
    def j(c,d):
        return bit(T,c,d)
    assert T[key(1,1)]==2*T[key(1,2)]==Fraction(prod(p*p-1 for p in primes),12)
    failures = 0
    for a,b,u in D:
        w = n//(a*b)
        U = next(x for x in range(u,n+1,w) if gcd(x,n)==1)
        c,d = a*U,b
        y = U*pow(b,-1,w)%w
        assert (bit(D,c,d)^j(c,d))==correction(c,d)
        assert j(c,d)==j(a*b*y,1)==j(2*d,c)
        if c%n and d%n and (c-d)%n:
            assert (j(c,d)^j(d,c)^j(c-d,d)^j(c-d,c))==0
        if b==1:
            t=c*pow(4,-1,n)%n
            v=sum(opposite_bits(m,t%m) for m in divisors(n))%2
            assert mod4(D[key(4*c,d)]-D[key(c,d)])==2*v
            failures+=v
    assert failures
    return len(D),failures

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    total=0
    for ps in [(3,5),(3,7),(3,11),(5,7),(5,13),(7,17),(7,23),(3,5,7),(3,7,11),(5,7,11),(3,5,7,11)]:
        size,failures = check(ps)
        print(prod(ps),'positions',size,'opposite sign failures',failures)
        total+=size
    print('Total projective positions:',total)
