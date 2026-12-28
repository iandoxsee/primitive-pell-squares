# When one prime is much larger than the rest

**Proposed refinement for review.** Let $a\ge3$ be any integer and $p>a$ a prime. With the [primitive Pell factors](pell-result.md), we obtain

$$
L_{ap}\text{ square}\quad\Longrightarrow\quad
\log p < 40\,\varphi(a)\log(8a).
$$

In particular this addresses a range with **two varying primes**, taking $a=q$ prime and $p>(8q)^{40(q-1)}$. It leaves a large gap, including primes of comparable size. The bound is effective but very large. The argument was developed with extensive use of Astra. It depends on the logarithmic estimate in the [first-exponent note](pell-prime.md#2-explicit-logarithmic-bound).

~~~text
                one prime ideal away from a
                             |
           can occur in at most one factor
                             |
            sum the costs over all φ(a) factors
                             |
             choose one with cost ≤ the average
~~~

The [smaller-field estimate](pell-radical.md) improves the ceiling for multipliers with large repeated factors. It also bounds the product of primes of odd multiplicity even without assuming a square.

## 1. Choosing a factor

Use the notation $f=\varphi(a)$, $K=\mathbb Q(\sqrt2,\zeta_a)$, $b=[K:\mathbb Q]$, $x=-\alpha^{2p}$. Put $D=2f$ if $8\mid a$ and $D=4f$ otherwise. Thus $2b\le D$. Assume $L_{ap}$ is a square. We have

$$
\prod_{(j,a)=1}w_j=\alpha^{-pf}L_a L_{ap},\qquad w_j=1-\zeta_a^j/x .
$$

Let $\mathfrak b_j$ be the product of the distinct primes of $K$ away from $a$ at which $w_j$ has odd valuation. These ideals are pairwise coprime because the primitive roots stay distinct after reduction at each such prime. Every prime in their product divides $L_a$ by the displayed identity and the square assumption. Therefore

$$
\prod_j N\mathfrak b_j\le L_a^b,\qquad
N\mathfrak b_j\le L_a^{b/f}\quad\text{for at least one }j .
$$

Choose that $j$. No comparison between different fields is needed. The local removal of squares as in the first-exponent proof bounds the relative discriminant of $F=K(\sqrt{w_j})$ by the ideal $(4a)\mathfrak b_j$ in the sense of divisibility. Hence

$$
|\Delta_F|\le(8a)^D(4a)^b L_a^{b/f}.
$$

Set $L=\log(8a)$. Since $L_a<8^{f/2}$, we obtain $\log|\Delta_F|\le 2DL$. At the chosen complex embedding $1+\sqrt{w_j}$ is again a unit exponentially close to 2, choosing the square root with positive real part. All the estimates there apply to this choice of $j$.

## 2. A simple uniform constant

Use the logarithmic proof with $t=DL$, $r=D/2-1$, $m=r+2$ and $S=9DL$. The sufficient inequalities there before rounding are

$$
4+(3m+2)\log(44D)+2\log D+r\log D+t+D\log(2t)\le S,
\qquad 10D\log(32D)\le S^2 .
$$

Indeed $D\ge8$, $D\le4a$, $\log(44D)\le2L$, $\log D\le L$ and $\log(2t)\le2L$. Thus the first left side is at most $4+(3D+10)L+2L+DL/2+DL+2DL<9DL$. The second follows immediately. Since $DL>25$, also $2\log(4S)+1<DL$ by monotonicity of $u-2\log(36u)-1$ for $u\ge25$. We get

$$
\log p < S+2\log(4S)+1 <10DL\le40\varphi(a)L .
$$

In the excluded range $p\ge (8a)^{40\varphi(a)}$ we also get an odd prime outside $ap$ occurring to odd valuation. In fact $L_{ap}$ is odd by its homogeneous polynomial modulo 2 for indices with an odd prime factor. More explicitly the homogeneous arguments both reduce to 1 at a prime over 2, and $\Phi_{ap}(1)=1$ since $ap$ has at least two prime factors. An odd prime $\ell\mid a$ dividing $L_{ap}$ would require $p\mid\ell\pm1$ by the [order calculation](pell-result.md#assembling-all-powers), impossible for two odd primes with $p>\ell$. And $p\mid L_{ap}$ requires $p\mid L_a$, impossible because $p>L_a$.

## 3. A shorter numerical ceiling

For the small multipliers one can keep the integer arithmetic of the earlier generator and use $t=D J(8a)$ instead. The original verification uses its larger ceiling throughout, so it does not depend on this refinement. To generate the optional shorter input and run it with the [same lifting code](pell-prime.md#4-reproduction), use

~~~sh
python3 dominoes/pell-plan.py --distributed > shorter-plan.txt
./pell-lift < shorter-plan.txt
~~~

The two sufficient inequalities with rounding are checked for each of the 98 multipliers. For example at $a=97$ this lowers the ceiling for $\log p$ from 44,838 to 19,110.

For that row the lifting calculation was also repeated with the shorter input, stopping at prime 20,887 instead of 48,593. The complete 98-row lifting run reported in the [checklist](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/review-sprint.md) used the original input.
