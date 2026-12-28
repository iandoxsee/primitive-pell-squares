# Four times an odd number with at least two distinct prime divisors

**Proposed proof for independent review.** Ian Doxsee used Astra extensively for the discovery, calculations, checks and writing. This note uses the [sign formula at four times an odd index](pell-four-sign.md), the [many-prime projective sums](pell-many.md) and the [Dedekind eta obstruction](pell-doubling.md). The sign argument uses earlier computer-assisted proofs. We make no claim of priority.

**Theorem.** For every positive odd $M$ with at least two distinct prime divisors, $L_{4M}$ is nonsquare. The odd primes may occur to arbitrary positive powers.

~~~text
A square at 4M
    ↓ combine the sign tests at opposite positions
The sawtooth sum is invariant under multiplication by four
    ↓ the cotangent bit becomes invariant under inversion
Consecutive positions have equal bits
    ↓ compare the two sums including the two-prime correction
Contradiction to the eta obstruction
~~~

## 1. Multiplication by four

Let $n=\operatorname{rad}(M)$, $k=\omega(n)\ge2$, and suppose $L_{4M}$ is square. Write $A_s=\pm s\equiv1\bmod4$ for the signed representative of any positive odd integer $s$. Use the bits $b_m(t)$ of the [fourfold sign calculation](pell-four-sign.md). They are even functions of $t$, they satisfy $b_{mu}(A_u t)=b_m(t)$, and
$$
\sum_{m\mid n} b_m(t)=0\pmod2\qquad\text{for all integers }t.
$$
Put $B_m(x)=m s(x,m)+(m-1)/4$ for $s$ the ordinary Dedekind sum. At a unit position, with $x=4t$, the formula for the bit gives
$$
2b_m(t)\equiv
\big(B_m(4x)-B_m(2x)\big)+\big(B_m(2x)-B_m(x)\big)
=B_m(4x)-B_m(x)\pmod4.
\tag{1}
$$
The cancellation uses the indicated signs before dividing by two. Congruences of rationals allow odd denominators.

Use the sums $D,T$ of [Section 1 of the many-prime note](pell-many.md#1-two-sums-on-projective-positions). Its divisor formulas, 2-integrality and affine reduction apply unchanged for $k=2$ since $4\mid\varphi(n)$. In the affine chart write $c=au\bmod n$ with $a=\gcd(c,n)$ and $u$ a unit. Put $w=n/a$ and choose $z$ with $4z\equiv u\bmod n$. The formula for $D$ and (1) give
$$
\begin{aligned}
D(4c,1)-D(c,1)
&=\sum_{A\mid a,\ m\mid w}\mu(n/(Am))\frac nm
\left[B_m(4(a/A)u)-B_m((a/A)u)\right]\\
&\equiv 2\sum_{A\mid a,\ m\mid w} b_m((a/A)z)\\
&=2\sum_{A\mid a,\ m\mid w} b_{Am}(A_a z)
\equiv0\pmod4 .
\end{aligned}
$$
Here the weight multiplying each even difference is odd, and the second equality of bit sums follows by evenness and scaling. Every divisor of $n$ occurs once.

For a projective pair $[c:d]$ with $\gcd(c,d,n)=1$ write $c=au,d=bv\bmod n$ with $a=\gcd(c,n),b=\gcd(d,n)$ and $u,v$ units. Then $D(c,d)=\mu(b)D(ab y,1)$ with $y$ a unit congruent to $u/(bv)$ modulo $n/(ab)$. Multiplying $c$ by four replaces $y$ by $4y$. Thus
$$
D(4c,d)\equiv D(c,d)\pmod4
\tag{2}
$$
for every pair, including those with neither coordinate a unit.

## 2. The exact correction between the two bits

For $V=D,T$ set
$$
j_V[c:d]=\frac{V(c,d)-V(c,2d)}2\pmod2.
$$
We show these are defined and compute their difference without assuming that the corrections vanish for two primes. Write $e(m)=[m\equiv\pm3\bmod8]$ and $\ell(m)=[m\equiv3\bmod4]$.

In the divisor formulas for $D,T$, let $A\mid a,B\mid b,m\mid n/(ab)$. The coefficients of $B_m$ in the two sums are respectively $\mu(n/(ABm))n/m$ and $\mu(n/(ABm))AB$. Doubling $d$ halves the argument, always a unit modulo $m$. By the [crossing identity](pell-dedekind.md#1-counting-crossings) and Gauss's lemma, the resulting difference in $B_m$ has parity $e(m)$. The sum of these parities vanishes because $e(m)$ is linear in the chosen prime indicators modulo two and there are $k\ge2$ independent indicators in total. Thus both numerators are even. Taking their **difference** gives
$$
j_D[c:d]+j_T[c:d]
=\sum_{A,B,m}\frac{n/m-AB}{2}e(m)
=\sum_{A,B,m}\ell(n/(ABm))e(m)
\pmod2.
\tag{3}
$$
The Möbius signs can be dropped here since the coefficient differences were even before division.

With $k\ge3$ the last sum vanishes, since each monomial has degree at most two and omits a free indicator. With $n=pq$ only the product of the two indicators contributes, giving
$$
j_D[c:d]+j_T[c:d]
=e(p)\ell(q)[p\nmid cd]+e(q)\ell(p)[q\nmid cd].
\tag{4}
$$
Indeed $p$ can occur in $m$ precisely if $p\nmid cd$, and likewise for $q$. Both cases of (3) are invariant under multiplying either coordinate by two.

## 3. From inversion to consecutive positions

By common unit scaling,
$$
2j_D[2c:d]+2j_D[c:d]\equiv D(2c,d)-D(c/2,d)\equiv0\pmod4
$$
by (2). Hence $j_D[2c:d]=j_D[c:d]$. Equations (3) and (4) give the same invariance for $j_T$. By symmetry of $T$ and common unit scaling this implies
$$
j_T[d:c]=j_T[2c:d]=j_T[c:d].
$$

The [four-term cotangent identity](pell-bridge.md#2-a-four-term-equation-including-nonunits) applies at every projective pair with $c,d,c-d$ nonzero modulo $n$. Its proof works for any odd $n$ with the present $T$, since the sum is over units and the normalizing constant is one fourth of their number. It gives
$$
j_T[c:d]+j_T[d:c]+j_T[c-d:d]+j_T[c-d:c]=0.
$$
Use $c=t+1,d=t$ for $1\le t\le n-2$. The first two terms cancel and inversion gives $j_T[t:1]=j_T[t+1:1]$.

This constant is zero. Indeed the unit formula for $T$ gives
$$
T(1,1)=2T(1,2)=\frac1{12}\prod_{p\mid n}(p^2-1).
$$
Here $B_m(1)=2B_m(2)=(m^2-1)/12$ by the three-term cotangent identity at 1, also true for $m=1$ by direct evaluation. Since $k\ge2$, the product has 2-adic valuation at least six, more than sufficient for $j_T[1:1]=0$. Also $j_T[0:1]=0$ by definition of $T$.

The affine reduction from Section 1 gives $j_D[au:bv]=j_D[ab y:1]$, because doubling $d$ halves $y$. The correction (4) has the same value at these two positions since the same primes divide the respective coordinate products. Thus $j_T$ vanishes everywhere.

It follows that $j_D$ vanishes everywhere if $k\ge3$, and equals the right side of (4) if $k=2$. The first possibility contradicts the [Dedekind eta obstruction](pell-doubling.md) since $8\mid\varphi(n)$. The second contradicts the [two-prime eta argument](pell-eta-pair.md), which allows exactly this correction. This completes the proof.

## 4. Small checks

Run **python3 pell-four.py** with assertions enabled. The [optional verifier](pell-four.py) checks the correction, affine reduction and cotangent bit relations at 4,028 projective positions across eleven moduli. At the 2,325 affine positions it compares the change in the sawtooth sum under multiplication by four with bits computed from the two shifted floor formulas. The calculations use exact arithmetic. They do not replace the earlier finite proof inputs or the analytic argument.
