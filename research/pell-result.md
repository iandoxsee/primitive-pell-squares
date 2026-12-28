# Robinson's primitive Pell squares and a consequence for dominoes

[Consolidated manuscript](pell-manuscript.md) · [PDF](pell-manuscript.pdf) · [Audit and replay](pell-audit.md) · [Prior results](pell-literature.md)

**Proposed results for independent review.** Let $P_0=0,P_1=1,P_{n+2}=2P_{n+1}+P_n$. Remove from $P_m$ the factors already accounted for at proper divisors, once each. This gives the primitive factors $L_1=1,\ L_m=P_m/\prod_{d\mid m,\ d<m}L_d$. They form [OEIS A008555](https://oeis.org/A008555), where T. D. Noe records a test through 10,000. The nontrivial known squares are $L_7=13^2$ and $L_{30}=31^2$. Raphael Robinson asked whether any others occur.

The notes below were developed by Ian Doxsee with extensive use of Astra for derivation, exploration, program design, checking and writing. The arguments have not received independent review. We make no priority or computational record claim.

## Proposed classification at every index

The [proof map](pell-classification.md) proposes that the list above is complete for indices greater than one. See the [shorter proof for prime pairs](pell-pair-short.md), the cases of [twice an odd number with two](pell-double-pair.md) or [more odd primes](pell-double-odd.md), [four times an odd number](pell-four.md) and [multiples of eight](pell-high.md). The [combined checker](check-pell-classification.py) runs finite computations. The mathematical deductions require independent review.

## Main proposed classification for odd indices and two primes

The [two-prime argument](pell-bridge.md) proposes a nonsquare at every $p^a q^b$ with distinct primes and positive exponents, including 2. It uses the [Dedekind eta obstruction](pell-doubling.md) for the remaining odd pairs. The [many-prime extension](pell-many.md) treats every odd index with at least three distinct prime factors. Together with the [prime and prime-power results](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#2-a-nonsquare-estimate-for-every-higher-odd-prime-power), this would leave **7 as the only odd index above 1** with a square primitive factor. These proofs use finite calculations. The general sign symmetry question and the separate prime-times-square question remain open.

## What the new drafts cover

~~~text
Index m                         Question                  Outcome in these notes

3 through 4,294,967,295         Any more squares?         None in the finite test
a × p^b with 1 ≤ a ≤ 100        Any prime, any b ≥ 1?     Only 7 and 30 proposed
Fixed primes plus one more      Finitely many squares?    Proposed effective bound
Powers of twin primes          Any positive exponents?   No squares proposed
Two distinct primes            Any positive exponents?   No squares proposed
Odd indices above 1            Any squares?              Only 7 proposed
~~~

For example the second line covers $3p$, $30p^2$ and $97p^{1000}$ for arbitrarily large primes. The third line allows an index such as $2^i3^j5^k p^l$ with every exponent varying. Its effective bound is much larger than the practical range. The statement for a fixed set of primes plus one more is a finiteness result. It does not give an explicit list of all solutions for every fixed set.

A [refinement for very unequal factors](pell-unbalanced.md) also excludes $m=ap$ whenever $a\ge3$ and the prime $p$ is at least $(8a)^{40\varphi(a)}$. Both factors can vary. The proof for arbitrary pairs above uses a different method.

The [smaller-field argument](pell-radical.md) sharpens the ceiling for repeated factors in $a$. For example, a square at $p^2q$ with $q>p^2$ requires $\log q=O(p^2)$.

### A separate obstruction at arbitrary indices

The [rank test](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/paley-rank.md) and [two prime sieves](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/paley-sieve.md) propose that **$qL_m$ cannot be square for any odd prime $q\mid m$ below $2^{32}$**. Here $m$ itself has no upper bound. This allows a direct reduction to the ordinary square question for all mixed indices with prime factors below that cutoff. The same note gives a convergent reciprocal sum over the potentially obstructing primes.

### Unbounded numbers of distinct primes

The [weight rule](pell-weights.md) gives nonsquares at odd $m$ and at $2m$ whenever the sum of $2^{v_2(p^2-1)-3}$ over distinct primes dividing $m$ is one of $3,5,9,17,33,\ldots$. In particular, for a pair with one prime in $\{3,5\}$ modulo 8 and the other in $\{1,7\}$ modulo 8, there is no level-gap restriction. See the [optional checks](pell-weights.py).

The [modulo-seven proof](pell-seven.md) proposes that for every $n\ge2$ with $49\nmid n$ and no prime factor congruent to $\pm1$ modulo 7, the only squares occur at 7 and 30. It allows any power of two. See the [standalone verifier](pell-seven.py).

The [modulo-13 proof](pell-thirteen.md) treats odd indices with at least two distinct primes, all congruent to $\pm2,\pm3,\pm4,\pm6\bmod13$, with an even number of distinct prime factors congruent to $\pm2,\pm6$. Every positive exponent is allowed. The proof also treats these indices multiplied by 13 once. See the [sign table check](pell-thirteen.py).

### When one prime is two

The [prime-2 argument](pell-two.md) proposes nonsquareness at every $2^a q^b$ with $a,b\ge1$ and $q$ an odd prime. It also excludes squares in $X_{vq}/X_v$ whenever $v\ge64$ and $q\ge3$ is odd, even composite. See the [verifier](pell-two.py). The [internal audit](pell-two-audit.md) gives a [separate verifier](pell-two-audit.cpp) for the route via associated Pell numbers.

The [2002 summary by Le](https://zbmath.org/6173945) reports the square-class result for these sequences. The [broader classification](pell-companion.md) proposes that $X_i X_j$ is a square for positive indices precisely when $i=j$. It also gives a second route to the small multipliers, including every odd composite quotient of indices. See the [congruence check](pell-companion.py).

### A uniform reduction for arbitrary prime pairs

The [sign-list proof](pell-symmetry.md) proposes a necessary condition at every odd index depending only on its distinct prime factors. For two primes, a square at any exponents would force the multiplier from each prime to preserve the entire sign list of the other. A conjecture about a single prime would exclude all pairs. See the [scaling verification and experiments](pell-symmetry.py). The conjecture remains open.

The [floor formula](pell-floors.md) expresses each sign at a coprime position as the parity of a count. The [rank obstruction](pell-rank.md) shows that along any unbounded sequence of counterexamples at least a quarter of the real circular-unit sign dimensions would have to be missing in the limit inferior. The [period formula](pell-periods.md) relates the signs to a modular form of level 32. None of the three arguments proves that all unwanted symmetries are impossible.

The [Dedekind sum identity](pell-dedekind.md) gives an exact arithmetic condition on a hypothetical symmetry. The [nonconstancy argument](pell-both.md) proposes that both signs occur on nonzero residues at every prime $q>7$. If $d$ is the order of 2 modulo $q$, the [short-cycle argument](pell-three.md) excludes order three when $3\nmid d$ or $9\mid d$, and order four when $4\mid d$. See the [witness search](pell-both.py).

The [two-way cubic proof](pell-cubic.md) excludes a square at all exponents when $p^3\equiv\pm1\bmod q$ and $q^3\equiv\pm1\bmod p$. See the [residue check](pell-cubic.py). A separate [crossing-count replay](pell-symmetry-replay.cpp) tests the one-prime conjecture from 11 through ten million, with [results and build instructions](pell-symmetry.md#4-what-was-checked).

For $q>7$ let $n$ be the odd part of $(q-1)/2$. The [reciprocal-root argument](pell-reciprocal.md) excludes every unwanted symmetry when some power of two is $-1$ modulo $n$. See the [estimate checks](pell-reciprocal.py).

### Restrictions on one-prime symmetries

These independent investigations leave the full symmetry question open. The [sum-free argument](pell-sumfree.md) excludes additive triples among multipliers preserving the doubling differences, even after adjoining negation. The [joint rank bound](pell-joint.md) counts the dimensions lost through the two multiplier orders together. A [projection of the reciprocal condition](pell-projection.md) bounds the order after removing a divisor of the odd part of $(q-1)/2$, with a large explicit size hypothesis. Finally, the [order-three calculation](pell-triples.md) and [odd subgroup extension](pell-edge.md) use character estimates to bound the number of cosets of the subgroup generated by 8 and $-1$. None of these results is required for the classification proposed above.

### Two-prime square test

**Combined result.** For distinct primes $p,q>7$, the [level comparison](pell-levels.md) proposes nonsquareness at $p^e q^f$ for every positive $e,f$ whenever the valuations $v_2(p^2-1)$ and $v_2(q^2-1)$ differ by at most ten. This condition covers a limiting proportion of $1535/1536$ of prime pairs. See the [verifier](pell-levels.py), [local calculation](pell-levels-local.py) and [counts](pell-levels-counts.txt).

The [all-exponent congruence proof](pell-pair-powers.md) proposes that for $p<q$ distinct primes and $a,b\ge1$, a square $L_{p^a q^b}$ requires $q>10^{90}$ and $\min(a,b)=1$. For every gap from 4 through 230 at any size it also establishes the stronger odd-valuation condition. See the [verifier](pell-pair-powers.cpp) and the [earlier first-power argument](pell-pairs.md).

**Unrestricted distance.** For $p,q>3$ prime with $v_2(p^2-1)=v_2(q^2-1)$ the [new reciprocity argument](pell-matched.md) proposes nonsquareness for all $p^a q^b$ with $a,b\ge1$ and $p\ne q$. This is a family of limiting proportion one third of pairs. See the [small verification](pell-matched.py). The prime-times-square question remains separate.

**Unequal levels and more primes.** The [eight-position rule](pell-eight.md) applies to odd indices and twice odd indices. It covers four families with arbitrary positive exponents on two through five distinct odd primes. For squarefree pairs of odd primes, combining the specified unequal-level rules with the equal-level result gives a limiting proportion of two thirds. The [calculator](pell-eight.py) tests a supplied factorization. The [second implementation](pell-eight-replay.cpp) checks the sign formula.

**Gap two.** The [reciprocity argument](pell-twin-symbol.md) proposes the stronger odd-valuation result for all powers of twin primes, removing the $10^{100600}$ cutoff in the earlier [midpoint](pell-twins.md) and [repeated-prime](pell-twins-powers.md) calculations. It also rules out squares in $P_{n^2-1}/(P_{n-1}P_{n+1})$ for every even $n\ge4$, even with composite neighbors. See the [80 sign checks](pell-twin-symbol.py) and [second implementation](pell-twin-replay.cpp). The [reflection argument](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/lucas-gaps.md) gives a separate counting estimate for prescribed gaps.

**Repeated primes.** The [paired trace argument](pell-next.md) excludes $p q^3$ for every prime $q\ge10001$ and every other odd prime $p$. Combined with the one-extra-prime theorem, it gives effective finiteness at $p^a q^b$ with $a,b\ge1$ and $a+b\ge4$. The remaining two-prime patterns for finiteness are $pq$ and $p^2 q$.

**New trace bounds.** The [sum-of-divisors argument](pell-shifts.md) handles $8p^2q$ for $p>q\ge10001$ prime, among other families. A separate refinement in the same note excludes $p^2q$ for $p\ge0.79(q-1)^2$ and $q-1\ge10^6$.

**Beyond Pell.** The [Lucas and Lehmer theorem](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/lucas-density.md) generalizes the density argument to new prime multiplicities. It allows both the parameters and the exponent being tested to grow with the index.

### Counting possible exceptions

These proposed arguments reach beyond the fixed-prime setting.

| What is counted? | Proposed result |
|---|---|
| [Two varying primes](pell-box.md) $p,q\le X$ | At most $O(X^{17/10}\log X)$ exceptional pairs, even with comparable primes |
| [Any powers on the same primes](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/lucas-corners.md) | The same pair bound simultaneously for all powers. For $p^2q\le X$ the bound is $O_\varepsilon(X^{207/220+\varepsilon})$ |
| [All integers](pell-tail.md) | The proportion with even one exceptional divisor above $B$ tends uniformly to zero as $B$ grows |
| [All domino widths](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/stanley-density.md) | Irreducibility of Stanley's explicit polynomial has a natural density strictly above zero and at most $29/35$ |

Here an exceptional index lacks an odd prime outside the index occurring to odd valuation in its primitive factor. The second estimate implies density zero for squares of the primitive factor among all indices. The estimate by itself leaves the exact list open. The newer classification draft above uses other methods. The third result uses the second one and a separate argument on Galois orbits.

### Reading order

1. The [first-exponent note](pell-prime.md) converts a hypothetical square at $ap$ to a unit very close to two in a field of bounded discriminant. A logarithmic lower bound sets a ceiling, then a modular calculation forces any prime candidate beyond it. The same note handles exponents at least three by a different argument.
2. The [second-exponent note](pell-second.md) cancels many terms of a power series with integer differential operators. It is a separate check for $ap^2$, including a different congruence sieve.
3. The [uniform estimate](pell-support.md) controls the number of possible exponents even when the one outside prime is unknown. It uses integer-valued polynomials to keep the size of the operator under control.
4. The extra calculation below turns the first two results into an odd-valuation guarantee. That is what the [irreducibility criterion](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md) needs.

The powerful-index bound and prime-power results in the [earlier draft by other authors](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/priority.md) are important precedents. The present notes seek to cover a variable prime times an arbitrary small multiplier, and a fixed finite set with one unrestricted additional prime. The proof at $ap$ uses the explicit logarithmic estimate from [Bérczes, Evertse and Győry](https://arxiv.org/abs/1301.7168), Proposition 3.10. We have not found a full resolution of Robinson's question in the sources checked.

## Assembling all powers

We propose the following stronger form. For $m=ap^b>2$ with $1\le a\le100$, $p$ any prime and $b\ge1$, except at $7,30$, there is **an odd prime outside $m$ having odd valuation in $L_m$**.

First check nonsquareness. For $a\ge3$ combine the first and second exponent notes. The case $a=1$ is the [prime-power result](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#2-a-nonsquare-estimate-for-every-higher-odd-prime-power) and the [power-of-two argument](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#3-the-factors-at-powers-of-two). For $a=2$ and odd $p$ at the first exponent use [Ribenboim §2.7](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf), on the associated Pell numbers. At higher exponents with $p^{b-1}\ge64$ use the $2p$ radical estimate in the first note. The smaller cases are in the sweep. At pure powers of two the same sweep and power-of-two argument give the stronger assertion directly.

For the other indices $L_m$ is odd. The only further obstruction is $q L_m$ square for the largest odd prime divisor $q$ of $m$, with $q\mid L_m$. Indeed write $m=q^j r$ with $q\nmid r$. Modulo $q$ the homogeneous cyclotomic factor equals $\Phi_r(\alpha,\beta)^{\varphi(q^j)}$ by Frobenius. Thus $\alpha/\beta$ has order exactly $r$ after reduction, and $r\mid q-1$ or $r\mid q+1$. Orders one and two are impossible at odd $q$, since $\alpha-\beta=2\sqrt2$ and $\alpha+\beta=2$. This also explains why any odd prime of $m$ dividing $L_m$ must be the largest one.

If $q\ne p$ then $q^j\le a\le100$ and $m\le100\cdot101$. The [sweep](pell-prime.md#5-independent-sweep-and-prime-powers) covers this case. Otherwise $r\le100$, and $p$ divides $L_r$. There are **183 pairs** $(r,p)$ with $3\le r\le100$, $p$ an odd prime outside $r$ dividing $L_r$. The [multiplier checker](pell-multiplier.py) factors these small-index norms, verifies the factorizations and certifies primality recursively by producing elements of order $p-1$ modulo each prime candidate $p$ using the verified prime factors of $p-1$. Its largest prime in these pairs is $4\,760\,981\,394\,323\,203\,445\,293\,052\,612\,223\,893\,281$.

For each pair compare the quadratic character of
$p G_r(C_{p^j})G_r(C_{p^{j-1}})$
at auxiliary primes, using the notation in [Section 3 of the first note](pell-prime.md#3-certifying-all-primes-up-to-an-exponential-ceiling). A negative character excludes $p L_{rp^j}$ square. The state is $p^{j-1}$ modulo a period of $C$. Only trials cycling back to their starting state are used. Combining their periods by least common multiple and removing every residue with a negative witness leaves no exponent. The largest auxiliary prime used was 47 and the largest combined period was 90. This completes the proposed stronger assertion.

## Consequence for Stanley's polynomial

Let $n=k+1=ap^b$ with $a,p,b$ as above. All divisors of $n$ are again of the stated form or are at most 100. Thus, subject to review of the [Galois argument](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md), for odd $n$ we obtain irreducibility exactly when $7\nmid n$. For even $n$ divisibility by 14 or 30 already gives repeated roots. In the remaining cases use the square-class comparison with $n/2$ from that note.

For **even $a$, $p>100$** and $7\nmid a,\ 30\nmid a$ this comparison simplifies. In any expression for the class of $n/2$ as a product of $R_m$, no chosen $m$ can involve $p$. Otherwise a maximal-score chosen block has score $\operatorname{lcm}(m,2)\ge2p$. Its distinguishing prime is at least $2p-1$, divides no other chosen class to odd order by the descent in the irreducibility proof, and is larger than every prime in $n$. This is impossible. Only the divisors of $a$ remain.

The following table records **splitting into two equal-degree irreducibles** under those hypotheses. A dash means no prime $p>100$ in that column. All omitted admissible even multipliers and unlisted primes give irreducibility.

| $a$ | Even $b$ | Odd $b$, list of $p$ |
|---:|---|---|
| 2, 8, 50 | All | — |
| 18 | All | 197 |
| 24 | All | 1153 |
| 32 | All | 577, 665857 |
| 38 | — | 9369319 |
| 54 | — | 199, 7761799 |
| 58 | — | 63018038201 |
| 72 | All | 197, 199, 1153 |
| 94 | — | 489133282872437279 |
| 96 | All | 577, 1153, 665857 |

The [table program](pell-even.py) performs elimination on sets of primes with odd valuation, using symmetric difference. For odd $b$ the prime $p>100$ would be the largest prime of the target class. Hence only leading primes of basis rows need testing. For example $R_9=197$, so $n=18\cdot197$ gives $n/2=9\cdot197$ in the span. This phenomenon concerns polynomial factorization even when all roots are distinct.

## Reproducing the work

Use the instructions in [the first](pell-prime.md#4-reproduction) and [second](pell-second.md#5-the-remaining-primes-at-exponent-two) notes. Then, with the generated plan file, run

~~~sh
python3 dominoes/pell-multiplier.py < pell-plan.txt
python3 dominoes/pell-even.py < pell-plan.txt
~~~

The second program reruns the first one. Use Python 3 with SymPy and leave assertions enabled. For the full numerical sweep see [the separate invocation](pell-prime.md#5-independent-sweep-and-prime-powers). It is much longer than the finite test needed for the multiplier theorem. None of these programs verifies the analytic proofs.
