"""Standalone checks for pell-seven.md. Python 3.10+, no dependencies."""
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Run without -O")

@lru_cache(None)
def prime(p):
    assert p>=3 and all(p%i for i in range(2,isqrt(p)+1))
    return p

def chi(n,p):
    a = pow(n,(prime(p)-1)//2,p)
    assert a in (0,1,p-1)
    return -1 if a==p-1 else a

def pell(n):
    """Exact X_n, P_n."""
    if n<0:
        x,y = pell(-n)
        return (-x,y) if n%2 else (x,-y)
    x,y = 1,0
    for _ in range(n):
        x,y = x+2*y,x+y
    return x,y

def root13(j):
    # z = 6+5t in F_13[t]/(t^2-2). Character via the norm.
    u,v = 1,0
    for _ in range(j%28):
        u,v = (6*u+10*v)%13,(5*u+6*v)%13
    return chi((1-u)**2-2*v*v,13)

def root_test(c,r,p,z,L):
    """Check z^r + z^(-r) against the chosen quadratic Pell unit."""
    assert (c,r) in ((0,2),(1,2),(1,4),(2,2))
    T = (-6,6,-34)[c]
    assert (T*T-4)%p
    assert (z**(2*r)-T*z**r+1)%prime(p)==0
    assert pow(z,L,p)==1 and z%p!=1
    return [chi(1-pow(z,j,p),p) for j in range(L)]

def term_test(c,p,L):
    """For c=0 use P_j. For c>0 use X_(2^(c-1)*j)."""
    d = 1<<max(c-1,0)
    x,y = pell(L*d)
    assert y%p==0 and chi(x,p)==1
    return [chi(pell(d*j)[int(c==0)],p) for j in range(L)]

def check_columns():
    assert chi(2,13)==-1
    u,v = 1,0
    for j in range(1,29):
        u,v = (6*u+10*v)%13,(5*u+6*v)%13
        if j==4:
            assert (u,v) in ((10,2),(10,11))
    assert (u,v)==(1,0)
    assert pell(7)[1]==13**2
    for c in [0,2,3,4,5]:
        # It suffices for the signs to repeat. Allow a negative scalar
        # in the doubling cycle and check the signed rows directly.
        R = term_test(c,13,28)
        if c==0:
            S = [root13(j) for j in range(28)]
        elif c==2:
            S = root_test(2,2,113,7,28)
        else:
            S = term_test(c,113,28)
        U = range(1,28,4)
        table = {}
        for j in U:
            k = min(j%7,-j%7)
            entry = R[j],S[j]
            assert table.setdefault(k,entry)==entry
        assert len({table[k] for k in [1,2,3]})==3
        assert all(0 not in table[k] for k in [1,2,3])
        assert 0 not in table[0] if c else table[0]==(0,1)
        print("c =",c,"columns",*(table[k] for k in [1,2,3,0]))
    # Multiplying the index of X by eight changes it by 28 times
    # an integer for c>=3. X_28 is a square scalar modulo both primes.
    for p in (13,113):
        x,y = pell(28)
        assert not y%p and chi(x,p)==1
    for j in range(1,9,2):
        assert pell(j)[1]%8==[1,5,5,1][j//2]
    assert tuple(t%8 for t in pell(8))==(1,0)

def xorset(S,b,L):
    return S.symmetric_difference((a*b)%L for a in S)

def lists(S,seven,L):
    if not seven:
        return list(S)
    return list(S)+[(-7*x)%L for x in S]

def positive(t,indices):
    return prod(t[x] for x in indices)==1

def one_prime():
    # One prime besides 2 and a possible single 7.
    L = 112
    U = [i for i in range(1,L,4) if i%7 in (2,3,4,5)]
    for x in U:
        assert pow(x,12,L)==1
    even = [term_test(1,p,L) for p in (13,113,209441)]
    for p,z in [(113,52),(113,61),(337,27),(337,310),(1535466241,228487)]:
        even.append(root_test(1,2,p,z,L))
    odd = [term_test(0,p,L) for p in (113,337,239)]
    odd += [root_test(0,2,p,z,L) for p,z in [(113,11),(113,41),(337,7),(337,48)]]
    odd.append([root13(j) for j in range(L)])
    for tests,seven in [(odd,True),(even,False),(even,True)]:
        for a,e in product(U,range(12)):
            indices = lists([pow(a,e,L),pow(a,e+1,L)],seven,L)
            assert all(t[j] for t in tests for j in indices)
            assert not all(positive(t,indices) for t in tests)
    print("One-prime lists checked",3*len(U)*12)

def closure():
    L = 112
    U = [i for i in range(1,L,4) if i%7]
    steps = [i for i in U if i%7 in (2,3,4,5)]
    tests = [term_test(1,p,L) for p in (13,113,209441)]
    tests += [root_test(1,r,p,z,L) for r,p,z in
              [(4,113,20),(4,113,39),(4,337,97),(4,337,135),
               (2,113,52),(2,337,27),(2,1535466241,228487)]]
    assert all(t[i] for t in tests for i in range(1,L,4))
    def expand(states):
        return {xorset(S,x,L) for S in states for x in steps}
    twice = expand(expand({frozenset([x]) for x in U}))
    seen = set()
    todo = expand(twice)
    while todo:
        seen.update(todo)
        todo = expand(todo)-seen
    assert len(twice)==720 and len(seen)==4176
    for seven in [False,True]:
        def passes(S):
            J = lists(S,seven,L)
            return all(positive(t,J) for t in tests)
        assert not any(passes(S) for S in seen)
        remaining = [S for S in twice if passes(S)]
        assert len(remaining)==1
        S, = remaining
        assert len(S)==4
        for w,a,b in product(U,steps,steps):
            if xorset(xorset(frozenset([w]),a,L),b,L)==S:
                assert a%8==b%8==5
        print("Seven included",seven,"two-step survivor",sorted(S))
    print("States from three or more steps",len(seen))


def last_pairs():
    for L in [96,240]:
        def rows(*args):
            return [term_test(1,k,L) if isinstance(k,int) else
                    root_test(1,*k,L) for k in args]
        def verify(tests,A,B,W,seven):
            count = 0
            for a,b,w in product(A,B,W):
                J = lists([w,w*a%L,w*b%L,w*a*b%L],seven,L)
                # A zero is inconclusive, so demand a strict negative.
                assert any(prod(t[x] for x in J)==-1 for t in tests)
                count += 1
            print("Period",L,"seven included",seven,"tuples excluded",count)
        W = range(1,L,4)
        U = [i for i in W if i%8==5 and gcd(i,L)==1]
        if L==96:
            tests = rows((2,17,7),97,(2,97,15),193,(2,577,35),
                         (2,1153,199),(4,1153,95),(4,1153,536))
            for seven in [False,True]:
                verify(tests,U,U,W,seven)
            verify(tests,U,[-3],W,True)
        else:
            tests = rows((2,17,7),19,31,(2,31,9),(4,31,3),97,241,
                         (2,241,23),(2,601,223))
            verify(tests,U,[-3],W,False)
            tests = rows((2,17,7),19,(2,31,22),97,(2,241,23))
            verify(tests,[5],[-3],[w for w in W if gcd(w,15)>1],False)

def endpoints():
    X = lambda i: pell(i)[0]
    for c in range(1,6):
        d = 2**(c-1)
        q,r = divmod(X(7*d),X(d))
        assert r==0 and isqrt(q)**2!=q
    primes = (13,113,449)
    for p in primes:
        x,y = pell(224)
        assert y%p==0 and chi(x,p)==1
    for d in [32,64,128]:
        assert any(chi(X(d)*X(7*d),p)==-1 for p in primes)
    assert X(15)==31**2*X(3)*X(5)
    print("Endpoints checked")

if __name__=="__main__":
    check_columns()
    one_prime()
    closure()
    last_pairs()
    endpoints()
