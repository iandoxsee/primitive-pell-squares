"""Exact checks and a usable nonsquare certificate for pell-eight.md."""
from itertools import product
from math import isqrt, prod
from pathlib import Path
import runpy
import sys

routines = runpy.run_path(str(Path(__file__).with_name("pell-twin-symbol.py")))
pair, jacobi = routines["pair"], routines["jacobi"]

def level(p):
    j = p if p%4==1 else -p
    return ((j-1)&(1-j)).bit_length()-1

def positions(a):
    return {pow(1+(1<<a),u,8<<a):u for u in range(8)}

def negative(u):
    return u%8 in (3,5)

def criterion(steps,u,marks=(3,5)):
    # Keep the eight possible positions only, adding counts modulo two.
    S = {u%8}
    for t in steps:
        S ^= {(v+t)%8 for v in S}
    return len(S.intersection(marks))%2==1

def even_marks(a):
    return {2:(5,7),3:(1,7)}.get(a,(3,5))

def certificate(factors):
    """Distinct primes with positive exponents. A single factor of 2 is allowed."""
    factors = dict(factors)
    even = factors.pop(2,0)
    if not factors or even>1:
        raise ValueError("Use an odd part above 1 and at most one factor of 2")
    a = min(map(level,factors))
    table = positions(a)
    steps = [table[(p if p%4==1 else -p)%(8<<a)] for p in factors]
    u = sum((e-1)*t for e,t in zip(factors.values(),steps))%8
    return a,steps,u,criterion(steps,u,even_marks(a) if even else (3,5))

def direct(a):
    k = 1<<(2*a-2)
    i = 2*pair(k,1<<(2*k))[0]
    M = i*i+1
    r,s = pair(k,M)
    rt = (2*(s-r))%M
    assert rt*rt%M==2
    def evaluate(j,even=False):
        if even:
            u,v = pair(j,M)
            return jacobi(v-u+rt*u-1,M)
        u,v = pair((j-1)//2,M)
        return jacobi(v+i*u,M)
    return evaluate

def checks():
    signs = 0
    for a in range(2,9):
        H = direct(a)
        table = positions(a)
        assert len(table)==8
        bound = min(1<<(a+1),32)
        for x in range(-bound,bound):
            j = 1+(x<<a)
            u = table[j%(8<<a)]
            assert H(j)==(-1 if negative(u) else 1)
            expected = -1 if u in even_marks(a) else 1
            assert H(j,True)==H(-j,True)==expected
            signs += 3
        for x in (3,9,23):
            for y in (-5,-3,7):
                # Directly check the Jacobi quotient used in Section 2.
                j = 1+(x<<a)
                assert H(j)==H(j+(y<<(a+3)))
                signs += 2
    print("Direct signed character evaluations",signs)
    total = 0
    for n in range(1,6):
        for t in product(range(1,8),repeat=n):
            weight = sum(x&-x for x in t)
            for u in range(8):
                ans = criterion(t,u)
                if weight>=5:
                    assert ans==(weight==5)
                    for b in (2,3):
                        assert criterion(t,u,even_marks(b))==ans
                if n==2 and t[0]%2 and t[1] in (2,6):
                    s = u if u%2 else u+t[0]
                    assert ans==(s%4==t[1]//2)
                total += 1
    print("Step lists and starting positions checked",total)
    # Independent integer recurrence and inclusion-exclusion at m <= 5001.
    P = [0,1]
    for _ in range(5000):
        P.append(2*P[-1]+P[-2])
    count = [0,0]
    for m in range(3,5002):
        if m%4==0:
            continue
        z = m
        factors = {}
        if z%2==0:
            factors[2] = 1
            z //= 2
        for p in range(3,isqrt(m)+1,2):
            while z%p==0:
                factors[p] = factors.get(p,0)+1
                z //= p
        if z>1:
            factors[z] = 1
        if not certificate(factors)[3]:
            continue
        top,bot = 1,1
        for choice in product((0,1),repeat=len(factors)):
            term = P[m//prod(p for p,b in zip(factors,choice) if b)]
            if sum(choice)%2:
                bot *= term
            else:
                top *= term
        L,r = divmod(top,bot)
        assert not r and isqrt(L)**2!=L
        count[int(m%2==0)] += 1
    print("Certificates checked on exact primitive factors through 5001 (odd, even)",count)

if __name__=="__main__":
    if len(sys.argv)==1:
        checks()
    else:
        # Supply one p^e argument per prime. Primality is assumed.
        factors = {}
        for arg in sys.argv[1:]:
            p,e = map(int,arg.split("^"))
            if p<2 or (p>2 and p%2==0) or p in factors or e<1:
                raise ValueError("Use distinct primes and positive exponents")
            factors[p] = e
        a,t,u,ok = certificate(factors)
        print("Minimum level",a,"steps",t,"start",u)
        print("Nonsquare by the eight-position test" if ok else "Inconclusive")
