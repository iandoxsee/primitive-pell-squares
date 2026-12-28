# A power saving for two varying primes in the Sylvester–Pell problem

**Proposed theorem for independent review.** Use the [primitive Pell factors](pell-result.md) $L_m$. Call $m>2$ exceptional if no odd prime outside $m$ occurs to odd valuation in $L_m$. This includes every index where $L_m$ is square. We propose the following upper bounds for distinct primes $p,q$.

| Exceptional indices $pq$ | Upper bound |
|---|---|
| $p,q\le X$ | $O(X^{17/10}\log X)$ |
| $pq\le X$ | $O_\varepsilon(X^{69/70+\varepsilon})$ for each $\varepsilon>0$ |

These estimates allow comparable primes. They still allow infinitely many exceptions. The [earlier limiting argument](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/one.md) treated fixed numbers of primes. Here we track the number of variables and use only pairwise comparisons between auxiliary moduli. This also gives a [result for unrestricted integers](pell-tail.md). We used Astra extensively and make no priority claim.

~~~text
One prime ℓ gives one sign test
     fix the small part of its period
     shift each remaining coordinate two ways
     multiply all the signs
             |
Only terms involving every coordinate survive
             |
A character sum forces a fraction of negative tests
             |
Center the tests and use pairwise orthogonality
~~~

## 1. Many distinct large parts of periods

For all sufficiently large real $Y$ there are $\gg Y^{3/5}/\log Y$ primes $\ell\le Y$ with

$$
\ell\equiv1\bmod 8,\quad \ell-1=sR,\quad R>Y^{3/5}\text{ prime},
\quad \alpha^s\ne1\text{ in }\mathbb F_\ell,\qquad \alpha=1+\sqrt2.
$$

We can take all $R$ distinct and no selected $R$ equal to any selected $\ell$. We have $8\mid s$, $s<Y^{2/5}$.

Here are details of the numerical change to the [auxiliary-prime argument](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/one.md#2-auxiliary-primes-with-a-long-period). Sum $\log(\ell-1)$ over primes $\ell\equiv1\bmod8$ up to $Y$. The prime number theorem in progressions gives $(1+o(1))Y/4$. Expanding into contributions of prime powers, powers of exponent at least two contribute $o(Y)$ by dominated convergence, using the summable majorant $(\log q)/q^j$ after division by $Y$ for $j\ge2$. The first power of 2 contributes $o(Y)$.

For odd primes $q\le Y^{0.49}$ the contribution is $(0.49+o(1))Y/4$ by Bombieri–Vinogradov for moduli $8q$ and Mertens' prime sum. The extra logarithmic weight is absorbed by choosing the logarithmic saving larger than two. For $Y^{0.49}<q\le Y^{0.60}$, Brun–Titchmarsh gives the upper bound

$$
\sum_q \frac{2Y\log q}{4(q-1)\log(Y/(8q))}
=\left(2\log(0.51/0.40)+o(1)\right)Y/4
$$

by partial summation. Since $0.49+2\log(0.51/0.40)<1$, there remain $\gg Y/\log Y$ primes with the required large factor. Failures of the order condition divide the product of the nonzero absolute norms of $(1+\sqrt2)^s-1$ for $s\le Y^{2/5}$, whose logarithm is $O(Y^{4/5})$. This handles either choice of square root. Each $R$ occurs at most $Y^{2/5}$ times. Retain one $\ell$ per $R$. Directed edges $\ell\to R$ between retained primes have both indegree and outdegree at most one and decrease strictly. Keep alternating vertices of the resulting paths, losing at most half.

## 2. The box estimate

Take $r\ge1$, $a\ge1$ integers and $0<\eta<1/10$ fixed. Suppose

$$
a(1+\log a)(20\log Y)^r\le Y^{1/10-\eta}.
$$

Count tuples of distinct primes $u_i>Y$ in intervals of lengths $H_i$, with $m=a\prod_i u_i$. All constants below are uniform in these parameters for sufficiently large $Y$ depending on $\eta$. For a fixed $1\le b\le 2a$ and a fixed subset $I$ of the coordinates, ask whether

$$
b\left(\prod_{i\in I}u_i\right)L_m\quad\text{is a square}.
$$

If $I$ is empty require $H_i\ge Y^2$, otherwise $H_i\ge Y^4$. The number of such tuples is at most

$$
C\,16^r\frac{\log Y}{Y^{3/5}}\prod_i H_i .
$$

Here and below we can take integer lengths counting consecutive integers, enlarging intervals when needed. The proof allows arbitrary integers in the ambient box. Only the tuples being counted need be prime.

### The local test

Put $\mathcal D=\{a/e:e\mid a,\ e\text{ squarefree}\}$. At each selected $\ell$ take the quadratic character of

$$
b\left(\prod_{i\in I}u_i\right)
\prod_{d\in\mathcal D}\ \prod_{S\subseteq\{1,\ldots,r\}}
P_{d\prod_{i\in S}u_i}.
$$

For the desired prime tuples this must be $+1$. Indeed the Möbius formula for $L_m$ gives precisely these Pell terms with exponents $\pm1$, and inversion preserves the character. None vanishes. To see this write $\alpha=\gamma\zeta$ in the prime field with $\gamma^s=1$ and $\zeta$ of order $R$. This is possible since $R\nmid s$ and $\alpha^s\ne1$. The Pell formula uses the two roots $\alpha,-1/\alpha$. Vanishing of $P_j$ implies $\alpha^{2j}=(-1)^j$, hence $R\mid j$, impossible here.

The test is periodic in each $u_i$ modulo $M_\ell=sR$ for empty $I$, and modulo $M_\ell=\ell sR$ otherwise. For the ambient integer tuples define the test by periodic continuation. Write $h_i=u_i\bmod s$ and $x_i=u_i\bmod R$. Hold the $h_i$ fixed and, for nonempty $I$, also fix the residues modulo $\ell$. Temporarily require every $x_i\ne0$ and every multiplier residue for $i\in I$ nonzero.

### A product over shifts

Choose an odd prime $T\le10\log Y$ not dividing $as$. Such a prime exists by the prime number theorem applied to the product of primes up to $10\log Y$. Also $T<R$. For uniform independent $x_i$ in $\mathbb F_R^\times$, multiply the tests at all $2^r$ choices $x_i\mapsto x_i$ or $Tx_i$, leaving the fixed residues unchanged.

Every term missing at least one coordinate occurs an even number of times and cancels. So does the multiplier. Write $h=\prod h_i$, $z=\prod x_i$, $A=\gamma^h$ and $\sigma=(-1)^h$. The surviving sign is the quadratic character of the product, over $d\in\mathcal D$ and masks with $j$ shifted coordinates, of

$$
\frac{(A\zeta^{T^j z})^d-\sigma^d(A\zeta^{T^j z})^{-d}}{2\sqrt2}.
$$

The multiplicity of the masks at $j$ is $\binom rj$. The variable $z$ is uniform nonzero modulo $R$. To include $z=0$ costs at most $2/R$ in the mean. Now replace $\zeta^z$ by $y^s$ for uniform $y\in\mathbb F_\ell^\times$. The Laurent monomials cleared from the denominator have even exponents since $s$ is even. Up to a nonzero scalar we take the character of the polynomial

$$
\prod_{j=0}^r\ \prod_{d\in\mathcal D}
\left((A y^{sT^j})^{2d}-\sigma^d\right)^{\binom rj}.
$$

This polynomial has a **simple root** over the algebraic closure. Choose $w$ so $w^2/\sigma$ has exact order $a$. Then $w$ has order dividing $4a$. Solve $A y^{sT^r}=w$ with the $T$-part of the order of $y$ exactly $T^r$. Indeed $w/A$ has order prime to $T$, so one can first take a root of order prime to $T$ and then multiply it by a primitive $T^r$th root. At $j=r$ only $d=a$ vanishes, with mask multiplicity one and nonzero derivative since $\ell\nmid 2asT$. At $j<r$, $A y^{sT^j}$ still has order divisible by $T$, so it cannot satisfy any of the displayed equations.

The degree is at most $2s(1+T)^r a(1+\log a)$ by the divisor sum bound. Since $s/\sqrt\ell\le\sqrt Y/R<Y^{-1/10}$, the Weil bound for the quadratic character of a polynomial with a simple root gives an absolute mean $O(Y^{-\eta}+1/R)$. In particular the shifted product is negative with probability at least $1/4$ for large $Y$. A negative product requires at least one negative test and every shift preserves the uniform distribution. Thus the original conditional negative probability is at least

$$
\delta=2^{-r-2}.
$$

This is where using every shift together avoids an iteration of square roots in the error estimate.

### Combining periods without taking their full product

Let $B_\ell$ be the negative-test indicator minus its conditional mean over the nonzero $x_i$. Set $B_\ell=0$ when any $x_i$ is zero or a required multiplier residue is zero. Then $|B_\ell|\le1$ and its mean over all $x_i$ is zero for every setting of the fixed residues. On a desired prime tuple $B_\ell\le-\delta$.

For $\ell\ne\ell'$ the product $B_\ell B_{\ell'}$ averages to zero on full residue boxes modulo $\operatorname{lcm}(M_\ell,M_{\ell'})$. Indeed $R$ is coprime to the entire other modulus, and to $M_\ell/R$. Average over the $R$ coordinates first. No independence of the small period parts is required.

For clarity, the following positive weights implement the same cancellation in an interval. On the integers centered at an integer $c$ in the middle of an interval of length $H$ use the probability mass

$$
w(n)=\frac1{2H}\left(\frac{\sin(\pi(n-c)/(2H))}{\pi(n-c)/(2H)}\right)^2
$$

with the continuous value at the center. It is at least $1/(4H)$ throughout that interval since $|n-c|\le H/2$. It is exactly uniform modulo every integer $M\le 2H$. To see both normalization and uniformity, take the squared Fourier coefficients of the indicator of an arc of length $1/(2H)$ on the unit circle in turns, divided by its length. Parseval gives total mass one. Each nonzero shift $j/M$ of the arc has zero overlap in measure, so the corresponding Fourier average vanishes. Translation by $c$ preserves these properties.

Use independent weights on the $r$ intervals. Every pair lcm is at most $Y^2$ or $Y^4$ respectively. Writing $J$ for the number of tests, their centered sum has second moment at most $J$. The desired tuples have absolute sum at least $\delta J$, so their probability is at most $1/(\delta^2J)$. Each such tuple in the box has mass at least $4^{-r}/\prod H_i$. This proves the estimate.

## 3. Counting prime pairs

First let $p,q\le X$. For squares use $r=2$, $a=b=1$, $I$ empty and $Y=\sqrt X$ with integer box lengths rounded up. Pairs with a prime at most $Y$ cost $O(X^{3/2})$ trivially. This proves the first bound for squares.

For $pq\le X$ use dyadic intervals $p\in[P,2P)$, $q\in[Q,2Q)$ with $p<q$, $P\le Q$, $PQ\le X$. Fix $0<\rho<1/20$ arbitrarily close to $1/20$.

* For $P\le Q^\rho$ fix $p$ and take $a=p$, $r=1$, $Y=\sqrt Q$. The size condition holds for some fixed $\eta>0$ since $2\rho<1/10$. This gives $O(PQ^{7/10}\log Q)$ in the box.
* Otherwise use $a=1$, $r=2$, $Y=\sqrt P$. The bound is $O(PQ P^{-3/10}\log P)$. Here $P>(PQ)^{\rho/(1+\rho)}$.

The first bound is at most $O(X^{0.85}\log X)$ since $Q\ge\sqrt{PQ}$. In the second the exponent on $PQ$ approaches $1-(3/10)/21=69/70$. Summing over $O(\log^2 X)$ boxes proves the second assertion for squares.

Finally $L_{pq}$ is odd since $\Phi_{pq}(1)=1$ and both homogeneous arguments reduce to 1 over 2. If exceptional but nonsquare, the [order calculation](pell-result.md#assembling-all-powers) forces $q\mid L_p$ and $p\mid q\pm1$ for $p<q$. The smaller prime cannot divide $L_{pq}$ since for odd $p$ this would require $q\mid p\pm1$. For $p=2$ the same conclusion follows from oddness. In the first count the congruence costs at most $O(X\log X)$ pairs. In the second, for $p\le X^{1/3}$, $L_p=P_p$ has $O(p)$ distinct prime divisors, giving $O(X^{2/3})$ pairs. For larger $p\le\sqrt X$ sum $O(1+X/p^2)$, again $O(X^{2/3})$. This completes both bounds.

In particular the sum of $1/(pq)$ over exceptional pairs converges, by dyadic summation.

## Checking the local identities

Run `python3 dominoes/pell-box-test.py` from the repository root. The [checker](pell-box-test.py) compares the original Pell recurrence with the shifted product, including even small parts and a three-variable example. It checks 287,568 residue tuples over 16 cases. These small examples test the algebra. They do not verify the analytic estimates, which require independent review.
