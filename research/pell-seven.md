# A modulo-seven criterion for primitive Pell squares

**Proposed computer-assisted proof for independent review.** Ian Doxsee used Astra extensively for the derivation, search, verification code and writing. This builds on the [modulo-13 argument](pell-thirteen.md). We make no priority claim. The general [Robinson question](pell-result.md) remains open in this work.

Let $P_0=0$, $P_1=1$ and $P_{j+2}=2P_{j+1}+P_j$. Write $L_n=\prod_{d\mid n}P_{n/d}^{\mu(d)}$.

**Theorem.** Let $n\ge2$. Suppose $49\nmid n$ and no prime dividing $n$ is $1$ or $-1$ modulo 7. Then $L_n$ is a square if and only if $n=7$ or $n=30$.

~~~text
Build an index from these primes

  remainder mod 7       examples             allowed powers
       2, 3, 4, 5        2, 3, 5, 11, 17      any
       0                 7                     at most one copy

  7                 →       13²
  2 × 3 × 5         →       31²
  every other index ≥ 2 built this way → nonsquare
~~~

There is no bound on the number of distinct primes. The finite part can be reproduced with **python3 pell-seven.py** from this directory, using [this standalone file](pell-seven.py). The argument below explains why the computation covers an infinite set.

## 1. Signed indices

Use $\alpha=1+\sqrt2$ and write $\alpha^j=X_j+P_j\sqrt2$ for signed integers $j$. Thus $P_{-j}=P_j$ and $X_{-j}=-X_j$ for odd $j$, while $X_{-j}=X_j$ for even $j$.

Write $n=2^c M$, $M=7^\epsilon m$ odd with $7\nmid m$ and $\epsilon\in\{0,1\}$. For now take $M>1$. For every prime $p\mid M$ with exponent $e_p$, choose $A_p=\pm p$ congruent to 1 modulo four. Form the list $J$ of all

$$
j=w\prod_{p\in S} A_p,\qquad w=\prod_{p\mid M} A_p^{e_p-1},\qquad S\subseteq\{p:p\mid M\}.
$$

All indices are 1 modulo four. The base list for $m$ uses the primes other than 7. If $\epsilon=1$, append a copy multiplied by $-7$.

By Möbius inversion and $P_{2j}=2X_j P_j$, the square class of $L_n$ is that of the product over $J$ of

$$
P_{|j|}\quad(c=0),\qquad X_{2^{c-1}|j|}\quad(c\ge1).
$$

Indeed the extra factors of 2 cancel since $M>1$, and inverses may be replaced by the original factors modulo squares. In ordinary sign tests we use signed indices. For $c=1$ this can change a sign, but when $M$ has at least two distinct primes the number of negative indices is even. Toggling a negative prime pairs opposite signs, and otherwise all are positive. For just one prime and $c=1$ our ordinary test primes are all 1 modulo four, so the possible minus sign has character $+1$.

## 2. Why extra roots give valid tests

Suppose $L_n$ is square. For the following choices take **any** $z$ with $z^b=T$.

| $c$ | $T$ | $b$ | Additional condition |
|---|---|---|---|
| 0 | $-\alpha^2$ | 2 or 4 | even counts in each residue modulo 8 in $J$ |
| 1 | $\alpha^2$ | 2 | none |
| 1 | $\alpha^2$ | 4 | even counts in each residue modulo 8 in $J$ |
| 2 | $-\alpha^4$ | 2 | none |

The even-count condition holds whenever $M$ has two or more distinct primes. The only residues are 1 and 5. Either they are constant or toggling a prime congruent to 5 interchanges them.

**Claim.** $U=\prod_{j\in J}(1-z^j)$ is a square in $K=\mathbb Q(z)$.

First, $K$ contains $\sqrt2$ since $T$ does. Up to signs, powers of the unit $\alpha$ and factors supported at 2, the expressions $T^j-1$ are the terms in Section 1. Explicitly for odd $j$ they are $-2\sqrt2\,\alpha^jP_j$, $2\alpha^j X_j$ and $-2\alpha^{2j}X_{2j}$ respectively. Thus their product has even valuations at every odd prime of $K$.

The cofactor $(1-z^{bh})/(1-z^h)$ cannot vanish at an odd prime dividing $1-z^j$ for any two indices $j,h$. Indeed $z$ is a unit and its residue has odd order dividing $|j|$. Vanishing of the cofactor requires $z^h$ to be a nontrivial $b$-th root of unity there, which is impossible. Consequently $U$ itself has even valuations at those primes.

At primes over 2 normalize $v(2)=1$. Here are the local bounds. The last column uses the indicated pairing modulus $D$.

| $(c,b)$ | $v(1-z)$ | $D$ | $v(1-z^D)$ |
|---|---|---|---|
| $(0,2)$ | $3/4$ | 8 | $7/2$ |
| $(0,4)$ | $3/8$ | 8 | $5/2$ |
| $(1,2)$ | $1/2$ | 4 | $5/2$ |
| $(1,4)$ | $1/4$ | 8 | $5/2$ |
| $(2,2)$ | $1/2$ | 4 | $7/2$ |

Indeed $v(1-T)$ is $3/2,1,1$ in the three cases. If $v(1-x^2)<2$, the two factors $1\pm x$ have equal valuation since their difference has valuation 1 for a unit. This gives the second column. The last follows from $\alpha^4=17+12\sqrt2$ and $\alpha^8=577+408\sqrt2$.

Every odd signed $j$ gives $v(1-z^j)=v(1-z)$ by the odd geometric sum. Pair indices $j,h$ congruent modulo $D$. The ratio $(1-z^j)/(1-z^h)$ differs from 1 by an element of valuation at least $v(1-z^D)-v(1-z)\ge2$. Hence $U$ is a square times a unit $1+4a$ with $a$ locally integral. Adjoining its square root gives a split or unramified extension even in the equality case, by the equation $Y^2+Y=a$ with unit derivative. Thus $K(\sqrt U)/K$ is unramified at all finite places, using even valuations at the odd ones.

To finish, the normal closure of $K$ over $\mathbb Q$ has degree a power of two and is unramified away from 2. Adjoin $\sqrt2$, the $b$-th roots of unity and roots of $x^b-T$ and its conjugate. These binomials have unit discriminant away from 2, and after the roots of unity are present each splitting extension has degree dividing $b$. The normal closure of $K(\sqrt U)$ still has these properties, since it only adds conjugate quadratic extensions unramified outside 2.

Every such Galois extension of $\mathbb Q$ is totally ramified at 2. Otherwise inertia would be contained in a maximal proper subgroup, which in a finite 2-group is normal of index two. Its fixed quadratic field would be unramified at all finite primes, contradicting the quadratic discriminant formula. Total ramification passes to intermediate towers, so the unramified extension $K(\sqrt U)/K$ must be trivial. This proves the claim.

**Using the claim.** In an odd finite field test the product of the quadratic characters of $1-z^j$. A negative product excludes a square. We take roots of

$$
z^{2b}-t z^b+1=0,\qquad t=T+T^{-1}\in\{-6,6,-34\}
$$

in the corresponding rows. All test roots are simple since the characteristics avoid $2(t^2-4)$. Each lifts by Hensel's lemma in the unramified local field with that residue field. The lifted root has $b$-th power equal to $T$ or its conjugate, so the claim or its conjugate applies. This does not require the polynomial to be irreducible. A zero character never excludes a square.

## 3. Three positions handle most cases

Assume $m>1$ and let $r$ count its distinct prime factors. Sort the base list into the three classes $\{\pm1\},\{\pm2\},\{\pm3\}$ modulo 7. Keep only classes with odd multiplicity. Starting with the single class of $w$, each prime replaces the current set by its symmetric difference with a cyclic shift by one or two steps. Indeed the quotient of the unit group modulo 7 by signs is cyclic of order three and each allowed prime of $m$ acts nontrivially. The first step gives two classes and **every subsequent step still gives two**.

For $c=0,2,3,4,5$ here are two signs per column. The first sign uses the ordinary term of Section 1 modulo 13. For the second use

* $c=0$ — Section 2 with $b=4$, $z=6+5s$ in $\mathbb F_{13}[s]/(s^2-2)$, taking the Legendre symbol of the norm,
* $c=2$ — Section 2 with $b=2$, $z=7$ modulo 113,
* $c\ge3$ — the ordinary term modulo 113.

~~~text
c        ±1      ±2      ±3       0     (residues of j modulo 7)
0        ++      +-      -+       0+
2        +-      ++      --       ++
3        +-      --      ++       ++
4        --      ++      +-       ++
5        ++      +-      --       ++
~~~

The function **check_columns** verifies this by checking $j=1,5,\ldots,25$ modulo 28. For ordinary terms $\alpha^{28}$ reduces to a scalar square modulo both primes, so shifts by 28 preserve signs. The test roots have 28th power 1. For $c\ge3$, increasing $c$ by three adds a multiple of 28 to the index of $X$ and thus preserves both signs.

For $c\ge2$ the extra list from 7, if present, contributes only positive signs. The two surviving base columns are distinct with nonzero entries, forcing a negative product in some coordinate.

For $c=0$ without 7, the same argument applies when the parity hypothesis of Section 2 holds. The only missing case has $r=1$ and $A_p\equiv5\bmod8$. Here $P_j$ is 1 or 5 modulo 8 for $j$ respectively 1 or 5 modulo 8, by the recurrence. The product is 5 modulo 8, impossible for a square.

For $c=0$ with 7 and $r\ge2$ we must handle the zero. Remove $P_7=13^2$ from every $P_{-7j}=P_{7j}$ before testing. Expanding $(X_7+\sqrt2 P_7)^j$ gives

$$
P_{7j}/13^2\equiv j X_7^{j-1}\pmod {13}.
$$

The expansion is valid for negative powers too since $X_7=239$ is a unit modulo 13. No $j$ is divisible by 13 because $13\equiv-1\bmod7$. The product of the base indices is a square, namely $w^{2^r}\prod_{p\mid m}A_p^{2^{r-1}}$. Thus this adjusted first sign contributes $+1$ over the appended list. The second sign already contributes $+1$. This leaves the same contradiction.

## 4. One prime besides 2 and a possible 7

For $r=1$ the remaining cases are $c=0$ with 7 and $c=1$ with or without 7. Work modulo 112. Let $A$ run over the 16 classes congruent to 1 modulo 4 and to $2,3,4,5$ modulo 7. Each satisfies $A^{12}=1$ modulo 112. Use the pair $A^i,A^{i+1}$ for $0\le i<12$, appending the $-7$ copy when indicated.

The function **one_prime** checks all $3\cdot16\cdot12=576$ lists. For $c=1$ it uses only ordinary terms and $b=2$ tests, so parity modulo 8 is immaterial. In the odd case there are two odd primes and the parity hypothesis holds. Every list gives a negative product in at least one row.

For clarity, throughout the verifier **term_test** checks that $\alpha^{dL}$ is a scalar with positive character for period $L$ and term multiplier $d$. **root_test** checks the defining polynomial and $z^L=1$. Every rational test modulus is checked for primality by trial division.

## 5. Twice an odd number with more primes

It remains to take $c=1$ and $r\ge2$. Again use period 112. Let $V$ be the 24 classes congruent to 1 modulo four and prime to 7, and $A$ range over the 16 allowed steps of Section 4. Begin with any singleton $\{w\}$ in $V$. For every prime of $m$ perform

$$
S\longmapsto S\mathbin{\triangle} A S.
$$

This computes the residues of odd multiplicity since multiplication by $A$ is invertible. We may allow arbitrary starting positions and repeated steps, which only enlarges the search. For each sign row multiply the entries indexed by the resulting set, including its $-7$ copy if required. All rows here are nonzero on all classes 1 modulo four, including multiples of 7.

The function **closure** computes the sets after two steps and then starts with all three-step sets and repeatedly adds all images until no new set occurs. It uses three ordinary rows and seven root rows. The finite results are

| Steps | Sets reached | Passing without 7 | Passing with 7 |
|---|---|---|---|
| 2 | 720 | $\{1,5,97,109\}$ | $\{5,41,57,109\}$ |
| 3 or more | 4176 | none | none |

In every representation of either remaining set by a start and two steps, both steps are 5 modulo eight. This is verified by going through all $24\cdot16^2$ representations.

**Finishing the two steps.** Write the signed primes as $A,B$. For a period $L$ test the four entries $w,wA,wB,wAB$, appending the $-7$ copy as before. Keep multiplicities here. Allow all $w$ congruent to 1 modulo four, except for the restriction in the last line. A free step runs over all units modulo $L$ congruent to 5 modulo eight.

| Case | $L$ | Steps | Tuples excluded |
|---|---|---|---|
| Neither prime is 3, without 7 | 96 | both free | 1536 |
| Neither prime is 3, with 7 | 96 | both free | 1536 |
| 3 present, with 7 | 96 | free and $-3$ | 192 |
| 3 present, without 5 or 7 | 240 | free and $-3$ | 960 |
| 3 and 5, without 7, $\gcd(w,15)>1$ | 240 | $5,-3$ | 28 |

The function **last_pairs** supplies the rows and tests every tuple. It demands a strictly negative product in some row, even when other rows give zeros. In the final line the restriction holds if either odd prime occurs more than once. The only remaining index is 30 and indeed $X_{15}/(X_3 X_5)=31^2$.

## 6. Endpoints

When $M=1$ we have $c\ge1$ and $L_n=2X_{2^{c-1}}$ with odd $X$, impossible for a square. For $M=7$ and $c=0$ we get $L_7=169$. For $M=7$ and $c\ge1$, put $d=2^{c-1}$. Then $L_n=X_{7d}/X_d$. The function **endpoints** tests $c=1$ through 5 by integer square roots. For $c=6,7,8$ it finds a negative character of $X_dX_{7d}$ at one of $13,113,449$. At each prime $\alpha^{224}$ is a scalar square. Since $8d-d$ is divisible by 224 for $c\ge6$, the signs repeat with period three. This completes the proof.

## What this leaves open

A new square would require $49\mid n$ or a prime factor $p\equiv\pm1\bmod7$. A step of the latter kind acts trivially on the three classes in Section 3, cancelling the entire parity set. This identifies a specific limitation of that argument. Passing its filter gives no evidence that an index actually produces a square.
