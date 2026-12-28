"""Exact checks of the sparse Rodrigues identities, not the large bounds."""
from fractions import Fraction as F
from sympy import cyclotomic_poly, Poly, symbols, totient, divisors, mobius

def add(a,b,m=1):
    c=a.copy()
    for i,j in b.items():
        c[i]=c.get(i,0)+m*j
    return {i:j for i,j in c.items() if j}

def mul(a,b):
    c={}
    for i,u in a.items():
        for j,v in b.items():
            c[i+j]=c.get(i+j,0)+u*v
    return {i:j for i,j in c.items() if j}

def scale(a,k):
    return {i:k*u for i,u in a.items() if k*u}

def theta(a):
    return {i:i*u for i,u in a.items() if i}

A={-1:-1,1:1}
T={-1:1,1:1,0:-6}
X=symbols('X')

def test(N,sigma):
    D=[int(i) for i in divisors(N) if i<N]
    d=sum(D)
    J=int(totient(N))//4
    h=max(1,N//(2*(d+10)))
    I=range(2*J+h+1+(d+2)*h,N-3*h)
    assert len(I)>2*h+3
    G={0:1}
    L={}
    for a in D:
        b={0:1,a:-sigma**a}
        L=add(mul(L,b),mul(G,theta(b)),int(mobius(N//a)))
        G=mul(G,b)
    H2=Poly(cyclotomic_poly(N,X).subs(X,sigma*X),X)
    # H^2=P, so 2P H'=P'H.
    coeff=[int(H2.nth(i)) for i in range(N)]
    c=[F(1)]
    for n in range(1,N):
        c.append(sum((3*i-2*n)*coeff[i]*c[n-i]
                     for i in range(1,n+1) if coeff[i])/(2*n))
    tr=[2,6]
    for i in range(N):
        tr.append(6*tr[-1]-tr[-2])
    E={n:7*tr[abs(n-J)]-c[n]-sum(c[n-i]*tr[i] for i in range(1,n+1))
       for n in range(N)}
    U=dict(enumerate(c))
    V={n:sum((c[n+i]-c[n-i])*F(1,7**i) for i in range(1,h+1))
       for n in range(h,N-h)}
    check=add(mul(T,E),mul(A,U),-1)
    assert not any(check.get(n) for n in range(1,N-1))
    g=scale(mul(G,A),2)
    R=mul(g,A)
    def step(B,j):
        b=add(scale(mul(A,theta(G)),2*j),mul(A,L))
        b=add(b,mul(G,theta(A)),2*(2*j+1))
        return add(mul(g,theta(B)),mul(b,B),-1)
    Z=mul(A,U)
    for j in range(h):
        Z=mul(Z,R)
    for j in range(h+1):
        W=E
        for k in range(h-j):
            W=mul(W,R)
        if j:
            check=add(mul(T,W),prev,j)
        else:
            check=add(mul(T,W),Z,-1)
        assert not any(check.get(n) for n in I)
        prev=W
        if j<h:
            E,V=step(E,j),step(V,j)
    assert not any(V.get(n) for n in I)
    assert all(Z.get(n) for n in I)
    print(f"N={N} sign={sigma:+} h={h} tested {len(I)} coefficients")

if __name__=='__main__':
    for N in (143,221,323,437):
        for sigma in (-1,1):
            test(N,sigma)
