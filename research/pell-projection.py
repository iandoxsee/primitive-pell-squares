"""Optional checks of constants and sample products. Python 3.10+, standard library."""
from math import isqrt
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

def constants():
    # With 1/q < epsilon/100, the probability bound beats 6 epsilon.
    assert 14*(F(1,2)-F(1,100))-F(42**2,10**4)>6
    # For L+1 <= 4097 r^2 and sqrt(R) = 2^32 r^4.
    assert F(4097*30,2**32)<F(6,10**4)
    # Height estimate, using log 2 < 0.7 and log(3/2)>0.4.
    assert F(64*7,10)+9<54
    assert F(2*54*4,4096)<F(4,10)
    # Exact threshold comparison at r=4d.
    assert 129+2*18==165
    print("Constant comparisons passed")

def test(q,r,v):
    # Bit 1 means the negative sign. Pack all residues into bit arrays.
    d = [((16*i//q)^(2*i//q))&1 for i in range(q)]
    rows = []
    for j in range(r):
        a = pow(v,j,q)
        rows.append(sum(d[a*i%q]<<i for i in range(q)))
    subgroup = {pow(v,j,q) for j in range(2*r)}
    assert len(subgroup)==2*r
    assert pow(v,r,q)==q-1
    count = 0
    for mask in range(1,1<<r):
        w = 0
        for j,row in enumerate(rows):
            if mask>>j&1:
                w ^= row
        if w in (0,(1<<q)-2):
            return False
        for c in range(1,q):
            if c in subgroup:
                continue
            if all(((w>>t)^(w>>(t*c%q)))&1==0 for t in range(1,q)):
                return False
        count += 1
    return count

if __name__=="__main__":
    constants()
    for r in range(1,9):
        q = 1000+(1-1000)%(2*r)
        while any(q%p==0 for p in range(2,isqrt(q)+1)):
            q += 2*r
        v = next(a for a in range(2,q) if pow(a,2*r,q)==1
                 and all(pow(a,j,q)!=1 for j in range(1,2*r)))
        n = test(q,r,v)
        assert n==(1<<r)-1
        print("Experimental sample prime, r, subsets",q,r,n)
