# Twice an odd index with at least three distinct odd primes

**Proposed proof for independent review.** Ian Doxsee used Astra extensively for derivation, exploration, checking and writing. This uses the [companion sign formula](pell-xsign.md), the [projective sums for many primes](pell-many.md) and the [Dedekind eta obstruction](pell-doubling.md). The sign arguments use the finite proof checks described in the linked notes. We make no claim of priority.

**Theorem.** If $N$ is odd and divisible by at least three distinct primes, then $L_{2N}$ is nonsquare. This includes all positive powers of the odd primes, including 3.

~~~text
A square at twice an odd index
      ↓ scaling the companion signs removes the exponents
The doubling bits agree at x and 4x
      ↓ five equations give an additive recurrence
The bits repeat after ten positions
      ↓ squarefree odd modulus
All bits are zero, contradicting the eta obstruction
~~~

The condition on the number of odd primes matters here. The cancellation below does not apply to $2\cdot3\cdot5$, where the primitive factor is square.

## 1. Removing the exponents

Let $n=\operatorname{rad}(N)$ and $v=N/n$. For odd $m$ write $A_m=\pm m\equiv1\bmod4$. Use the companion signs
$$
F'_m(t)=S((A_m,0),(8t,1))=(-1)^{f'_m(t)}
$$
of the [companion sign formula](pell-xsign.md), with $S$ the quadratic symbol of the [sign reduction](pell-symmetry.md). These are periodic modulo $m$ by adding eight copies of the numerator row to the denominator row.

The shift by twice the denominator row gives $F'_m(t)=F_{|A_m+16t|}(t)$, since the factor $\zeta^2$ in the numerator is a square. Thus the original scaling identity immediately yields
$$
F'_{rm}(A_r t)=F'_{m}(t).
$$
Indeed $A_{rm}+16A_r t=A_r(A_m+16t)$, and the signed representative of $|A_m+16t|$ is exactly $A_m+16t$.

Suppose $L_{2N}$ is square. Applying [the companion square condition](pell-xsign.md#2-the-square-condition) with its $M=N$, $R=n$ and $w=v$ gives
$$
\sum_{m\mid n} f'_m(t)=0\pmod2\qquad\text{for every integer }t. \tag{1}
$$

## 2. Why the bit is invariant under four

Use $D,T,j$ from [Sections 1 and 3 of the many-prime proof](pell-many.md). In particular $j[c:d]=(D(c,d)-D(c,2d))/2\bmod2$ is defined whenever $\gcd(c,d,n)=1$. We use only the identities there independent of its odd-index square hypothesis. All congruences of rationals are taken with odd denominators allowed.

For a unit $t$ modulo $m$ let $B_m(t)=m s(t,m)+(m-1)/4$ with $s$ the Dedekind sum. Put $J_m(t)=B_m(t)-B_m(t/2)$ and $\epsilon(m)=(1-(2/m))/2$ using the Jacobi symbol. The [companion sign formula](pell-xsign.md) gives
$$
2f'_m(t)\equiv J_m(32t)+J_m(8t)+g(m)\pmod4,\qquad
g(m)=\frac{m^2-1}{24}-\epsilon(m).
\tag{2}
$$
The case $m=1$ has all terms zero. Each $J_m$ has constant parity $\epsilon(m)$ by the crossing formula, so each pair of $J_m$ terms has even sum.

We have $\sum_{m\mid n}g(m)=0\bmod4$. In detail, $a(m)=(m^2-1)/24$ is additive modulo four on products of odd integers since each odd square is 1 modulo eight. Also $a(m)\equiv\epsilon(m)\bmod2$. For the subset of primes dividing $m$, the parity of the sum of their bits $\epsilon(p)$ equals that sum minus twice the sum of pairwise products, modulo four. Hence $g(m)/2$ modulo two has degree at most two in the subset indicators. Its sum vanishes because $n$ has at least three primes.

For any residue $c$ write $a=\gcd(c,n)$, $c=au$ modulo $n$ with $u$ a unit, and $w=n/a$. The affine part of equation (1) in the many-prime proof gives
$$
2j[c:1]\equiv
\sum_{A\mid a,\ m\mid w} \mu(n/(Am))\frac nm J_m((a/A)u) \pmod4 .
$$
Add this to the same expression with $c$ replaced by $4c$. Both arguments of $J_m$ are units modulo $m$. The paired sum is even, so every odd weight can be replaced by 1. Choose $z$ with $8z\equiv u\pmod n$. Applying (2) gives
$$
2j[c:1]+2j[4c:1]\equiv
\sum_{A\mid a,\ m\mid w}
\left(2f'_m((a/A)z)-g(m)\right)\pmod4.
$$
The constants disappear by the subset argument if $a=1$. Otherwise each even constant is repeated an even number of times.

For units $t$, equation (2) gives $f'_m(-t)=f'_m(t)$ since $J_m(-x)=-J_m(x)$ and the sum of the two terms is even. We may therefore replace $a/A$ by $A_{a/A}$. The bit sum is now (1) at $A_a z$, using $f'_{Am}(A_a z)=f'_m(A_{a/A}z)$ since $A_a=A_A A_{a/A}$. This proves $j[c:1]=j[4c:1]$.

This affine calculation suffices even when neither coordinate of a pair is a unit. Equation (2) of the [many-prime proof](pell-many.md) gives $j[au:bv']=j[ab y:1]$, where $a,b$ are the respective gcds with $n$, $u,v'$ are units and $y$ is any unit equal to $u/(bv')$ modulo $n/(ab)$. Multiplying the first coordinate by four replaces $y$ by $4y$. Thus
$$
j[4c:d]=j[c:d]\qquad\text{at every projective position}. \tag{3}
$$

## 3. Five equations and a period of ten

Use $j(c/d)$ to mean $j[c:d]$, allowing nonunit coordinates. By interchange, (3) and projective scaling,
$$
j(2c/d)=j(d/c),\qquad j(c/(2d))=j(d/c).
$$
Negating either coordinate preserves the bit. Write $K(c/d)=j(c/d)+j(d/c)$. The four-term relation from Section 3 of the many-prime proof is
$$
K(a/b)+j((a-b)/b)+j((a-b)/a)=0
$$
for a valid pair with $a,b,a-b$ nonzero modulo $n$. This relation uses only the cotangent identity and the comparison of the two sums, independently of any square hypothesis.

For $t\not\equiv0,1,-1\bmod n$, set $A=t$, $B=t-1$, $C=t+1$. Apply the relation to five pairs. A single letter denotes denominator 1.

| Pair | Sum equal to zero |
|---|---|
| $(C,2)$ | $K(C)+j(1/B)+j(B/C)$ |
| $(C,2A)$ | $K(C/A)+j(A/B)+j(B/C)$ |
| $(B,-1)$ | $K(B)+j(A)+j(A/B)$ |
| $(C,1)$ | $K(C)+j(A)+j(A/C)$ |
| $(A,-1)$ | $K(A)+j(C)+j(C/A)$ |

Every difference is nonzero modulo $n$ and all indicated pairs are valid because 2 is a unit and $A,B,C$ have pairwise unit differences. Adding leaves $j(B)+j(C)+K(A)=0$. Therefore for $W(t)=j[t:1]$,
$$
W(t-1)+W(t+1)=W(t)+W(t/2).
\tag{4}
$$
It also holds at zero by evenness and $W(0)=0$, and at $\pm1$ since $W(1)=0$ by the endpoint calculation of the many-prime proof, and $W(2)=W(1/2)=W(1)$.

Over the two-element field let $U$ shift a function by one, $P=U+U^{-1}$, and $(S V)(t)=V(t/2)$. Equation (4) gives $P W=(1+S)W$, while (3) gives $S^2W=W$. In characteristic two, $P^2 S=S P$, by evaluating both sides at $t$. Hence
$$
P^2(P+1)W=P^2 S W=S P W=P W.
$$
Multiplying by $U^3$ gives
$$
(U^6+U^5+U+1)W=(U+1)(U^5+1)W=0.
$$
The product divides $U^{10}+1=(U^5+1)^2$, so 10 is a period. Since $n$ is odd and squarefree, $\gcd(n,10)$ is 1 or 5. The values at $0,1,-1,2,-2$ are zero and cover all classes modulo that gcd. Thus $W$ is zero everywhere.

The reduction to the affine chart now gives $j[c:d]=0$ for every projective pair. By interchange, $D(2c,d)\equiv D(c,d)\bmod4$ everywhere. This contradicts the [doubling obstruction](pell-doubling.md) since $8\mid\varphi(n)$, completing the proposed proof.

## 4. Checks

Run **python3 pell-double-odd.py** with assertions enabled. The [optional verifier](pell-double-odd.py) checks the polynomial identity exactly in characteristic two. It compares the affine change of the bit under multiplication by four, calculated directly from sawtooth sums, against the companion sign sum from shifted floor counts. It checks all 3,042 affine positions at the six moduli $105,165,231,385,1001,1155$. These checks illustrate the identities and are separate from the underlying proof computations.
