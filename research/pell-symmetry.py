"""Uniform sign reduction in pell-symmetry.md. Python 3.10+, SymPy.
Run without arguments for the proof check and experiments, or supply two
distinct odd primes for a search for an all-exponent certificate.
"""
from pathlib import Path
import runpy
import sys
from sympy import factorint, primerange

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

local = runpy.run_path(str(Path(__file__).with_name("pell-levels-local.py")))
verify = local["verify"]
labels = local["compute"]()

def scale(i):
    # A row (x,v) modulo 8 is encoded by 8*x + v.
    x,v = divmod(i,8)
    return 8*(5*x%8)+v

def add(i,j):
    return 8*((i//8+j//8)%8)+(i+j)%8

def swap(i,j):
    return labels[80+64*min(i,j)+max(i,j)]

def terminal(i,j):
    return labels[4180+64*i+j]

def prove_scaling():
    """Check that the difference of the two path sums is a potential."""
    seen = {(10,1):0, (42,1):0}  # first row (1,2) or (5,2)
    todo = list(seen)
    ends = 0
    while todo:
        i,j = todo.pop()
        v = seen[i,j]
        a,b = scale(i),scale(j)
        assert ((i//8)*j-(j//8)*i)%2
        if i<8:  # possible terminal numerator (0,i)
            assert i%2 and terminal(i,j)^terminal(a,b)==v
            ends += 1
        edges = [((j,i),swap(i,j)^swap(a,b)),
                 ((add(i,j),j),labels[8+j]^labels[8+b])]
        for state,bit in edges:
            if state in seen:
                assert seen[state]==v^bit
            else:
                seen[state] = v^bit
                todo.append(state)
    assert (len(seen),ends)==(1536,128)
    print("Scaling proof checked",len(seen),"states and",ends,"terminal states")

def signed(q):
    return q if q%4==1 else -q

def sign(q,t):
    """0 for positive, 1 for negative. q can be any positive odd integer."""
    k = 8*(t%q)
    return verify["path"](signed(q),k,labels) if k else 0

def direct(j,t):
    """Ordinary Jacobi calculation, with signed index j and positive t."""
    k = 8*t
    i = 2*verify["pair"](k,1<<(2*k))[0]
    M = 1+i*i
    a,b = verify["pair"]((j-1)//2,M)
    h = verify["jacobi"](b+i*a,M)
    assert h in (-1,1)
    return int(h<0)

def check_small():
    count = 0
    for q in range(1,200,2):
        for t in range(1,25):
            expected = sign(q,t)
            assert expected==direct(signed(q),t)
            for d in [5,-3,-7,9]:
                if q<=9:
                    t1 = d*t%(abs(d)*q) or abs(d)*q
                    assert expected==direct(d*signed(q),t1)
                assert expected==sign(abs(d)*q,d*t)
            count += 1
    print("Direct comparisons",count,"plus scaling samples")
    assert sign(17,1)==0 and sign(17,7)==1
    assert any(sign(5,t)!=sign(5,-3*t) for t in range(1,5))
    assert all(sign(7,t)==0 for t in range(7))
    for p in [3,5]:
        assert any(sign(p,t)!=sign(p,-7*t) for t in range(1,p))

def generators(q):
    """One generator for each odd prime order, plus order four if present."""
    for l,e in factorint(q-1).items():
        l = int(l)
        if l==2 and e==1:
            continue
        order = 4 if l==2 else l
        b = 2
        while pow(b,(q-1)//l,q)==1:
            b += 1
        a = pow(b,(q-1)//order,q)
        assert pow(a,order,q)==1 and pow(a,order//l,q)!=1
        yield order,a

def experiment(bound):
    count = checks = 0
    record = (0,0,0)
    for prime in primerange(11,bound+1):
        q = int(prime)
        count += 1
        for order,a in generators(q):
            for t in range(1,q):
                if sign(q,t)!=sign(q,a*t):
                    record = max(record,(t,q,order))
                    checks += 1
                    break
            else:
                raise AssertionError(("Unexpected symmetry",q,order,a))
    print("Experimental bound",bound,"primes",count,"generators",checks)
    print("Largest first witness (t, q, order)",record)

def certificate(p,q,limit=128):
    """Inputs assumed prime. A miss proves nothing."""
    if min(p,q)<3 or p*q%2==0 or p==q:
        raise ValueError("Supply two distinct odd primes")
    for t in range(1,limit+1):
        for m,r in [(q,p),(p,q)]:
            u = signed(r)*t%m
            if sign(m,t)!=sign(m,u):
                return ("Unequal signs at modulus, positions",m,t%m,u)
        if sign(p*q,t)^sign(p,t)^sign(q,t):
            return ("Three-sign identity fails at",t)
    return "Inconclusive within this search"

if __name__=="__main__":
    prove_scaling()
    if len(sys.argv)==1:
        check_small()
        experiment(100000)
    else:
        p,q = map(int,sys.argv[1:])
        print(certificate(p,q))
