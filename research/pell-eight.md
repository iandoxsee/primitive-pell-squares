# An eight-position test for primitive Pell squares

**Proposed theorem for independent review.** Ian Doxsee used Astra extensively for the derivation, experiments, verification code and writing. The proof builds on the [Gaussian factor and reciprocity lemmas](pell-twin-symbol.md). It does not resolve Robinson's full question or establish priority.

For odd $m>1$ let

$$
L_m=\prod_{d\mid m}P_{m/d}^{\mu(d)},\qquad P_0=0,\quad P_1=1,\quad P_{j+2}=2P_{j+1}+P_j.
$$

**Result.** A calculation on eight positions certifies nonsquareness for infinite families of indices with up to five distinct odd prime factors. It works even with arbitrary positive exponents in the families below. There is no bound on prime sizes. Section 6 also gives a rule for twice an odd index.

For each odd prime $p$ take $A_p=p$ or $-p$ so $A_p\equiv1\bmod4$. Call $a(p)=v_2(A_p-1)$ its level. For example, 7 has level 3 since $-7-1=-8$. For a given $m$ take $a$ to be the minimum level of its primes.

| Distinct primes | Levels, in any order, guaranteeing a nonsquare for all positive exponents |
|---|---|
| 2 | $a,\ a+2$ |
| 3 | $a,\ a+1,\ a+1$ |
| 4 | $a,\ a,\ a,\ a+1$ |
| 5 | $a,\ a,\ a,\ a,\ a$ |

There are further cases. In particular the test handles half the pairs with levels $a,a+1$ for any fixed exponent assignment, in the limiting sense of Section 5. The [earlier test](pell-matched.md) separately handles equal levels for two primes above 3.

~~~text
Example with m = 3 × 7 × 23, so a = 2. Work modulo 32.

Signed primes        −3       −7       −23
Powers of 5           3        2         6       exponents modulo 8

Positions             0   1   2   3   4   5   6   7
Test sign             +   +   +   −   +   −   +   +
Subset counts         2   1   1   2   0   1   1   0

The minus positions occur 2 + 1 = 3 times. A square is impossible.
~~~

## 1. The rule

Write $m=\prod p^{e_p}$. For $j\equiv1\bmod 2^a$ let $t(j)$ be the unique position $0,\ldots,7$ with

$$
j\equiv(1+2^a)^{t(j)}\pmod{2^{a+3}}.
$$

The generator has order eight, since each squaring raises the valuation of its difference from 1 by one. Thus positions add under multiplication. Put $s_p=t(A_p)$ and $u=\sum_p(e_p-1)s_p\bmod8$.

**Test.** Start at position $u$. For each prime, duplicate the current list and shift the copies by $s_p$ modulo eight, keeping the originals too. If the total number of occurrences of 3 and 5 is odd, $L_m$ is nonsquare. One may cancel pairs of identical entries at every stage.

Indeed let $w=\prod A_p^{e_p-1}$. Möbius inversion says $L_m$ has the same rational square class as the product of the Pell numbers at indices $j=w\prod_{p\in S} A_p$ for all subsets $S$. Negative signs do not matter since $P_{-j}=P_j$ at odd indices. The positions of these indices are precisely the list in the test.

For $l=(j-1)/2$, write $G_j=P_{l+1}+iP_l$. By the [orientation lemma](pell-twin-symbol.md#1-keeping-track-of-one-gaussian-factor), a square product of the $P_j$ makes the product of the $G_j$ a square in $F=\mathbb Q(\zeta)$, with $\zeta=(1+i)/\sqrt2$. Set $\alpha=1+\sqrt2$ and $\alpha^n=X_n+P_n\sqrt2$. Write $J(U,D)$ for the quadratic symbol in $F$ using only odd prime ideals of $D$, counted with multiplicity. We prove the following formula with **one modulus for every index in the list**.

$$
k=2^{2a-2},\qquad
J(G_j,\alpha^k-\zeta)=
\begin{cases}
-1 & t(j)=3\text{ or }5,\\
+1 & \text{otherwise}.
\end{cases} \tag{1}
$$

A product with sign $-1$ cannot be square. This proves the test once (1) is established.

## 2. Cancelling the reciprocity steps

For a row $(n,v)$ put $B(n,v)=\alpha^n-\zeta^v$. For an integer matrix $R$ with odd determinant let $S(R)$ be $J$ of the first row's element against the second row's element. The rows have no common odd prime ideal since $\zeta$ retains order eight at odd primes.

We need this consequence of [the local square classes and Hilbert reciprocity](pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember). If $R\equiv R'\bmod8$ and $U$ is an integer unimodular matrix, then

$$
S(R)S(R')=S(UR)S(UR'). \tag{2}
$$

In fact a row swap has a correction determined by the rows modulo eight. Adding a multiple of the second row to the first has such a correction too, by reducing at the second row's odd primes. These operations generate the unimodular group, and the matrices stay congruent throughout. Every correction occurs twice. This works without any bound on the number of operations.

For $a\ge3$, $k\equiv0\bmod8$. In $G_j=\alpha^{-l}B(j,2)/B(1,2)$ the first factor is square and the denominator has only dyadic support. Its symbol against $B(k,1)$ is the same as against $B(0,1)$ by the same local lemma, hence is 1. So compare

$$
R=\begin{pmatrix}j&2\\ k&1\end{pmatrix},
\qquad R'=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
$$

They are congruent modulo eight and $S(R')=1$. Thus (1)'s left side equals the product in (2).

Write $j=1+2^a x$. If $2^{a-1}\mid x$ then $j=1+2kn$ for an integer $n$. At the odd primes of $B(k,1)$ reduce $B(j,2)$ to $\zeta^{2n} B(1,2-2n)$. The first factor is square and the second has only dyadic support, so again the symbol is 1.

Otherwise write $x=2^v y$ with $y$ odd and $0\le v\le a-2$. Put

$$
r=2^{a-2-v},\qquad c=4\cdot 2^{2v},\qquad j=1+cry,\qquad k=cr^2.
$$

Choose a positive $d$ inverse to $y$ modulo $4r$ and set $b=(dy-1)/r$. Then $4\mid b$ and

$$
U=\begin{pmatrix}d&-b\\-r&y\end{pmatrix},\qquad
UR=\begin{pmatrix}d+cr&2d-b\\-r&y-2r\end{pmatrix},\qquad
UR'=\begin{pmatrix}d&2d-b\\-r&y-2r\end{pmatrix}.
$$

The denominators are identical, $D=B(-r,y-2r)$. At their odd primes $\alpha^{4r}=-1$. If $v>0$, then $8\mid c$, so the two numerators agree there and their product has sign 1.

If $v=0$ then $c=4$, $r=2^{a-2}\ge2$, and $2d-b\equiv2\bmod4$. The product of the numerators reduces to

$$
-(\alpha^{2d}+1)=-2\sqrt2\,\alpha^d P_d.
$$

This uses odd $d$. We show next that the sign is precisely $(2/d)$, the ordinary Jacobi symbol. Since $dy\equiv1\bmod8$ here, this is $(2/y)$. For $a\ge3$, $t(j)\equiv x\bmod8$ by the binomial theorem. We have obtained $+1$ for even $x$ and the sign $(2/x)$ for odd $x$ (interpreted by its residue modulo eight). These give (1).

## 3. Evaluating the remaining character

Here $r\ge2$ is a power of two and the second coordinate of $D$ is odd. Its odd absolute norm is

$$
M=X_{2r}=1+4P_r^2=2X_r^2-1.
$$

Indeed multiply $\alpha^{-r}-\zeta^s$ by $\alpha^r+\zeta^s$ for odd $s$, then take the Gaussian norm. This gives $2M$ before removing 2. Consequently for rational integers $z$ prime to $M$ one has $J(z,D)=(z/M)$ by the residue degree formula.

**The factor $-2\sqrt2\,\alpha^d$.** At each odd prime of $D$, the order of $\alpha$ is exactly $8r$ since $\alpha^r$ has order eight and $r$ is a power of two. For residue field size $Q$ we get $Q\equiv1\bmod 8r$ and the character of $\alpha$ is $(-1)^{(Q-1)/(8r)}$. Multiplying with multiplicities yields $(-1)^{(M-1)/(8r)}$, since the exponents add modulo two under multiplication of such $Q$. By $P_{2n}=2X_n P_n$ with $X_n$ odd, $v_2(P_r)=v_2(r)$. Thus this sign is negative exactly at $r=2$.

The factors $-1,2$ are squares in $F$. Also $2X_r=\alpha^r+\alpha^{-r}$ reduces to $\pm\sqrt2$ at those primes. Hence

$$
J(\sqrt2,D)=\left(\frac{2X_r}{M}\right)=\left(\frac{-1}{X_r}\right)
$$

by $M\equiv1\bmod8$, quadratic reciprocity and $M=2X_r^2-1$. This too is negative exactly at $r=2$, since $X_2=3$ and $X_{2n}=2X_n^2-1$ for even $n$. As $d$ is odd, the entire factor has sign 1.

**The factor $P_d$.** For every power of two $h\ge2$ we have

$$
\left(\frac{P_h}{P_d}\right)=\left(\frac{2}{P_d}\right)
$$

for odd $d>0$. For $d=1$ use the usual symbol with denominator 1. Otherwise $P_{h+d}\equiv P_{d-1}P_h\bmod P_d$ and $P_{d-1}^2\equiv-1\bmod P_d$ by the Pell matrix identity. The [odd coprime index lemma](pell-pair-powers.md#a-jacobi-identity) gives $(P_{h+d}/P_d)=1$. At each prime dividing $P_d$, a square root of $-1$ has character $(-1)^{(p-1)/4}=(2/p)$ since $p\equiv1\bmod4$. This proves the displayed identity.

Apply it at $h=2r,4r$. Since $P_{4r}=2M P_{2r}$,

$$
J(P_d,D)=\left(\frac{P_d}{M}\right)
=\left(\frac{M}{P_d}\right)
=\left(\frac{2}{P_d}\right)
=\left(\frac{2}{d}\right).
$$

The last step uses $P_d\bmod8=1,5,5,1$ for $d\equiv1,3,5,7\bmod8$, respectively. This finishes the large-level proof.

**Level 2.** Here $k=4$, $2P_k=24$ and $X_{2k}=577$. The [integer evaluation](pell-twin-symbol.md#2-the-test-and-its-integer-evaluation) is $( (P_{l+1}+24P_l)/577 )$. Increasing $j$ by 32 increases $l$ by 16 and negates both Pell terms modulo 577, since $\alpha^{16}\equiv-1$ there. The sign therefore repeats. The eight entries are

~~~text
t(j)                0   1   2   3   4   5   6   7
j = 5^t mod 32      1   5  25  29  17  21   9  13
Jacobi symbol       +   +   +   −   +   −   +   +
~~~

## 4. More than two primes

We give a short proof of the four families in the opening table. Work over the field of two elements on functions on the eight positions. Let $T$ shift a function by one, $(Tf)(u)=f(u+1)$, and write $\Delta=1+T$. The function $f$ marking positions 3 and 5 satisfies

$$
\Delta^5 f=1,\qquad \Delta^6 f=0.
$$

Indeed $\Delta^5=1+T+T^4+T^5$ and each translate of these four positions contains exactly one mark. A step $s$ applies $1+T^s$. If $s\ne0$ it factors as $\Delta^{2^{v_2(s)}}$ times a polynomial in $T$ taking value 1 at $T=1$. This follows by factoring out the lowest power of two in $s$ and summing an odd number of terms in the geometric series.

For each prime the step has weight $2^{a(p)-a}$ when the level difference is at most two. This follows from the order of the generator modulo $2^{a+3}$. Larger level differences give step zero, which duplicates every entry and forces even parity. Thus if the weights sum to five, applying all steps gives the constant 1 regardless of the starting position. The four ways to make five from 1, 2 and 4 give the table. Total weight above five always gives zero. This limits the reach of this particular test.

## 5. How many prime pairs?

For two primes of levels $a,a+1$ the steps are odd $x$ and $2y$ with $y=1$ or 3. Exactly one of $u,u+x$ is odd, say $s$. The total sign is negative exactly when $s\equiv y\bmod4$, by comparing the marks at $s,s+2y$. With fixed exponents $e,f$ assigned to the lower and higher levels, $u=(e-1)x+2(f-1)y$ modulo eight. Thus $s$ has the form $cx+2(f-1)y$ for an odd $c$. Exactly half the choices of odd $x$ pass for each $y$.

Choose two distinct primes up to $X$ and let $X$ grow. By the prime number theorem in fixed arithmetic progressions the probability of level $a$ tends to $2^{1-a}$. Conditional on this level the four odd positions are equally frequent, and the two positions at level $a+1$ are equally frequent. These distributions are independent in the limit. The tails can be truncated since level at least $b$ means $\pm1$ modulo $2^b$. Therefore the probabilities of equal levels, levels differing by one, and levels differing by two tend respectively to $1/3,1/3,1/6$, by geometric summation.

For squarefree pairs the earlier [equal-level theorem](pell-matched.md) and the two unequal-level rules above thus cover disjoint classes of combined limiting proportion $1/3+1/6+1/6=2/3$. The same calculation holds for fixed exponents assigned by level. The finitely many choices of a prime at most 3 have zero limiting weight. This fraction describes these explicit rules only. The [separate counting argument](pell-box.md) gives a stronger asymptotic rarity statement for possible exceptions.

## 6. An extension to twice an odd index

The four families in the opening table also give nonsquares at $L_{2m}$ for odd $m$ in those families. Use the same positions, steps and starting point computed from $m$, but mark positions according to this table.

| Minimum level | Marks for $L_{2m}$ |
|---|---|
| 2 | 5 and 7 |
| 3 | 1 and 7 |
| At least 4 | 3 and 5 |

These are translates of the same pair of marks, so the constant fifth difference is unchanged.

**Orientation for the companion numbers.** By doubling, $P_{2j}=2P_jX_j$. Consequently $L_{2m}=\prod_{d\mid m} X_{m/d}^{\mu(d)}$ for odd $m>1$. Now $X_{-j}=-X_j$ for odd $j$, so use absolute indices initially. For positive odd $j$ put

$
U_j=\frac{\alpha^j-1}{\alpha-1}\in\mathbb Z[\sqrt2].
$

Its norm is $X_j$, since the conjugate of $\alpha$ is $-\alpha^{-1}$. Both real embeddings of $U_j$ are positive. No odd prime ideal can divide one $U_j$ and a conjugate $\overline U_h$ from the list. This would give $\alpha^j=1$ and $\alpha^h=-1$ at the same prime with both indices odd. All norms are odd. Therefore if the product of the $X_j$ is square, the product of the $U_j$ is a square up to a unit in $\mathbb Z[\sqrt2]$, by unique factorization. The unit is totally positive, hence square. Here the ring is norm Euclidean by rounding both coefficients to nearest integers, and the units are $\pm\alpha^n$ since there is no unit strictly between 1 and $\alpha$ in the positive real embedding (use the conjugate of absolute value below 1 to bound the two coefficients).

Use $D_k=B(k,1)$ from (1). Replacing an index by its negative is now harmless in the symbol since $U_{-j}=-\alpha^{-j}U_j$ and $J(\alpha,D_k)=1$ for $k\ge4$ a power of two. This follows from exactly the order calculation of Section 3 with $r=k$. Also $J(\alpha-1,D_k)=J(\sqrt2,D_k)=1$ by that section.

**The character calculation.** For $a\ge3$ repeat Section 2 with second column $(0,1)$ in both matrices. The starting symbol is $J(U_j,D_k)$. In the case $2^{a-1}\mid x$ the reduced numerator is now $\zeta^{2n} B(1,-2n)$ and gives 1 as before. For $v>0$ the cancellation is unchanged. When $v=0$ the transformed numerator row has second coordinate $-b\equiv0\bmod4$ and the common denominator is $B(-r,y)$. The product of the two numerators reduces to

$
1-\alpha^{2d}=-2\alpha^d X_d.
$

We have $(X_d/M)=(2/d)$ for the same $M=X_{2r}$ and positive odd $d$. Here are details. For any coprime odd $d,n>0$, $(X_d/P_n)=1$ since $2X_d P_d=P_{2d}$, $(P_d/P_n)=1$ and $(P_{2d}/P_n)=(2/P_n)$. The last identity follows by the same shift by $n$ used in Section 3, valid for every even index prime to $n$. Put $n=2r+d$. Then $(P_n/X_d)=1$ by reciprocity since $P_n\equiv1\bmod4$. But $P_n\equiv M P_d\bmod X_d$, giving

$
\left(\frac{X_d}{M}\right)=\left(\frac{M}{X_d}\right)
=\left(\frac{P_d}{X_d}\right)=\left(\frac{X_d}{P_d}\right)
=\left(\frac{2}{P_d}\right)=\left(\frac{2}{d}\right),
$

where $X_d^2\equiv-1\bmod P_d$. The character of $\alpha^d$ contributes an extra minus sign precisely at $r=2$, or $a=3$, for the odd $x$ considered here. This gives the last two rows of the table.

For $a=2$ we have $k=4$. At the odd primes of $D_k$ one has $\sqrt2=\zeta+\zeta^{-1}\equiv2X_k$ since $k$ is even and $\alpha^k\equiv\zeta$. Evaluate $( (X_j+2X_kP_j-1)/577 )$ at the same eight representatives as in Section 3. In order the entries are $+,+,+,+,+,-,+,-$. They repeat modulo 32 since $\alpha^{32}\equiv1\bmod577$. This proves the first row as well.

## 7. Check or use the rule

Run the [Python verifier](pell-eight.py) from the repository root with Python 3.10 or later and assertions enabled. The first command checks the proof's small table, extra signed characters, the combinatorics and exact primitive factors up to 5001 for odd indices and twice odd indices. The remaining commands illustrate individual certificates. Give one argument per distinct prime, assumed prime. The odd part must exceed 1 and at most one factor of 2 is allowed.

~~~sh
python3 dominoes/pell-eight.py
python3 dominoes/pell-eight.py 7^1 31^1
python3 dominoes/pell-eight.py 3^1 7^1 23^1
python3 dominoes/pell-eight.py 2^1 3^1 7^1 23^1
python3 dominoes/pell-eight.py 3^1 5^1 11^1 13^1 19^1
~~~

A [second implementation](pell-eight-replay.cpp) uses exact powers in the quadratic ring and GMP Jacobi symbols. It checks 594 signs through level 10.

~~~sh
g++ -O2 -std=c++17 dominoes/pell-eight-replay.cpp -lgmpxx -lgmp -o eight
./eight
~~~

Only the two level-2 tables need finite arithmetic in the proof. The other computations are internal checks. An inconclusive output gives no evidence for a square. The proof addresses ordinary squares. It leaves open the extra prime-times-square condition used in the [domino irreducibility criterion](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md).
