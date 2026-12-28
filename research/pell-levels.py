"""Exact finite reductions for pell-levels.md. Python 3.10+, assertions enabled."""
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import runpy
import sys

routines = runpy.run_path(str(Path(__file__).with_name("pell-twin-symbol.py")))
pair, jacobi = routines["pair"], routines["jacobi"]

# Variables for denominator corrections, unit factors, swaps and terminal signs.
# Code (u,v) by 8*u+v after reducing both entries modulo eight.
SIZE = 4180 + 8*64
unit = [1<<i for i in range(SIZE)]

def path(j,k,labels):
    """XOR the local factors for the ordinary Jacobi symbol at j,k."""
    assert j%4==1 and k>0 and k%2==0
    u,v,w,d = j,2,k,1
    row = labels[k%8]
    while True:
        q,u = divmod(u,w)
        W = 8*(w%8)+d
        if q%2:
            row ^= labels[8+W]  # symbol of zeta^d at B(w,d)
        v = (v-q*d)%8
        if not u:
            assert v%2
            return row ^ labels[4180+64*v+W]
        V = 8*(u%8)+v
        row ^= labels[80+64*min(V,W)+max(V,W)]
        u,v,w,d = w,d,u,v

def reduce_labels():
    """Use exact Jacobi identities as linear equations over F_2."""
    basis = {}
    for k in range(2,246,2):
        i = 2*pair(k,1<<(2*k))[0]
        M = 1+i*i
        u,v = 0,1
        for j in range(1,8*k,4):
            row = path(j,k,unit)
            chi = jacobi(v+i*u,M)
            assert chi in (-1,1)
            rhs = int(chi<0)
            while row:
                pivot = row.bit_length()-1
                if pivot not in basis:
                    basis[pivot] = (row,rhs)
                    break
                old,sign = basis[pivot]
                row ^= old
                rhs ^= sign
            else:
                assert rhs==0
            u,v = (u+2*v)%M,(2*u+5*v)%M
    # Bit zero is the constant. Each free variable keeps its own higher bit.
    labels = [x<<1 for x in unit]
    for pivot in sorted(basis):
        row,rhs = basis[pivot]
        row ^= unit[pivot]
        while row:
            col = row.bit_length()-1
            rhs ^= labels[col]
            row ^= unit[col]
        labels[pivot] = rhs
    print("Independent equations",len(basis),flush=True)
    return labels

@lru_cache(None)
def rational(M):
    primes = []
    for p in range(3,3000,2):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        u,v = pair(8*M,p)
        if not u and pow(v,(p-1)//2,p)==1:
            primes.append(p)
    return primes

@lru_cache(None)
def divisors(M):
    return [(r,s) for r in range(1,M+1,2) for s in range(1,M//r+1,2)
            if M%(r*s)==0 and gcd(r,s)==1]

@lru_cache(None)
def sign(a,r,S,R,t):
    """One representative with j=R modulo the odd part of r*S."""
    h = 1<<a
    stride = 8*(S&-S)
    m = r*S//(S&-S)
    j = 1+h*t
    j += h*stride*((R-j)*pow(h*stride,-1,m)%m)
    z = pow(j,-1,r)+2*r
    if z%2==0:
        z += r
    k = S*h*((j*z-1)//r)
    assert j%4==1 and j%m==R and z%2 and (j*z-1)%r==0
    bit = path(j,k,labels)
    assert bit in (0,1), "unresolved local factor"
    return bit

@lru_cache(None)
def block(a,M,level,R,t):
    word = 0
    for r,s in divisors(M):
        word = 2*word + sign(a,r,s<<level,R%(r*s),t)
    return word

@lru_cache(None)
def small(a,M,R,parity):
    h = 1<<a
    j = 1+h*parity
    j += 2*h*((R-j)*pow(2*h,-1,M)%M)
    word = 0
    for p in rational(M):
        chi = jacobi(pair(j,p)[0],p)
        assert chi!=0
        word = 2*word + int(chi<0)
    return word

def screen(a,gap,level,M,candidates):
    # The projected triples are (y, even u, odd v). A None input means all.
    h = 1<<a
    L = 8<<level
    units = [z for z in range(1,M) if gcd(z,M)==1]
    width = len(divisors(M))
    @lru_cache(None)
    def signature(R,t):
        word = small(a,M,R,t%2)
        for b in range(level+1):
            word = (word<<width) | block(a,M,b,R,t%(8<<b))
        return word

    out = set()
    for y in range(1<<gap,L,2<<gap):
        if candidates is None:
            evens,odds = range(0,L,2),range(1,L,2)
        else:
            evens = {u for b,u,v in candidates if b==y}
            odds = {v for b,u,v in candidates if b==y}
        if not evens:
            continue
        for B in units:
            seen = {}
            for R in units:
                RB = R*B%M
                for u in evens:
                    key = signature(R,u)^signature(RB,(u+y+h*u*y)%L)
                    seen.setdefault(key,set()).add(u)
            for R in units:
                RB = R*B%M
                for v in odds:
                    key = signature(R,v)^signature(RB,(v+y+h*v*y)%L)
                    for u in seen.get(key,()):
                        if candidates is None or (y,u,v) in candidates:
                            out.add((y,u,v))
    signature.cache_clear()
    return out

def check(a,gap):
    candidates = None
    sizes = []
    for level in range(gap+1,gap+4):
        if candidates is not None:
            n = 4<<level
            candidates = {(y+i,u+j,v+k) for y,u,v in candidates
                          for i in (0,n) for j in (0,n) for k in (0,n)}
        for M in (15,21,35,45,63):
            assert pow(2,12,M)==1
            candidates = screen(a,gap,level,M,candidates)
            # For a square, the exponent of the lower-level prime is <=14.
            # Thus 16 | u implies 2^gap | u (Section 4).
            candidates = {(y,u,v) for y,u,v in candidates
                          if u%16 or u%(1<<gap)==0}
            sizes.append(len(candidates))
            if not candidates:
                print(a,gap,sizes,flush=True)
                return
    raise AssertionError((a,gap,len(candidates),min(candidates)))

if __name__=="__main__":
    # Optional arguments select a single shard by zero-based number and count.
    assert __debug__
    start,step = map(int,sys.argv[1:]) if len(sys.argv)>1 else (0,1)
    assert 0<=start<step
    labels = reduce_labels()
    for a in range(2+start,28,step):
        for gap in (1,3,4,5,6,7,8,9,10):
            if a<=gap+17:
                check(a,gap)
        block.cache_clear()
        sign.cache_clear()
    print("Passed shard",start,"of",step,flush=True)
