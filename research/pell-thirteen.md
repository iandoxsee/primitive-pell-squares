# A Pell square test with arbitrarily many prime factors

**Proposed proof for independent review.** Ian Doxsee used Astra extensively in the exploration, derivation, verification and writing. The main new step in this draft is to split an oriented Pell factor once more in a quadratic extension. The argument needs Hilbert reciprocity but no class number computation. We make no priority claim.

Let $P_0=0,P_1=1,P_{j+2}=2P_{j+1}+P_j$ and $L_m=\prod_{d\mid m}P_{m/d}^{\mu(d)}$.

**Theorem.** Suppose $m$ is odd and has at least two distinct prime factors, each in one of the following groups modulo 13.

~~~text
Group A       ±3, ±4       any number of distinct primes
Group B       ±2, ±6       an even number of distinct primes, possibly zero

Every prime may occur to any positive exponent.
~~~

Then $L_m$ and $L_{13m}$ are nonsquares. For example the six primes $3,17,23,43,61,101$ all lie in group A. The theorem allows arbitrarily many more by Dirichlet's theorem. The oddness restriction excludes the prime 2 itself.

## 1. The product to test

We first consider an arbitrary odd index $n$ with at least two distinct prime divisors. Give each prime a sign making it 1 modulo 4, and write these signed primes as $A_i$ with exponents $e_i$. Put $w=\prod A_i^{e_i-1}$. Our list consists of the indices

$$
j=w\prod_{i\in S}A_i
$$

over all subsets $S$. All satisfy $j\equiv1\bmod4$. Negative odd indices use $P_{-j}=P_j$. A square at $L_n$ makes the product of the $P_j$ a square by Möbius inversion. The list has even length and the number of indices congruent to 5 modulo eight is even. Indeed the latter number is zero, the full list, or half the list, according as the residues are constant or paired by toggling one prime.

Write $\alpha=1+\sqrt2$, $\alpha^j=X_j+P_j\sqrt2$, $\zeta=(1+i)/\sqrt2$, $F=\mathbb Q(\zeta)$. By the [orientation lemma](pell-twin-symbol.md#1-keeping-track-of-one-gaussian-factor), a square makes the product of

$$
G_j=\alpha^{-(j-1)/2}\frac{\alpha^j-i}{\alpha-i}
$$

a square in $F$.

## 2. Splitting the factor once more

Put $\gamma=\sqrt{\alpha}$ and $K=F(\gamma)$. This extension has degree two since $\alpha$ has opposite signs under the two real embeddings of $\mathbb Q(\sqrt2)$, so neither $\alpha$ nor $-\alpha$ is square there. Adjoining $i$ cannot make $\alpha$ a square since a square in the real subfield must come from a real or purely imaginary element.

Define $C_j=\gamma^j-\zeta^j$ and $U_j=C_j/C_1$. Let $\tau$ negate $\gamma$ over $F$. Since $j\equiv1\bmod4$,

$$
U_j\tau(U_j)=\frac{\alpha^j-i}{\alpha-i}=\alpha^{(j-1)/2}G_j.
$$

Write $U=\prod U_j$. Under the square assumption $U\tau(U)$ is square. The denominator $C_1$ has norm $i-\alpha$ to $F$, supported at 2. No odd prime ideal can divide both $C_j$ and $\tau(C_h)$, since modulo it $(\gamma/\zeta)^j=1$ and $(\gamma/\zeta)^h=-1$ for odd $j,h$. Thus every odd valuation of $U$ is even.

**At primes above two** normalize $v(2)=1$. We have $v(\alpha-i)=3/4$ and

$$
(\gamma-\zeta)(\gamma+\zeta)=\alpha-i.
$$

Both factors have valuation $3/8$, since their difference has valuation 1. Each $C_j$ has the same valuation by factoring the odd power difference, also for negative $j$. If $j\equiv h\bmod8$, then $v(C_j-C_h)\ge5/2$ since $\gamma^8-1=\alpha^4-1=16+12\sqrt2$. Consequently $C_j/C_h$ is 1 up to an error of valuation at least $17/8>2$, hence a square by Hensel's lemma. The even counts in Section 1 now show that $U$ is a square locally at every dyadic place.

For any integral $D$ prime to $U$ away from 2, this implies $J_K(U,D)=1$, where $J_K$ is the product of quadratic symbols at odd prime ideals of $D$ counted with multiplicity. Indeed the quadratic Hilbert product formula has trivial dyadic and complex contributions. At odd primes outside $D$, the valuation of $U$ is even and the tame symbol is trivial. The remaining terms give exactly $J_K(U,D)$. This argument does not need a global square root of $U$.

## 3. Returning to ordinary integers

Choose $D=\gamma^{13}-1$. At any odd prime of $D$ the order of $\gamma$ divides 13, whereas $\zeta^j$ has order eight. Thus no $C_j$ vanishes there. The number of $C_1$ denominators is even, so we can omit them in the product of signs.

With $l=(j-13)/2$ even we have $C_j\equiv\alpha^l-\zeta^j$ at these primes. For an element from the smaller field the residue character in an extension is its original character raised to the residue degree. Thus one may take the norm of the denominator down to $F$, giving $1-\alpha^{13}$. This is already in $\mathbb Q(\sqrt2)$. We can now take the norm of the **numerator** from $F$ to that real field, because the denominator ideal is extended from it. At odd primes this follows by multiplying characters over the two split primes, or by compatibility with the finite-field norm at an inert prime. The extension by $i$ is unramified away from two.

Set $\epsilon_j=1$ for $j\equiv1\bmod8$ and $-1$ for $j\equiv5\bmod8$. The resulting numerator is

$$
(\alpha^l-\zeta^j)(\alpha^l-\zeta^{-j})
=\alpha^l(2X_l-\epsilon_j\sqrt2).
$$

Here $\alpha^l$ is square. Modulo odd primes of $1-\alpha^{13}$ we have $X_{13}\equiv0$, $\sqrt2 P_{13}\equiv1$, hence $\sqrt2\equiv2P_{13}$. The odd part of the absolute denominator norm is $X_{13}=47321=79\cdot599$. Dropping the factor 2 in each numerator multiplies the whole product by a square. Consequently a square at $L_n$ requires both of the following sign products to be positive.

$$
R(j)=\left(\frac{P_j}{79}\right),\qquad
H(j)=\left(\frac{X_{(j-13)/2}-\epsilon_j P_{13}}{47321}\right).
$$

The first is the ordinary test directly on the Pell numbers. Both signs are nonzero as verified below. We can replace $H(j)$ by $T(j)=-\epsilon_j H(j)$ in a full list by the parity observation of Section 1.

## 4. Six positions

For $13\nmid j$ the two signs depend only on the class up to sign modulo 13. The [short verifier](pell-thirteen.py) checks all $j\equiv1\bmod4$ modulo 104. This suffices for signed indices since $\alpha^{26}\equiv1\bmod X_{13}$ by doubling. The positions are successive powers of 2 modulo 13 up to sign.

| Position | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Class up to sign | 1 | 2 | 4 | 5 | 3 | 6 |
| $R$ | + | − | − | − | + | + |
| $T$ | + | + | + | − | − | + |

When $13\mid j$ the direct table gives $R(j)=+1$ and the **unnormalized** $H(j)=-1$.

Apply this to $n=m$. Multiplication of indices adds positions modulo six. Start at the position of $w$. For each prime, copy the current positions and shift the copies by that prime's position, retaining the originals. Identical positions in pairs may be erased since only the product of the signs matters. Shifts commute.

A group A prime shifts by 2 or 4. A group B prime shifts by 1 or 5. Pair off all group B primes. A pair with equal shifts duplicates every entry with a shift of 2 or 4 after cancelling the two middle copies. A pair with opposite shifts leaves the copies shifted by 1 and 5, which differ by 4. Thus every operation, up to a common translation, makes a copy shifted by 2 or 4.

The first operation leaves two positions of the same parity. Any further operation leaves two such positions again. Indeed within the three positions of one parity a shift by 2 or 4 moves the pair to a different pair with one shared entry, and the shared entry cancels. In the table the three even positions have distinct sign pairs, and so do the three odd positions. The final two positions disagree in at least one sign. This contradicts the square requirement.

For $n=13m$ exactly half the indices are divisible by 13. Their $R,H$ products are both positive because their number is even. The remaining indices are exactly the list for $m$, and the preceding contradiction applies to that list. This proves both claims.

Run the checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 dominoes/pell-thirteen.py
~~~

The test does not bound the number of distinct primes. It restricts their residue classes. It leaves the general [primitive square problem](pell-result.md) open.
