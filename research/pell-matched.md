# A common power of two in the two-prime Pell problem

**Proposed theorem for independent review.** Ian Doxsee used Astra extensively for exploration, derivation, checking and writing. This draft uses the first three sections of the [twin-prime reciprocity argument](pell-twin-symbol.md). We make no priority claim.

For an odd integer $p>1$, let $a(p)$ be the largest $a$ such that $p\equiv1$ or $-1\bmod 2^a$. Equivalently take the one of $p-1,p+1$ divisible by four and count its factors of two.

**Theorem.** Let $p,q>3$ be distinct primes with $a(p)=a(q)$. For all positive $e,f$, the primitive Pell factor $L_{p^e q^f}$ is nonsquare. There is no restriction on the relative sizes of the primes.

~~~text
p = 17      p − 1 = 16 = 2⁴ × 1
q = 47      q + 1 = 48 = 2⁴ × 3
                          ↑
             same power of two, gap 30

p = 17 and any prime q ≡ 15 or 17 modulo 32 work the same way.
~~~

For two primes independently chosen up to a growing bound, this condition has limiting probability $1/3$. Indeed for fixed $a\ge2$ the two admissible classes modulo $2^{a+1}$ give frequency $2^{1-a}$ by the prime number theorem for arithmetic progressions. Sum the squared frequencies, bounding the tail by the probability of $p\equiv\pm1$ modulo the corresponding power of two. Discarding equal primes has no effect in the limit. This describes the size of the family. The [counting result](pell-box.md) already gives density zero for possible square exceptions but does not decide any specified pair beyond its explicit tests.

## 1. A statement for products

Use the Pell numbers $P_0=0,P_1=1,P_{j+2}=2P_{j+1}+P_j$, with $P_{-j}=P_j$ for odd $j$. We show that

$$
P_w P_{wA}P_{wB}P_{wAB}
$$

is nonsquare whenever $3\nmid wAB$ and, for some $a\ge2$,

$$
A=1+2^a x,\qquad B=1+2^a y,\qquad w=1+2^a u,\qquad x,y\text{ odd}.
$$

Signed integers are allowed. For the theorem choose $A=\pm p$ and $B=\pm q$ so both are 1 modulo 4. Put $w=A^{e-1}B^{f-1}$. The four-term product is $L_{p^e q^f}(P_{wA}P_{wB})^2$ by Möbius inversion.

Recall the [orientation lemma and symbol rules](pell-twin-symbol.md#1-keeping-track-of-one-gaussian-factor). For each index $j$ above put $l=(j-1)/2$ and $G_j=P_{l+1}+iP_l$. A square would force the product of the four Gaussian integers to be a square times a Gaussian unit, hence a square in $\mathbb Q(\zeta_8)$. We will exhibit a quadratic character taking value $-1$ on their product.

## 2. A sign formula for $a\ge3$

Let $h=2^{a-1}$. Take any $N>1$ odd with $N\equiv1\bmod3$, and put $k=h(N-1)/3$. For a signed divisor $j=1+2ht$ of $N$, we claim

$$
J(G_j,\alpha^k-\zeta_8)=
\left(\frac{j}{3}\right)(-1)^{\binom{t}{2}+[a\ {\rm even}]t}.
\tag{1}
$$

Here $\alpha=1+\sqrt2$, $[a\ {\rm even}]$ is 1 for even $a$ and 0 otherwise, and $J$ uses the odd prime ideals only. The left side equals the ordinary Jacobi symbol of $P_{l+1}+2P_k P_l$ modulo $1+4P_k^2$.

To prove the formula write $z=N/j$ and choose signs

$$
\epsilon\equiv hz\bmod3,\qquad \rho\equiv 2\epsilon t-1\bmod3.
$$

Both are nonzero modulo 3 since $z\equiv j\bmod3$ and $2\epsilon t-1\equiv z(j-1)-1\equiv-z\bmod3$. Starting from the vectors $(j,2),(k,1)$ apply the [swap and subtraction rule](pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember), replacing $(V,W)$ by $(W-qV,V)$. The determinant starts odd and stays odd. The numerator first coordinates are as follows.

| Step | Quotient $q$ | First coordinate |
|---|---|---|
| 1 | $(hz-\epsilon)/3$ | $(\epsilon j-h)/3$ |
| 2 | $3\epsilon$ | $\epsilon h$ |
| 3 | $(2\epsilon t-1-\rho)/(3\epsilon)$ | $(\epsilon+\rho h)/3$ |
| 4 | $3\epsilon\rho$ | $-\rho$ |

We are at the terminal case with first coordinate $\pm1$. The initial reduction from $G_j$ also has the fixed denominator $\alpha-i$ supported at 2, whose symbol is determined by $k\bmod8$. The remaining factor $\alpha^{-l}$ is a square. Consequently the sign depends only on the initial vectors modulo eight, these four quotients modulo eight and the terminal first coordinate.

Group $a$ by 3, even at least 4, odd at least 5. In each group $h\bmod24$ is fixed. We have $j\equiv1$ and $k\equiv0\bmod8$. Knowing $t\bmod12$ fixes $j\bmod3$, hence $z\bmod3$. As $z$ is odd and $4\mid h$, this fixes $hz\bmod24$. These data determine the four quotients modulo eight, including the third since it uses $2t$ modulo 24. They fix $-\rho$ exactly. The proposed right side also depends only on these data.

For each of the 24 allowed entries take $a=3,4,5$ respectively, $0\le t<12$, and $N=jz$ with $z=1$ if $j\equiv1\bmod3$ and $z=5$ otherwise. At $j=1$ take $z=7$. Direct evaluation by the integer Jacobi formula gives this table, with dots for $3\mid j$. The entries agree with (1).

~~~text
t                  0 1 2 3 4 5 6 7 8 9 10 11
a = 3              + . + − . − − . − +  .  +
a even, a ≥ 4      + + . + − . − − . −  +  .
a odd,  a ≥ 5      + . + − . − − . − +  .  +
~~~

## 3. How the four signs combine

Use the **same** $N=(wAB)^2$ in all four tests. It is greater than one since $A,B$ cannot be $\pm1$, and is 1 modulo 3. Write $t(j)=(j-1)/2^a$. Since $4\mid 2^a$, the values of $t$ on the four indices reduce modulo four to

$$
u,\quad u+x,\quad u+y,\quad u+x+y.
$$

The four Legendre symbols multiply to 1 since the product of indices is a square prime to 3. The linear part of the exponent in (1) sums to an even integer. The function $g(t)=\binom{t}{2}$ depends modulo two only on $t\bmod4$, and

$$
g(u+x+y)-g(u+x)-g(u+y)+g(u)=xy.
$$

This is odd, so the product of signs is $-1$. This proves the assertion for $a\ge3$.

## 4. The small power $a=2$

Here $A,B\equiv5\bmod8$ and $w\equiv1\bmod4$, all prime to 3. Work modulo 96 on the indices. For each pair $(r,i_0)$ below, $r$ is prime, $i_0^2\equiv-1\bmod r$ and $r\equiv1\bmod8$. Therefore all Gaussian units map to squares under $i\mapsto i_0$ in the field of $r$ elements. Test the product of the four $G_j$ there. Discard a triple $(A,B,w)$ only when the product is a nonzero nonsquare.

For these primes $P_{48}\equiv0\bmod r$ and $P_{49}$ is a nonzero square modulo $r$. Thus adding 96 to $j$ multiplies $G_j$ by a square after reduction, by the addition formula. The following check covers every signed index in the stated classes.

| Prime $r$ | Root $i_0$ | Surviving triples |
|---|---|---|
| Initial | | 1024 |
| 17 | 4 | 512 |
| 97 | 22 | 176 |
| 97 | 75 | 48 |
| 577 | 24 | 16 |
| 1153 | 140 | 0 |

## 5. Scope and reproduction

Run [the verifier](pell-matched.py) from the repository root with Python 3.10 or later, assertions enabled.

~~~sh
python3 dominoes/pell-matched.py
~~~

It imports the integer Pell and Jacobi routines from [the twin-prime calculation](pell-twin-symbol.py), checks the 24 signs and the five modular tests and compares 8526 extra paths of the division algorithm. Only the signs and the five tests enter the proof. The reduction of all sizes to the finite calculation depends on Hilbert reciprocity as explained in the linked note.

For unequal $a(p),a(q)$, taking the smaller power makes $xy$ even. The cancellation then gives a positive sign, so Section 3 does not answer that case. Even in the matched family, exclusion of an ordinary square alone does not exclude $q$ times a square. That distinction matters for [domino polynomial irreducibility](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md).
