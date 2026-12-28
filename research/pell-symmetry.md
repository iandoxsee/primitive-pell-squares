# Removing every exponent from a necessary Pell square test

**Proposed reduction for independent review.** Ian Doxsee used Astra extensively for the mathematics, experiments, code and writing. This note does not solve the arbitrary-prime problem. It isolates a sufficient conjecture about one prime at a time. We make no priority claim.

Let $P_0=0$, $P_1=1$, $P_{j+2}=2P_{j+1}+P_j$ and $L_n=\prod_{d\mid n}P_{n/d}^{\mu(d)}$. We ask whether $L_{p^a q^b}$ can be square for distinct odd primes $p,q$ and positive $a,b$. See the [research overview](pell-result.md) for earlier results, including those with the prime 2.

## 1. A list for each odd number

For a positive odd integer $d$ let $A_d$ be $d$ or $-d$, whichever is 1 modulo four. Thus $A_{xy}=A_x A_y$. Put $l=(A_d-1)/2$. Define a list of $d$ signs $F_d(t)$ indexed modulo $d$. At zero use $+1$. For a representative $1\le t<d$, set $k=8t$ and take the ordinary Jacobi symbol

$$
F_d(t)=\left(\frac{P_{l+1}+2P_k P_l}{1+4P_k^2}\right).
$$

Use $P_{-j}=(-1)^{j+1}P_j$ at negative indices. All signs are nonzero. There is a fast evaluation by Euclidean division in [the accompanying script](pell-symmetry.py), without forming a Pell number of index $d$ or $k$.

**Proposed theorem.** If $n>1$ is odd and $L_n$ is square, then with $R$ the product of the distinct prime divisors of $n$ we have

$$
\prod_{d\mid R}F_d(t)=+1\qquad\text{for every integer }t. \tag{1}
$$

In particular, at $p^a q^b$ we would have all three identities

$$
F_{pq}(t)=F_p(t)F_q(t),\qquad
F_q(A_p t)=F_q(t),\qquad F_p(A_q t)=F_p(t). \tag{2}
$$

The same identities must hold for every choice of positive exponents if a square occurs for even one choice. This is a statement about the sign tests. It does not imply that a square occurs at the squarefree index.

~~~text
Example with p = 17 and q = 41

                 multiply the position by 41 modulo 17
           1  ─────────────────────────────────────────►  7
  F₁₇     +                                               −

The change in sign rules out every 17ᵃ 41ᵇ with a,b ≥ 1.
~~~

## 2. The remaining one-prime question

**Sufficient conjecture.** For every prime $q>7$, if a nonzero residue $c$ satisfies $F_q(ct)=F_q(t)$ for all $t$ modulo $q$, then $c=1$ or $-1$ modulo $q$.

If this holds, take $p<q$. The integer $A_p$ cannot be $\pm1$ modulo $q$ since $3\le p\le q-2$. The middle identity in (2) is therefore impossible. For $q=7$ the list is constant, but for $p=3,5$ the last identity in (2) fails directly. For $q=5$, $p=3$ the middle identity fails. Thus the conjecture would settle **all pairs of distinct odd primes simultaneously**, including all exponents.

There is also an additive way to see why both prime lists matter. Under (2), for arbitrary integers $x,y$,

$$
F_{pq}(A_p x+A_q y)=F_q(x)F_p(y).
$$

The Chinese remainder theorem runs through all positions in the long list this way. Even if extra symmetries exist for some prime, the whole two-dimensional table must split into products of row and column signs. One exceptional symmetry alone would not produce a Pell square.

## 3. Proof of the reduction

Use the field $\mathbb Q(\zeta)$ with $\zeta=(1+i)/\sqrt2$, the unit $\alpha=1+\sqrt2$ and $B(u,v)=\alpha^u-\zeta^v$. For rows $V,W$ of odd determinant let $S(V,W)$ denote the product of the quadratic symbols of $B(V)$ at odd prime ideals of $B(W)$, counted with their multiplicities. We use [Sections 1 through 3 of the reciprocity proof](pell-twin-symbol.md), including its orientation lemma, Jacobi evaluation and local square classes.

For integer $t$,

$$
F_d(t)=S((A_d,2),(8t,1)). \tag{3}
$$

Indeed $G_{A_d}=\alpha^{-l} B(A_d,2)/B(1,2)$ with $l$ even. The correction from $B(1,2)$ is trivial because it is supported at 2 and the second row agrees modulo eight with $(0,1)$, whose element also has only dyadic support. This gives (3) for positive representatives by the Jacobi evaluation. The determinant is odd, so no zero symbol occurs. Adding $8A_d$ to the second row's first entry changes no sign, by subtracting eight copies of the first row and using $\zeta^8=1$. At $t=0$ the denominator has no odd support. This proves (3) in full.

**Scaling lemma.** For any positive odd $d,m$ and integer $t$,

$$
F_{md}(A_m t)=F_d(t). \tag{4}
$$

In (3) the change multiplies both first coordinates by $A_m$ and leaves both second coordinates alone. Reduce the original first coordinates by Euclidean row operations until the numerator row starts with 0. Apply the identical operations to the scaled matrix. Multiplication by $A_m$ commutes with these operations, even when the multiplier is negative. Swaps and additions of the second row to the first suffice, allowing inverses. Both determinants stay odd. We can terminate at first coordinate 0 regardless of the gcd of the first coordinates.

Each sign correction depends just on the rows modulo eight and the operation. At termination the numerator $1-\zeta^v$ with odd $v$ has only dyadic support, and its symbol also depends just on the rows modulo eight. Thus if $A_m\equiv1\bmod8$ all factors agree. For $A_m\equiv5\bmod8$ we need a small calculation. The following gives its full specification.

* Keep the two rows modulo eight as a state. The scaled state multiplies just the first coordinates by 5. A bit 1 denotes a negative sign.
* Start either at $((1,2),(0,1))$ or $((5,2),(0,1))$ with accumulated difference bit zero. On each edge add modulo two the difference of the two correction bits, original and scaled.
* For a swap the correction is $S(V,W)S(W,V)$ on any representatives by Hilbert reciprocity. For addition it is the symbol of $\zeta^{W_2}$ against $B(W)$. The [local computation](pell-levels-local.py) computes these by small finite-field arithmetic using first coordinates from $-3$ through 4. It also supplies the terminal symbols.
* Traverse the finite graph. Require that every revisit assigns the same bit. Therefore the bit is determined by the state and the same transition law holds for inverse steps. At **every** reachable state whose numerator starts with residue zero, check that the accumulated bit is the difference of the terminal symbols computed with first coordinate exactly zero.

The function **prove_scaling** checks both transitions on all 1,536 reached states and all 128 possible terminal states. Hence the total difference is zero on any actual reduction path. This proves (4). These checks are part of the proof, separate from the larger experiment in Section 4.

**Removing the exponents.** Let $w=n/R$. Möbius inversion shows that a square forces $\prod_{d\mid R}P_{A_{wd}}$ to be square. Negative odd indices do not change the Pell numbers. By the orientation lemma the product of the corresponding $G_{A_{wd}}$ is square in the field. Use the same denominator $B(8A_w t,1)$ for all terms. Taking signs and applying (4) gives

$$
1=\prod_{d\mid R}F_{wd}(A_w t)=\prod_{d\mid R} F_d(t).
$$

This proves (1). At $R=pq$ we have $F_1=1$, giving the first identity of (2). Replace $t$ by $A_p t$ in it. The left side becomes $F_q(t)$ by (4), and the factor $F_p(A_p t)$ is 1. Swapping primes gives the last identity. This completes the proposed proof.

## 4. What was checked

Run **python3 pell-symmetry.py** in this directory with SymPy installed and assertions enabled. The [script](pell-symmetry.py) runs the scaling proof, direct Jacobi comparisons and the following experiment. Give it two distinct odd prime arguments instead to look for a contradiction to (2) in the first 128 positions. It assumes the supplied arguments are prime. An inconclusive search is not a positive square test.

The residues preserving the sign list form a subgroup of the cyclic group of nonzero residues modulo $q$. If its size exceeds two, it contains a subgroup of odd prime order or of order four. There is just one subgroup of each such order. For each odd prime divisor of $q-1$ and for order four when applicable, find one generator and exhibit one position whose sign changes. This can disprove all unwanted symmetries without enumerating the full list.

For the 9,588 primes from 11 through 100,000, all 26,828 generators tested changed a sign. The largest first witness was position 26 at prime 12,097 for a multiplier of order three. This is evidence for the one-prime conjecture only. It does not extend the existing [numerical bound on exceptional pairs](pell-pair-powers.md), give a uniform bound on the first witness, or establish the conjecture for unbounded primes.

**Second implementation through ten million.** The [C++ replay](pell-symmetry-replay.cpp) uses [crossing counts](pell-dedekind.md) independently of the Pell-symbol code. It checks its sign computation against the literal [floor sum](pell-floors.md) at every nonzero position for primes from 11 through 499. Build with `g++ -O3 -std=c++17 pell-symmetry-replay.cpp -o replay` and run `./replay`.

~~~text
Primes from 11 through 10,000,000       664,575
Subgroup generators tested            2,123,668
Generators preserving every sign             0
Largest first mismatch                      31   (prime 2,400,767, order 1,200,383)
~~~

For $x$ reduced modulo $q$ the code counts crossings by summing $\lfloor 2xi/q\rfloor-2\lfloor xi/q\rfloor$ from $i=0$ through $(q-1)/2$. For $S(n,m,a,b)=\sum_{i=0}^{n-1}\lfloor(ai+b)/m\rfloor$, first strip off multiples of $m$ from $a,b$. With $0\le a,b<m$, write $an+b=mn'+b'$ with $0\le b'<m$. If $n'=0$ the sum vanishes. Otherwise $S(n,m,a,b)=S(n',a,m,b')$ by interchanging rows and columns in the count of pairs $0\le i<n$, $1\le j\le(ai+b)/m$. This implements Euclidean division. The ten-million limit keeps all intermediate products within signed 64-bit range. The observed position 31 is a finite maximum for this choice of generators. We claim no bound for larger primes.

## 5. Why no fixed initial segment of (2) can work

For **every** positive integer $T$ there are infinitely many prime pairs passing all three tests (2) at all $1\le t\le T$. In fact fix any prime $p\equiv1\bmod4$ and take primes

$$
q\equiv1\pmod {64p\,\mathrm{lcm}(1,2,\ldots,T)}.
$$

There are infinitely many by Dirichlet's theorem. To see the obstruction, fix a positive $t$ and use the sign formula with $k=8t$. At the odd primes of $B(k,1)$ we have $\alpha^{8k}=1$ in the residue field. Thus (3) depends on its signed first coordinate only modulo $8k=64t$. The use of arbitrary positive $t$ here is justified by the periodicity in Section 3.

For $1\le t\le T$ it follows that $F_q(t)=F_q(pt)=F_1(t)=1$, since $q\equiv1\bmod64pt$. Also $F_{pq}(t)=F_p(t)$ since $pq\equiv p\bmod64t$. Finally $F_p(qt)=F_p(t)$ since $q\equiv1\bmod p$. All three identities hold throughout the prescribed interval.

This does not obstruct choosing positions adaptively or using generators of subgroups as in Section 4. It rules out a universal bound on how far the **pair** test (2) has to look if it always starts at 1 and advances by one.
