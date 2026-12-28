"""Separate diagnostics for the projective, path and series arguments.
Standard Python 3.10+. These examples cannot prove the universal lemmas.
"""
from math import gcd, prod, factorial
from fractions import Fraction as Fr
from random import Random
from functools import cache

def require(ok):
    if not ok:
        raise ArithmeticError("identity failed")

def mod(v,m):
    return v.numerator*pow(v.denominator,-1,m)%m

def fr(x,n):
    return 2*(x%n)-n if x%n else 0

@cache
def s(x,n):
    # Evaluate normalized-by-one Dedekind sums by reciprocity.
    x %= n
    if n == 1:
        return Fr(0)
    require(gcd(x,n)==1)
    return Fr(x*x+n*n+1-3*x*n,12*x*n)-s(n%x,x)

def jac(a,b):
    sign=1
    while b>1:
        a%=b
        require(a!=0)
        while not a%2:
            if b%8 in (3,5):
                sign=-sign
            a//=2
        if a%4==b%4==3:
            sign=-sign
        a,b=b,a
    return sign

@cache
def pell(k):
    if k<0:
        return (-1 if k%2==0 else 1)*pell(-k)
    a,b=0,1
    for _ in range(k):
        a,b=b,a+2*b
    return a

def bit(m,t):
    v=pell(8*(t%m))
    j=((m if m%4==1 else -m)-1)//2
    return int(jac(pell(j+1)+2*v*pell(j),1+4*v*v)<0)

def audit(primes):
    n=prod(primes)
    f=prod(p-1 for p in primes)
    units=[x for x in range(n) if gcd(x,n)==1]
    div={1:(-1)**len(primes)}
    for p in primes:
        div.update({p*r:-v for r,v in div.items()})
    @cache
    def D(a,b):
        return Fr(sum(fr(a*x,n)*fr(b*x,n) for x in units),4*n)
    @cache
    def T(a,b):
        # cot(pi a/n)=i*(1+2/n sum_i i*zeta^(ia)), a nonzero mod n.
        # Take the trace over primitive roots by Ramanujan sums.
        if not a or not b:
            return Fr(f,4)
        total=0
        for r,mu in div.items():
            left=[0]*r
            right=[0]*r
            left[0]=right[0]=n
            for i in range(1,n):
                left[a*i%r]+=2*i
                right[-b*i%r]+=2*i
            total+=r*mu*sum(x*y for x,y in zip(left,right))
        return Fr(f*n*n-total,4*n*n)
    def j(a,b):
        a,b=a%n,b%n
        return mod((T(a,b)-T(a,2*b%n))/2,2)
    e=lambda p:int(p%8 in (3,5))
    def corr(a,b):
        if len(primes)!=2:return 0
        p,q=primes
        return (e(p)*(q%4==3)*(a*b%p!=0)+e(q)*(p%4==3)*(a*b%q!=0))%2
    R=int(len(primes)==2 and all(map(e,primes)))
    def check_pair(c,d):
        c,d=c%n,d%n
        require(gcd(gcd(c,d),n)==1)
        require((j(c,d)^corr(c,d))==mod((D(c,d)-D(c,2*d%n))/2,2))
        require(j(c,d)==j(2*d,c))
        if c and d and c!=d:
            require(j(c,d)^j(d,c)^j(c-d,c)^j(c-d,d)==0)
        a,b=gcd(c,n),gcd(d,n)
        w=n//(a*b)
        y=(c//a)*pow(d,-1,w)%w if w>1 else 0
        require(j(c,d)==j(a*b*y,1))
    area=0
    for c in range(n):
        # Direct Jacobi symbols including nonunits, without scaling.
        t=c*pow(4,-1,n)%n
        signs=sum(bit(m,t) for m in div)%2
        require(mod((T(8*c%n,1)-T(c,1))/2,2)==(signs^(R*(gcd(c,n)==1))))
        check_pair(c,1)
        area+=1
    gen=Random(n)
    # All projective representatives with some infinite components.
    for b in div:
        if b==1: continue
        for i in range(n//b):
            c=i
            while gcd(c,b)>1:
                c+=n//b
            check_pair(c,b)
            area+=1
    require(area==prod(1+p for p in primes))
    def path(A,C):
        # Choose left endpoints backwards, permitting negative numerators.
        rev=[(A,C)]
        while C>1:
            B=pow(-A,-1,C)
            A,C=(1+A*B)//C,B
            rev.append((A,C))
        result=[(1,0)]+rev[::-1]
        for _ in range(5):
            i=gen.randrange(1,len(result))
            result.insert(i,tuple(x+y for x,y in zip(result[i-1],result[i])))
        return result
    def verify(P):
        a,C=P[-1]
        total=Fr(0)
        error=Fr(0)
        for i in range(1,len(P)):
            x,c=P[i-1]
            y,d=P[i]
            require(x*d-y*c==1)
            total+=D(c%n,d%n)
            if i+1==len(P):continue
            k=(c+P[i+1][1])//d
            g=gcd(n,d)
            mu=div[g]
            error+=Fr(k*f*(mu*g-n),12)
        rhs=n*(sum(mu*s(a,C//r) for r,mu in div.items())-f*s(a,C))
        require(total==rhs+Fr(n*f*(len(P)-2),4)+error)
        require(mod(error,4)==0)
        return total
    for k in range(1,21):
        C=2*n*k
        a=gen.randrange(-C,C)|1
        while gcd(a,C)>1:a+=2
        base=path(a,C)
        verify(base)
        P=[base[0]]
        for (x,c),(y,d) in zip(base,base[1:]):
            if x*y%2:P.append((x+y,c+d))
            P.append((y,d))
        Q=[(x,2*c) if x%2 else (x//2,c) for x,c in P]
        gap=verify(P)-verify(Q)
        toggle=0
        for (x,c),(y,d) in zip(P,P[1:]):
            toggle^=j(c,d) if y%2 else j(d,c)
        require(mod(gap/2,2)==toggle)
    # Direct polynomial multiplication and recursive square root.
    size=32
    V=[1]+[0]*size
    for r,mu in div.items():
        for delta in range(r,size+1,r):
            exp=3*(mu-f*(r==1))
            for _ in range(abs(exp)):
                for i in (range(size,delta-1,-1) if exp>0 else range(delta,size+1)):
                    V[i]+=(1 if exp>0 else -1)*V[i-delta]
    W=[Fr(1)]
    for k in range(1,size+1):
        W.append((V[k]-sum((W[i]*W[k-i] for i in range(1,k)),Fr(0)))/2)
        twos=factorial(k)&-factorial(k)
        require(W[-1].denominator==(1<<k)*twos)
    return area,n

if __name__=="__main__":
    examples=[(3,5),(3,7),(3,11),(5,7),(5,13),(7,23),(7,17),(11,19),
              (17,41),(3,5,7),(3,5,11),(3,7,11),(5,7,11),(3,5,7,11)]
    totals=[audit(p) for p in examples]
    print("projective",sum(x for x,n in totals),"affine",sum(n for x,n in totals),
          "paths",len(totals)*60,"coefficients",len(totals)*32)
