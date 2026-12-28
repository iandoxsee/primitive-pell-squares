# Two-prime Pell squares would need a prime above 10⁸⁵

**Proposed computer-assisted theorem.** For distinct primes $p<q$, let $P_j$ denote the Pell sequence starting $0,1,2,5,\ldots$ and let

$$
L_{pq}=\frac{P_{pq}}{P_pP_q}.
$$

Set $B=5040$ and $M=B\prod_{11\le t\le211,\ t\ {\rm prime}}t$. If $L_{pq}$ is square, then

$$
q>M/2>10^{85}.
$$

**Unbounded consequence.** There is no square for any pair with $4\le q-p\le220$. There is a [general rule for gaps](#4-gaps-between-the-primes) that also excludes infinitely many gap sizes for primes above 211.

The [checker](pell-pairs.cpp) uses modular arithmetic only. It does not depend on logarithmic lower bounds or on the [asymptotic counting result](pell-box.md). We used Astra extensively in deriving and checking the method. Independent verification is needed.

~~~text
Normalize the signs of p and q modulo 5040
          |
          +-- one residue stays 1 at every prime t
          |          → one input prime is ±1 modulo M
          |
          +-- the two residues agree and square to 1
                     → the input primes agree up to sign modulo M

Either way the two distinct primes cannot both lie below M/2.
~~~

The proof gets more than a size bound. For $p,q>211$ one of the alternatives in the diagram is necessary. The second alternative is important. If the signs agree after normalization and the common residue squares to 1, every character test used on that modulus automatically passes. A proof checking only the first alternative would have a gap.

## 1. The sign tests

A square requires $P_p P_q P_{pq}$ to be a square. A negative quadratic character of this product at **any** odd prime $\ell$ excludes the pair. Write $\chi$ for that character. For a trial period $N$ the code checks

$$
P_N=0,\qquad \chi(P_{N+1})=1\quad\bmod\ell .
$$

By the recurrence, $P_{j+N}=P_{N+1}P_j$ modulo $\ell$, so $S(j)=\chi(P_j)$ has period $N$. On units modulo $N$ it never vanishes. Otherwise $P_j=0$ would imply $P_{hj}=0$ for every positive $h$ by the addition formula, contradicting $P_1=1$ on taking $hj\equiv1\bmod N$. Also $P_{-j}=(-1)^{j+1}P_j$. Thus at odd indices either input prime may be negated independently.

The fast tables pack up to 64 such signs in a word, with a bit set for each negative character. The test is the bitwise exclusive-or of the three words at $p,q,pq$. It is used only when all three indices are units in the table. Direct tests with a fixed small prime allow zeros and reject only on a negative product.

Here is how additional tests work. If both residues survive modulo $N$, choose a prime $z\nmid N$ at most 43. Check all possible lifts modulo $Nz$, omitting multiples of $z$ for the unknown primes, which are greater than 211. A fixed input prime retains its exact value. To reject a pair, **every** such lift must have a negative witness. Different lifts may have different witnesses. The routine `all_lifts` tries several choices of $z$ and needs only one successful choice.

## 2. First handle small primes

For $p<q\le211$ check each of the 1,081 pairs directly. For fixed $p\le211<q$ the tests on units modulo $B$ require $q\equiv\pm1\bmod B$, with only $+1$ remaining when $p=2$. Negate $q$ if necessary when $p$ is odd. At each prime $t$ from 11 through 211 all lifts of this signed $q$ from 1 modulo $B$ to units modulo $Bt$ other than 1 are excluded. Thus $q\equiv\pm1\bmod M$ for the original positive prime, forcing $q\ge M-1$.

## 3. Both primes above 211

Write $x,y$ for the independently signed primes whose residues modulo $B$ lie strictly between 0 and $B/2$. At the base the exhaustive test on 576 representatives, up to interchange, leaves only

* one of $x,y$ equal to 1 modulo $B$, or
* $x=y$ and $x^2=1$ modulo $B$.

Here and below equalities in residue conditions are congruences. At each $t$ the same alternatives hold modulo $Bt$. To check this, if the second base residue is 1 enumerate all lifts of the first coordinate and all lifts of the second except 1 modulo $Bt$. Skip pairs already satisfying an allowed alternative. For a common nonidentity base residue squaring to 1, try both lifts from that residue up to interchange. This is the single-prime loop in the verifier.

If only one base residue is 1, the same coordinate must stay 1 at every $t$. If both share a nonidentity base residue, they must agree and square to 1 everywhere. This leaves just $x=y=1\bmod B$.

### Combining the tests when both start at 1

At every $t$ there are now four types.

| Type | $x\bmod t$ | $y\bmod t$ |
|---|---|---|
| Empty | 1 | 1 |
| X | any unit except 1 | 1 |
| Y | 1 | any unit except 1 |
| D | $-1$ | $-1$ |

We show that **two distinct nonempty types cannot occur together**. Process all 903 pairs $t>u$ in increasing order of $t$, then of $u$. Put $k=tu$. In the table at step $B$, address $i$ denotes residue $1+Bi$ modulo $Bk$. The product address is $i+j+Bij$ modulo $k$.

Let $i$ run through the nonzero multiples of $u$ below $k$ and $j$ through the nonzero multiples of $t$ below $k$, retaining only unit residues. These represent departures at $t$ and at $u$ respectively. Test the following pairs of addresses.

* $(i,j)$ checks X with Y, up to exchange of coordinates.
* $(i,i+j)$ when $1+Bi=-1\bmod t$ checks D at $t$ with a single departure at $u$.
* $(j,i+j)$ when $1+Bj=-1\bmod u$ checks D at $u$ with a single departure at $t$.

If direct tests do not exclude a pair, any earlier prime $11\le z<u$ must have empty type. Indeed both $(t,z)$ and $(u,z)$ were processed already. Any nonempty type at $z$ would have to agree with both different types. Thus we can test the **unique** lift with $x=y=1\bmod z$ for such an earlier prime. The code uses this implication only for $z\le97$. It can also use the unconditional all-lifts test of Section 1.

All incompatible pairs are excluded. Consequently either one signed coordinate is 1 throughout or the two signed coordinates agree throughout and square to 1. By the Chinese remainder theorem this holds modulo $M$. Undoing the signs, the first case gives a prime at least $M-1$. In the other case $p\equiv\pm q\bmod M$ with $p<q$, so either $q-p\ge M$ or $q+p\ge M$. Both give $q>M/2$.

## 4. Gaps between the primes

Suppose $p,q>211$ and put $H=q-p$. A necessary condition for a square is

$
\gcd(H-1,M)=1\quad\text{or}\quad\gcd(H+1,M)=1 .
$

Indeed if either prime is $1$ or $-1$ modulo $M$, one of $H\pm1$ is congruent up to sign to the other prime. In the remaining case $p\equiv\pm q$ and $p^2\equiv1$ modulo $M$. Either $H\equiv0$ or $H^2\equiv4$ modulo $M$. In the latter case any common prime divisor of $H\pm1$ and $M$ divides $4-1=3$, which cannot divide both neighbors. The same proof works with the sum of the primes.

~~~text
Gap H       H−1       H+1        Conclusion from this test
    2         1         3        open
    4         3         5        excluded
    6         5         7        excluded
  220       219       221        excluded (3 and 13 suffice)
  222       221       223        open
~~~

For $4\le H\le220$ even, both neighbors are odd integers from 3 through 221. Every such number has a prime divisor at most 211, since the next prime is 223. Smaller input primes in this gap range give $q\le431$ and were already covered by the size bound. The only odd gaps in this range would involve $p=2$ and are covered too.

For a further example, **every gap $H\equiv4\bmod30$ is excluded when $p>211$**, since 3 divides $H-1$ and 5 divides $H+1$. More generally among even positive integers $H$ the fraction excluded by the gcd rule is

$
1-2\prod_{3\le t\le211}\left(1-\frac1t\right)
+\prod_{3\le t\le211}\left(1-\frac2t\right)
=0.6146454659\ldots ,
$

with both products over primes, by inclusion-exclusion and the Chinese remainder theorem. This is a count of possible gap sizes, without weighting them by how often they occur between primes. The primes in a pair need not be consecutive. For gap two, when $p,q>211$, the base conditions force $p\equiv-1,\ q\equiv1$ modulo $M$ in the first alternative since the other choices violate coprimality at 3. In the diagonal alternative $2(p+1)\equiv0\bmod M$, leaving $p\equiv-1\bmod M/2$ in either case.

## 5. Arithmetic and replay

The trial primes up to 70 million are generated by a smallest-prime-factor sieve. The search tries to shorten periods from $\ell-1$ or $\ell+1$, allowing a doubling. If a trial period is $a$, filing the prime at $a/\gcd(a,B)$ makes it available for any needed multiple of $\operatorname{lcm}(a,B)$. The search need not find all primes or minimal periods. Each use checks the period criterion directly by doubling the Pell pair.

For a table of step $b$ the sampled recurrence has trace $2(P_{b+1}-P_b)$ and determinant $(-1)^b$, from the two Pell roots. The program uses steps 1 and $B$. All sign table lengths fit signed 32-bit indices. Products of large lifted residues use a 128-bit intermediate. Run from the repository root with a GNU-compatible compiler.

~~~sh
g++ -O3 -std=c++17 dominoes/pell-pairs.cpp -o pell-pairs
./pell-pairs
~~~

The sieve requires about 280 MB for the factor array. The verifier stops on a failed check. Two runs, one with undefined-behavior checks and standard-library assertions enabled, agreed on the following output.

~~~text
47 fixed primes passed, extra lifts 2
576 base representatives, 16 involutions including identity
43 single slots passed, cumulative lifts 425
903 pairs passed, earlier slots 2349, cumulative lifts 425
~~~

The modulus in decimal is

~~~text
39498805219085049305653944274454177471548015744071581985951116452734142419138044901840
~~~

This is a finite congruence result for the square question. It does not exclude every prime times a square or cover arbitrary exponents in the two input primes. No record or priority claim is made.
