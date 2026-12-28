"""Optional checks for pell-double-odd.md. Python 3.10+, standard library."""
from functools import cache
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

def signed(n):
    return n if n%4==1 else -n

@cache
def companion(m,t):
    # Scale to a unit, shift the denominator, use the literal floor formula.
    g=gcd(m,t)
    if g!=1:
        return companion(m//g,t//signed(g)%(m//g))
    d=abs(signed(m)+16*t)
    assert gcd(t,d)==1
    return sum(1+32*t*i//d+64*t*i//d+128*t*i//d
               for i in range(d//8+1,3*d//8+1))%2

def check(ps):
    n=prod(ps)
    divs=[d for d in range(1,n+1) if n%d==0]
    units=[x for x in range(1,n) if gcd(x,n)==1]
    saw=[0]+[2*x-n for x in range(1,n)]
    # Direct D(c,1) multiplied by 4n.
    D=[sum(saw[c*x%n]*saw[x] for x in units) for c in range(n)]
    inv2=pow(2,-1,n)
    diff=[D[c]-D[c*inv2%n] for c in range(n)]
    assert all(x%8==0 for x in diff)
    j=[x//8%2 for x in diff]  # n is odd
    assert any(j)
    changes=0
    inv8=pow(8,-1,n)
    for c in range(n):
        # The signed argument in the proof is A_a*u/8 for c=a*u.
        a=gcd(c,n)
        z=signed(a)*(c//a)*inv8%n
        bit=sum(companion(d,z%d) for d in divs)%2
        assert j[c]^j[4*c%n]==bit
        changes+=bit
    assert changes>0
    return changes

def formal():
    # Formal multiplication in F_2[U,U^{-1}], sets encode nonzero coefficients.
    def mul(A,B):
        C=set()
        for a in A:
            for b in B:
                C^={a+b}
        return C
    P={1,-1}
    R=mul({3},mul(mul(P,P),P^{0})^P)
    assert R==mul({5,0},{1,0})
    assert mul(R,{4,3,2,1,0})=={10,0}

if __name__=='__main__':
    formal()
    for ps in [(3,5,7),(3,5,11),(3,7,11),(5,7,11),(7,11,13),(3,5,7,11)]:
        print(prod(ps),"positions checked, changes under four",check(ps))
