"""Second check of the reciprocity signs using small residue fields. Requires SymPy."""
from pathlib import Path
import runpy
from random import Random
from sympy import Poly, Symbol, factorint, resultant

x = Symbol("x")
cyclo = x**4+1
a = 1+x-x**3
ainv = a-2
verify = runpy.run_path(str(Path(__file__).with_name("pell-levels.py")))

def B(n,v):
    return (a**n if n>=0 else ainv**(-n))-x**v

def representative(i):
    u,v = divmod(i,8)
    return B(u if u<=4 else u-8,v)

def odd_place(expr):
    """Find the sole odd prime ideal, if any, and its valuation from the norm."""
    norm = abs(int(resultant(cyclo,expr,x)))
    assert norm
    factors = factorint(norm)
    factors.pop(2,None)
    if not factors:
        return None
    assert len(factors)==1
    p,e = map(int,next(iter(factors.items())))
    g = Poly(cyclo,x,modulus=p).gcd(Poly(expr,x,modulus=p))
    assert g.is_irreducible and e%g.degree()==0
    return p,g,e//g.degree()

def chi(expr,place):
    """Additive encoding of the odd symbol. Reduce in the polynomial quotient."""
    if place is None:
        return 0
    p,g,e = place
    z = Poly(expr,x,modulus=p).rem(g)
    assert not z.is_zero
    if e%2==0:
        return 0
    power = (p**g.degree()-1)//2
    out = Poly(1,x,modulus=p)
    while power:
        if power&1:
            out = (out*z).rem(g)
        z = (z*z).rem(g)
        power >>= 1
    assert out.degree()==0 and int(out.LC()) in (-1,1)
    return int(out.LC()==-1)

def compute():
    labels = [None]*verify["SIZE"]
    vectors = {i:representative(i) for i in range(64) if i&9}
    places = {i:odd_place(v) for i,v in vectors.items()}
    for k in range(0,8,2):
        labels[k] = chi(a-x**2,places[8*k+1])
    for i,place in places.items():
        labels[8+i] = chi(x**(i%8),place)
        for v in (1,3,5,7):
            labels[4180+64*v+i] = chi(1-x**v,place)
        for j in vectors:
            if i<j and ((i//8)*j-(j//8)*i)%2:
                labels[80+64*i+j] = chi(vectors[i],places[j])^chi(vectors[j],place)
    print("Odd residue characteristics",sorted({p[0] for p in places.values() if p}))
    return labels

def check():
    raw = compute()
    reduced = verify["reduce_labels"]()
    path = verify["path"]
    pair = verify["pair"]
    jacobi = verify["jacobi"]
    count = 0
    for k in range(2,246,2):
        R = 2*pair(k,1<<(2*k))[0]
        M = R*R+1
        for j in range(1,8*k,4):
            u,v = pair((j-1)//2,M)
            assert path(j,k,raw)==int(jacobi(v+R*u,M)<0)
            count += 1
    print("Direct Jacobi comparisons",count)
    rng = Random(849)
    for _ in range(5000):
        j = 4*rng.randrange(-10**20,10**20)+1
        k = 2*rng.randrange(1,10**20)
        assert path(j,k,raw)==path(j,k,reduced)
    print("Large signed comparisons",5000)

if __name__=="__main__":
    check()
