"""Small arithmetic checks for pell-edge.md. Python 3.9+, no dependencies."""
from math import isqrt

def check(q):
    G=range(1,q)
    def div(a,b):return a*pow(b,-1,q)%q
    m=(q-1)//2
    B=[None]+[(q*q-1)//12-sum((i-i*t%q)**2 for i in range(1,m+1))//q for t in G]
    def E(a,t):return B[a*t%q]-B[t%q]
    k=q-1
    while k%2==0:k//=2
    C={x for x in G if pow(x,k,q)==1}
    counts=[0,0]
    for b in C:
        h=div(-1,b+1)
        if h not in C and q-h not in C:continue
        a=h if h in C else q-h
        counts[a!=h]+=1
        for x in G:
            if x in (b,q-1):continue
            z,w=x+1,x-b
            def total(a):
                return E(a,div(w,x))+E(b*a,div(z,x))+E(a,z)-E(b*a,div(w,b))
            v=E(b,div(z,w))-E(div(1,b),x)
            assert v+total(h)==2*m
            assert (v+total(a))%4==(2*m if a==h else 0)%4
    return counts

if __name__=='__main__':
    assert __debug__
    print(tuple(map(sum,zip(*(check(q) for q in range(11,200,2)
                 if all(q%d for d in range(2,isqrt(q)+1)))))))
