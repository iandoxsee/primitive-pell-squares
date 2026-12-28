"""Optional exact checks for pell-dedekind.md. Python 3.10+, standard library."""
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def prime(q):
    return all(q%p for p in range(2,isqrt(q)+1))

def floor_bit(q,t):
    return sum(1+(32*t*i)//q+(64*t*i)//q+(128*t*i)//q
               for i in range(q//8+1,3*q//8+1))%2

def check_twists(q,period):
    # Evaluate simultaneously in Z[X]/(X^m+1). If g is primitive, each
    # odd character has chi(g)^m=-1. beta is q times the Bernoulli element.
    m = (q-1)//2
    for g in range(2,q):
        a = [pow(g,j,q) for j in range(2*m)]
        if len(set(a))==2*m:
            break
    assert set(a)==set(range(1,q))
    b = a.index(2)
    out = [0]*m
    for j,x in enumerate(a):
        val = period[x] if x<=m else -period[q-x]
        assert (val-period[x])%4==0
        out[j%m] += (1 if j<m else -1)*val
    beta = [a[i]-a[i+m] for i in range(m)]
    for i,u in enumerate(beta):
        for j,v in enumerate(beta):
            for shift,sign in [(-4*b,-1),(-b,1)]:
                r,k = divmod(i-j+shift,m)
                out[k] += (-1 if r%2 else 1)*sign*u*v
    assert all(x%8==0 for x in out)

def checks(q):
    m = (q-1)//2
    e = int(q%8 in (3,5))
    N,S,period = {},{},{}
    for x in range(1,q):
        if gcd(x,q)!=1:
            continue
        # S is 4q^2 times the Dedekind sum.
        S[x] = sum((2*i-q)*(2*(i*x%q)-q) for i in range(1,q))
        N[x] = sum((i*x%q)>m for i in range(1,m+1))
        diff = sum((i-i*x%q)**2 for i in range(1,m+1))
        assert S[1]-S[x]==4*diff
        assert diff%4==N[x]%4
        # x = 2t mod q. Use the sign bit without evaluating any periods.
        t = x*pow(2,-1,q)%q
        period[x] = (1 if q%4==1 else -1)*(2*floor_bit(q,t)+e)
    for x in N:
        assert (period[x]-N[2*x%q]+N[16*x%q])%4==0
        assert (4*period[x]-S[16*x%q]+S[2*x%q])%16==0
    if q<5 or not prime(q):
        return len(N),0
    B,D = {},{}
    for t in N:
        B[t],remainder = divmod(S[t]+q*(q-1),4*q)
        assert remainder==0
        D[t] = -q*B[t]
        assert (D[t]-N[t]-(q*q-1)//12)%4==0
        assert (B[t]+q*N[t]-(q*q-1)//4)%4==0
        assert D[t]%2==int(pow(t,m,q)!=1)
    assert B[1]==(q*q-1)//12
    half = pow(2,-1,q)
    for t in N:
        u = pow(t,-1,q)
        assert B[t]==B[u] and B[t]+B[q-t]==m
        if t==q-1:
            continue
        assert B[t]==B[t+1]+B[u+1]
        assert 3*B[t]==(B[t*half%q]+B[2*t%q]+B[(t+1)*half%q]
                         +B[(u+1)*half%q])
    check_twists(q,period)
    return len(N),1

if __name__=="__main__":
    rows = [checks(q) for q in range(3,200,2)]
    print("Reduced positions checked",sum(r for r,_ in rows))
    print("Prime levels for exact relations and twists",sum(p for _,p in rows))
