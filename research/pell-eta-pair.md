# The eta obstruction with a correction at two primes

**Proposed lemma for independent review.** Ian Doxsee used Astra extensively in the research, checking and writing. This extends the [path argument](pell-doubling.md) to all pairs of odd primes and accounts for the difference between the sawtooth and cotangent sums.

Let $p,q$ be distinct odd primes, $n=pq$, $f=(p-1)(q-1)$. Use $D,T$ of [the many-prime calculation](pell-many.md#1-two-sums-on-projective-positions). Its divisor formulas (1) and (2) apply to two distinct primes as well. For $V=D,T$ write
$$
j_V[c:d]=\frac{V(c,d)-V(c,2d)}2\bmod2
$$
whenever $\gcd(c,d,n)=1$. Use rational congruences with odd denominators invertible. Put $e(p)=[p\equiv\pm3\bmod8]$ and $\ell(p)=[p\equiv3\bmod4]$.

**Lemma.** Both bits are defined, with
$$
j_D[c:d]+j_T[c:d]
=e(p)\ell(q)[p\nmid cd]+e(q)\ell(p)[q\nmid cd].
\tag{1}
$$
It is impossible for $j_T$ to vanish everywhere.

~~~text
Along the path used to divide fractions by two
   first denominator       inner denominators       last denominator
       counted once          each counted twice         counted once
       divisible by n                                    divisible by n
The two correction terms each sum to zero modulo two.
~~~

## 1. Comparing sums

The differences before division are even by the parity calculation for the [five equations](pell-bridge.md). Explicitly, if both coordinates are units, write $x=c/d\bmod n$ and $J_m(x)=B_m(x)-B_m(x/2)$ as there. For $D$ the difference is $J_n(x)-qJ_p(x)-pJ_q(x)$, while for $T$ it is $J_n(x)-J_p(x)-J_q(x)$. Use $J_m(x)\equiv e(m)\bmod2$ and $e(n)\equiv e(p)+e(q)\bmod2$. Subtracting the two expressions and dividing by two proves (1) for units.

When $d$ is a unit and $c/d=pu\bmod n$ with $u$ prime to $q$, the differences are $pJ_q(u)-pJ_q(pu)$ and $pJ_q(u)-J_q(pu)$ respectively. This gives the second term of (1) alone. The other cases follow by interchanging primes and coordinates, using $j_V[d:c]=j_V[2c:d]$. If either coordinate is zero modulo $n$, or neither is a unit, both differences vanish by separation.

## 2. Corrections cancel along the path

First observe that the [path congruence in Section 2](pell-doubling.md#2-summing-over-a-rational-path) there holds for every $n=pq$ under consideration. The only additional check is that for $g\mid n$
$$
\frac{f}{12}\big(\mu(n/g)g-n\big)\equiv0\pmod4 .
$$
Indeed if $8\mid f$, the parenthesis is even. Otherwise both primes are 3 modulo four, so $4\mid f$ and $\mu(n/g)g\equiv n\equiv1\bmod4$ for all four divisors.

Assume $j_T$ vanishes everywhere. Compare the two paths in [Section 3](pell-doubling.md#3-halving-the-path) there. For each edge with successive denominators $c,d$, exactly one denominator doubles. Thus its contribution to the difference of the two sums $Y$ is twice the right side of (1) modulo four, by symmetry. For $r=p$ or $q$, adjacent denominators cannot both vanish modulo $r$. Hence
$$
[r\nmid cd]\equiv1+[r\mid c]+[r\mid d]\pmod2.
$$
The refined path has even length since the endpoint numerators are both odd and the parities alternate. Each interior denominator is counted twice. The first and last denominators are both divisible by $n$. The displayed bit therefore sums to zero. This applies separately to each term in (1).

The two $Y$ values agree modulo four. The deduction of (2) in the path proof and the entire [bounded-denominator contradiction](pell-doubling.md#4-a-contradiction-at-infinity) now apply unchanged. This rules out identically zero $j_T$.
