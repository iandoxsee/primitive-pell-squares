"""Optional checks of the signs for four times an odd index. Requires SymPy."""
from math import gcd
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

ordinary = run_path(str(Path(__file__).with_name("pell-symmetry.py")))
signed = ordinary["signed"]
sign = ordinary["sign"]
def direct(j, t):
    k = 8*t
    pair = ordinary["verify"]["pair"]
    i = (2 if k > 0 else -2)*pair(abs(k), 1 << (2*abs(k)))[0]
    modulus = 1+i*i
    a,b = pair((j-1)//2, modulus)
    result = ordinary["verify"]["jacobi"](b+i*a, modulus)
    assert result in (-1, 1)
    return int(result < 0)


def bit(m, t, a=None):
    j = signed(m)
    if a is None:
        a = 2-j
    return sign(abs(j+8*a*t), t) ^ sign(abs(j-8*a*t), -t)


def formula(m, t):
    def crossings(x):
        return sum(2*(i*x % m) > m for i in range(1, (m+1)//2))
    count = (crossings(4*t)-crossings(16*t)) % 4
    assert count in (0, 2)
    return count//2


def main():
    comparisons = units = jacobi = 0
    for m in range(1, 120, 2):
        for t in range(m+1):
            result = bit(m, t)
            assert result == bit(m, t+m)
            for a in (1, 5, -3, 9):
                assert result == bit(m, t, a)
            for u in (3, 5, 7, 9):
                assert result == bit(u*m, signed(u)*t)
            comparisons += 1
            if gcd(t, m) == 1:
                assert result == formula(m, t)
                units += 1
            if 1 <= t <= 8:
                j = signed(m)
                k = 8*(2-j)*t
                assert result == direct(j+k, t) ^ direct(j-k, -t)
                jacobi += 1
    print("Comparisons", comparisons, "unit positions", units, "Jacobi", jacobi)


if __name__ == "__main__":
    main()
