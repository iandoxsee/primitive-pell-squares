"""After the multiplier checks, print the exceptional even parameters for p>100."""
from math import prod, gcd
from sympy import divisors, cyclotomic_poly
# Reuse the factors certified recursively in pell-multiplier.py.
import runpy
from pathlib import Path
P=runpy.run_path(str(Path(__file__).with_name("pell-multiplier.py")))
def kernel(x):
    out=set()
    for q in P["factors"](int(x)):
        while x%q==0:
            out.symmetric_difference_update([q])
            x//=q
    assert x==1
    return out
def basis(a):
    b={}
    for d in divisors(a):
        if d<3:continue
        F=abs(int(cyclotomic_poly(d,polys=True).eval(-1)))
        u=kernel(P['norm'](d)*F)
        while u and max(u) in b:
            u^=b[max(u)]
        assert u
        b[max(u)]=u
    return b
def contains(B,u):
    u=u.copy()
    while u and max(u) in B:
        u^=B[max(u)]
    return not u
for a in range(2,101,2):
    if a%7==0 or a%30==0:continue
    B=basis(a)
    t=kernel(a//2)
    even=contains(B,t)
    odd=sorted(p for p in B if p>100 and contains(B,t^{p}))
    if even or odd:print(a,even,odd)
