import argparse
import sympy as s

parser = argparse.ArgumentParser(description="Generate the primitive Pell lifting input")
parser.add_argument("--distributed", action="store_true",
                    help="Use the optional discriminant bound in pell-unbalanced.md")
args = parser.parse_args()

x=s.Symbol('x')
def make(a):
    # G_a(X) = product over primitive inverse pairs of (X+z+1/z).
    d=s.totient(a)//2
    pol=s.cyclotomic_poly(a,x,polys=True)
    c=[2,x]
    for i in range(2,d+1): c.append((x*c[-1]-c[-2]).expand())
    ans=pol.nth(d)+sum(pol.nth(d+i)*c[i] for i in range(1,d+1))
    return [int(i) for i in s.Poly((-1)**d*ans.subs(x,-x),x).all_coeffs()]
from sympy import totient

def lg(x):
    return (7*(int(x)-1).bit_length()+9)//10
def bound(a):
    phi=int(totient(a))
    D=4*phi if a%8 else 2*phi
    t=D*lg(8*a) if args.distributed else D*(1+lg(8*a)+(phi+2)//3)
    r=D//2-1
    S=2*t+4*D+r*lg(8*t*D*D)+(4*(r+2)+6)*lg(32*D)
    assert 4+(3*(r+2)+2)*lg(44*D)+2*lg(D)+r*lg(D)+t+D*lg(2*t)<=S
    assert 10*D*lg(32*D)<=S*S
    return S+2*lg(4*S)+1
for i in range(3,101):
    v=make(i)
    assert max(map(abs,v)) < 2**62
    print(i,bound(i),len(v)-1,*v)
