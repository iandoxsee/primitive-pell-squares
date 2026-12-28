# Two primes with arbitrary exponents in the Sylvester–Pell problem

**Proposed results for review.** Write $P_0=0$, $P_1=1$, $P_{j+2}=2P_{j+1}+P_j$. For $m=p^a q^b$, where $p<q$ are primes and $a,b\ge1$, put $v=m/(pq)$. The primitive part in the sense of Möbius inversion is

$$
L_m=\frac{P_v P_{pqv}}{P_{pv} P_{qv}}
=\Phi_{pq}(\alpha^v,\beta^v),\qquad
\alpha=1+\sqrt2,\quad\beta=1-\sqrt2.
$$

Here $\Phi$ is the homogeneous cyclotomic polynomial.

1. If $L_m$ is a square then **$q>10^{90}$**. If also $p>229$ then $q>10^{92}$. If $a,b\ge2$ there are **no squares at any size**.
2. If $p$ is odd and $qL_m$ is a square then, with $r=p^a$, **$q>(2r-1)^2$**. The appendix improves this to $q\ge8r^2-10r+3$. These bounds are purely algebraic. The optional appendix strengthens the inequality to **$q\ge8r^2-10r+3$**.
3. Whenever **$4\le q-p\le230$**, some prime outside $m$ occurs in $L_m$ to an odd power, with no size or exponent restriction. This stronger conclusion is useful in the domino recurrence problem.

The first result extends [the squarefree calculation](pell-pairs.md). For $p^2q$ or $pq^2$ the size cutoffs follow from the modular calculation alone. The full exponent range uses two earlier estimates in this repository. We used Astra extensively for the proofs, code and testing. These are research drafts without independent review or a claim of priority.

~~~text
                    Index m = p^a q^b
                           |
             +-------------+-------------+
             |                           |
        Can L be a square?       Can q times L be a square?
        modular sieve and         character of differences
        exponent bounds            in a subgroup mod q
             |                           |
             +-------------+-------------+
                           |
             If both answers are no, an
             outside prime has odd valuation.
~~~

The [arbitrary-index extension](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/paley-rank.md) removes the two-prime restriction on the extra square class. Its [prime sieve](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/paley-sieve.md) excludes that class at every mixed index whose largest prime is below $2^{32}$.

## 1. A finite list of exponent patterns

When both exponents are at least two we have $v\ge pq$. For $v\ge64$ apply the [trace bound](pell-prime.md#extending-the-prime-to-arbitrary-powers). Indeed $v\ge\varphi(pq)/4$ and $4\mid\varphi(pq)$ when both primes are odd. For $p=2$ use the separate bound there for radical $2q$, since $v\ge q$. All remaining cases with $v<64$ here have both primes below 64 and are checked directly.

For the other patterns orient the primes as $x,y$ so $m=x^{e+1}y$ and $v=x^e$. Either prime can come first. When $y$ is odd, the [uniform estimate](pell-support.md#1-the-uniform-estimate) with radical $xy$ excludes $v\ge10^6 x^8$. This holds for $e\ge28$ since $2^{20}>10^6$, and already for $e\ge11$ when $x>229$. When $x>229$ and $y\le229$, the trace bound applies for $e\ge2$ since $v\ge x^2$ exceeds $64$, $\varphi(xy)/4$ and $x$. When $y=2$ and $x\le229$, the same trace argument covers $e\ge28$.

| $x$ | $y$ | Values of $e$ checked |
|---|---|---|
| at most 229 | any | 0 through 27 |
| above 229 | at most 229 | 0 and 1 |
| above 229 | above 229 | 0 through 10 |

## 2. What the program proves

Set

$$
B=5040,\qquad T=\{t\text{ prime}:11\le t\le229\},\qquad
M=B\prod_{t\in T}t.
$$

Thus $M>4.57\cdot10^{92}$. Call a prime in $T$ a slot. The [verifier](pell-pair-powers.cpp) looks for an odd prime $\ell$ at which

$$
P_v P_{vx} P_{vy} P_{vxy}
$$

is a quadratic nonresidue. This product equals $L_m(P_{vx}P_{vy})^2$, so a negative character proves nonsquareness. A zero character is inconclusive.

The program checks each period $N$ used by testing $P_N=0$ and $\chi_\ell(P_{N+1})=1$ modulo $\ell$. The recurrence gives $P_{i+N}=P_{N+1}P_i$ modulo $\ell$. At a unit index modulo $N$ the character cannot vanish, since $P_i\mid P_{hi}$ and one may choose $hi\equiv1\bmod N$. For unit indices we pack up to 64 character signs into one word and use exclusive-or on the four words. A set bit gives a witness. For nonunit indices we test the product directly.

When this misses, the function **all_lifts** can introduce another prime $z$ from 11 through 43 coprime to $N$. For each unknown prime it tries every lift modulo $Nz$ that is nonzero modulo $z$. A fixed prime stays fixed. A rejection requires a witness for every combination, possibly a different witness each time.

### Small primes

**Both at most 229.** Direct tests using $\ell\le229$ cover the listed exponents and the extra cases with both exponents at least two and $v<64$.

**Only one at most 229.** Call the fixed prime $s$ and the other $w$. Put $B'=B$ if $s=y$, and otherwise remove all factors of $s$ from $B$ to obtain $B'$. Testing every unit $w$ modulo $B$ forces $w\equiv\pm1\bmod B'$. For each $t\in T$ other than $s$, the program checks every possible unit lift of the surviving residues modulo $Bt$ and forces the same sign modulo $t$. This argument uses both signs explicitly and works even for $s=2$. Thus

$$
w\equiv\pm1\pmod{B'\prod_{t\in T,\ t\ne s}t}.
$$

The modulus is at least $M/229$, so $w\ge M/229-1>10^{90}$.

### Both primes above 229

All four indices are odd. Since $P_{-i}=P_i$ for odd $i$, either prime can be negated independently, even in the multiplier $x^e$. Choose signs once so the residues modulo $B$ lie between 1 and $B/2$. In these signed variables the program establishes

$$
x=1\quad\text{or}\quad y=1\quad\text{or}\quad x=y,\ x^2=1
\qquad\text{modulo }M. \tag{1}
$$

**Base and single slots.** First test (1) modulo $B$ for all ordered pairs of the 576 representatives. Then test it modulo $Bt$ for every slot $t$. To see the coverage in **one_slot**, let $X,Y$ denote the lifted residues, $V=X^e$, $W=VX$. Skip $X=1$, which satisfies (1) already. When $X\equiv1\bmod B$, try every base representative of $Y$. Otherwise $Y$ must reduce to 1 or, if $X^2\equiv1\bmod B$, possibly to $X$. The Chinese remainder table has rows modulo $B$ and columns modulo $t$. As the column $j=VY\bmod t$ runs through all nonzero values, the column of $WY$ is $Xj\bmod t$. The two rows are fixed and the code recovers $Y\bmod t$ by dividing $j$ by $V$. This tests all possibilities in both orientations.

**Combining slots.** If either base residue differs from 1, the base chooses a unique alternative in (1) and every slot must agree. When both start at 1, each slot has one of four types.

| Type | $x\bmod t$ | $y\bmod t$ |
|---|---|---|
| Empty | 1 | 1 |
| X | other | 1 |
| Y | 1 | other |
| D | $-1$ | $-1$ |

It suffices to rule out two different nonempty types at any pair of slots. The routine **two_slots** works modulo $Btu$ for $t>u$, using addresses $a$ for residues $1+Ba$. Product addresses are $a+b+Bab\bmod tu$. Take nonzero multiples $i$ of $u$ and $j$ of $t$ below $tu$ giving unit residues. The pair of addresses $(i,j)$ covers X and Y. If $1+Bi\equiv-1\bmod t$, also test $(i,i+j)$ for D and Y. If $1+Bj\equiv-1\bmod u$, test $(j,i+j)$ for Y and D. Reverse each ordered pair as well.

The pair loop increases $t$, then $u$ within $t$. If two incompatible types occur, any earlier $z<u$ in $T$ must be empty by the previously verified pairs $(t,z)$ and $(u,z)$. Hence **earlier** may test the unique lift with both residues 1 modulo $z$. This induction, or an exhaustive extra lift, resolves the remaining cases. All 1,035 pairs pass, proving (1).

Undo the signs. One prime is $\pm1$ modulo $M$, or $p\equiv\pm q\bmod M$ with $p^2\equiv1\bmod M$. Since the primes are distinct, $q>M/2>10^{92}$ in either case.

### Gaps

For $p,q>229$ let $H=q-p$. If one prime is $\pm1$ modulo $M$, one of $H\pm1$ is a unit. Otherwise $H\equiv0$ or $H^2\equiv4\bmod M$. In the latter case a common prime divisor of $M$ and either neighbor of $H$ must divide 3, which cannot divide both neighbors. Again at least one neighbor is a unit.

For an even gap from 4 through 230, both neighbors are odd numbers from 3 through 231, each divisible by a prime at most 229. This is impossible. For $p\le229$ in the stated gap range, $q\le459$ and the size bound applies directly.

## 3. The remaining square class via a finite field

The integer $L_m$ is odd by reducing $\Phi_{pq}(\alpha^v,\beta^v)$ in the residue field at 2, where $\alpha,\beta$ become 1 and $\Phi_{pq}(1,1)=1$. If an odd prime $s\mid m$ divides $L_m$, the ratio $\rho=\alpha/\beta$ modulo $s$ has order $m/s^{v_s(m)}$. Indeed in characteristic $s$ the cyclotomic polynomial at $m$ reduces to that at $m/s^{v_s(m)}$ raised to the power $\varphi(s^{v_s(m)})$, and the latter index is prime to $s$. Frobenius fixes or interchanges the two roots, so this order divides $s-1$ or $s+1$. Thus only $q$ can divide $L_m$ among the primes of $m$. If no outside prime occurs to odd valuation, either $L_m$ or $qL_m$ must be square.

Suppose now $p$ is odd and $qL_m$ is square. Clearly $q\mid L_m$. At odd indices the values of $P_i\bmod8$ for $i=1,3,5,7\bmod8$ are $1,5,5,1$, a multiplicative pattern by the recurrence. Thus $L_m\equiv1\bmod8$ and $q\equiv1\bmod8$. Both roots are in $\mathbb F_q$ and $\rho$ generates a subgroup $H$ of odd order $r=p^a$.

### A Jacobi identity

Let $U_0=0$, $U_1=1$, $U_{j+2}=2cU_{j+1}+U_j$ with $c$ a positive integer. For odd coprime $i,j$ the Jacobi symbol satisfies

$$
\left(\frac{U_i}{U_j}\right)=1.
$$

Indeed odd terms are 1 modulo 4. The companion matrix $A$ has $A^j\equiv U_{j-1}I\bmod U_j$ and determinant $-1$, giving $A^{2j}\equiv-I\bmod U_j$ for odd $j$. Hence $U_{i+2j}\equiv-U_i\bmod U_j$. The sign does not matter, and $U_{-i}=U_i$ for odd $i$. Reduce the larger index up to sign modulo twice the smaller and interchange by quadratic reciprocity. Coprimality of the indices ensures strict descent until one index is 1. This proves the identity, including coprimality of the terms.

For any positive odd $k$ prime to $q$ with $r\nmid k$, put $g=\gcd(k,r)$. Then $g\mid v$ and $k'=k/g$ is prime to $pq$. Write $\alpha^g=X_g+P_g\sqrt2$. We have

$$
L_m=\Phi_{m/g}(\alpha^g,\beta^g)\equiv X_g^{\varphi(m/g)}\pmod{P_g}.
$$

The identity follows by absorbing prime powers into the arguments while both primes remain in the index. The residue is a square unit since $\Phi_{m/g}(1,1)=1$ and $X_g^2-2P_g^2=-1$. Next take $c=X_g$ in the identity above, so $U_j=P_{gj}/P_g$. In

$$
L_m=\frac{U_{v/g}U_{pqv/g}}{U_{pv/g}U_{qv/g}}
$$

all four indices are coprime to $k'$. Thus $L_m$ has Jacobi symbol 1 modulo both $P_g$ and $U_{k'}$, hence modulo $P_k=P_g U_{k'}$. Since $q\nmid P_k$ by the order of $\rho$, the square assumption gives

$$
\left(\frac{P_k}{q}\right)=\left(\frac{q}{P_k}\right)=1.
$$

We can choose such a $k$ in **every nonzero residue class** modulo $r$ by the Chinese remainder theorem, including classes divisible by $p$.

### A bound on the subgroup

Write $\chi$ for the quadratic character modulo $q$. From

$$
P_k=\beta^{k-1}\frac{\rho^k-1}{\rho-1}
$$

we get $\chi(h-1)=\chi(\rho-1)=\sigma$ for every $h\in H$ other than 1. Every member of $H$ is a square since $r$ is odd. Thus all nonzero differences between members have the same character $\sigma$.

The sums of two members are all squares. Indeed for $u\in H$ with $u\ne1$, both $u^2-1$ and $u-1$ have character $\sigma$, so their quotient $u+1$ has character 1. For $u=1$ use $\chi(2)=1$. Factoring out a member of $H$ gives the assertion. Thus between the disjoint sets $H$ and $-H$ all differences have character 1, and within each set all nonzero differences have character $\sigma$ since $\chi(-1)=1$.

Let $C$ be the real matrix $C_{ij}=\chi(i-j)$ indexed by $\mathbb F_q$, with $\chi(0)=0$. We have $CC^\mathsf{T}=qI-J$, where $J$ is the all-ones matrix. The diagonal is $q-1$, and for $i\ne j$ the substitution $t=(i-k)/(j-k)$ as $k$ runs over the field except $j$ gives $\sum_k\chi(i-k)\chi(j-k)=\sum_{t\ne1}\chi(t)=-1$. Hence $\|Cw\|_2\le\sqrt q\,\|w\|_2$.

Take $w$ equal to 1 on $H$, to $\sigma$ on $-H$, and zero elsewhere. On its support $Cw=\sigma(2r-1)w$, so $2r-1\le\sqrt q$. Equality is impossible since $q$ is prime. When $\sigma=1$ we can even include 0 in the support with weight 1, giving $2r<\sqrt q$.

### Finishing the gap result

If $p\ge11$, then $q-p>(2p-1)^2-p\ge430$. For smaller odd $p$ in the gap range, $q\le237$ and the bound forces $r\le8$. For $r=3,5,7$ the corresponding $P_r$ are $5,29,13^2$ respectively. None has a prime factor 1 modulo 8, contradicting $q\mid P_r$.

If $p=2$ then $q\le232$ and $r=2^a$ divides $q-1$ or $q+1$, so $r\mid128$. Thus $q\mid P_{128}$. The recurrence gives $\gcd(P_{128},232!)=6528=2^7\cdot3\cdot17$. Only $q=17$ fits the gap range, with $r=8$ since $17\mid P_8$ and $17\nmid P_4$. Now $v=4\cdot17^{b-1}$ is 4 or 8 modulo 12. Modulo 5 the Pell sequence has period 12, and for either choice $P_vP_{2v}P_{17v}P_{34v}$ is a nonzero square. Multiplication by 17 makes it a nonsquare, a contradiction.

### Consequence for dominoes

For instance take primes $13<p<q\le10^{90}$ with $q<8p^2-10p+3$. For every $a,b\ge1$ the size bound excludes a square and the appendix excludes $q$ times a square since $r=p^a\ge p$. Thus each mixed index supplies an odd prime outside it of odd valuation. The [single-prime result](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md) handles the remaining nontrivial divisors. By the separate [Galois criterion](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md), Stanley's polynomial would be irreducible over the rationals for every width $p^a q^b-1$ in this family. The same follows without the size bound for $13<p<q$ and gaps from 4 through 230.

## 4. Replay

From the repository root, with GNU C++17 or a compatible compiler supporting 128-bit integer arithmetic, run

~~~sh
g++ -O3 -std=c++17 dominoes/pell-pair-powers.cpp -o pell-pair-powers
./pell-pair-powers
~~~

The prime sieve through 70 million uses about 280 MB. The search for periods is only a way to select witnesses. Every period used is verified, and the proof does not require the search to be exhaustive. Packed tables have $N\le5040\cdot229^2$, and larger auxiliary lifts use 64-bit moduli and 128-bit products. A successful run ends with

~~~text
68633 direct small tests
50 fixed primes, extra lifts 60
576 base representatives, cumulative lifts 60
46 single slots passed, cumulative lifts 10911
1035 pairs passed, earlier slots 93413, cumulative lifts 10911
~~~

The counters for extra lifts count rejections obtained by that method. The direct small tests include both orientations for squarefree pairs. The modular calculation cannot resolve arbitrary gaps or exclude every prime pair above the cutoff.

## Appendix. A stronger polynomial bound

We can use a version of the Hanson–Petridis polynomial method for the Paley clique bound that handles both signs of the within-set character. Retain the hypotheses and notation of Section 3. The subgroup $K=H\cup(-H)$ has order $2r$. Set $w(h)=1$ when $\sigma=1$ and $w(h)=h^r$ when $\sigma=-1$. This last power is 1 on $H$ and $-1$ on $-H$. Thus for distinct $u,h\in K$ we have

$$
\chi(u-h)=\sigma w(u)w(h).
$$

Since $r$ is odd, $8r\mid q-1$. In particular $D=(q-1)/2+2r-2<q$. Work in $\mathbb F_q[X]$ and form

$$
f(X)=\sum_{h\in K}h w(h)(X-h)^D.
$$

The sum of the $i$th powers of members of $K$ is zero unless $2r\mid i$, in which case the sum is $2r$. Consequently the first nonzero coefficient of $X^{D-j}$ in descending degree occurs at $j=2r-1$ when $\sigma=1$, and at $j=r-1$ when $\sigma=-1$. The binomial coefficients are nonzero since $D<q$. In particular $f$ is nonzero of degree at most $(q-1)/2+r-1$.

At $u\in K$ take derivatives of orders $j=0,\ldots,2r-3$. Apart from a scalar, their evaluations equal

$$
\sum_{h\in K}h w(h)(u-h)^{D-j}
=\sigma w(u)\sum_{h\in K}h(u-h)^{2r-2-j}=0.
$$

The residual exponent is positive, so the diagonal term vanishes on both sides. On expanding the last sum, only powers of $h$ from 1 through $2r-1$ appear. This proves multiplicity at least $2r-2$ at each of $2r$ points. Therefore

$$
2r(2r-2)\le(q-1)/2+r-1,\qquad q\ge8r^2-10r+3.
$$
