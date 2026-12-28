# Large exceptional Pell divisors are rare among all integers

**Proposed theorem for independent review.** For $m>2$ let $L_m$ be the [primitive Pell factor](pell-result.md). Write $\mathcal E$ for the indices where no odd prime outside $m$ has odd valuation in $L_m$. In particular all square indices belong to $\mathcal E$. There is an absolute $\delta>0$ such that, uniformly in $N$ and for $B$ sufficiently large,

$$
\frac1N\#\{n\le N:\ \exists m\mid n,\ m>B,\ m\in\mathcal E\}
\ll (\log B)^{-\delta}.
$$

We can take $\delta=1/2000000$. The small exponent makes this an asymptotic result. No useful numerical error at today's computational cutoffs is claimed. In particular:

* $L_m$ is nonsquare for a density-one set of **all positive integer indices**. There is no fixed number of primes or bound on exponents in this assertion.
* The set of integers with **no exceptional divisor** has positive natural density. Its density is the decreasing limit of finite periodic avoidance densities.
* This controls [irreducibility at arbitrary domino widths](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/stanley-density.md) via a separate Galois argument.

This does not show that the list of exceptional indices is finite. The quantifier $m>B$ matters since every multiple of seven has an exceptional divisor. We used Astra extensively for the proof and writing. No priority claim is intended.

~~~text
Choose a large divisor m of a typical n
     |
a gap among prime factors of n is inherited by m
     |
m = a × u₁ × ... × uᵣ
    small   distinct primes far above a
     |
the box estimate makes the reciprocal cost small
     |
sum over scales X < m ≤ X²
~~~

## 1. Work on one scale

Let $X$ be large, $N\ge X$, $W=\log\log X$ and choose $n$ uniformly in $[1,N]$. We bound the probability that some exceptional $m\mid n$ satisfies $X<m\le X^2$. All estimates are uniform in $N$. The range $N<X$ is empty.

Put $\Omega_z(n)=\sum_{p\le z}v_p(n)$. Except on a set of probability $O(e^{-W})$ we have $\Omega_{X^2}(n)\le5W$. Indeed expand $(3/2)^{\Omega_{X^2}(n)}$ into a nonnegative divisor sum by telescoping at prime powers and use $\Pr(d\mid n)\le1/d$. Its expectation is at most

$$
\prod_{p\le X^2}\frac{1-1/p}{1-3/(2p)}\ll(\log X)^{1/2}
$$

by Mertens' theorem. Markov's inequality gives the claim. We can also exclude any $p^2\mid n$ for $p>\exp(W^4)$ at cost $O(\exp(-W^4))$ by summing $p^{-2}$.

We seek an empty interval of primes where the entire product below it, including multiplicity, is controlled. Set

$$
A=20000,\quad J=\lfloor W/20\rfloor,\qquad t_j=W^4 A^j\quad (0\le j\le J).
$$

In particular $t_J\le(\log X)^{0.55}$ for all sufficiently large $X$, since $(\log A)/20<0.50$. Call $j<J$ eligible if

$$
H_j=\frac1{t_j}\sum_{p\le \exp(t_j)}v_p(n)\log p\le300.
$$

Each prime occurrence contributes at most $A/(A-1)$ to $\sum_{j<J}H_j$, by summing a geometric progression from its first appearance. On the preceding count bound there are therefore at least $W/40$ eligible indices for large $X$. A success means that an eligible $j$ has no prime divisor of $n$ in $(\exp(t_j),\exp(t_{j+1})]$.

## 2. Getting a success

First use independent geometric valuations $V_p$ for primes up to $Z=\exp(t_J)$, with $\Pr(V_p\ge k)=p^{-k}$. Reveal primes up to the start of each interval before deciding eligibility. Conditionally on everything revealed, the probability of an empty next interval is

$$
\prod_{\exp(t_j)<p\le\exp(t_{j+1})}(1-1/p)\ge1/(2A)
$$

by Mertens' product theorem uniformly for large $X$. Hence the probability of no success and at least $W/40$ eligible indices is at most $(1-1/(2A))^{W/40}$. For instance multiply the indicator of no success so far by $(1-1/(2A))^{-k}$ after $k$ eligible trials. At every step the conditional expectation does not increase. This handles eligibility depending on previous outcomes.

Here is an elementary upper comparison with the actual integer distribution, to avoid needing uniform independence of an increasing number of prime events. A specified valuation vector with total at most $5W$ corresponds to $d=\prod_{p\le Z}p^{v_p}\le Z^{5W}$. Its probability is the probability that $d\mid n$ and $n/d$ avoids all primes up to $Z$. For an even integer $K$ in $[100W,100W+2]$, inclusion-exclusion through $K$ terms in the number of distinct primes gives the upper bound

$$
\frac1d\left(\prod_{p\le Z}(1-1/p)
+\frac{(\sum_{p\le Z}1/p)^{K+1}}{(K+1)!}\right)
+\frac{(K+1)Z^K}{N}.
$$

Indeed use $\lfloor N/(df)\rfloor/N$ for each squarefree product $f$ in the truncated sum. For the corresponding independent product the two adjacent Bonferroni bounds differ by at most the displayed factorial term. The prime reciprocal sum is at most $W$ for large $X$, so this term is $o(1/\log Z)$. Also $Z^{K+5W}(K+1)\log Z=X^{o(1)}$. Thus each such vector has probability at most twice its independent probability $d^{-1}\prod_{p\le Z}(1-1/p)$. Summing over the vectors with at least $W/40$ eligible intervals and no success is legitimate. Together with Section 1 this gives failure probability $O(\exp(-W/1600000))$.

## 3. A gap for every divisor on the scale

Given a success $j$, write $Y=\exp(4000t_j)$. Every divisor $X<m\le X^2$ of the retained $n$ has the form

$$
m=a u_1\cdots u_r,\qquad
a\le Y^{0.075},\qquad
u_i>Y^5\text{ distinct primes},\qquad 1\le r\le5W.
$$

Indeed the product of small prime powers is at most $\exp(300t_j)$, the next interval is empty and the remaining primes appear only once. Also $\exp(300t_j)<X$. The same gap works simultaneously for all these divisors.

If $m\in\mathcal E$, the product of primes with odd valuation in $L_m$ divides $2m$. Thus for some $b\le2a$ and some subset $I$ the integer

$$
b\left(\prod_{i\in I}u_i\right)L_m
$$

is a square. We allow every such $b,I$. The [box estimate](pell-box.md#2-the-box-estimate) applies with $\eta=0.01$ since

$$
a(1+\log a)(20\log Y)^r\le Y^{0.09}
$$

for large $X$. Indeed $\log Y\ge4000W^4$, $\log\log Y=O(W)$ and $r\le5W$.

For fixed $j,r,a,b,I$ use dyadic intervals $[U_i,2U_i)$ for the $u_i$. Each relevant $U_i>Y^5/2$ is large enough for the length requirement $Y^4$. The sum of the reciprocals $1/m$ in this box is at most

$$
\frac{C\,16^r\log Y}{aY^{3/5}},
$$

because we can divide the box count by $a\prod U_i$. Ordering the primes several ways only enlarges the bound. Summing over the choices of $b$ cancels the factor $1/a$ up to a constant. There are at most $Y^{0.075}$ choices of $a$, $2^r$ subsets, and at most $(C'\log X)^r$ dyadic boxes. Therefore the total for this $j$ is at most

$$
\exp(O(W^2))Y^{-0.525}\le Y^{-1/2}
$$

for sufficiently large $X$. The union bound $\Pr(m\mid n)\le1/m$ now applies without conditioning on the gap. We included all possible candidate divisors for that gap. Sum over $j<J$ and add the discarded probabilities to obtain $O((\log X)^{-\delta})$ for this scale.

## 4. Consequences

Use the scales $X=B,B^2,B^4,\ldots$. The error sums as a geometric series with ratio $2^{-\delta}$. This proves the claimed uniform tail estimate. Taking $B=\sqrt N$ and counting smaller indices trivially gives $\#(\mathcal E\cap[1,N])\ll N/(\log N)^\delta$.

Avoidance of exceptional divisors up to a fixed cutoff is periodic. The tail estimate shows that their decreasing avoidance densities converge to the density for all exceptional divisors. To see that it is positive, choose a fixed cutoff with tail probability below $1/2$. In a complete residue system modulo the lcm of a finite list, divisibility is described by independent truncated prime valuations. The two events of avoiding all exceptional divisors up to the cutoff and avoiding a finite further list are decreasing. Their intersection has probability at least the product of their probabilities, by positive association for product measures. This follows by the one-variable covariance inequality for monotone functions and induction on the coordinates. The first event has positive probability since residue 1 works, and the second has probability at least $1/2$ by the uniform tail bound and passage to the limit in $N$. Let the finite list increase.

The argument bounds the density of a union of multiples. It does not establish convergence of the sum of reciprocals of all exceptional indices. The distinction is why the gap was imposed on the sampled integer $n$, before considering its divisors.
