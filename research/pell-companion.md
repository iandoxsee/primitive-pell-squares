# Square classes of the associated Pell numbers

**Priority update.** The [2002 summary of Maohua Le’s result](https://zbmath.org/6173945) reports the associated Pell square-class statement covering this case. See the [source comparison](pell-literature.md) and [shorter independent calculation in Appendix A](pell-manuscript.md). We treat the present proof as an alternative derivation.

**Proposed computer-assisted theorem for independent review.** Ian Doxsee used Astra extensively for the derivation, experiments, code and writing. The problem is related to [Ribenboim, *Pell numbers, squares and cubes*, §3.6](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf). That paper uses $V_i=2X_i$ and discusses restrictions on products $V_iV_j$ that are squares. We make no priority claim.

Put $\alpha=1+\sqrt2$, $\beta=1-\sqrt2$, and $\alpha^j=X_j+P_j\sqrt2$ with $X_j,P_j$ integers. Thus $X_j=(\alpha^j+\beta^j)/2$. The sequence begins with $X_0=1,X_1=1,X_2=3$ and satisfies $X_{j+2}=2X_{j+1}+X_j$.

**Theorem.** For all **positive** indices $i,j$, $X_i X_j$ is a square if and only if $i=j$. Equivalently, two different positive indices always have different sets of primes occurring to odd multiplicity. Including index zero would give the extra coincidence $X_0=X_1$.

~~~text
Index             1     2     3     4     5     6      7      8
Associated Pell   1     3     7    17    41    99    239    577
Squarefree part   1     3     7    17    41    11    239    577
                                         99 = 3² × 11
~~~

**Corollary.** For any odd prime $p$ and $a,b\ge1$, $L_{2^a p^b}$ is a nonsquare. In fact for $v=2^{a-1}p^{b-1}$ the Pell doubling formula gives $L_{2^a p^b}=X_{pv}/X_v$. This recovers the [earlier two-prime theorem](pell-two.md) within a broader classification. Its original proof is independent of the present note. Here we use only Section 5 of that note and its inputs for the large-$v$ case. We do not use its small-multiplier results.

## 1. Reduction to quotients

We prove that

$$
X_{vq}/X_v \text{ is a nonsquare for every integer }v\ge1
\text{ and every odd integer }q\ge3. \tag{1}
$$

The quotient is integral because $(A^q+B^q)/(A+B)$ is a symmetric polynomial with integral coefficients for odd $q$, applied to $A=\alpha^v$, $B=\beta^v$. No primality is required of $q$.

To deduce the theorem let $d=\gcd(i,j)$ and $G=\gcd(X_i,X_j)$. Every $X_m$ is odd. In $\mathbb Z[\sqrt2]$ modulo $G$ put $U=\alpha/\beta$, a unit. Since $2X_m=\beta^m(1+U^m)$, we have $U^i=U^j=-1$ there. Bézout gives $U^d=\pm1$.

If one of $i/d,j/d$ is even then raising $U^d$ to that power gives $1=-1$ modulo $G$, so $G=1$. A square product would require both factors to be squares. But at least one index is even, and $X_{2m}=2X_m^2-(-1)^m$ is 3 modulo 8 for $m$ odd. For $m$ positive even it equals $4P_m^2+1$, strictly between consecutive squares.

If both ratios are odd, $U^d=-1$ modulo $G$, so $G\mid X_d$ by oddness of $G$ and comparison of integer coefficients. Conversely $X_d$ divides both terms by odd divisibility. Thus $G=X_d$. A square product would make the coprime quotients $X_i/X_d$ and $X_j/X_d$ squares. By (1) both ratios of indices are 1, so $i=j$.

## 2. A bounded-degree field for small $v$

For $v\ge64$ use [Section 5 of the operator proof](pell-two.md#5-a-more-general-consequence-for-associated-pell-numbers), valid for all odd $q\ge3$. Suppose henceforth that $1\le v\le63$, that $q\ge3$ is odd, and that $X_{vq}=X_v y^2$ for a positive integer $y$. We show that $\log q<620$, then rule out this entire range by congruences. All logarithms are natural.

Write $N=vq$ and $\epsilon=(-1)^v=(-1)^N$. Put

$$
K=\mathbb Q(i,\sqrt2),\qquad w=1+\epsilon\alpha^{-2N}
 = 2X_v y^2\alpha^{-N},\qquad F=K(\sqrt w).
$$

Here $i$ denotes the imaginary unit. The equality of the two formulas for $w$ is what keeps the field degree and discriminant small. The field is totally imaginary with degree $d=4$ or 8 and

$$
|\Delta_F|\le 8^8 (8X_v)^4 < e^{320}.
$$

Indeed $K$ is the eighth cyclotomic field, of discriminant $256$. Adjoining the square root of $2X_v\alpha^{-N}$ gives the same field as adjoining $\sqrt w$. In the nontrivial case the discriminant of the quadratic order divides the ideal $(8X_v)$ because $\alpha$ is a unit. Use the tower formula and $X_v<\alpha^{63}$.

The algebraic integer $u=1+\sqrt w$ is a unit since $(1+\sqrt w)(1-\sqrt w)=-\epsilon\alpha^{-2N}$. At the displayed embedding choose the positive square root. Then

$$
0<|u/2-1|=\frac{\alpha^{-2N}}{2|u|}<\alpha^{-2N}/2 .
$$

At any embedding both factors $1\pm\sqrt w$ have modulus at most $3\alpha^N$, and their product has modulus at least $\alpha^{-2N}$. Thus $|\log|\sigma(u)||\le4N$ for every embedding.

## 3. The logarithmic bound

We spell out the constants in the [unit-lattice argument](pell-prime.md#2-explicit-logarithmic-bound). Use [Bérczes, Evertse and Győry, arXiv:1301.7168v1](https://arxiv.org/pdf/1301.7168v1), Lemmas 3.5, 3.9 and Proposition 3.10.

Set $s=d/2-1\le3$. For a unit take the vector of logarithms of its ordinary absolute values at one embedding from each complex pair, omitting the last pair. The omitted coordinate is minus the sum of the others. By Dirichlet's unit theorem and Lemma 3.5 the lattice determinant $R$ satisfies

$$
R=2^{-s}R_F\le e^{160} 320^8
$$

where $R_F$ is the usual regulator. Choose units $\eta_1,\ldots,\eta_s$ realizing successive minima $b_1,\ldots,b_s$ in the sup norm cube. Minkowski's second theorem gives $\prod b_j\le R$. By determinant expansion their vectors span a sublattice of index $I\le s!\le6$. Thus for some root of unity $\xi$ and integers $m_j$,

$$
u^I=\xi\prod_{j=1}^s\eta_j^{m_j},\qquad
|m_j|\le 4Ns!/b_j .
$$

Indeed Cramer's rule for the vector of $u$ replaces column $j$ in a determinant of absolute value $IR$. Multiplying by $I$ and applying the product bound gives the indicated estimate.

The absolute logarithmic heights satisfy $8^{-4}\le h(\eta_j)\le s b_j$. The lower bound follows from Lemma 3.9 for the degree of each nontorsion unit, at most 8. The upper follows by including the omitted logarithmic coordinate. Consequently $B=\max(3,I,|m_1|,\ldots,|m_s|)$ satisfies $\log B\le\log N+20$.

Apply Proposition 3.10 at our complex place to the nonzero expression

$$
\Lambda=\xi\,2^{-I}\prod_{j=1}^s\eta_j^{m_j}-1=(u/2)^I-1.
$$

Nonvanishing follows since $u$ is a unit while 2 is not. There are at most five factors. The height floor of that proposition is at most one and at most the height of each nontorsion unit. Thus its height product is at most $8^3 R$. Its infinite-place factor is $2/\log2$, its leading constant is $12(16ed)^{3(s+2)+2}(\log d)^2$, and its normalized absolute value is the square of the ordinary modulus. Weakening the bound gives

$$
\log|\Lambda|>-36(128e)^{17}(\log8)^2 8^3 e^{160} 320^8\log B
> -e^{600}(\log N+20).
$$

For the last inequality, the logarithm of the coefficient before $\log B$ is below $4+17\cdot6+6+9+160+8\cdot6=329$.

On the other hand, $|(1+z)^I-1|\le I|z|e^{I|z|}$ at $z=u/2-1$ gives $\log|\Lambda|<-N$, since $I\le6$ and $N\ge3$. Hence $N<e^{600}(\log N+20)$. This fails at $N=e^{620}$ and $N/(\log N+20)$ is increasing there and beyond. This proves $q\le N<e^{620}$.

## 4. Excluding every odd multiplier in the bound

At every odd prime $p$ the quadratic character of $X_{vq}X_v$ cannot be negative under the square hypothesis. Zeros are inconclusive. A period for $X_n$ modulo $p$ is

$$
D_p=\begin{cases}
p-1 & p\equiv\pm1\pmod8,\\
2(p+1)& p\equiv\pm3\pmod8 .
\end{cases}
$$

Indeed the roots $\alpha,\beta$ reduce to units in the prime field in the first case. In the other case Frobenius exchanges them, so their $(p+1)$st powers are $-1$. For $p\equiv1\bmod8$ we can halve the period for character tests. Both $(p-1)/2$ powers give the same sign since the roots have product $-1$ and $-1$ is a square. Multiplying $X_n$ by that sign preserves the character.

Here is the finite calculation in [pell-companion.py](pell-companion.py).

1. For each $1\le v\le63$ start with **all odd residues** modulo $55440$. Test using odd primes below $200000$ with $D_p\mid55440v$. The survivors satisfy $q\equiv1$ modulo $27720$ when $v$ is odd. For even $v$ they satisfy $q\equiv\pm1$ modulo $27720$ except for $v=16$ where the guaranteed modulus is $13860$. For even $v$ replace $q$ by $-q$ if needed, since $X_{-vq}=X_{vq}$. We now have a signed integer $Q=\pm q$ equal to 1 modulo a known modulus $M$.
2. Adjoin successively every prime $r$ from 13 through 900. Suppose $Q\equiv1\bmod M$ and let $\delta=(Q-1)\bmod r$. Test every $1\le\delta<r$, including the possibility $Q\equiv0\bmod r$. Use even $k<5000$ dividing $M$. Since $r\nmid M$, the representative $j=1+k(\delta k^{-1}\bmod r)$ is congruent to $Q$ modulo $kr$.
3. Try primes among $y+1,y-1,2y+1$ for $y=kr$ and, when $r\le63$, also $y=kr^2$. Use a prime only if its character period from above divides $vkr$. A negative character of $X_vX_{vj}$ then discards this $\delta$. For each $v$ and each $r$ all nonzero differences are discarded, so we replace $M$ by $Mr$.
4. The final modulus exceeds $2^{1200}>e^{620}+1$. Hence $Q\equiv1\bmod M$ and $|Q|<e^{620}$ force $Q=1$, contradicting $q\ge3$.

This proves (1) for the remaining $v$, completing the proposed classification.

## Verification and scope

Run **python3 pell-companion.py** and **python3 pell-two.py** from this directory without optimization. Both use only the Python standard library. The first script checks the small-$v$ congruences. It evaluates $X_j$ by doubling and proves primality of the additional trial primes by trial division. The second script includes the 230,400 direct checks for large $v$ in the earlier proof. The computations do not verify the analytic estimates or the cited theorems.

An [optional second implementation](pell-companion-replay.cpp) uses direct powering of the quadratic unit and Jacobi symbols. Compile it with **g++ -O3 -std=c++17 pell-companion-replay.cpp -o companion** and run **./companion**. The replay uses the shorter character period at primes congruent to one modulo eight in the initial test as well. The Python proof uses an exact integer comparison for the final modulus.

The classification concerns the associated Pell numbers $X_j$. The [question for arbitrary pairs of odd primes](pell-symmetry.md) uses the ordinary Pell numbers $P_j$ and remains separate.
