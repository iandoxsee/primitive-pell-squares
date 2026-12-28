"""Small proof table and optional witness checks for pell-both.md.
Run without -O. The witness routine assumes its input is a prime > 7.
"""
from math import isqrt
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Run without -O")

def N(q,u):
    return sum(i*u%q>q//2 for i in range(1,q//2+1))

def small_table():
    for q in range(1,3841,16):
        if q%3==0 or q%5==0:
            continue
        tests = [i<<j for i in (1,3,5,15) for j in range(3)]
        assert (N(q,4)-N(q,32))%4==0
        if q%3==2:
            assert any((N(q,4*t)-N(q,32*t))%4==2 for t in tests)
        else:
            assert all(N(q,t)%4==0 for t in (4,8,16,12,24,48))
    print("Period 3840 table passed")

def witness(q,sign):
    """Find two nonzero positions with unequal signs using the proof."""
    if q%8 in (3,5):
        return 1,q-1
    j = q if q%4==1 else -q
    r = 1 if j%16==1 else -7
    a = ((j-r)&(r-j)).bit_length()-1
    z = pow(r,-1,q)
    first = sign(q,z)
    for i in (1,3,5,15):
        for k in range(2*a-2 if i<=3 else 3):
            t = (i<<k)*z%q
            if sign(q,t)!=first:
                return z,t
    raise AssertionError(q)

def examples():
    sign = runpy.run_path(str(Path(__file__).with_name("pell-symmetry.py")))["sign"]
    assert all(sign(7,t)==0 for t in range(7))
    count = 0
    for q in range(11,100001,2):
        if any(q%i==0 for i in range(3,isqrt(q)+1,2)):
            continue
        x,y = witness(q,sign)
        assert 0<x<q and 0<y<q and sign(q,x)!=sign(q,y)
        count += 1
    print("Primes with two witnessed signs",count)
    for q in (17,23,31,73,257,65537):
        print(q,witness(q,sign))

if __name__=="__main__":
    small_table()
    examples()
