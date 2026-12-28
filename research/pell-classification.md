# Which primitive Pell factors are squares?

[Consolidated manuscript](pell-manuscript.md) · [PDF](pell-manuscript.pdf) · [Audit and replay](pell-audit.md) · [Prior results](pell-literature.md)

**Version guide.** This page maps the longer original proof. The consolidated version replaces the state graph with a local proof of scaling, combines the mixed-prime cases and reduces the prime-2 computation. Use the audit link for its two verification commands.

**Proposed computer-assisted proof for independent review.** Ian Doxsee used Astra extensively for the mathematics, programming, internal audits and writing. This is a research draft. There is no claim of priority, external verification or formal verification. The argument is distributed across the linked notes. This page gives the case split, the dependencies and the reproduction instructions.

Let $P_0=0$, $P_1=1$ and $P_{k+2}=2P_{k+1}+P_k$. Write $(1+\sqrt2)^k=X_k+\sqrt2 P_k$. Remove from $P_N$ the primitive factors already counted at its proper divisors. By Möbius inversion the result is
$$
L_N=\prod_{d\mid N}P_{N/d}^{\mu(d)}.
$$
These are the Sylvester–Pell numbers [A008555](https://oeis.org/A008555). See [the background and earlier results](pell-result.md) for Robinson's question. The term “primitive factor” here includes all the multiplicities in this definition.

**Proposed theorem.** For $N\ge2$, $L_N$ is a square if and only if $N=7$ or $N=30$. Separately $L_1=1$.

Both examples follow from the recurrence. We have $L_7=P_7=169=13^2$. Since $P_{2j}=2X_jP_j$,
$$
L_{30}=\frac{X_{15}X_1}{X_3 X_5}
=\frac{275807}{7\cdot41}=961=31^2.
$$

## Exhaustive split

Write $N=2^a M$ with $M$ odd. Let $r$ count the distinct primes of $M$. Exponents in $M$ can be arbitrary positive integers.

~~~text
                              r = 0         r = 1          r = 2         r ≥ 3
a = 0                         N = 1         only 7         none          none
a = 1                         none          none           only 30       none
a = 2                         none          none           none          none
a ≥ 3                         none          none           none          none
~~~

### At most one odd prime

* For $M=1$ and $a\ge1$, $L_N=2X_{2^{a-1}}$. All $X_k$ are odd by the recurrence, so the 2-adic valuation is one.
* For $a=0$ and $M=p^b$, use the [odd prime-power proof](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#2-a-nonsquare-estimate-for-every-higher-odd-prime-power). For $b=1$, a square $P_p=y^2$ gives $X_p^2+1=2y^4$. Ljunggren's theorem gives only $(1,1),(239,13)$ in positive integers, occurring at indices 1 and 7. For $b>1$ the argument traps the quotient strictly between squares or uses a trace estimate.
* For $a\ge1$ and $M=p^b$, let $v=2^{a-1}p^{b-1}$. The doubling identity gives $L_N=X_{vp}/X_v$. Use [Section 5 of the prime-2 proof](pell-two.md) with its trace and shifted-coefficient arguments for $v\ge64$, then [Sections 2–4 of the companion proof](pell-companion.md) for $v<64$. The latter uses an explicit bound for logarithms and modular lifting. See the [audit and separate computation](pell-two-audit.md). This route proves nonsquareness of $X_{vq}/X_v$ for every $v\ge1$ and odd $q\ge3$. It bypasses the larger first-exponent calculation.

### Two or more odd primes

| Power of two | Proof for $r=2$ | Proof for $r\ge3$ |
|---|---|---|
| $a=0$ | [Five equations for odd pairs](pell-pair-short.md) | [Cancellation over subsets](pell-many.md) |
| $a=1$ | [Corrected equations and the exception 30](pell-double-pair.md) | [Period ten](pell-double-odd.md) |
| $a=2$ | [Opposite positions](pell-four.md) | [Same proof](pell-four.md) |
| $a\ge3$ | [Paired lifts](pell-high.md) | [Same proof](pell-high.md) |

These rows together with the preceding three cases exhaust all indices. The special pair in the second row is $M=3^i5^j$. After taking out one copy of each prime there are just 30 possible residues of $3^{i-1}5^{j-1}$ modulo 840 for $(i,j)\ne(1,1)$. Tests at 281, 13 and 83 discard respectively 22, 7 and 1. Thus higher exponents cannot repeat the exception. The [earlier proof of the odd pair case](pell-bridge.md) is an alternative using the weight rule and matched levels in some residue classes.

## How the arguments fit together

1. The [quadratic symbol calculation](pell-twin-symbol.md), [sign reduction](pell-symmetry.md), [floor formula](pell-floors.md) and [arithmetic Dedekind conversion](pell-dedekind.md#1-counting-crossings) turn a square into simultaneous equations. Scaling removes the repeated prime powers. At $g=\gcd(m,t)$ the ordinary sign reduces to modulus $m/g$ at position $t/A_g$, where $A_g=\pm g\equiv1\pmod4$. The sign of this divisor matters. The even rows use different inputs at [twice](pell-xsign.md), [four times](pell-four-sign.md) and [higher powers of two times](pell-high-sign.md) an odd number.
2. Write $n=\operatorname{rad}(M)$. Compare a sum at $[c:d]$ and $[c:2d]$ modulo $n$, taking half their difference modulo two. This records a single bit. The [divisor formulas](pell-many.md) handle even positions where neither coordinate is invertible. The [cotangent relations](pell-bridge.md#2-a-four-term-equation-including-nonunits) couple adjacent positions. These identities are used independently of the odd-index square assumption.
3. In the simplest odd case, five equations force the bit $W(t)$ at $[t:1]$ to satisfy $W(t-1)+W(t+1)=W(t/2)$ in characteristic two. A second relation from multiplication by eight forces period nine. Squarefreeness and the values at $0,\pm1$ then force zero. The twice-odd row instead gives period ten in the homogeneous case. At two primes a nonzero correction can give an impossible local pattern in either row. Four times an odd number uses opposite signs. Higher powers use pairs of odd lifts to cancel the rational correction in Dedekind reciprocity.
4. The [eta obstruction](pell-doubling.md#2-summing-over-a-rational-path) rules out vanishing of all the bits. It compares a rational path with the path obtained by dividing all fractions by two. If all changes vanished, a fractional power of an eta product would have bounded Fourier denominators. Direct expansion gives unbounded powers of two in those denominators. For two odd primes the [extra terms cancel along the path](pell-eta-pair.md). This argument uses the general path calculation in Sections 2–4 of the eta note and makes no assumption about the Pell square problem.

No proof of the [one-prime sign symmetry conjecture](pell-symmetry.md#2-the-remaining-one-prime-question) is needed. The separate question of whether $qL_N$ can be a square for an odd prime $q\mid N$ remains [a further obstruction for the domino problem](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/paley-rank.md).

## Replaying the calculations

From this directory, use Python 3.10 or newer with SymPy and assertions enabled, and g++ with C++17 support.

~~~sh
python3 check-pell-classification.py
python3 check-pell-classification.py --extra
~~~

The [driver](check-pell-classification.py) runs the following finite checks. The second command repeats them and adds diagnostics.

| Calculation | Expected result |
|---|---|
| [Associated Pell quotient audit](pell-two-audit.cpp) | 230,400 direct cases, 63 starting checks and 9,387 lifting stages |
| [Sign scaling](pell-symmetry.py) | 1,536 states and 128 terminal states |
| [Floor formula](pell-floors.py) | 690 generators and 5,520 comparisons |
| [Matched levels](pell-matched.py) for the earlier odd-pair route | 1,024 initial triples and no survivors |
| [Exceptional pair](pell-double-pair.py) | All 30 residue classes excluded for higher exponents |

The additional checks include [10,805 odd-pair positions](pell-pair-short.py), [5,088 many-prime positions](pell-many.py), [426 path comparisons](pell-doubling.py), [4,028 positions for four times an odd number](pell-four.py) and [a separate calculation for higher powers](pell-high-replay.py) with 1,281 cases including 591 nonunits. These illustrate the identities. The driver cannot verify universal deductions, applicability of cited theorems or completeness of the mathematical reductions.

## Points for independent review

The most valuable checks would be to rederive the local symbol rules and the scaling certificate, verify the treatments of nonunits and the signed indices in the even cases, reconstruct the path congruence and logarithmic eta transformation, and audit the estimates for associated Pell quotients. A correction to the earlier eta draft changes the linear coefficient of $V$ from $1-\varphi(n)$ to $\mu(n)-\varphi(n)$. The two expressions agree for two primes. For every squarefree $n$ used here the corrected coefficient is odd, as required for the denominator argument.
