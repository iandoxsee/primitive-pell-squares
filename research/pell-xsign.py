"""Optional verification of the twice-odd Pell signs. Requires SymPy."""
from math import gcd
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

ordinary = run_path(str(Path(__file__).with_name("pell-symmetry.py")))
signed = ordinary["signed"]
jacobi = ordinary["verify"]["jacobi"]


def pell(j):
    """Return (X_j, P_j) as integers via repeated multiplication by alpha."""
    x, p = 1, 0
    for _ in range(abs(j)):
        x, p = x + 2*p, x + p
    if j < 0:
        if j % 2:
            x = -x
        else:
            p = -p
    return x, p


def direct(m, t):
    x, p = pell(signed(m))
    z = pell(8*t)[0]
    sign = jacobi(x - 1 + 2*z*p, 2*z*z - 1)
    assert sign in (-1, 1)
    return int(sign < 0)


def formula(m, t):
    """Evaluate via the crossing congruence for the Dedekind differences."""
    def crossings(x):
        return sum(2*(i*x % m) > m for i in range(1, (m+1)//2))
    x = 4*t
    j = signed(m)
    g = (3*((m*m-1)//8) - int(m % 8 in (3, 5))) % 4
    assert g == (2*(j//8)) % 4
    total = crossings(x) - crossings(2*x) + crossings(4*x) - crossings(8*x)
    result = (m*total + g) % 4
    assert result in (0, 2)
    return result//2


def shifted(m, t):
    return ordinary["sign"](abs(signed(m)+16*t), t)


def main():
    comparisons = units = 0
    for m in range(1, 120, 2):
        for t in range(-m, m+1):
            bit = direct(m, t)
            assert bit == shifted(m, t) == shifted(m, t+m)
            for u in (3, 5, 7, 9):
                assert bit == shifted(u*m, signed(u)*t)
            comparisons += 1
            if gcd(m, t) == 1:
                assert bit == formula(m, t)
                units += 1
    print("Direct comparisons", comparisons, "including", units, "unit positions")


if __name__ == "__main__":
    main()
