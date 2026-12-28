"""Optional checks of pell-triples.md. Python 3.9+, no dependencies."""
from math import isqrt
from itertools import combinations, product
from collections import Counter

def verify(q):
    G = range(1,q)
    c = next(t for t in range(2,q) if pow(t,3,q)==1)
    m = (q-1)//2
    def div(a,b): return a*pow(b,-1,q)%q
    def B(t):
        return ((q*q-1)//12-sum((i-i*t%q)**2 for i in range(1,m+1))//q)
    def E(t): return B(c*t)-B(t)
    H = {1,q-1}
    while True:
        H1 = H | {8*t%q for t in H}
        if H1==H: break
        H = H1
    F = {x:min(t*x%q for t in H) for x in G}
    r = len(set(F.values()))
    N = Counter()
    for x in G:
        if x in (q-1,c): continue
        z,w = x+1,(x-c)%q
        assert E(div(z,w))==2*m-E(div(w,x))+E(div(c*c*z,x))-E(z)-E(c*w)-E(c*c*x)
        N[F[x],F[z],F[w]] += 1
    # Parseval bound times r^3.
    assert r**3*sum(t*t for t in N.values())-(q-3)**2<=4*q*(r**3-1)
    # Check all bit functions satisfying the orbit sum for small quotients.
    if r>9 or F[c]==F[1]:return 0
    R = sorted(set(F.values()))
    def labels(x,z,w):
        return (F[div(z,w)], F[div(w,x)], F[div(c*c*z,x)], F[z], F[c*w%q], F[c*c*x%q])
    tests = 0
    for values in product(range(2),repeat=r):
        if not any(values):continue
        e = dict(zip(R,values))
        if any(e[t]^e[F[c*t%q]]^e[F[c*c*t%q]] for t in R):continue
        tests+=1
        k = sum(values)
        bad = sum(sum(e[u] for u in labels(*triple))%2!=m%2
                  for triple in product(R,repeat=3))
        assert 4*bad>=k*r*r
        for i,j in combinations(range(6),2):
            pairs = 0
            for triple,n in N.items():
                v=labels(*triple)
                pairs+=n*e[v[i]]*e[v[j]]
            excess = r*r*pairs-k*k*(q-3)
            assert max(excess,0)**2<=4*q*k*k*r**4
    return tests

if __name__=='__main__':
    assert __debug__
    primes = [q for q in range(13,200,6) if all(q%d for d in range(2,isqrt(q)+1))]
    print('Primes checked:',len(primes))
    print('Nonzero test functions:',sum(verify(q) for q in primes))
