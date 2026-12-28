# Primitive Pell factors at two primes when one prime is 2

**Priority update.** The [2002 summary of Maohua Le’s result](https://zbmath.org/6173945) reports the associated Pell square-class statement covering this case. See the [source comparison](pell-literature.md) and [shorter independent calculation in Appendix A](pell-manuscript.md). We treat the present proof as an alternative derivation.

**Proposed theorem for independent review.** Ian Doxsee used Astra extensively for derivation, code, checking and writing. This note specializes the [shifted coefficient argument](pell-support.md) to a single binomial. It uses the existing [first-exponent proof](pell-prime.md) for five small multipliers. We make no priority claim.

Let $P_0=0$, $P_1=1$, $P_{n+2}=2P_{n+1}+P_n$, and $L_m=\prod_{d\mid m}P_{m/d}^{\mu(d)}$.

**Theorem.** For every odd prime $q$ and every $a,b\ge1$, the primitive factor $L_{2^a q^b}$ is not a square.

There are no restrictions on the prime or on the difference between the exponents. This addresses ordinary squares. It leaves the separate question about $q$ times a square.

~~~text
Put v = 2^(a−1) q^(b−1)

v at least max(q,64)              direct trace argument
v smaller, q below 1024           1,558 elementary checks
q at least 1024, v below 64       six possible multipliers
q at least 1024, v at least 64    one binomial and a short operator
~~~

## 1. Why the four cases suffice

Put $\alpha=1+\sqrt2$, $\alpha^i=X_i+P_i\sqrt2$, $T=\alpha^v$, $\epsilon=(-1)^v$, $J=(q-1)/2$ and $z=T^{-2}$. Doubling the Pell indices gives

$$
L_{2^a q^b}=\frac{P_{2qv}P_v}{P_{qv}P_{2v}}
=\frac{X_{qv}}{X_v}
=\frac{T^q+\epsilon T^{-q}}{T+\epsilon T^{-1}}.
$$

* For $v\ge\max(q,64)$ apply the [trace estimate for radical $2q$](pell-prime.md#extending-the-prime-to-arbitrary-powers), also recalled below.
* For $q<1024$ and $v<\max(q,64)$ the [standalone script](pell-two.py) checks every possible $v$ by taking powers of two and multiplying by successive powers of $q$ while within the bound. For each it finds a prime where $X_{qv} X_v$ has negative quadratic character. This excludes a square of the quotient. The largest test prime used is 73.
* For $q\ge1024$ and $v<64$, we have $b=1$ so $2v\in\{2,4,8,16,32,64\}$. At $2v=2$ the quotient is $X_q$, excluded by the result on associated Pell numbers cited in [Ribenboim §2.7](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf). Indeed $X_q=x^2$ would give $x^4+1=2P_q^2$ and hence $P_q^4-x^4=(P_q^2-1)^2$, a nonzero square contrary to Fermat's theorem on the difference of fourth powers. For the other five multipliers use the [first-exponent result](pell-prime.md), including its verification for these multipliers. This is the only appeal to the earlier logarithmic bounds and modular lifting.
* The proof for $q\ge1024$, $v\ge64$ occupies Sections 2 through 4. The overlap with the trace estimate is harmless.

For the trace estimate, write the positive square root as

$$
y=T^J(1+\epsilon z^q)^{1/2}(1+\epsilon z)^{-1/2}.
$$

Set $c_i=\binom{-1/2}{i}\epsilon^i$. For $v\ge\max(q,64)$, truncate the last binomial at $r=\lfloor J/2\rfloor$ and complete each positive power of $T$ to its integral trace by adding the conjugate power of $\epsilon/T$. Keep the constant term once when present. The resulting rational number differs from $y$ by less than $4/T$, using $|c_i|\le1$, geometric sums for the two tails and $|\sqrt{1+\epsilon z^q}-1|\le z^q$. The valuations of $c_i$ decrease by $1+v_2(i)$ at each step. Every positive-power trace is twice an odd integer. For $r\ge2$ the final term thus has uniquely lowest valuation, strictly negative. All denominators divide $4^r$, so the distance to any integer is at least $4^{-r}>4/T$. The case $q=5$ has a final constant with denominator two. For $q=3,7$ put $W=2X_v=T+\epsilon/T$. The quotient is respectively $W^2-3\epsilon$ or $(W^3-7\epsilon W/2)^2+7W^2/4-7\epsilon$. Both lie strictly between consecutive squares for $v\ge64$.

## 2. A window of rational errors

Suppose $q\ge1024$, $v\ge64$ and $y$ above is an integer. Put

$$
h=\lceil q/64\rceil,\qquad S=4h,\qquad n=\lceil 3q/5\rceil.
$$

Here $h\le q/60$, $n\le0.601q$, and $n-S-J\ge2h+1$, since $n-J\ge q/10+1/2>6h$. For $n-S\le m\le n$ define

$$
E_m=y(T^{2m-J}+\epsilon^J T^{J-2m})
-c_m-\sum_{i=1}^m c_{m-i}(T^{2i}+T^{-2i}).
$$

The two types of parenthesis are integral traces. Since $c_i=(-\epsilon)^i4^{-i}\binom{2i}{i}$, we have $4^n E_m\in\mathbb Z$. Expanding $y$ gives

$$
E_m=\sum_{l=1}^{2h}(c_{m+l}-c_{m-l})z^l+R_m,
\qquad |R_m|\le6z^{2h+1}.
$$

Indeed dropping the numerator square root costs at most $2z^{q-m}$, and the term $y\epsilon^JT^{J-2m}$ costs at most $2z^{m-J}$, using the bounds above. The two geometric tails together cost at most $2z^{2h+1}/(1-z)$. For the stated constant 6 one may use $q-m\ge2h+2$ to gain an extra factor $z$ in the first bound. Here $z<1/4$.

## 3. Keeping just one coefficient

Write $F(x)=1+\epsilon x$, $U=F^{-1/2}$ and $\theta=x\,d/dx$. Use the integer-valued polynomial

$$
B(Y)=\binom{Y+2h}{3h}\binom{2h-Y}{h}.
$$

It has degree $S$ and vanishes at every integer of $[-2h,2h]$ except $h$, where its value is 1. Define

$$
\mathcal D= F^{S-1/2} B(\theta) F^{1/2}
$$

with multiplication on the right applied first. On any Laurent monomial times $U$ it gives

$$
\mathcal D(x^\mu U)= B(\mu)x^\mu F^{S-1/2}.
$$

We verify that the coefficient of $x^n$ after applying this operator is a linear combination of the original coefficients at $n-S,\ldots,n$, with denominators dividing $4^S$ and sum of absolute weights below $e^{q/2}$.

Write $B(Y)=\sum_{i=0}^S b_i\binom Yi$ by finite differences, so $b_i=\Delta^i B(0)$ with $\Delta B(t)=B(t+1)-B(t)$. For integers $0\le t\le S$ we have $|B(t)|\le2^{9h}$. Indeed the top of the first binomial is at most $6h$ and the second, after reflecting a negative top by $\binom{-d}{h}=(-1)^h\binom{d+h-1}h$, uses a top at most $3h$. Hence $b_i$ is integral and $|b_i|\le2^{13h}$.

The product rule with $\binom\theta i=x^i(d/dx)^i/i!$ gives, on input $A$,

$$
\mathcal D A
=\sum_{i=0}^S b_i\sum_{j=0}^i
\binom{1/2}{j}\epsilon^j x^j F^{S-j}\binom\theta{i-j}A .
$$

The shift $x^j F^{S-j}$ has degree $S$ with absolute coefficient sum $2^{S-j}$. The half-binomial has absolute value at most one and denominator dividing $4^j$ by $F^{1/2}=FU$. On this window the diagonal factor of the last operator is bounded by $\binom nS$, since $S<n/2$. This proves the support and denominator bounds. The sum of absolute weights is at most

$$
(S+1)^2 2^{13h+S}(en/S)^S < e^{q/2}.
$$

For example $2\log(q+1)<0.014q$, $(13h+S)\log2<0.197q$, and $S\log(en/S)\le(q/15)\log(15e\cdot0.601)<0.214q$ by monotonicity in $S$.

## 4. The contradiction

Apply this row of weights to the actual $E_m$, calling the output $W$. We have $4^{n+S}W\in\mathbb Z$. The truncated parts in Section 2 are coefficients of the Laurent series

$$
\sum_{l=1}^{2h} z^l(x^{-l}-x^l) U .
$$

Therefore, writing $g=[x^{n-h}]F^{S-1/2}$, we obtain

$$
|W+z^h g|\le 6e^{q/2}z^{2h+1}.
$$

Since the exponent $S-1/2$ is not an integer, $g\ne0$. By $F^{S-1/2}=F^S U$ we have $4^{-n}\le|g|\le2^S$.

Finally $z^h\le\alpha^{-2q}<e^{-1.7q}$. The error divided by $z^h$ is at most $6e^{-1.2q}<4^{-n}$, so $W\ne0$. On the other hand,

$$
|W|\le z^h(2^S+1)<4^{-n-S}
$$

using $S\le q/15$ and $n\le0.601q$. This contradicts the grid for $W$ and completes the argument.

## 5. A more general consequence for associated Pell numbers

For **every integer $v\ge64$ and every odd integer $q\ge3$**, the quotient $X_{qv}/X_v$ is a nonsquare. In particular the smaller index need not be a product of powers of 2 and $q$. The quotient is integral since $A+B$ divides $A^q+B^q$ for odd $q$ and the quotient is a symmetric polynomial in $A=\alpha^v$, $B=\epsilon/T$, with integer elementary symmetric functions.

Neither primality nor the special form of $v$ entered the trace argument or the operator proof. The only additional range to check is $64\le v<q<1024$ with odd $q$. The verifier finds a negative character at a prime at most 157 for each of the 230,400 cases. This consequence does not use the small-multiplier theorem.

## Reproduction and limits

Run **python3 pell-two.py** in this directory. It checks the small cases, rechecks the 30,792 pairs with $q\le50000$ and $2v\in\{2,4,8,16,32,64\}$, and tests 150 sample identities for the operator. The operator tests are optional consistency checks. For the five small multipliers in Section 1 the separate proof and verification instructions in [the first-exponent note](pell-prime.md) are also needed. The unrestricted case of two odd primes is a different problem, discussed in [the sign-list reduction](pell-symmetry.md).
