# A quadratic reciprocity test for Pell numbers two indices apart

**Proposed proof for independent review.** Ian Doxsee used Astra extensively in the mathematics, code and writing. The proof uses Hilbert reciprocity over the eighth cyclotomic field and a small finite calculation. The general Sylvester–Pell problem remains open in this work. We make no claim of priority.

Write $P_0=0$, $P_1=1$, $P_{j+2}=2P_{j+1}+P_j$ and $\alpha=1+\sqrt2$, $\beta=1-\sqrt2$. Put $X_j=(\alpha^j+\beta^j)/2$, so $\alpha^j=X_j+P_j\sqrt2$. Extend to negative indices by these identities, in particular $P_{-j}=P_j$ for odd $j$. The primitive factor is $L_m=\prod_{d\mid m} P_{m/d}^{\mu(d)}$ for $m>1$.

**Theorem 1.** For every even integer $n\ge4$,

$$
Q(n)=\frac{P_{n^2-1}}{P_{n-1}P_{n+1}}
$$

is an integer and is not a square. Neither neighbor needs to be prime. Integrality follows from $P_i\mid P_{ij}$ and $\gcd(P_a,P_b)=P_{\gcd(a,b)}$, immediate by Euclidean reduction from the Pell addition formula.

**Theorem 2.** If $p,p+2=q$ are prime, $L_{p^a q^b}$ is not a square for any positive $a,b$. In fact it has an odd prime outside its index to odd valuation.

For example $Q(4)=1345$ and $Q(6)=1800193921$. The [previous midpoint computation](pell-twins.md) imposed a very large lower bound on a hypothetical twin pair. The key here is a modulus chosen from the actual midpoint. Only its quadratic symbol needs to repeat as the midpoint varies.

~~~text
An integer square made from Pell numbers of odd indices
                  ↓  choose signed indices congruent to 1 modulo 4
A square in the field containing i and √2
                  ↓  test at a modulus depending on n
A quadratic sign that must be +1
                  ↓  four reciprocity steps and a finite check
The sign is −1
~~~

## 1. Keeping track of one Gaussian factor

Set $F=\mathbb Q(\zeta)$ with $\zeta=(1+i)/\sqrt2$, a primitive eighth root. For $j\equiv1\bmod4$ set $l=(j-1)/2$ and

$$
G_j=P_{l+1}+iP_l=X_l+(1+i)P_l
=\alpha^{-l}\frac{\alpha^j-i}{\alpha-i}.
$$

Indeed $l$ is even and $\sqrt2(\alpha+i)/(\alpha-i)=1+i$. Its Gaussian norm is $P_{2l+1}=P_j$.

**Orientation lemma.** If a product of such $P_j$ is a square, the product of the corresponding $G_j$ is a square in $F$.

All norms in question are odd. No Gaussian prime over an odd prime can divide both $G_j$ and $\overline{G_h}$ for any two of the indices. Otherwise extend that prime to $F$ and reduce there. We obtain $\alpha^j=i$ and $\alpha^h=-i$. Raising to $h$ and $j$ respectively gives two different values for $\alpha^{jh}$, since both indices are 1 modulo 4. Negative exponents are allowed since $\alpha$ is a unit. Thus the product and its conjugate are coprime. Their product is a square, so unique factorization in $\mathbb Z[i]$ makes the first product a square times a Gaussian unit. All four units are squares in $F$.

## 2. The test and its integer evaluation

For an integral element $D$ of $F$ write $J(C,D)$ for the product of the quadratic characters of $C$ at odd prime ideals dividing $D$, each taken to the power of its valuation in $D$. We only use nonzero elements, coprime away from 2. Negative powers of units cause no problem.

For even signed $k\ne0$ choose

$$
D=\alpha^k-\zeta,\qquad M=X_{2k}=1+4P_k^2.
$$

Then, with the ordinary Jacobi symbol on the right,

$$
J(G_j,D)=\left(\frac{P_{l+1}+2P_k P_l}{M}\right). \tag{1}
$$

Indeed the relative norm to $\mathbb Q(i)$ is

$$
(\alpha^k-\zeta)(\alpha^{-k}+\zeta)
=(1-i)(1+2iP_k).
$$

On odd prime ideals the character of an element of the smaller field pulls back to its character raised to the residue degree, so the ideal norm gives the same symbol. Modulo $1+2iP_k$ one has $i=2P_k$. The quotient Gaussian ring is $\mathbb Z/M\mathbb Z$ by this substitution and equality of orders. In particular its primes have residue degree one and the multiplicities are exactly those in $M$. This proves (1).

For coprimality and reduction write $B(u,v)=\alpha^u-\zeta^v$. A pair $B(u,v),B(w,d)$ has no common odd prime ideal when $ud-wv$ is odd. Otherwise reduction would give $\zeta^{ud-wv}=1$, impossible since $\zeta$ retains order eight. In particular $B(j,2)$ is coprime to $D$ away from 2. The element $\alpha-i$ is supported at 2 since its absolute norm is 8. Thus every sign in (1) is nonzero.

## 3. What the reciprocity steps need to remember

Here are details allowing reduction without a formula for the local Hilbert symbol. Write $J(V,W)=J(B(u,v),B(w,d))$ when $V=(u,v)$ and $W=(w,d)$, with odd determinant. In particular each vector has at least one odd entry.

**Local fact.** The square class of $B(u,v)$ at the unique prime above 2 depends only on $(u,v)\bmod8$ when at least one entry is odd. Normalize the valuation by $v_\pi(1-\zeta)=1$, so $v_\pi(2)=4$. For $v$ odd the valuation of $B$ is one, because $\alpha\equiv1\bmod\pi^2$. For $v$ even we have $u$ odd. Since $v_\pi(\alpha^2-1)=4$, we may compare with $\alpha$ modulo $\pi^4$. The valuations of $\alpha\mp1$ are two and of $\alpha\mp i$ are three, the latter by $1\mp i=\sqrt2\,\zeta^{\mp1}$. Also $\alpha^8=577+408\sqrt2$, so $v_\pi(\alpha^8-1)=14$. Changing the entries by multiples of eight changes $B$ by a quantity of valuation at least 14. The ratio of the new value to the old is therefore 1 modulo $\pi^{11}$. This is a local square by Hensel's lemma since $11>2v_\pi(2)$.

**Swap.** By the quadratic Hilbert product formula, $J(V,W)J(W,V)$ is the local Hilbert symbol at 2 of the two elements. The infinite places are complex. At an odd place at most one valuation is positive and the tame formula gives exactly the character in our definition. Thus the swap factor depends only on the two vectors modulo eight. For the same reason, for a fixed element $C$ supported at 2 (including a unit), $J(C,B(w,d))$ depends only on $(w,d)\bmod8$.

**Subtract.** At each odd prime ideal of $B(u,v)$ we have

$$
B(w,d)\equiv \zeta^{qv} B(w-qu,d-qv)
$$

for every integer $q$. The unit factor in the symbol therefore depends only on $q,V$ modulo eight. Together a swap and subtraction replace

$$
(V,W)\longmapsto (W-qV,V)
$$

with a sign determined by $V,W,q$ modulo eight. The determinant remains odd. This statement compares two calculations following the same residue data. It never requires the unknown local factors to be $+1$.

**Terminal step.** If the numerator vector has first entry $\pm1$, swap once. The odd support of $B(\pm1,v)$ lies over 3 at most. In fact the possible absolute norms for even $v$ are 4 and 8 and for odd $v$ are 2 and 18, by multiplication of conjugates. The new numerator $B(w,d)$ at those primes depends only on $w,d$ modulo eight, since $\alpha^4=-1\bmod3$. This determines the terminal sign. If the first entry is $\pm3$ and $v$ is even, the possible norms are $14^2$ and $8\cdot5^2$ from $\alpha^3=7+5\sqrt2$. Its odd support lies over 5 or 7. Here $\alpha^{12}=1\bmod5$ and $\alpha^6=1\bmod7$ by Frobenius. Provided $3\mid w$, knowing $w\bmod8$ fixes $w\bmod12$, so again the sign is determined. The terminal vector's first entry in comparisons is always the same signed integer, and its second entry fixes the same power of $\zeta$.

We use the standard Hilbert reciprocity law and the odd-place formula for the quadratic Hilbert symbol, as in J. Neukirch, *Algebraic Number Theory*, Chapter VI, or the corresponding local and global reciprocity theorems of class field theory.

## 4. A short division calculation

The following calculation explains our choice of $k$. For a nonzero signed $T=2^a c$ with $c$ odd, choose a positive power of two $K$ (possibly 1) and set $k=KT$. All the indices used below have the form

$$
j=b+3fT+mk,\qquad b\in\{1,-1,-3\}.
$$

Since $\alpha^k\equiv\zeta$ at every odd prime of $D$, the numerator $\alpha^j-i$ reduces there to $\zeta^m B(b+3fT,2-m)$. In $G_j$ the factor $\alpha^{-l}$ is a square. Thus evaluating (1) amounts to evaluating the symbol of

$$
V=(b+3fT,2-m),\qquad W=(k,1)
$$

times corrections for $\zeta^m$ and $\alpha-i$ determined by $m,k\bmod8$. The determinant is $j-2k$, odd. If $f=0$ in our applications then $b=\pm1$ and we are already at the terminal step.

Otherwise $m$ is even and we write $f=\delta\lambda$ with $\delta=\pm1$ and $\lambda=|f|$ dividing $K$. Put $U=\lambda T$, $H=K/\lambda$ and write $H=3u+\epsilon$ with $\epsilon=\pm1$. Start with first coordinates $b+3\delta U,HU$. Apply the transformation of Section 3 four times. The table gives the new numerator's first coordinate after each step.

| Step | Integer $q$ | First coordinate |
|---|---|---|
| 1 | $\delta u$ | $\epsilon U-\delta u b$ |
| 2 | $3\delta\epsilon$ | $\epsilon H b$ |
| 3 | $U/(H b)$ | $-\delta u b$ |
| 4 | $-3\delta\epsilon$ | $b$ |

Here $K=2^{a-1}$ whenever $f\ne0$, so the third quotient is $2c\lambda^2/b$. When $b=-3$ we require $3\mid c$. Thus it is always an even integer. These identities also work for $u=0$, as no step needs division by a vector coordinate. Starting with second coordinates even and odd, the successive new numerator second coordinates are odd, odd, odd, even. In the final pair the denominator first coordinate $-\delta u b$ is divisible by $b$. This is exactly the terminal case of Section 3.

Consequently it suffices to match $b$ exactly, the initial vectors and $m$ modulo eight, and the four quotients modulo eight whenever the four steps are used. The recurrence for vectors then matches modulo eight throughout. This comparison is the reason we can use (1) on small representatives without explicitly evaluating any dyadic Hilbert symbols.

## 5. Midpoints divisible by six

Set $n=3T$ with $T=2^a c$, $a\ge1$, $c$ odd and positive. Take $K=2^{a-1}$ except that $K=1$ for $a=2$. Let $s=-1$ if $a=1$ and $s=1$ otherwise. Put

$$
A=s(1-n),\quad C=s(1+n),\quad AC=1-n^2.
$$

These are all 1 modulo 4. For each $w\in\{1,A,C\}$ we test

$$
P_w P_{wA} P_{wC} P_{wAC}.
$$

If this were square, Section 1 would force the product of the four signs (1) to be $+1$. The sign at $j=1$ is 1. For the other indices the following expansion gives $b,f$ in Section 4, with $m=(j-b-3fT)/k$.

| $j$ | $b$ | $f$ |
|---|---|---|
| $A$ | $s$ | $-s$ |
| $C$ | $s$ | $s$ |
| $AC$ | $1$ | $0$ |
| $A^2$ | $1$ | $-2$ |
| $C^2$ | $1$ | $2$ |
| $A^2C$ | $s$ | $-s$ |
| $AC^2$ | $s$ | $s$ |

Indeed the remaining terms are integer combinations of $n^2,n^3$ and $n^2/k=18c$ (or $36c$ for $a=2$). Thus $m$ is even. **For $K=1$** replace $m$ by $m+3f$ and set $f=0$ so only the terminal rule for $\pm1$ is needed, allowing odd $m$.

For fixed $c\bmod8$ group $a$ by

$$
1,\quad 2,\quad 3,\quad 4,\quad \text{odd at least 5},\quad \text{even at least 6}.
$$

In each group the data required at the end of Section 4 match. Indeed $T,K,k,n,m$ agree modulo eight by the expansion. When $f\ne0$, $\lambda$ is 1 or 2, so for $a\ge5$ even $H$ is divisible by eight. Its residue modulo three is given by the parity of the exponent of two in $H$. These determine $\epsilon$ and $u\bmod8$ since 3 is invertible modulo eight. The third quotient is determined modulo eight by $c\bmod8$ and the table.

For $a=1,\ldots,6$ and $c=1,3,5,7$, all 24 triples of sign products in the order $w=1,A,C$ are $(-1,-1,-1)$ by the calculation in Section 8. This proves nonsquareness in all three cases. In particular for $w=1$ the product equals $Q(n)(P_{n-1}P_{n+1})^2$.

## 6. All other even midpoints

Test the product $P_{n-1}P_{n+1}P_{n^2-1}$ modulo the primes

$$
13,19,31,71,73,83,97,127,241,281,673,1259.
$$

For each the pair of Pell residues returns to $(0,1)$ after 10080 steps. Among the even residues modulo 10080, discarding only products that are nonzero nonsquares at some prime leaves

~~~text
0  2  1260  2520  3780  5038  5040  5042  6300  7560  8820  10078
~~~

Every survivor outside Section 5 has $n\equiv\pm2\bmod144$. We may negate $n$ since the three Pell factors are unchanged as a multiset. Write

$$
n=2+3T,\qquad T=2^a c,\quad a\ge4,\quad c\text{ odd},\quad 3\mid c.
$$

Here $c$ may be negative and is nonzero since $|n|\ge4$. Use $K=2^{a-1}$, $A=n-1$, $C=-n-1$. The three signed indices are again 1 modulo 4.

| $j$ | $b$ | $f$ | $m$ |
|---|---|---|---|
| $A$ | $1$ | $1$ | $0$ |
| $C$ | $-3$ | $-1$ | $0$ |
| $AC$ | $-3$ | $-4$ | $-18c$ |

This time group $a$ by $4,5$, even at least 6, odd at least 7. Use $c/3\bmod4$, which determines both $m\bmod8$ and the third quotient modulo eight. The initial $T,k$ vanish modulo eight, and $H=K/\lambda$ is divisible by eight from $a=6$ on even when $\lambda=4$. The other quotients match by the parity argument of Section 5. Thus $a=4,\ldots,7$ and $c=3,9$ represent all possibilities. All eight products of signs are $-1$. Sections 1 and 2 exclude squares, completing Theorem 1.

## 7. Twin primes and the domino application

Write $q=p+2$, $v=p^{a-1}q^{b-1}$ for positive exponents $a,b$. By definition

$$
L_{p^a q^b}=\frac{P_v P_{vpq}}{P_{vp}P_{vq}}.
$$

A square would make the product of all four Pell numbers a square. For $p>3$ the midpoint is divisible by six, since neither prime is divisible by three. If $a+b\le3$ then $v=1,p,q$ respectively for the three possibilities. Section 5 applies directly since signs of odd indices do not change their Pell numbers.

For $a+b\ge4$ we have $v\ge p^2>(p-1)(q-1)/4$. Thus the [trace estimate](pell-prime.md#extending-the-prime-to-arbitrary-powers) applies once $v\ge64$. The small remaining cases have $p=3,5$ or $7$, and 7 has no prime twin above it. The Python check covers all $p=3,5$ with $v<64$, including the low powers at $p=3$.

For clarity, here is the estimate in this case. Write $h=(p-1)(q-1)/4$, $Y=\alpha^v$. The positive square root equals $Y^{2h}F(Y^{-2})$ where

$$
F(Z)=\sqrt{\frac{(1+Z)(1+Z^{pq})}{(1+Z^p)(1+Z^q)}}=\sum_{i\ge0}c_i Z^i.
$$

For $i\ge1$ the reduced denominator of $c_i$ is exactly $2^{i+v_2(i!)}$. Indeed $F^2-1$ is integral with leading term $Z$, so the binomial expansion contributes $\binom{1/2}{i}$ plus an integer combination of earlier binomial coefficients. Their denominators are strictly increasing powers of two by the factorial formula and integrality at odd primes (or the Catalan formula). Complete the terms $i<h$ to integer traces $Y^{2(h-i)}+Y^{-2(h-i)}$ multiplied by $c_i$, and retain $c_h$ once. The resulting rational is nonintegral, at least $4^{-h}$ from every integer.

With $\rho=9/10$, the majorant for $\sum |c_i|\rho^i$ is $\prod_{d\ge1}(1-\rho^d)^{-1}<e^{16}$ by expanding its logarithm and using $\sum_{j\ge1}1/[j(\rho^{-j}-1)]\le\pi^2/(6\log(1/\rho))$. Both tails, the omitted series and the added conjugates, together cost at most $2e^{16}\rho^{-h-1}Y^{-2}$, by factoring out the first power of $Y^{-2}$ and using $Y^{-2}<\rho$. This is below $4^{-h}$ for $v\ge\max(h,64)$ since $2\log\alpha-\log(4/\rho)>0.27$ and $64(0.27)>16+\log(2/\rho)$.

**An odd prime outside the index.** All four Pell numbers are odd. If $r=p$ or $q$ divides $L_{p^a q^b}$, use the homogeneous cyclotomic expression $L_m=\beta^{\varphi(m)}\Phi_m(\alpha/\beta)$, immediate by Möbius inversion. Modulo $r$, the roots of $\Phi_m$ have exact order $m/r^{v_r(m)}$ by the cyclotomic identity in characteristic $r$. The order of $\alpha/\beta$ divides $r-1$ or $r+1$ by Frobenius. This rules out $r=p$ since $q>p+1$. For $r=q$ it requires $p\mid p+1$ or $p\mid p+3$, leaving only $p=3,q=5$. But $P_j\bmod8$ for odd $j$ is multiplicative in the index, with values $1,5,5,1$ on $1,3,5,7\bmod8$ by recurrence. Thus $L_{p^a q^b}\equiv1\bmod8$, so it cannot be 5 times a square. Nonsquareness now gives the claimed outside prime even in this last case.

**Tiling consequence.** For width $p^a q^b-1$ with twin primes, the [odd prime-power result](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#2-a-nonsquare-estimate-for-every-higher-odd-prime-power) and Theorem 2 give the required primes for every divisor above 2 when neither prime is 7. Applying the separate [Galois criterion](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md), Stanley's original polynomial is then irreducible over the rationals. If either prime is 7 that note gives reducibility. This concerns factorization of the polynomial, a separate question from the minimal recurrence length.

## 8. Reproducing the calculation

From the repository root with ordinary Python 3.10 or later and assertions enabled, run

~~~sh
python3 dominoes/pell-twin-symbol.py
~~~

The [Python calculation](pell-twin-symbol.py) uses binary Pell doubling and integer Jacobi symbols. The finite proof uses 72 product signs for Section 5, the 10080-period sieve, eight product signs for Section 6 and the small integer square tests in Section 7. The 2500 comparisons of division steps are extra debugging checks. The proof of coverage is in Sections 3 through 6.

A [second implementation](pell-twin-replay.cpp) for 64-bit Linux with GMP uses multiplication in $\mathbb Z[\sqrt2]$, reduces signed exponents by $\alpha^{4k}\equiv-1\bmod X_{2k}$ and takes one GMP Jacobi symbol on the product. It checks the same 80 signs, 106 extra signs and the sieve's survivor count and restriction.

~~~sh
g++ -O3 -std=c++17 dominoes/pell-twin-replay.cpp -lgmpxx -lgmp -o twin-replay
./twin-replay
~~~

The two implementations are internal checks. Independent review of the orientation argument, local square classes, reciprocity reduction and coverage is still needed. For composite neighbors Theorem 1 constrains a product of primitive factors. It does not assert that each factor is nonsquare. In particular this argument leaves general prime pairs and the [full square question](pell-result.md) open.
