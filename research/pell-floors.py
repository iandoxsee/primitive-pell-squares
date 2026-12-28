"""Proof check for pell-floors.md. Requires Python 3.10+ and SymPy."""
from collections import deque
from math import gcd
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Assertions are required")

sym = runpy.run_path(str(Path(__file__).with_name("pell-symmetry.py")))
I = (1,0,0,1)

def mul(A,B):
    a,b,c,d = A
    e,f,g,h = B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def inv(M):
    a,b,c,d = M
    s = a*d-b*c
    assert abs(s)==1
    return s*d,-s*b,-s*c,s*a

def mod(M):
    return tuple(z%16 for z in M)

def generators():
    rep = {I:I}
    todo = deque([I])
    gens = set()
    while todo:
        V = todo.popleft()
        for E in [(0,1,-1,0),(1,1,0,1)]:
            B = mul(E,V)
            R = mod(B)
            if R not in rep:
                rep[R] = B
                todo.append(B)
            G = mul(inv(rep[R]),B)
            assert mod(G)==I
            if G!=I:
                gens.add(G)
    assert len(rep)==3072
    return gens

def left(M,n):
    a,b,c,d = M
    if n is None:
        return c,d,a,b
    return a+n*c,b+n*d,c,d

def word(M):
    # Record a reduction to I, then reverse it.
    steps = []
    V = M
    def step(n):
        nonlocal V
        steps.append(n)
        V = left(V,n)
    while V[2]:
        step(-(V[0]//V[2]))
        step(None)
    assert abs(V[0])==abs(V[3])==1
    step(-V[1]*V[3])
    # This sequence negates the bottom row.
    flip = [-1,None,1,None,-1,None]
    if V[3]<0:
        for n in flip:
            step(n)
    if V[0]<0:
        for n in [None]+flip+[None]:
            step(n)
    assert V==I
    result = [None if n is None else -n for n in reversed(steps)]
    for n in result:
        V = left(V,n)
    assert V==M
    return result

def rowbit(steps,x,y):
    i,j = 8*(x%8)+2,8*(y%8)+1
    bit = 0
    for n in steps:
        if n is None:
            bit ^= sym["swap"](i,j)
            i,j = j,i
        else:
            if n%2:
                bit ^= sym["labels"][8+j]
            i = 8*((i//8+n*(j//8))%8)+(i+n*j)%8
    return bit

def limits(x):
    return (x-1)//8,(3*x-1)//8

def tri(n):
    return n*(n+1)//2

def floorbit(steps,x,y):
    bit = 0
    for n in steps:
        a,b = limits(y)
        if n is None:
            c,d = limits(x)
            bit ^= (a*c+b*d)&1
            x,y = y,x
        else:
            c,d = limits(x)
            bit ^= n*(tri(a)+tri(b))&1
            x = (x+n*y)%16
            e,f = limits(x)
            bit ^= (a*(c+e)+b*(d+f))&1
    return bit

def formula(q,t):
    a,b = limits(q)
    return sum(1+32*t*i//q+64*t*i//q+128*t*i//q
               for i in range(a+1,b+1))%2

def main():
    gens = generators()
    reps = [(x,y) for x in [1,5,9,13] for y in [8,16]]
    for x,y in reps:
        assert sym["sign"](x,y//8)==formula(x,y//8)
    for G in gens:
        a,b,c,d = G
        steps = word(G)
        words = [(h,word((a,b//h,c*h,d))) for h in [4,8,16]]
        for x,y in reps:
            v = rowbit(steps,x,y)
            for h,W in words:
                v ^= floorbit(W,x,h*y)
            assert v==0,(G,x,y)
    print("Generators",len(gens),"comparisons",len(gens)*len(reps))

if __name__=="__main__":
    main()
