from math import gcd,prod,lcm
from sympy import factorint,primerange
from functools import cache
@cache
def factors(n):
    f={int(q):int(e) for q,e in factorint(n).items()}
    assert prod(q**e for q,e in f.items())==n
    for q in f:
        if q==2:continue
        assert q>2 and q%2==1
        primes=factors(q-1)
        for j in range(2,2000):
            if pow(j,q-1,q)==1 and all(pow(j,(q-1)//p,q)!=1 for p in primes):break
        else: raise ValueError(q)
    return tuple(f)
def norm(a):
    x,y=0,1
    A=B=1
    for j in range(1,a+1):
        x,y=y,2*y+x
        if a%j:continue
        q=a//j
        f=factors(q)
        if prod(f)!=q:continue
        if len(f)%2:A*=x
        else:B*=x
    assert B%A==0
    return B//A
pairs=[(a,p) for a in range(3,101) for p in factors(norm(a)) if p%2 and a%p]
print(len(pairs),max(p for a,p in pairs),flush=True)
def chi(x,l):
    s=pow(x,(l-1)//2,l)
    return -1 if s==l-1 else s
@cache
def signs(a,l):
    # Quadratic characters of G_a at the traces for an entire period.
    C=[2,6%l]
    while C[-2:]!=[2,6%l] or len(C)==2:
        C.append((6*C[-1]-C[-2])%l)
    return [chi(poly(a,x),l) for x in C[:-2]]
polys={}
import sys
for row in sys.stdin:
    a,H,f,*c=map(int,row.split())
    assert len(c)==f+1 and c[0]==1
    polys[a]=c
def poly(a,x):
    y=0
    for c in polys[a]:y=y*x+c
    return y
assert len(polys)==98 and all(poly(a,6)==norm(a) for a in range(3,101))
assert len(pairs)==183
def test(a,p,cap=3000000):
    M=1;todo=[0]
    for l in primerange(3,5000):
        if p==l:continue
        sg=signs(a,l)
        m=len(sg)
        # state u=p^b, b>=0
        u=1;seen={};vals=[]
        while u not in seen:
            seen[u]=len(vals)
            v=u*p%m
            vals.append(chi(p,l)*sg[u]*sg[v])
            u=v
        if seen[u]!=0 or lcm(M,len(vals))>cap:continue
        new=lcm(M,len(vals))
        todo=[v for j in todo for v in range(j,new,M) if vals[v%len(vals)]!=-1]
        M=new
        if not todo:return l,M
    return 0,M,len(todo)
data=[]
for a,p in pairs:
 t=test(a,p)
 if not t[0]: print('unresolved',a,p,t,flush=True)
 assert t[0]>0
 data.append(t)
print('peak',max(data),max(t[1] for t in data))
