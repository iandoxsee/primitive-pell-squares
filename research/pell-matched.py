"""Checks for pell-matched.md. Run with Python 3.10+ and assertions enabled."""
from math import isqrt
from itertools import product
from pathlib import Path
import runpy

pell = runpy.run_path(str(Path(__file__).with_name("pell-twin-symbol.py")))
pair, jacobi = pell["pair"], pell["jacobi"]

def predicted(a,t):
    j = 1+(t<<a)
    assert j%3
    return (1 if j%3==1 else -1)*(-1)**((t*(t-1)//2+(a%2==0)*t)%2)

def direct(j,k):
    r = 2*pair(k,1<<(2*k))[0]
    M = r*r+1
    u,v = pair((j-1)//2,M)
    return jacobi(v+r*u,M)

def chain(a,t,z):
    h = 1<<(a-1)
    j = 1+2*h*t
    assert j*z%3==1 and z%2
    k = h*(j*z-1)//3
    eps = 1 if h*z%3==1 else -1
    rho = 1 if (2*eps*t-1)%3==1 else -1
    V,W = (j,2),(k,1)
    path = []
    for num,den in [(h*z-eps,3),(3*eps,1),(2*eps*t-1-rho,3*eps),(3*eps*rho,1)]:
        q,r = divmod(num,den)
        assert not r and (V[0]*W[1]-W[0]*V[1])%2==1
        path.append(tuple(x%8 for x in (*V,*W,q)))
        V,W = (W[0]-q*V[0],W[1]-q*V[1]),V
    assert V[0]==-rho
    return path,tuple(x%8 for x in (*V,*W))

def sample(a,t):
    j = 1+(t<<a)
    z = 7 if j==1 else (1 if j%3==1 else 5)
    return j,z,(1<<(a-1))*((j*z-1)//3)

def table():
    for a in (3,4,5):
        row = ""
        for t in range(12):
            j,z,k = sample(a,t)
            if not j%3:
                row += "."
                continue
            score = direct(j,k)
            assert score==predicted(a,t)
            row += "+" if score==1 else "-"
        print(a,row)
    checks = 0
    for a,t in product(range(3,61),range(-36,37)):
        j = 1+(t<<a)
        if j%3==0:
            continue
        b = a if a==3 else 4+a%2
        _,z,_ = sample(b,t%12)
        baseline = chain(b,t%12,z)
        for lift in (-3,0,2):
            assert chain(a,t,z+6*lift)==baseline
            checks += 1
    print("Extra path comparisons",checks)

def small():
    residues = [j for j in range(1,96,4) if j%3]
    odd = [j for j in residues if j%8==5]
    S = set(product(odd,odd,residues))
    print("Initial triples",len(S))
    for p,r in [(17,4),(97,22),(97,75),(577,24),(1153,140)]:
        assert all(p%i for i in range(2,isqrt(p)+1))
        assert p%8==1 and (r*r+1)%p==0
        u,v = pair(48,p)
        assert u==0 and pow(v,(p-1)//2,p)==1
        T = {}
        for j in residues:
            u,v = pair((j-1)//2,p)
            T[j] = pow(v+r*u,(p-1)//2,p)
        S = {(x,y,w) for x,y,w in S
             if T[w]*T[x*w%96]*T[y*w%96]*T[x*y*w%96]%p!=p-1}
        print(p,r,len(S))
    assert not S

if __name__=="__main__":
    table()
    small()
