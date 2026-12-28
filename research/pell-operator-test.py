"""Small exact regressions for the normalized operator. No asymptotic claims."""
from math import comb, prod
from fractions import Fraction as Q
from sympy import cyclotomic_poly, Poly, symbols

def power_series(poly,t,N):
    # F theta G = t (theta F) G, G(0)=1
    g=[Q(1)]
    for n in range(1,N+1):
        g.append(sum(((t+1)*i-n)*poly[i]*g[n-i] for i in range(1,min(n,len(poly)-1)+1))/n)
    return g

def choose(x,h):
    return comb(x,h) if x>=0 else (-1)**h*comb(h-1-x,h)

def run(r,p,h,tau):
    X=symbols('X')
    F=Poly(cyclotomic_poly(r,tau*X**2),X)
    d=F.degree()
    f=[int(F.nth(i)) for i in range(d+1)]
    I=[(-2*h,h),(1-h,3*h)]+[(j*p-2*h,4*h+1) for j in range(1,d//2+1)]
    S=sum(m for _,m in I)
    def P(k):return prod(choose(k-a,m) for a,m in I)
    assert P(-h)
    B=(d+1)*p//2
    assert B-d*S>p*d//2+2*h and B+2*h<p*(d//2+1)
    z=Q(1,7)
    u=power_series(f,Q(-1,2),B+2*h)
    b=power_series(f,Q(1,2),d//2)
    c=[sum(b[j]*u[n-j*p] for j in range(n//p+1)) for n in range(B+2*h+1)]
    g=power_series(f,Q(2*S-1,2),B+h)
    assert any(g[B-i] for i in range(4*r))
    E={n:sum((c[n+l]-tau**l*c[n-l])*z**l for l in range(1,2*h+1)) for n in range(B-d*S,B+1)}
    # Apply the operator by truncated convolution. Verify the row is integral.
    left=power_series(f,Q(1,2),d*S)
    row=[4**S*sum(g[j]*P(B-j)*left[i-j] for j in range(i+1)) for i in range(d*S+1)]
    assert all(t.denominator==1 for t in row)
    assert sum(row[i]*E[B-i] for i in range(d*S+1))==4**S*P(-h)*z**h*g[B+h]
    # Check that earlier coefficients make zero contribution.
    for i in range(d*S+1,d*S+8):
        if i>=len(left):left=power_series(f,Q(1,2),d*S+7)
        assert sum(g[j]*P(B-j)*left[i-j] for j in range(i+1))==0
    print(r,p,h,tau,S,len(row))
for r,p,h in [(2,101,1),(3,293,1),(5,499,1),(6,293,2)]:
    for tau in [-1,1]:run(r,p,h,tau)
