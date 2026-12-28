# Dedekind signs for four times an odd index

**Proposed result for independent review.** Ian Doxsee used Astra extensively in the mathematics, checking and writing. No priority claim is made. We use the [Pell sign list](pell-symmetry.md), its [crossing formula](pell-dedekind.md), and the notation of the [twice-odd calculation](pell-xsign.md).

Let $M$ be odd with at least two distinct prime divisors. Put $R=\operatorname{rad}(M)$, and use $A_m=\pm m\equiv1\bmod4$ for any positive odd $m$. Define
$$
F''_m(t)=S((A_m,A_m),(8t,1)),\qquad
(-1)^{b_m(t)}=F''_m(t)F''_m(-t).
$$
Thus the sign bit $b_m$ **combines the two opposite positions**. Define $B_m(v)=m s(v,m)+(m-1)/4$ and $J_m(v)=B_m(v)-B_m(v/2)$ for units $v$ as in the twice-odd calculation.

**Proposition.** If $L_{4M}$ is square then
$$
\sum_{m\mid R} b_m(t)=0\pmod2\qquad\text{for every integer }t. \tag{1}
$$
The bits are periodic modulo $m$, vanish at position zero and satisfy $b_{mu}(A_u t)=b_m(t)$ for all positive odd $u$. At every unit position, with $x=4t$,
$$
2b_m(t)\equiv J_m(4x)+J_m(2x)\pmod4. \tag{2}
$$
Congruences of rationals use the valuation at two. In particular primes dividing $m$ can include 3.

## 1. Orientation

Write $\alpha=1+\sqrt2$, $\zeta=(1+i)/\sqrt2$, $K=\mathbb Q(\zeta)$, $z=\alpha/\zeta$ and $T=z^4=-\alpha^4$. Use the list of signed indices $j=A_{M/R} A_m$ for $m\mid R$. By Möbius inversion and $P_{2k}=2P_k X_k$, a square $L_{4M}$ requires $\prod_j X_{2j}$ square. Since $T^j-1=-2\alpha^{2j}X_{2j}$, the product $\prod_j(1-T^j)$ has even valuations at every odd prime ideal of $K$.

We claim that $U=\prod_j(1-z^j)$ is square in $K$. The proof is the extra-root argument in [Section 2 of the modulo-seven note](pell-seven.md#2-why-extra-roots-give-valid-tests), with a different fourth root. At every odd prime dividing some $1-z^j$ the residue of $z$ has odd order. Thus for every index $h$ the geometric sum $(1-z^{4h})/(1-z^h)$ is a unit at that prime, since otherwise $z^h$ would be a nontrivial fourth root of unity. This proves even valuations of $U$ at all odd primes.

Normalize the dyadic valuation by $v(2)=1$. Then $v(1-z)=1/4$ since $v(1-\zeta)=1/4$ and $v(1-\alpha)=1/2$. Also $v(1-z^8)=7/2$ by $\alpha^8=577+408\sqrt2$. The indices can be paired within each residue class modulo eight. Indeed they are 1 or 5 modulo eight, and either they are all the same or toggling a prime with $A_p\equiv5\bmod8$ interchanges the classes. Since there are at least two primes, both counts are even. For a pair $j,h$ we have $v(1-z^h)=1/4$ by the odd geometric sum, and
$$
v\left(\frac{1-z^j}{1-z^h}-1\right)\ge7/2-1/4>2.
$$
Each ratio is a local square by Hensel's lemma. Thus $U$ is a local square above 2.

For completeness, $K(\sqrt U)/K$ is unramified at all finite places and split above 2. Its normal closure over $\mathbb Q$ is a Galois extension of degree a power of two, unramified away from 2, since over $K$ we need only the conjugate square roots. Inertia at 2 must be the entire Galois group. Otherwise a maximal proper subgroup containing inertia has index two and would yield a quadratic field unramified at all finite primes. Hence 2 is totally ramified, forcing the split extension $K(\sqrt U)/K$ to be trivial.

Each $\alpha^j-\zeta^j=-\zeta^j(1-z^j)$. The product of the factors $-\zeta^j$ is square since there are evenly many odd indices. The product of the $F''_{(M/R)m}$ at any common position must therefore be positive. The determinants are odd, so there is no zero character. Combine opposite positions $\pm A_{M/R}t$ and use scaling below to obtain (1).

## 2. Evaluation and removal of the exponents

Take any $j=A_m$ and any integer $a\equiv1\bmod4$. For the moment consider the pair of ordinary signs
$$
F_{|d_+|}(t) F_{|d_-|}(-t),\qquad
x=4t,\qquad d_\pm=j\pm2ax.
$$
For $a=2-j$ this is exactly $(-1)^{b_m(t)}$. At the denominator primes $\alpha^{\pm8t}=\zeta$ for the corresponding sign, so
$$
\alpha^{d_\pm}-i=\zeta^{2-j}(\alpha^j-\zeta^j).
$$
Here $A_{|d_\pm|}=d_\pm$. The extra factor $\zeta^{2-j}$ contributes trivially, since its symbol depends only on the denominator row modulo eight by [Hilbert reciprocity](pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember), and at $(0,1)$ there is no odd support.

We show that the bit of the pair is independent of $a$. At $t=0$ both signs are positive. Otherwise, by symmetry, take $t>0$. First suppose $\gcd(t,m)=1$. With signed convention $s(v,-d)=-s(v,d)$ set
$$
H(d)=s(8x,d)-s(x,d).
$$
Twice the bit of the pair is congruent to $H(d_+)+H(d_-)$ modulo four. Indeed for each sign use the [crossing identity and the sum of squares](pell-dedekind.md#1-counting-crossings), subtracting the second bit instead of adding it. For positive $d\equiv1\bmod4$ these identities give $2f_{|d|}(t)+e(m)\equiv H(d)$ since $d\equiv j\bmod8$ and $d^2\equiv1\bmod4$. For negative $d$ the same holds because negating the Dedekind sum absorbs the extra $2[|d|\equiv3\bmod8]=2e(m)$. The two copies of $e(m)$ cancel on subtraction, and replacing $t$ by $-t$ negates $H$.

Apply Dedekind reciprocity to $H(d_+)+H(d_-)$. Since $a\equiv1\bmod4$ the two arguments modulo $8x$ are $j\pm2x$. Twice using the [half-shift identity](pell-xsign.md#3-changing-the-denominator-in-the-dedekind-formula) yields
$$
\begin{aligned}
s(j+2x,8x)+s(j-2x,8x)
&=3s(j+2x,4x)-s(j+2x,2x)\\
&=-3s(j,4x)+8s(j,2x)-3s(j,x).
\end{aligned}
$$
Consequently
$$
\begin{aligned}
H(d_+)+H(d_-)&=3s(j,4x)-8s(j,2x)+5s(j,x)+Q_a,\\
Q_a&=\frac7{12}\left[\left(x-\frac1{8x}\right)
\frac{2j}{j^2-4a^2x^2}-\frac j{4x}\right].
\end{aligned}
$$
Here $Q_a\equiv Q_1\bmod4$ because the difference of the two reciprocal denominators is divisible by $4x^2(a^2-1)$ in the ring of rationals integral at two, and $8\mid a^2-1$. Applying reciprocity back to denominator $j$ gives, modulo four,
$$
-3s(4x,j)+8s(2x,j)-5s(x,j)
+\frac{x(-15j^2+4x^2+7)}{12j(4x^2-j^2)}.
$$
The last term vanishes modulo four since $4\mid x$ and the parenthesis in the numerator is a multiple of eight. Differences of these Dedekind sums are integral at two by the sum-of-squares identity. Thus the displayed expression is congruent to $s(4x,j)-s(x,j)$, which gives (2) because $j\equiv1\bmod4$. In particular the bit is independent of $a$ at unit positions.

Finally let $g=\gcd(t,m)$ at an arbitrary position. Divide $j,t$ by $A_g$ keeping $a$ unchanged. This divides both $d_\pm$ by $A_g$, so neither ordinary sign changes by [ordinary scaling](pell-symmetry.md#3-proof-of-the-reduction). Now the position is a unit, proving independence of $a$ in general. Scaling $m,t$ to $mu,A_u t$ therefore preserves the bit, even though the particular choice $a=2-j$ changes. Periodicity follows since $g$ is unchanged by adding $m$ to $t$, and the resulting unit positions agree modulo $m/g$. This proves the proposition.

## 3. Optional checks

Run **python3 pell-four-sign.py** with SymPy installed and assertions enabled. The [checker](pell-four-sign.py) tests the symmetrization, several choices of $a$, scaling, periodicity and the crossing interpretation of (2). It does not verify the field argument.
