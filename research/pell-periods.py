"""Proof checks for pell-periods.md. Python 3.10+, SymPy. No numerical integration."""
from pathlib import Path
import runpy
from sympy import Matrix, eye

if not __debug__:
    raise RuntimeError("Run without -O")

local = runpy.run_path(str(Path(__file__).with_name("pell-levels-local.py")))
L = local["compute"]()
path = local["verify"]["path"]
assert L[0] == L[4] == 0  # path's correction for B(1,2)


# A row is 8*x+y for (x,y) modulo eight.
def add(i,j):
    return 8*((i//8+j//8)%8)+(i+j)%8

def swap(i,j):
    return L[80+64*min(i,j)+max(i,j)]

def terminal(i,j):
    return L[4180+64*i+j]

def compare(start,first,second):
    """Difference bit for every pair of paths from a common state."""
    seen = {start:0}
    todo = [start]
    while todo:
        i,j = todo.pop()
        a,b = first(i),first(j)
        x,y = second(i),second(j)
        for r,s in [(a,b),(x,y)]:
            assert ((r//8)*s-(s//8)*r)%2
        edges = [((j,i),swap(a,b)^swap(x,y)),
                 ((add(i,j),j),L[8+b]^L[8+y])]
        for st,bit in edges:
            value = seen[i,j]^bit
            if st in seen:
                assert seen[st]==value
            else:
                seen[st] = value
                todo.append(st)
    assert len(seen)==768
    return seen

def homomorphism_checks():
    def scale(i):
        return 8*(i//8)+(5*i)%8
    for J in [1,5]:
        for K in [0,1]:
            seen = compare((8*J+2,32*K+1),lambda i:i,scale)
            ends = {v^terminal(i,j)^terminal(scale(i),scale(j))
                    for (i,j),v in seen.items() if i<8 and j//8==1}
            assert ends=={int(J==5)}
            for u in [1,5]:
                def image(i):
                    x,y = divmod(i,8)
                    return 8*((J*x+4*K*y)%8)+u*(2*x+y)%8
                def base(i):
                    x,y = divmod(i,8)
                    return 8*x+u*(2*x+y)%8
                seen = compare((8,1),image,base)
                for w in [0,4]:
                    assert seen[8*u,8*w+u]==0
    print("Homomorphism checks passed")

I = (1,0,0,1)
S = (0,-1,1,0)
R = (0,-1,1,-1)
D = (-1,0,0,1)
H = (13,1,64,5)  # maps 0 to 1/5

def multiply(g,h):
    a,b,c,d = g
    x,y,z,w = h
    return a*x+b*z,a*y+b*w,c*x+d*z,c*y+d*w

def inverse(g):
    a,b,c,d = g
    return d,-b,-c,a

def coset(g):
    _,_,c,d = g
    if d%2:
        return c*pow(d,-1,32)%32
    return 32+(d*pow(c,-1,32)%32)//2

def schreier():
    reps = {0:I}
    todo = [I]
    gens = []
    while todo:
        g = todo.pop()
        for t in [S,R]:
            h = multiply(g,t)
            if coset(h) not in reps:
                reps[coset(h)] = h
                todo.append(h)
            M = multiply(h,inverse(reps[coset(h)]))
            assert M[2]%32==0
            gens.append(M)
    assert len(reps)==48 and len(gens)==96
    return reps.values(),gens

basis = eye(48)
def edge(g):
    return basis.row(coset(g))

def integral_row(M):
    """From 0 to infinity and then along the convergents to M(0)."""
    _,b,_,d = M
    out = edge(I)
    a,c = 1,0
    x,y = 0,1
    while d:
        k,r = divmod(b,d)
        b,d = d,r
        e,f = k*a+x,k*c+y
        det = e*c-f*a
        assert abs(det)==1
        out += edge((det*e,a,det*f,c))
        x,y,a,c = a,c,e,f
    assert a*M[3]==c*M[1]
    return out

def pell_character(M):
    _,b,c,d = M
    assert c%32==0
    s = 1 if d%4==1 else -1
    k = (4*s*b)%(8*abs(d))
    bit = path(s*d,k,L) if k else 0
    return 2*bit+int(d%8 in (3,5))

def modular_checks():
    reps,gens = schreier()
    eq = []
    for g in reps:
        gR = multiply(g,R)
        eq += [edge(g)+edge(multiply(g,S)),
               edge(g)+edge(gR)+edge(multiply(gR,R)),
               edge(g)+edge(multiply(D,multiply(g,D)))]
    N = Matrix.hstack(*Matrix.vstack(*eq).nullspace())
    B = Matrix.vstack(*[integral_row(M) for M in gens+[H]])*N
    assert N.shape==(48,3) and B.rank()==1
    for i in range(N.cols):
        if integral_row(H).dot(N.col(i)):
            break
    else:
        raise AssertionError("Normalization fails")
    z = N.col(i)/integral_row(H).dot(N.col(i))
    assert all(v.is_integer for v in z)
    for M in gens:
        assert integral_row(M).dot(z)%4==pell_character(M)
    print("All 96 generator comparisons passed")

if __name__=="__main__":
    homomorphism_checks()
    modular_checks()
