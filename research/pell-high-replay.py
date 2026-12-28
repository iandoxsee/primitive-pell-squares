"""Independent cross-check of the paired lift argument from literal floor signs.
Python 3.10+, no dependencies. No assertion of the square hypothesis.
"""
from math import gcd,prod
from random import Random

if not __debug__:
    raise RuntimeError('Enable assertions')

def floor_sum(count,c,k):
    # Sum floor(i*k/c) for 1 <= i <= count. Reduce the slope, then
    # transpose the rectangle; subtract 1 from the inverse floor sum
    # whenever a point on the diagonal was subtracted by mistake.
    total=0
    sign=1
    while count:
        d,k=divmod(k,c)
        total+=sign*d*count*(count+1)//2
        rows=count*k//c
        if rows==0:break
        total+=sign*(rows*count+rows//(k//gcd(k,c)))
        count,c,k=rows,k,c
        sign=-sign
    return total

def signed(m):
    return m if m%4==1 else -m

def bit(s,t):
    g=gcd(s,t)
    s,t=s//g,t//signed(g)
    lo,hi=s//8,3*s//8
    return (hi-lo+sum(floor_sum(hi,s,k*t)-floor_sum(lo,s,k*t)
                      for k in (32,64,128)))%2

def D(n,t):
    # Return D(t,1) modulo four computed directly from sawtooth products.
    num=sum((2*x-n)*(2*(x*t%n)-n) for x in range(1,n)
            if gcd(x,n)==1 and x*t%n)
    assert num%4==0
    return num//4*pow(n,-1,4)%4

def check(ps,a,t,w):
    n=prod(ps)
    ms=[m for m in range(1,n+1,2) if n%m==0]
    h=2**(a-2)
    total=0
    for j in range(1,2**(a-1),2):
        x=j+2**a*((t-j)*pow(2**a,-1,n)%n)
        y=-x+2**(a+4)*((t+x)*pow(2**(a+4),-1,n)%n)
        if y<0:y+=2**(a+4)*n
        assert y>0 and x%n==y%n==t and (x+y)%(2**(a+4))==0
        for b in (x,y):
            s=w*b
            for m in ms:
                u=h*signed(w*m)*pow(8,-1,s)%s
                if (w*m%8 in (3,5))^(h==2):u=-u
                total^=bit(s,u)
    assert (2*D(n,t)-D(n,2*t)-D(n,t*pow(2,-1,n)))%4==2*total
    return total

if __name__=='__main__':
    rng=Random(197)
    for i in range(1000):
        n,k,r=rng.randrange(50),rng.randrange(-500,501),rng.randrange(1,80)
        assert floor_sum(n,r,k)==sum(j*k//r for j in range(1,n+1))
    count=changes=nonunits=0
    for ps in [(3,5),(3,7),(3,11),(5,7),(5,13),(7,17),(7,23),(3,5,7),(3,7,11),(5,7,11),(3,5,7,11)]:
        n=prod(ps)
        for a in (3,4,5,6,8,10):
            ts=range(n) if n<=105 and a<=5 else [0,1,n-1,*ps,*(rng.randrange(n) for _ in range(4))]
            for t in ts:
                w=prod(p**rng.randrange(3) for p in ps)
                changes+=check(ps,a,t,w)
                nonunits+=gcd(t,n)>1
                count+=1
    print(count,'tests,',nonunits,'nonunit positions,',changes,'nonzero defects')
