# Two-prime Pell squares at nearby levels

**Proposed computer-assisted proof for independent review.** Ian Doxsee used Astra extensively for the mathematics, code and writing. The argument uses the [orientation and reciprocity rules](pell-twin-symbol.md), the [equal-level theorem](pell-matched.md) and the [eight-position test](pell-eight.md). We make no priority claim.

For odd primes $p$ define $a(p)$ by counting the factors of 2 in whichever of $p-1,p+1$ is divisible by four. Equivalently $a(p)=v_2(p^2-1)-1$.

**Theorem.** For distinct primes $p,q>7$ and all positive exponents $e,f$, the primitive Pell factor $L_{p^e q^f}$ is nonsquare whenever

$$
|a(p)-a(q)|\le10.
$$

There is no restriction on the numerical distance between the primes. See the [small-multiplier results](pell-result.md) for separate results involving small primes.

~~~text
Possible levels for the second prime, given that the first has level 3

2  3  4  5  6  7  8  9  10  11  12  13  |  14  15  ...
         covered by this theorem         |  outside this theorem
~~~

For uniformly chosen distinct primes up to $X$, the proportion satisfying the theorem's hypotheses tends to $1535/1536$, about 99.93%. Indeed the limiting probability of level $a\ge2$ is $2^{1-a}$ by the prime number theorem for arithmetic progressions. Thus the probability of difference $d\ge1$ is $2^{1-d}/3$ by summing the two orders. The sum for $d\ge11$ is $1/1536$. Truncation is justified since level at least $b$ is just a pair of residue classes modulo $2^b$. Excluding primes through 7 has zero limiting cost.

This is the coverage of an explicit rule on prime pairs. The [analytic bound](pell-box.md) already puts the possible exceptions in a density-zero set. No claim about a square times a prime is made here.

## 1. Four signed indices

Write $P_0=0$, $P_1=1$, $P_{i+2}=2P_{i+1}+P_i$. The primitive factor is $L_m=\prod_{d\mid m}P_{m/d}^{\mu(d)}$. Suppose $a=a(p)\le a(q)=a+d$ and set $h=2^a$. Difference zero is the [equal-level result](pell-matched.md) and difference two follows from [weight five](pell-eight.md#4-more-than-two-primes).

Choose signs $A=\pm p$, $B=\pm q$ with $A,B\equiv1\bmod4$. Put $w=A^{e-1}B^{f-1}$. A square would require

$$
P_wP_{wA}P_{wB}P_{wAB}
$$

to be square by Möbius inversion, since changing the signs of odd indices leaves Pell numbers unchanged. One of $w,wA$ is $E=1+hu$ with $u$ even and the other is $O=1+hv$ with $v$ odd. Also $B=1+hy$ with $v_2(y)=d$.

For $d=1,3,4,5,6,7,8,9,10$ we test four indices $E,O,EB,OB$ of this form, with $\gcd(EOB,105)=1$. We retain just one additional necessary condition on $u$, derived in Section 4. All other dependence on the prime exponents drops out.

## 2. A family of moduli

Use $\alpha=1+\sqrt2$, $\zeta=(1+i)/\sqrt2$, and $F=\mathbb Q(\zeta)$. Put $G_j=P_{l+1}+iP_l$ where $l=(j-1)/2$. By [Sections 1 through 3 of the earlier note](pell-twin-symbol.md), a square product forces the product of the four $G_j$ to be square in $F$. For any positive even $k$ we may therefore test the four signs

$$
H(j,k)=J(G_j,\alpha^k-\zeta)=
\left(\frac{P_{l+1}+2P_kP_l}{1+4P_k^2}\right).
$$

Here $J$ uses the odd prime ideals of its second argument and the right side is the ordinary Jacobi symbol. These signs are never zero. Their product must be positive when the **same** $k$ is used for all four indices.

Choose one of $M=15,21,35,45,63$. For odd $r,s$ with $rs\mid M$ and $\gcd(r,s)=1$, take $S=2^b s$ with $b\ge0$. Let $N>1$ be an odd multiple of all four indices, congruent to 1 modulo $r$. It exists because the indices are units modulo $M$. Use

$$
k=Sh(N-1)/r.
$$

The point of the next lemma is that we may calculate each of the four signs separately on a much smaller representative. The representative indices need not have a common multiple of the same size as the original $N$.

## 3. Periodicity lemma

Let $j=1+ht$ be a signed divisor of $N$, prime to $M$, and $z=N/j$. For fixed $r,S$, the data

$$
h\bmod 8rS,\qquad t\bmod 8rS
$$

determine $H(j,k)$. In particular there is no further dependence on $z$.

**Proof.** Associate the row $(n,c)$ with $\alpha^n-\zeta^c$. Start with rows $(j,2),(k,1)$. As in [the matrix comparison](pell-eight.md#2-cancelling-the-reciprocity-steps), performing an integer unimodular row operation changes the sign by a factor fixed by the starting rows modulo eight and the chosen sequence of elementary operations. For an elementary subtraction its multiplier need only agree modulo eight. The initial correction for $\alpha-i$ depends only on $k\bmod8$ and $\alpha^{-l}$ is square. The starting rows agree modulo eight in any two instances of the stated data, since $z$ is the unique odd lift of $j^{-1}\bmod r$ modulo $2r$ and $4\mid h$.

The following operations describe just the first coordinates. Apply them to entire rows so that agreement of second coordinates modulo eight follows along the way.

1. Write $Shz=rq+\epsilon$, $0\le\epsilon<r$. The residue of $Shz$ modulo $8r$ is fixed, so $\epsilon$ is fixed and $q$ is fixed modulo eight. Subtract $q$ copies of row one from row two. The new first coordinates are $j,(\epsilon j-Sh)/r$.
2. Choose integers $c,b_0$ depending only on $r,\epsilon$ with $cr+b_0\epsilon=1$. This is possible since $\gcd(Shz,r)=1$, also allowing $r=1$. Apply the unimodular matrix with rows $(c,b_0)$ and $(\epsilon,-r)$. The first coordinates become $(j-b_0 Sh)/r,Sh$.
3. Write $t-b_0 S=rS q'+T$ with $0\le T<rS$. Subtract $q'$ copies of row two from row one. The data fix $T$ exactly and $q'$ modulo eight. We have $(1+Th)/r,Sh$.
4. With $g=\gcd(T,rS)$ apply a fixed unimodular matrix having first row $(rS/g,-T/g)$, choosing its other row once for this $T,r,S$. The new first coordinate is $m_0=S/g$, an integer because $1+Th$ is divisible by $r$ and so $T$ is prime to $r$. The other first coordinate $w_0$ is fixed modulo $8S$ since $(1+Th)/r$ is fixed modulo $8S$.
5. Reduce $w_0$ modulo $m_0$ by subtracting copies of the first row. Its quotient is fixed modulo eight since $m_0\mid S$. Now both first coordinates agree exactly, and the second coordinates agree modulo eight. The associated elements of $F$ agree exactly since $\zeta^8=1$.

All comparison factors agree, proving the lemma. This argument permits negative indices and quotients and uses no assumption that the intermediate signs themselves are positive.

## 4. A constraint for repeated primes

A square requires

$$
16\mid u\quad\Longrightarrow\quad 2^d\mid u. \tag{3}
$$

For squarefree pairs $u=0$, and for $d\le4$ this implication is automatic. For the other cases we use the earlier [uniform estimate](pell-support.md#1-the-uniform-estimate). With lower-level prime $p$ as the fixed radical and the other prime $q$ as the additional prime, the estimate excludes squares when $p^{e-1}q^{f-1}\ge10^6p^8$. Since $p\ge11$ and $11^6>10^6$, this rules out $e\ge15$.

Thus $E=A^iB^{f-1}$ where $i$ is the even one of $e-1,e$ and $0\le i\le14$. If $i=0$ we have $2^d\mid u$. Otherwise $v_2(A^i-1)=a+v_2(i)\le a+3$ by successive squaring. For $d\ge5$, multiplying by $B^{f-1}\equiv1\bmod 2^{a+d}$ leaves this valuation unchanged, so $16\nmid u$. This proves (3). We state this dependency because the calculation alone need not eliminate arbitrary quadruples.

## 5. Exact signs without constructing huge Pell numbers

The [verifier](pell-levels.py) uses linear algebra over the two-element field. Encode a minus sign by 1, so products are sums. The comparison rules give a finite list of unknown local signs. We never have to assign arbitrary values to them.

For rows $(n,v),(w,c)$ with $w>0$, subtract $q=\lfloor n/w\rfloor$ copies of the second from the first, then swap if the remainder is nonzero. Continue by the Euclidean algorithm. All second coordinates are reduced modulo eight. A sign expression consists of the following terms, with labels as in the code. Encode a row by $8(n\bmod8)+(v\bmod8)$.

| Label range | Term |
|---|---|
| 0 through 7 | Correction for $\alpha-i$, indexed by $k\bmod8$ |
| 8 through 71 | For odd $q$, symbol of $\zeta^c$ against the second row, indexed by that row |
| 80 through 4175 | Swap factor indexed by the unordered pair of row codes after subtraction |
| 4180 through 4691 | Terminal factor indexed by $v\bmod8$ in the row $(0,v)$ and the denominator row code |

The determinant stays odd. At termination $v$ is odd, so $1-\zeta^v$ is supported above 2. Its symbol is therefore determined by the indicated residues just like the other terms. Each expression is a linear form in the same fixed unknowns by Hilbert reciprocity. The formula for $G_j$ has no further contribution because $l$ is even.

Use all even $2\le k\le244$ and $j=1,5,\ldots,8k-3$. For each, direct Jacobi evaluation from Section 2 gives a linear equation. The code constructs $P_k$ by doubling modulo $4^k$ (larger than $P_k$) and advances $(P_l,P_{l+1})$ by two at a time modulo $1+4P_k^2$. Elimination gives 712 independent equations.

Every queried expression must reduce to a constant. In the code bit zero represents the constant and the higher bits initially represent separate unknowns. Pivot substitution keeps independent bits for all remaining free variables. The program stops if even one free variable survives in a requested expression. This is an exact use of identities in the row span. There is no extrapolation from matching example signs.

## 6. Enumerating all levels and residue classes

Fix $d$ and a stage $D=d+1,d+2$ or $d+3$. Put $L=8\cdot 2^D$. Keep triples $(y,u,v)\bmod L$ with $v_2(y)=d$, $u$ even, $v$ odd and condition (3). Initially all such triples are possible. The code applies (3) after the first comparison, which gives the same set.

For each $M$ from Section 2, a signed index $j=1+ht$ is specified for the tests by $(R,t)$ with $R=j\bmod M$ a unit and $t$ taken modulo $L$. Construct a binary vector of signs as follows.

* Use the tests of Section 2 with every $r,s$ listed there and $0\le b\le D$. The lemma allows a representative $j'$ matching $j$ modulo $rs$ and with $t'\equiv t\bmod 8\cdot 2^b$. These conditions imply $t'\equiv t\bmod8rS$. Choose any odd $z'>1$ inverse to $j'$ modulo $r$ and take $N'=j'z'$. The code chooses positive $j'$ by the Chinese remainder theorem. It uses Section 5 for the sign.
* Add ordinary quadratic characters of $P_j$ at odd primes below 3000 for which $P_{8M}=0$ and $P_{8M+1}$ is a nonzero square modulo the prime. Then shifts by $8M$ preserve the sign, by the Pell addition formula. The pair $(R,t\bmod2)$ fixes $j\bmod8M$. No zero sign is used. The code checks nonvanishing, also immediate from $\gcd(j,8M)=1$ and strong divisibility.

For each $B\bmod M$ a unit and fixed $y$, the index $jB$ has coordinates

$$
(RB\bmod M,\ t+y+hty\bmod L).
$$

Form the bitwise exclusive-or of the vectors for $j$ and $jB$. A square requires equality of these combined vectors for $j=E$ and $j=O$. Store the vectors for every even $u$ with all possible $R$. Compare them with the vectors for every odd $v$, again with all possible $R$. The code uses exact integer equality. Keep a triple only if there is at least one match. It may use different odd residues at different $M$, which can only enlarge the set of survivors.

If the set empties, this case is proved. Otherwise carry remaining triples to the next stage, taking all eight lifts from $L$ to $2L$. A triple from an actual square survives each of these steps since its actual residues give an admissible match.

Finally, $h=2^a$ enters the comparisons only through its residues modulo $L$ and the odd moduli $M$. Each $M$ divides $2^{12}-1$. Since $D\le d+3$, the power of two part vanishes when $a\ge d+6$. Therefore it suffices to use $2\le a\le d+17$, including a complete period of twelve large levels. This gives 197 cases for the nine differences used in the program.

## 7. Reproduction and checks

Run the [full verifier](pell-levels.py) from the repository root with Python 3.10 or later and assertions enabled. It uses only the standard library and imports the two integer routines from [the twin-prime script](pell-twin-symbol.py).

~~~sh
python3 dominoes/pell-levels.py
~~~

To divide the work over four processes, run the same script with arguments `0 4`, `1 4`, `2 4` and `3 4`, one pair per process. All four must finish successfully. Each case line after the initial equation count gives $a$, the level difference $d$, and successive numbers of surviving triples through the moduli and lifts. Every list ends in zero. For example the case $a=12,d=4$ gives

~~~text
12 4 [160, 64, 32, 32, 32, 64, 0]
~~~

The rise from 32 to 64 is possible because the program first takes the eight lifts of each of the 32 remaining triples. See the [complete counts](pell-levels-counts.txt). The counts were produced in two batches using the same checking functions, first through difference eight and then for nine and ten. The published driver runs both ranges together. The validity of the reduction to that enumeration still needs independent mathematical review.

**Second sign calculation.** The optional [local check](pell-levels-local.py) uses SymPy. It computes the correction factors without using the linear equations. For a representative $(n,v)$ take $-3\le n\le4$ and evaluate $\alpha^n-\zeta^v$ in $\mathbb Z[x]/(x^4+1)$ where $\sqrt2=x-x^3$. Take the absolute norm via the resultant. The only odd residue characteristics encountered are 3, 5, 7, 11, 17 and 577. In every case with odd support the gcd with $x^4+1$ modulo that prime is irreducible, as the program checks. Thus there is just one odd prime ideal and its valuation is the norm exponent divided by the residue degree. Euler's criterion in the quotient field evaluates the character. For a swap, multiply the two opposite odd symbols of the representatives, as justified by Hilbert reciprocity. This independently supplies the local factors in the same Euclidean reduction.

~~~sh
python3 dominoes/pell-levels-local.py
~~~

The local check agrees with all 30,012 direct Jacobi evaluations used to generate the equations and with the resulting linear calculation on 5,000 extra large signed examples. It shares the Euclidean path code and does not repeat the combinatorial search. Neither implementation is an external review.

## 8. What is left

The proof gives no uniform bound on the number of stages needed for unbounded level differences. Even proving nonsquareness for every two-prime index would leave products of three or more distinct primes and the separate prime-times-square obstruction relevant to [domino polynomial irreducibility](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md).
