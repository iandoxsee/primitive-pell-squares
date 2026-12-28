# A doubling obstruction from Dedekind eta

**Proposed proof for independent review.** Ian Doxsee used Astra extensively for discovery, checking and writing. This note uses the [Dedekind sum formula](pell-dedekind.md) and the [reduction to simultaneous symmetries](pell-symmetry.md). We make no claim of priority.

Let $n$ be an odd squarefree integer with at least two prime factors, and put $f=\varphi(n)$. Assume either that $8\mid f$ or that $n$ is the product of two primes both congruent to $-1$ modulo eight. For $x$ nonintegral write $((x))=x-\lfloor x\rfloor-1/2$, with $((x))=0$ at integers. For integers $c,d$ coprime as a pair to $n$ define

$$
D(c,d)=n\sum_{x\in(\mathbb Z/n)^\times}((cx/n))((dx/n)).
$$

This is unchanged on multiplying both coordinates by the same unit modulo $n$.

**Theorem.** There exists a pair with $D(2c,d)\ne D(c,d)\pmod4$.

~~~text
Suppose all the sums agree after doubling
   ↓
Subdivide a rational path so all edges survive division by two
   ↓
Two sums along paths agree modulo four
   ↓
A power of an eta quotient would have bounded denominators
   ↓
Its coefficients have unbounded powers of two in their denominators
~~~

Section 1 connects the theorem to the Pell problem for two primes in specified residue classes. Sections 2 through 4 prove the theorem in the full generality stated above. The [five-equation argument](pell-bridge.md) explains the step from multiplication by eight to doubling. The [optional verifier](pell-doubling.py) checks the path congruence in 342 two-prime examples and 84 examples with three or four prime factors.

## 1. Relation to the Pell test

In this section only, let $n=pq$ for distinct primes $p,q$ each congruent to $1$ or $-1$ modulo eight.

Write $B_m(t)=m s(t,m)+(m-1)/4$ as in the [Dedekind note](pell-dedekind.md), for units $t$ modulo $m$. At $m=n$ this too is integral by the same sum-of-squares proof since $\gcd(n,6)=1$. If $d$ is a unit, use $t=c/d$ modulo $n$. When $t$ is a unit, removing nonunit summands gives

$$
D(c,d)=B_n(t)-q B_p(t)-p B_q(t)+f/4 .
$$

For $t=pu$ with $q\nmid u$, summing the second sawtooth over all lifts of a fixed residue modulo $q$ and then removing the lift divisible by $p$ gives

$$
D(c,d)=p\big(B_q(u)-B_q(pu)\big).
$$

Indeed $\sum_{j=0}^{p-1}(( (x+jq)/(pq) ))=((x/q))$. The corresponding formula applies to $t=qu$ with $p\nmid u$. Interchanging $c,d$ does not change $D$. It is zero when one coordinate vanishes modulo $n$, and also when each coordinate is divisible by a different prime of $n$, by separation of the two sawtooths. This covers all cases and proves integrality.

To check the eightfold invariance, let $b_m(t)$ be the bit of the sign $F_m(t)$ with negative encoded by one. The [crossing identity](pell-dedekind.md) and the congruence from the sum of squares there give

$$
2 b_m(t)\equiv m\big(B_m(32t)-B_m(4t)\big)\pmod4
$$

for $m=p,q,n$ and unit $t$, since $m\equiv\pm1\pmod8$. In particular the differences on the right are even. If $L_{p^a q^b}$ were a square, the simultaneous symmetries would give $b_n=b_p+b_q$ modulo two and $b_q(pu)=b_q(u)$, $b_p(qu)=b_p(u)$. Here opposite positions have the same sign by the crossing identity. Substituting in the formulas for $D$ and reindexing by four yields $D(8c,d)\equiv D(c,d)\pmod4$ for every pair.

## 2. Summing over a rational path

Return to the full hypotheses on $n$. Let $a/C$ be a reduced fraction with $C>0$ divisible by $n$. Take a decreasing path from infinity to $a/C$ with vertices represented by column vectors

$$
u_0=(1,0),\quad u_1=(a_1,c_1),\ldots,\quad u_k=(a,C)
$$

with $c_i>0$ for $i>0$ and $\det(u_{i-1},u_i)=1$. Such a path exists by the Euclidean algorithm. For example, when $C>1$ choose $0<C'<C$ with $aC'\equiv-1\pmod C$, take the preceding vertex $((aC'+1)/C,C')$, and recurse. Put $u_{i-1}+u_{i+1}=b_i u_i$ for $0<i<k$. Define

$$
S(a,C)=\sum_{r\mid n}\mu(n/r)s(a,C/r),\qquad
Y=\sum_{i=1}^k D(c_{i-1},c_i).
$$

We will prove the path congruence

$$
Y\equiv n\big(S(a,C)-f s(a,C)\big)+nf(k-1)/4\pmod4. \tag{1}
$$

Congruences for rationals here refer to the valuation at two. In particular odd denominators are invertible.

For a vector $u=(A,B)$ let $L(u)=A+TB$ with $T$ large enough that all the $L(u_i)$ are positive. For a shift $(x/n,0)$ consider the points of $(x/n,0)+\mathbb Z^2$ in the cone $su+tv$ with $s>0,t\ge0$, for each consecutive pair $u,v$. Sum $\exp(-z L(su+tv))$ over those points, $z>0$. The half-open conventions partition the whole cone from $u_0$ to $u_k$. Compare constant terms at $z=0$, which exist as Laurent coefficients since each sum is a finite combination of products of geometric series.

In a fundamental parallelogram use coordinates $0<s\le1$, $0\le t<1$. Each point contributes

$$
(s-1/2)(t-1/2)+
\frac{L(u)}{2L(v)} B_2(s)+\frac{L(v)}{2L(u)} B_2(t)
$$

to the constant term, where $B_2(t)=t^2-t+1/6$. This follows by multiplying the expansions of $e^{-s w}/(1-e^{-w})=1/w+(1/2-s)+B_2(s)w/2+O(w^2)$ at $w=zL(u)$ and its second-coordinate counterpart.

Use the **sum over all unit shifts $x$ minus $f$ copies of the unshifted sum**. On an edge the determinant is one, so $s,t$ are respectively $c_i x/n,-c_{i-1}x/n$ modulo one. In the shifted sums the product term totals $-D(c_{i-1},c_i)/n$. Indeed at an integral coordinate the other is nonintegral, and its contributions cancel between $x$ and $-x$. The unshifted product is $-1/4$. The weighted product terms over all edges therefore give $-Y/n+k f/4$.

Put $h(c)=\sum_{x\text{ unit}}B_2(\{cx/n\})$. The weighted $B_2$ terms at either outer vertex vanish since $h(0)=h(C)=f/6$. Those at each interior vertex give $b_i(h(c_i)-f/6)/2$ by the identity for $u_{i-1}+u_{i+1}$.

In the whole cone the parallelogram coordinates are $t=j/C$, $s\equiv x/n-aj/C\pmod1$ for $0\le j<C$. The $B_2$ contributions cancel between shifted and unshifted sums since $n\mid C$ and $a$ is coprime to $C$. In the product term a single integral coordinate makes zero net contribution after pairing $(x,j)$ with $(-x,-j)$ in the respective residue classes. The only double integral case is $x=j=0$ for the unshifted sum. Thus the unshifted sum of products is $-s(a,C)-1/4$. The sum of products over unit shifts is $-S(a,C)$ since

$$
\sum_{x\text{ unit}}((aj/C-x/n))=\sum_{r\mid n}\mu(n/r)((raj/C)),
$$

and summing $((j/C))((raj/C))$ over $j$ gives $s(a,C/r)$ by grouping modulo $C/r$.

Equating the two calculations gives

$$
Y=n(S(a,C)-f s(a,C))+nf(k-1)/4+
\sum_{i=1}^{k-1} b_i\frac n2\left(h(c_i)-f/6\right).
$$

For $g=\gcd(c,n)$ the Bernoulli multiplication formula gives $nh(c)=f\mu(n/g)g/6$, by summing over the units modulo $n/g$ with equal multiplicities. Thus each last factor is $f(\mu(n/g)g-n)/12$. If $8\mid f$ then the parenthesis is even. In the remaining case both primes are $-1$ modulo eight, so $4\mid f$ and $\mu(n/g)g\equiv n\equiv1\pmod8$. In either case the factor vanishes modulo four. This proves (1).

## 3. Halving the path

Assume $D(2c,d)\equiv D(c,d)$ for every pair. Let $M=\left(\begin{smallmatrix}a&b\\ C&d\end{smallmatrix}\right)$ belong to the principal congruence subgroup $\Gamma(2n)$ with $C>0$. Then $a$ is odd. In the path above, subdivide any edge whose numerators are both odd by inserting their vector sum. Consecutive determinants stay one. Now exactly one numerator on every edge is even. Divide all fractions by two, using $(a_i/2,c_i)$ at even numerators and $(a_i,2c_i)$ at odd numerators. The resulting path to $a/(2C)$ has the same number of edges and still has determinant one on every edge. In particular it starts at $(1,0)$. Each edge doubles just one denominator, so $Y$ agrees modulo four for the two paths.

Write $M'=\left(\begin{smallmatrix}a&b/2\\2C&d\end{smallmatrix}\right)$, and for $r\mid n$ put $M_r=\left(\begin{smallmatrix}a&rb\\C/r&d\end{smallmatrix}\right)$ and likewise $M'_r$. For matrices with positive lower left entry use

$$
\Phi(M)=(a+d)/C-12s(a,C),\qquad
R(M)=\sum_{r\mid n}\mu(n/r)\Phi(M_r)-f\Phi(M).
$$

Since $\sum_{r\mid n}\mu(n/r)r=f$, we have $R(M)=-12(S(a,C)-f s(a,C))$. Equation (1) gives

$$
R(M)-R(M')\equiv0\pmod {16}. \tag{2}
$$

The $\Phi$ values are integers by the classical Dedekind eta transformation formula (or the integrality of the Rademacher function).

## 4. A contradiction at infinity

Use the Dedekind eta function and put

$$
V(z)=\left(\frac{\eta(z/2)}{\eta(z)}\right)^f
\prod_{r\mid n}\left(\frac{\eta(rz)}{\eta(rz/2)}\right)^{\mu(n/r)}.
$$

Use the canonical logarithm $\log\eta(z)=\pi i z/12+\sum_{j\ge1}\log(1-e^{2\pi i jz})$ on the upper half-plane. In the **logarithmic** Dedekind transformation formula the additive term for $M$ with $C>0$ is $\pi i\Phi(M)/12$ in addition to $\tfrac12\log((Cz+d)/i)$. The latter cancels between each numerator and denominator since $M'_r$ acts on $rz/2$ as $rM(z)/2$. Thus

$$
\log V(Mz)-\log V(z)=\frac{\pi i}{12}(R(M)-R(M')) .
$$

By (2), $W=\exp(\tfrac32\log V)$ is invariant under $M$. This also covers $C<0$ by inversion. For $C=0$ in $\Gamma(2n)$ the action is translation by a multiple of $2n$, and the eta exponents give zero net change since $\sum_{r\mid n}\mu(n/r)r=f$. Thus $W$ is invariant under $\Gamma(2n)$. It is holomorphic on the upper half-plane and meromorphic at the cusps. For the latter, $W^{16}=V^{24}$ is a quotient of products of the modular discriminant at rational dilations, hence meromorphic at every cusp, and $W$ is single-valued on punctured cusp neighborhoods by invariance.

For clarity, the bounded-denominator fact used here follows from the classical newform decomposition and integrality of the Fourier coefficients of normalized newforms. Put $N=2n$. Multiply $W$ by $\Delta^k$ for a sufficiently large positive integer $k$ to obtain a cusp form $A$ on $\Gamma(N)$, where $\Delta=\eta^{24}$. Then $A(Nz)$ is a cusp form on $\Gamma_1(N^2)$ since replacing the entries $b,C$ by $Nb,C/N$ sends that group into $\Gamma(N)$. Its expansion is rational by the series below. A basis from dilations of normalized newforms has algebraic-integer coefficients. Solving a finite nonsingular minor shows that the coordinates in this basis are algebraic, so one integer clears all denominators. Divide back by $\Delta(Nz)^k$, whose inverse has integral Laurent coefficients. Thus the expansion of $W(Nz)$ has bounded denominators.

Take $X=e^{\pi i z}$. The eta product gives $V\in 1+X\mathbb Z[[X]]$ with linear coefficient $\mu(n)-f$, which is odd. Indeed the ratio at $r$ contributes $\prod_{j\ge1}(1+X^{rj})$ after its leading power, and all leading powers cancel. Thus $W^2=V^3$ has odd linear coefficient and $W$ has rational coefficients with constant term one. In the binomial series of $(1+(V^3-1))^{1/2}$ the term of degree index $j$ has strictly smaller coefficient valuation at two than all earlier binomial terms in degree $j$, because the successive binomial valuations decrease by $1+v_2(j)$ and the linear coefficient is odd. Consequently the coefficient of $X^j$ in $W$ has valuation $-j-v_2(j!)$, unbounded below. This contradicts bounded denominators and proves the theorem.
