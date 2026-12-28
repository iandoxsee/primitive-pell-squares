"""Arithmetic checks of pell-double-pair.md. Python 3.10+."""
from fractions import Fraction
from functools import cache
from math import gcd

def mod4(x):
    return x.numerator*pow(x.denominator,-1,4)%4

@cache
def B(m,t):
    return Fraction(m*m-1,12)-Fraction(
        sum((i-i*t%m)**2 for i in range(1,m//2+1)),m)

def signed(m):
    return m if m%4==1 else -m

@cache
def companion(m,t):
    # First remove the gcd by scaling. Then use the ordinary floor
    # formula at |A_m+16t|, independently of the Dedekind sums.
    g = gcd(m,t)
    m //= g
    t = t//signed(g)%m
    k = abs(signed(m)+16*t)
    assert gcd(k,t)==1
    return sum(1+32*i*t//k+64*i*t//k+128*i*t//k
               for i in range(k//8+1,3*k//8+1))%2

def check(p,q):
    n = p*q
    R = int(p%8 in (3,5) and q%8 in (3,5))
    assert R or (p%8 in (1,7) and q%8 in (1,7))
    @cache
    def T(x):
        if not x:
            return Fraction((p-1)*(q-1),4)
        for a,b in ((p,q),(q,p)):
            if x%a==0:
                return a*B(b,x//a%b)-B(b,x%b)
        return B(n,x)-B(p,x%p)-B(q,x%q)
    def j(c,d):
        if gcd(d,n)==1:
            x=c*pow(d,-1,n)%n
            v=mod4(T(x)-T(x*pow(2,-1,n)%n))
            assert v%2==0
            return v//2
        if gcd(c,n)==1:
            return j(2*d,c)
        return 0
    W = [j(t,1) for t in range(n)]
    rho = [int(gcd(t,n)==1) for t in range(n)]
    assert W[0]==W[1]==W[2]==0
    changes = 0
    for t in range(n):
        b = t*pow(8,-1,n)%n
        v = companion(n,b)^companion(p,b%p)^companion(q,b%q)
        assert W[t]^W[4*t%n] == (R & rho[t])^v
        changes+=v
        if t not in (0,1,n-1):
            for c,d in ((t+1,2),(t+1,2*t),(t-1,-1),(t+1,1),(t,-1)):
                assert j(c,d)^j(d,c)^j(c-d,d)^j(c-d,c)==0
    def P(F):
        return [F[t-1]^F[(t+1)%n] for t in range(n)]
    def S(F):
        return [F[t*pow(2,-1,n)%n] for t in range(n)]
    def add(*terms):
        return [sum(x)%2 for x in zip(*terms)]
    H = [v^((1-v)&w) for v,w in zip(rho,P(rho))]
    G = add(H,P(P(H)),S(H),rho)
    obstruction = add(G,P(G),H,S(S(H)),P(P(P(P(rho)))))
    if n==15:
        assert changes==0 and not any(obstruction)
        assert add(W,P(W))==add(S(W),H)
        assert S(S(W))==add(W,rho)
        assert add(P(W),P(P(W)),P(P(P(W))))==G
    elif R:
        a = {3:1,5:2}.get(p,5)
        t = next(i for i in range(5,n,q) if i%p==a)
        assert obstruction[t]==1
    else:
        assert any(W)
        for t in range(n):
            def D(c):
                return Fraction(sum((2*(c*x%n)-n)*(2*x-n)
                                    for x in range(1,n) if gcd(x,n)==1 and c*x%n),4*n)
            assert mod4(D(t)-D(t*pow(2,-1,n)%n))==2*W[t]
    return changes

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    total=0
    for p,q in [(3,5),(3,11),(5,11),(11,13),(7,17),(7,23),(17,41)]:
        print(p,q,'companion sign failures',check(p,q))
        total+=p*q
    print('Total affine positions:',total)
 

def check_pair_3_5():
    """X_w X_{3w} X_{5w} X_{15w}, where w = 3^i 5^j > 1."""
    residues = {3, 5}
    pending = list(residues)
    while pending:
        w = pending.pop()
        for p in (3, 5):
            v = p*w % 840
            if v not in residues:
                residues.add(v)
                pending.append(v)
    assert len(residues) == 30
    for r, count in ((281, 22), (13, 7), (83, 1)):
        assert all(r % d for d in range(2, r) if d*d <= r)
        x = [1, 1]
        for _ in range(840):
            x.append((2*x[-1] + x[-2]) % r)
        assert x[840:] == [1, 1]
        excluded = set()
        for w in residues:
            z = x[w]*x[3*w % 840]*x[5*w % 840]*x[15*w % 840]
            if pow(z, (r-1)//2, r) == r-1:
                excluded.add(w)
        assert len(excluded) == count
        residues -= excluded
    assert not residues
    x = [1, 1]
    for _ in range(14):
        x.append(2*x[-1] + x[-2])
    assert x[15] == 31**2*x[3]*x[5]

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_pair_3_5()
    print('All 30 residue classes for the pair 3 and 5 excluded')
