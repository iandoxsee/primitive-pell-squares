# Primitive Pell factors at multiples of eight

**Proposed proof for independent review.** Ian Doxsee used Astra extensively for the derivation, exploration, checking and writing. The proof uses the [high-power sign test](pell-high-sign.md), the [Dedekind formula](pell-dedekind.md), the [projective sums](pell-many.md) and the [eta obstruction](pell-doubling.md), including the [two-prime variant](pell-eta-pair.md). Some of these inputs rely on finite proof checks. We make no claim of priority.

**Theorem.** Let $a\ge3$ and let $M$ be odd with at least two distinct prime factors. Then $L_{2^a M}$ is nonsquare, with all exponents in $M$ unrestricted.

~~~text
A square forces a constraint at every odd test modulus
    ↓ choose paired representatives of all odd lifts
The rational terms from reciprocity cancel
    ↓ sum over the lifts
The doubling bits themselves are unchanged by doubling
    ↓ compare two consecutive positions
All cotangent bits are zero, contradicting the eta obstruction
~~~

## 1. Pairing lifts after reciprocity

Write $n=\operatorname{rad}(M)$, $w=M/n$, $h=2^{a-2}$, and $A_j=\pm j\equiv1\bmod4$ for odd positive $j$. Use $f_k(t)$ for the bit of the [ordinary sign](pell-symmetry.md), one for a negative sign. Rational congruences are taken at two, so odd denominators are allowed. Let $s(x,y)$ denote the Dedekind sum at modulus $y$, with each integral sawtooth value zero, including when the arguments are not coprime.

Suppose the asserted factor is square. We use the [high-power sign test](pell-high-sign.md) at odd moduli $wb$ with $b$ any positive odd integer. The ordinary scaling formula gives
$$
f_{wb}(h A_{wm}/8)=f_b(h A_m/8)
$$
for each $m\mid n$, taking division by eight modulo the corresponding odd modulus. Indeed we can use an integer representative for $h A_m/8\bmod b$ and multiply it by $A_w$ to obtain the first argument. The consequence needed here is
$$
\sum_{m\mid n} \big(f_b(h A_m/8)+f_{b'}(h A_m/8)\big)=0\pmod2
\quad\text{if}\quad b'\equiv b\pmod n,\quad b'\equiv-b\pmod8. \tag{1}
$$
In particular any sign reversal at the Galois step of that test occurs at both moduli together. Reversing the position at modulus $b$ changes the bit by $\epsilon(b/g)$, where $g=\gcd(m,b)$ and $\epsilon(r)=[r\equiv\pm3\bmod8]$, by scaling and the [opposite-position formula](pell-many.md). This change is the same for $b'$ because $g$ is unchanged and $b'/g\equiv-b/g\bmod8$.

Fix **any** residue $t$ modulo $n$, allowing nonunits. For each odd class modulo $2^a$ choose one positive representative $b$ in that class with $b\equiv t\bmod n$. Pair the opposite odd classes and require their representatives to satisfy
$$
b'\equiv-b\pmod{2^{a+4}} .
$$
This is possible by the Chinese remainder theorem. The higher precision in this choice will absorb even denominators in reciprocity.

Fix a divisor $m$ of $n$ and write $g=\gcd(b,m)=\gcd(t,m)$, $u=m/g$, $r=b/g$. By scaling,
$$
f_b(h A_m/8)=f_r(h A_u/8).
$$
The latter position is a unit at modulus $r$. Write $\sigma=A_u/u$ and $X=2^{a-3}u$. The [crossing and sum-of-squares identities](pell-dedekind.md#1-counting-crossings) give
$$
2 f_r(h A_u/8)\equiv
\sigma\big(s(8X,r)-s(X,r)\big)-H(r)\pmod4,
\qquad H(r)=\epsilon(r)-2[r\equiv3\bmod8].
$$
Indeed the two crossing arguments are $\sigma X$ and $8\sigma X$. The factor $r^2$ in the Dedekind difference may be dropped since the difference is integral at two. This includes $r=1$ with both signs positive and both sums zero.

Apply ordinary Dedekind reciprocity, which is valid here since $\gcd(r,8X)=1$:
$$
s(8X,r)-s(X,r)=s(b,2^{a-3}m)-s(b,2^a m)
+\frac7{12}\left(\frac Xr-\frac{r+1/r}{8X}\right). \tag{2}
$$
We used $s(gx,gy)=s(x,y)$, obtained by grouping lifts in the sawtooth sum. For the paired representative $r'=b'/g$ the function $H$ changes sign. The correction fraction in (2) also changes sign modulo four in the sense that the two fractions sum to zero modulo four. Indeed $r'+r$ and $1/r'+1/r$ are divisible at two by $2^{a+4}$, and the largest power of two in a denominator of the displayed correction, apart from odd factors, is $2^{a+2}$.

Thus the pair sum of the Dedekind differences in (2) is an even rational at two and equals twice the corresponding sum of sign bits modulo four. Multiplying by either $\sigma$ or $\mu(n/m)$ does not change that congruence because the pair sum is even. Sum over divisors and over pairs, using (1), to obtain
$$
\sum_{m\mid n}\mu(n/m)
\sum_b\big(s(b,2^a m)-s(b,2^{a-3}m)\big)\equiv0\pmod4 . \tag{3}
$$

## 2. Collapsing the sum to a doubling equation

For a fixed $m\mid n$, write $L_0=s(t,m)$ and let $L_i$ for $i\ge1$ be the sum of $s(b,2^i m)$ over the odd classes $b$ modulo $2^i m$ equal to $t$ modulo $m$. These $L_i$ are local notation for sums, unrelated to the primitive factors in the theorem. The [half-shift identity](pell-xsign.md#3-changing-the-denominator-in-the-dedekind-formula) gives
$$
L_2=3L_1-L_0,\qquad L_i=3L_{i-1}-2L_{i-2}\quad(i\ge3).
$$
In fact pair the two lifts differing by $2^{i-1}m$. The half-shift identity still holds for nonunits by removing their odd gcd with $m$. For $i=2$ only one odd class contributes at the last denominator. For $i\ge3$ each class contributes twice there. Induction gives
$$
L_i=(2^i-1)L_1-(2^{i-1}-1)L_0\qquad(i\ge1).
$$
The inner sum in (3) is $L_a-8L_{a-3}$ for $a\ge4$, or $L_3-4L_0$ for $a=3$. Either way it equals $7(L_1-L_0)$.

For odd $b\equiv t\pmod m$,
$$
L_1=s(b,2m)=3s(t,m)-s(2t,m)-s(t/2,m).
$$
To see this, sum $s(b,2m)+s(b+m,2m)$ by the same sawtooth argument as the half-shift identity. The even summands give $2s(t,m)$. For odd summands the two second sawtooths combine by the duplication formula. Extending the resulting sum to all indices gives $s(t,m)$, from which the even indices subtract $s(2t,m)$. The summand $s(b+m,2m)$ is $s(t/2,m)$ by removal of the common two. Here and below division by two in an argument modulo an odd integer is modular.

Use the sawtooth sum $D$ of the [many-prime argument](pell-many.md). Inclusion-exclusion, allowing nonunit arguments, gives $D(t,1)=n\sum_{m\mid n}\mu(n/m)s(t,m)$. Consequently (3) implies
$$
2D(t,1)-D(2t,1)-D(t/2,1)\equiv0\pmod4 \qquad\text{for every } t. \tag{4}
$$

## 3. From the affine chart to the contradiction

For projective pairs $[c:d]$ modulo $n$ with $\gcd(c,d,n)=1$ write
$$
j_D(c/d)=\frac{D(c,d)-D(c,2d)}2\bmod2,\qquad
j_T(c/d)=\frac{T(c,d)-T(c,2d)}2\bmod2
$$
using the cotangent sum $T$ from the [many-prime argument](pell-many.md). The slash denotes a projective pair, even with a nonunit denominator. In both cases use bit zero at a globally zero coordinate. Write $j_D(t)$ and $j_T(t)$ for denominator 1.

The parity argument in Sections 1 and 3 of that note applies already with two primes to make both bits well defined. In the divisor sum the parity is the sum of the additive bit $\epsilon(m)$ over the subsets of at least two primes, hence zero. With at least three primes the two bits agree everywhere. For $n=pq$ their difference is
$$
j_D(c/d)+j_T(c/d)
=\epsilon(p)\ell(q)[p\nmid cd]+\epsilon(q)\ell(p)[q\nmid cd]
\pmod2,\qquad \ell(r)=[r\equiv3\bmod4]. \tag{5}
$$
Indeed in the sum $\sum_{A,B,m}\ell(n/(ABm))\epsilon(m)$ of Section 3 there, a nonzero term can only have $m$ one prime, the complementary prime in $n/(ABm)$, and $A=B=1$. The choice $m=p$ is available just when $p\nmid cd$, and likewise for $q$.

By projective scaling, (4) gives $j_D(2t)=j_D(t)$. The difference in (5) is unchanged on doubling, so $j_T(2t)=j_T(t)$. Symmetry of $T$ gives $j_T(1/t)=j_T(2t)$. Apply the [four-term identity](pell-bridge.md#2-a-four-term-equation-including-nonunits) to the pair $(t+1,t)$ with $t\ne0,-1\bmod n$. The first two terms cancel since $j_T$ is invariant under interchange also at this pair. To justify this last step, equation (2) of the many-prime argument reduces $j_D(c/d)$ to $j_D(y)$ for some affine $y$, and doubling $c$ doubles $y$. Thus $j_D(2c/d)=j_D(c/d)$ and the same holds for $j_T$ by (5). Interchange follows as $j_T(d/c)=j_T(2c/d)$. The four-term relation therefore yields
$$
j_T(t)=j_T(1/t)=j_T(1/(t+1))=j_T(t+1).
$$
The common value on $1,\ldots,n-1$ is zero. Indeed $T(1,1)=2T(1,2)=\prod_{p\mid n}(p^2-1)/12$ by the three-term relation and inclusion-exclusion, and the product after division by 12 is divisible by eight.

For three or more primes the affine reduction for $j_D=j_T$ now gives $j_T=0$ at every projective pair. With two primes interchange covers pairs with one unit coordinate. If neither coordinate is a unit then the two coordinates are divisible by different primes and the cotangent sum is constant by separation, again giving zero. For at least three primes this contradicts the [doubling obstruction](pell-doubling.md). For two primes it contradicts the [two-prime eta obstruction](pell-eta-pair.md), which allows exactly the correction in (5). This completes the proposed proof.

## 4. Optional check

Run **python3 pell-high.py** with assertions enabled. The [checker](pell-high.py) uses crossing counts for the sign bits and a separate Dedekind computation for each pair of lifts. It compares their aggregate with the affine second difference in (4) computed by direct sawtooth sums. It tests all positions at $n=15,21,35,105$ for $3\le a\le7$, and at $n=1155$ for $a=3,4$. For example, at $n=105$ the second difference is nonzero modulo four at 40 of 105 positions. The checks illustrate the transfer without assuming a square.
