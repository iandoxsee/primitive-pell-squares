"""Internal checks of pell-weights.md. Run with python3, without -O."""
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def weight(p):
    """Takes an odd prime. Repeated copies are counted only once."""
    assert p>2 and p%2
    return ((p*p-1)&(1-p*p))//8

def covered(primes):
    """Distinct odd prime factors of m. Tests both m and 2m."""
    k = sum(weight(p) for p in set(primes))-1
    return k>=2 and k&(k-1)==0

def jacobi(x,n):
    assert n>0 and n%2
    x %= n
    v = 1
    while x:
        while not x%2:
            x //= 2
            if n%8 in (3,5):
                v = -v
        if x%4==n%4==3:
            v = -v
        x,n = n%x,x
    return v if n==1 else 0

def pell(n):
    x,y = 1,0
    for _ in range(n):
        x,y = x+2*y,x+y
    return x,y

def check_signs(k):
    x,y = pell(k)
    M = 2*x*x-1
    assert M==4*y*y+1
    i,r = 2*y,2*x
    a = r+1
    assert (i*i+1)%M==(r*r-2)%M==0
    assert pow(a,2*k,M)==i%M
    assert pow(a,4*k,M)==M-1
    for z in [i,1]:
        chi = [jacobi(pow(a,pow(5,t,8*k),M)-z,M) for t in range(2*k)]
        assert 0 not in chi
        delta = [chi[t]*chi[t+k] for t in range(k)]
        assert all(delta[t]==delta[0]*(-1)**t for t in range(k))
        for _ in range(k+1):
            chi = [u*v for u,v in zip(chi,chi[1:]+chi[:1])]
        assert set(chi)=={-1}
    print("Both sign identities hold at k =",k)

def exact(N):
    # Direct divisor removal, using only recurrence and integer division.
    remaining = [0,1]
    for _ in range(2*N-1):
        remaining.append(2*remaining[-1]+remaining[-2])
    factors = [[] for _ in range(N+1)]
    for p in range(3,N+1,2):
        if not factors[p]:
            for m in range(p,N+1,2*p):
                factors[m].append(p)
    for d in range(2,2*N+1):
        for j in range(2*d,2*N+1,d):
            remaining[j],r = divmod(remaining[j],remaining[d])
            assert r==0
    assert remaining[7]==169 and remaining[30]==961
    tested = 0
    for m in range(3,N+1,2):
        if covered(factors[m]):
            for j in [m,2*m]:
                v = remaining[j]
                assert isqrt(v)**2!=v
                tested += 1
    print("Covered indices checked by exact divisor removal",tested)

if __name__=="__main__":
    assert not covered([3,5]) and not covered([7])
    assert covered([3,7]) and covered([3,7,11,13,17])
    for e in range(1,10):
        check_signs(1<<e)
    exact(5001)
