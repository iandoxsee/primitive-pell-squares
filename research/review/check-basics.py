"""Independent checks for basics-review.md. Standard library only, Python 3.10+.

No files imported from dominoes/. The floor certificate uses direct floor sums on
transformed representatives. A second calculation checks the scaling potential
against every ordered pair of primitive rows of odd determinant modulo eight.
"""
from functools import cache
from math import gcd, isqrt
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def pell(k):
    # alpha^k = X + P sqrt(2)
    X, P = 1, 0
    for _ in range(abs(k)):
        X, P = X + 2*P, X + P
    if k < 0:
        s = (-1)**abs(k)
        X, P = s*X, -s*P
    return X, P


def norm(row):
    u, v = row
    X, P = pell(u)
    if v % 2:
        if u % 2:
            return 2*(2*P - (1 if v in (1,7) else -1))**2
        return 4*X*X - 2
    assert u % 2
    return 4*X*X if v % 4 == 0 else 8*P*P


def rows(u, v):
    return (u+4) % 8 - 4, v % 8


VECTORS = [r for r in product(range(-4,4),range(8)) if any(i%2 for i in r)]


@cache
def roots(p):
    """All primitive eighth roots, as a+b sqrt(h) over F_p."""
    f = 1 if p % 8 == 1 else 2
    h = next(i for i in range(2,p) if pow(i,(p-1)//2,p) != 1)

    def mul(x, y):
        a, b = x
        c, d = y
        return (a*c+h*b*d)%p, (a*d+b*c)%p

    result = []
    for z in product(range(p),range(1 if f == 1 else p)):
        zz = mul(z,z)
        if mul(zz,zz) == (p-1,0):
            result.append(z)
    assert len(result) == 4
    return f, h, mul, result


def evaluate(row, p, z):
    u, v = row
    X, P = pell(u)
    _, _, mul, _ = roots(p)
    z3 = mul(z,mul(z,z))
    a, b = 1, 0
    for _ in range(v):
        a, b = mul(z,(a,b))
    return (X+P*(z[0]-z3[0])-a)%p, (P*(z[1]-z3[1])-b)%p


@cache
def place(row):
    value = norm(row)
    assert value > 0
    while value % 2 == 0:
        value //= 2
    if value == 1:
        return None
    p = next(i for i in range(3,value+1,2) if value % i == 0)
    assert all(p%i for i in range(2,isqrt(p)+1))
    f, h, _, choices = roots(p)
    hits = [z for z in choices if evaluate(row,p,z) == (0,0)]
    assert len(hits) == f
    if f == 2:
        assert hits[0][0] == hits[1][0] and (hits[0][1]+hits[1][1])%p == 0
    e = 0
    while value % p**f == 0:
        value //= p**f
        e += 1
    assert value == 1 and e > 0
    return p, f, h, hits[0], e


def char(V,W):
    r = place(W)
    if r is None:
        return 0
    p, f, h, z, e = r
    a, b = evaluate(V,p,z)
    reduction = a if f == 1 else (a*a-h*b*b)%p
    assert reduction
    return (e%2)*int(pow(reduction,(p-1)//2,p) != 1)


@cache
def swap(V,W):
    return char(V,W) ^ char(W,V)


@cache
def add(W):
    # For odd d the character of zeta^d is the sign of the odd
    # part of the absolute norm among 1,9 (mod 16).
    if W[1]%2 == 0:
        return 0
    r = norm(W)
    while r%2 == 0:
        r //= 2
    assert r % 16 in (1,9)
    return int(r % 16 == 9)


def scaling():
    def times(V):
        return rows(5*V[0],V[1])

    def pot(V,W):
        u, v = V
        w, d = W
        return int(d%2 == 0 and (d-2*(u*d-v*w))%8 != 0)

    pairs = ends = 0
    for V,W in product(VECTORS,repeat=2):
        u, v = V
        w, d = W
        if (u*d-v*w)%2 == 0:
            continue
        pairs += 1
        Z, H = times(V), times(W)
        assert swap(V,W) ^ swap(Z,H) == pot(V,W) ^ pot(W,V)
        assert add(W) ^ add(H) == pot(V,W) ^ pot(rows(u+w,v+d),W)
        if u == 0:
            assert char(V,W) ^ char(Z,H) == pot(V,W)
            ends += 1
    assert pairs == 1536 and ends == 128
    print("Scaling potential verified on",pairs,"ordered pairs and",ends,"ends")
    print("Residue characteristics",sorted({place(V)[0] for V in VECTORS if place(V)}))


def symbol(x,y):
    """Bit of S((x,2),(y,1)). Stop at a purely dyadic denominator."""
    assert x%4 == 1 and y%8 == 0
    v, d, result = 2, 1, 0
    while y:
        q = x//y
        x -= q*y
        v = (v-q*d)%8
        if q%2:
            result ^= add(rows(y,d))
        result ^= swap(rows(x,v),rows(y,d))
        x,y,v,d = y,x,d,v
    assert d%2
    return result


def literal(x,y):
    q = abs(x)
    assert x%4 == 1 and y%8 == 0 and gcd(q,y) == 1
    return sum(1+(4*y*i)//q+(8*y*i)//q+(16*y*i)//q
               for i in range(q//8+1,3*q//8+1))%2


def generators():
    # Right multiplication by R=[[0,-1],[1,0]], T and T^-1.
    identity = 1,0,0,1
    rep = {identity:identity}
    elements = [identity]
    gens = set()
    for a,b,c,d in elements:
        for U in ((b,-a,d,-c),(a,b+a,c,d+c),(a,b-a,c,d-c)):
            key = tuple(x%16 for x in U)
            if key not in rep:
                rep[key] = U
                elements.append(U)
            A,B,C,D = U
            e,f,g,h = rep[key]
            # U times inverse of the representative is in Gamma(16).
            G = A*h-B*g, B*e-A*f, C*h-D*g, D*e-C*f
            assert G[0]*G[3]-G[1]*G[2] == 1
            assert tuple(x%16 for x in G) == identity
            gens.add(G)
    assert len(elements) == 3072
    print(len(elements),"residue matrices and",len(gens)-1,"nonidentity generators")
    return gens


def floors():
    bases = [(x,y) for x in (1,-3,5,-7) for y in (8,0 if x==1 else -16)]
    count = 0
    for a,b,c,d in generators():
        for x,y in bases:
            u, w = a*x+b*y, c*x+d*y
            assert literal(u,w) == symbol(u,w), (u,w,x,y)
            count += 1
    print("Direct transformed floor comparisons including base cases",count)


def arithmetic():
    # Re-evaluate the signs from Jacobi symbols with positive Pell indices
    # for the modulus. No call to the local symbol code in 'jacobi'.
    def jacobi(a,b):
        a %= b
        sign = 0
        while a:
            if a%2 == 0:
                a //= 2
                sign ^= int(b%8 in (3,5))
            else:
                sign ^= int(a%4 == b%4 == 3)
                a,b = b%a,a
        assert b == 1
        return sign

    def signed(q):
        return q if q%4 == 1 else -q

    units = imprimitive = 0
    for q in range(1,202,2):
        j = signed(q)
        ell = (j-1)//2
        A, B = pell(ell+1)[1], pell(ell)[1]
        for t in range(q):
            i = 2*pell(8*t)[1]
            bit = jacobi(A+i*B,1+i*i)
            assert bit == symbol(j,8*t)
            g = gcd(t,q)
            assert bit == literal(signed(q//g),8*(t//signed(g)))
            if g != 1:
                imprimitive += 1
                continue
            units += 1
            def N(x):
                return sum(x*k%q > q//2 for k in range(1,q//2+1))
            def s4(x):
                return sum((2*k-q)*(2*(x*k%q)-q) for k in range(1,q))
            lhs = 2*bit + int(q%8 in (3,5)) - 2*int(q%8 == 3)
            assert (lhs - N(4*t) + N(32*t))%4 == 0
            assert (4*lhs - s4(32*t) + s4(4*t))%16 == 0
    print("Jacobi and literal floor comparisons",units,"units and",imprimitive,"nonunits")


if __name__ == "__main__":
    scaling()
    floors()
    arithmetic()
