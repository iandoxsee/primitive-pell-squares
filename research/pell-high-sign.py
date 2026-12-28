"""Optional checks for Pell signs at indices divisible by eight. Requires SymPy."""
from math import gcd
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

ordinary = run_path(str(Path(__file__).with_name("pell-symmetry.py")))
signed = ordinary["signed"]
sign = ordinary["sign"]
pair = ordinary["verify"]["pair"]
jacobi = ordinary["verify"]["jacobi"]


def main():
    comparisons = nonunits = 0
    for s in range(3, 125, 2):
        k = signed(s)
        modulus = pair(s, 1 << (2*s))[0]
        a, b = pair((k-1)//2, modulus)
        i = -b*pow(a, -1, modulus) % modulus
        assert (i*i + 1) % modulus == 0
        for h in (2, 4, 8, 16, 32):
            for j in range(-59, 62, 4):
                e = int(j % 8 == 5)
                p = pair(h*j, modulus)[0]
                character = jacobi(1+(-1)**e*2*i*p, modulus)
                t = h*j*pow(8, -1, s)
                epsilon = (-1)**(e + int(h == 2))
                assert character == (-1)**sign(s, epsilon*t)
                g = gcd(s, j)
                correction = int(s//g % 8 in (3, 5))
                assert sign(s, -t) ^ sign(s, t) == correction
                comparisons += 1
                nonunits += g != 1
    print("Jacobi comparisons", comparisons, "including", nonunits, "nonunits")


if __name__ == "__main__":
    main()
