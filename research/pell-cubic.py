"""Checks for pell-cubic.md. Run with Python 3.10+ and SymPy."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

# The finite part of the proof. Modulo 480 suffices even after halving y.
a, b = 0, 1
for _ in range(120):
    for x, y in [(a,b),(b,a)]:
        if y%32 == 0:
            s = 1 if x%4 == 1 else -1
            assert (x-s)%3 == (3*y//2-x+s)%15 == 0
    a, b = b, (3*b-a)%480
assert (a,b) == (0,1)
print("Residue cycle checked")

# Additional checks of the two positions. Primality is unnecessary for
# these symbol evaluations. Generate both orders of consecutive terms.
sign = runpy.run_path(str(Path(__file__).with_name("pell-symmetry.py")))["sign"]
a, b = 0, 1
checks = 0
for _ in range(1537):
    for x, y in [(a,b),(b,a)]:
        if not y or y%32:
            continue
        l = (y & -y).bit_length()-2
        M = 1 << (2*l-1)
        p, q = 1+2*x*y, 1+2*y*y
        t = M*x//8
        assert x*x-3*x*y+y*y == 1
        assert (p*p+p+1)%q == (q*q-q+1)%p == 0
        assert (sign(q,t), sign(q,p*t)) == (1,0)
        checks += 1
    a, b = b, 3*b-a
print("Two-position checks", checks)
