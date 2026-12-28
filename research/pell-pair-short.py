"""Checks of the local compatibility proof. Python 3.10+, no dependencies."""
from fractions import Fraction
from functools import cache
from math import gcd
from itertools import combinations

@cache
def B(m,x):
    return Fraction(m*m-1,12)-Fraction(
        sum((i-i*x%m)**2 for i in range(1,m//2+1)),m)

def mod4(x):
    return x.numerator*pow(x.denominator,-1,4)%4

def signed(x):
    return x if x%4==1 else -x

@cache
def bit(m,x):
    g=gcd(m,x)
    x,m=x//signed(g),m//g
    return sum(1+32*i*x//m+64*i*x//m+128*i*x//m
               for i in range(m//8+1,3*m//8+1))%2

def check(p,q):
    n=p*q
    R=int(p%8 in (3,5) and q%8 in (3,5))
    def T(c,d):
        if gcd(d,n)!=1:
            if gcd(c,n)==1:return T(d,c)
            return Fraction((p-1)*(q-1),4)
        x=c*pow(d,-1,n)%n
        if not x:return Fraction((p-1)*(q-1),4)
        for a,b in ((p,q),(q,p)):
            if x%a==0:
                return a*B(b,x//a%b)-B(b,x%b)
        return B(n,x)-B(p,x%p)-B(q,x%q)
    @cache
    def j(c,d=1):
        z=mod4(T(c,d)-T(c,2*d))
        assert z%2==0
        return z//2
    @cache
    def change(c,d=1):
        return j(c,d)^j(2*c,d)^j(4*c,d)
    W=[j(t) for t in range(n)]
    assert W[0]==W[1]==W[2]==0
    rho=[int(gcd(t,n)==1) for t in range(n)]
    for t in range(n):
        if rho[t]:
            v=t*pow(4,-1,n)%n
            expected=2*(R^bit(n,v)^bit(p,v%p)^bit(q,v%q))
            assert mod4(T(8*t,1)-T(t,1))==expected
        if t in (0,1,n-1):continue
        a,b,c=t,t-1,t+1
        for x,y in ((c,2),(c,2*a),(b,-1),(c,1),(a,1)):
            assert j(x,y)^j(y,x)^j(x-y,y)^j(x-y,x)==0
        # No square assumed. 'change' gives the actual correction at each input.
        assert (j(b)^j(c)^j(a,2)^change(a,2)^change(c,2)^change(b,2)
                ^change(c,2*a)^change(b,2*a))==0
    def P(F):
        return [F[t-1]^F[(t+1)%n] for t in range(n)]
    def S(F):
        return [F[t*pow(2,-1,n)%n] for t in range(n)]
    def add(*terms):
        return [sum(x)%2 for x in zip(*terms)]
    def polysum(F,*indices):
        powers=[F]
        while len(powers)<=max(indices):
            powers.append(P(powers[-1]))
        return add(*(powers[i] for i in indices))
    def Q(F):
        return polysum(F,1,2,3,5)
    assert Q(polysum(W,0,1,3))==polysum(W,1,8)
    if R:
        a=2 if p==5 else 1
        t=next(j for j in range(0,n,q) if j%p==a)
        H=[v^((1+v)&u) for v,u in zip(rho,P(rho))]
        G=add(H,P(P(H)),S(H),rho)
        assert add(Q(G),H,S(S(S(H))))[t]==1
    else:
        assert any(W)
    return n

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    ps=(3,5,7,11,13,17,19,23,29,31)
    print(sum(check(p,q) for p,q in combinations(ps,2)),'affine positions')
