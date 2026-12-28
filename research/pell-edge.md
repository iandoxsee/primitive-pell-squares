# An extension of the three-coset bound

**Proposed proof for independent review.** Ian Doxsee used Astra extensively for the research and writing. Use the setup and character estimates of the [order-three bound](pell-triples.md).

Let $C$ be any odd-order subgroup of sign symmetries at a prime $q>7$. Suppose $\langle-1,C\rangle$ contains an additive triple. Put $H=\langle-1,8\rangle$ and $r=[\mathbb F_q^\times:H]$. Then
$$
\min\left\{\frac1{50},\frac{q-1-2r-10r\sqrt q}{20(q-3)}\right\}
\le\frac{4q(r^3-1)}{(q-3)^2}.
$$
In particular $r^3/q\ge 1/200-o(1)$ along any sequence of such primes tending to infinity.

## Six edges

In the additive relation, write the three terms on one side as signed elements of $C$. Two have the same sign. Dividing by one of these with its sign, we have $b\in C$ and $h=-1/(1+b)\in\pm C$. For $u\in C$ let $E_u(t)=B(ut)-B(t)$ and $e_u=E_u/2\bmod2$ as in the order-three proof. Each $e_u$ is a bit on $G/H$ since $u$ is a square and a symmetry.

For $x\ne0,-1,b$, write $z=x+1,w=x-b$. Applying Manin at $x,-x/b,-z/w,bz/w$ gives
$$
\begin{aligned}
 B(x)&=B(z)+B(z/x),\\
 B(x/b)&=B(w/b)-B(w/x),\\
 B(z/w)&=B(hz)-B(hw),\\
 B(bz/w)&=2m-B(hw/x)-B(bhz/x).
\end{aligned}
$$
So
$$
E_b(z/w)=2m-E_h(w/x)-E_{bh}(z/x)-E_h(z)+E_{bh}(w/b)+E_{1/b}(x).
$$
Write $h=\pm a$ with $a\in C$. If $h=-a$, use $E_{-u}(t)=m-2B(t)-E_u(t)$. The four parity terms cancel modulo four after doubling, as the product $(w/x)(z/x)z(w/b)$ is a square. Thus the six bits
$$
 e_b(z/w),\quad e_a(w/x),\quad e_{ba}(z/x),\quad
 e_a(z),\quad e_{ba}(w/b),\quad e_{1/b}(x)
$$
sum to a fixed bit, $m\bmod2$ for $h=a$ and zero for $h=-a$.

## Distance from affine functions

Let $p$ be the fraction of formal triples $(X,Z,W)$ of cosets violating that bit relation. The variance argument gives $p\le 4q(r^3-1)/(q-3)^2$. Regard the formal triples as four independent uniform cosets labeled by $x,z,w,1$, then divide each by the last one. The six arguments above are exactly the six edge ratios, with a fixed factor on one edge.

Fix any edge with bit function $f$. Shift its two endpoint cosets independently by uniform factors $v,w'$ and add the four equations for applying either, both or neither shift. All other edges cancel. Consequently for independent uniform $t,v,u$ on the quotient,
$$
\Pr[f(t)+f(vt)+f(ut)+f(vut)=1]\le4p.
$$
Here one shift was inverted. For $g=(-1)^f$, the expectation of the product of the corresponding four signs equals $\sum_\chi |\widehat g(\chi)|^4$ by character orthogonality, with averaged Fourier coefficients. This sum is at least $1-8p$. Parseval implies that some coefficient has squared magnitude at least $1-8p$.

Assume $p<1/50$. The maximizing character must be real since a nonreal pair would contribute two equal squares exceeding $1/2$ each. Choosing its sign, the corresponding affine bit (a constant plus a homomorphism into the bits) differs from $f$ on at most $(1-\sqrt{1-8p})/2\le 4p$ of the quotient. Do this for each edge. The six affine approximations sum to the prescribed bit on all formal triples since the failure rate is at most $p+6\cdot4p<1/2$, whereas a nonzero affine bit has weight at least half.

Subtract these approximations, leaving six residual bits whose sum is zero on the actual triples. At least one residual is nonzero. Otherwise every $e_u$ occurring above is affine and hence constant on each orbit of $u$ because $u$ has odd order. The sum on each orbit is zero by telescoping, so $e_u=0$. Thus $b$ and $a$ both preserve $B$ modulo four and hence $J$. But $1+b=-1/h\in\langle-1,a\rangle$ contradicts the [sum-free obstruction](pell-sumfree.md).

Let $\rho$ be the maximum residual weight. Then $1/r\le\rho\le4p$. Fix an edge attaining this maximum. Every 1 needs a partner and the pair bound in Section 3 of the order-three proof applies to two different residual functions by the same Cauchy estimate. Thus
$$
\rho(q-1)-2\le5\rho^2(q-3)+10r\rho\sqrt q.
$$
Using $2/\rho\le2r$ proves the stated inequality.

## Arithmetic check

The [optional checker](pell-edge.py) checks the six-term integer identity and its reduction modulo four for all admissible $x$ at primes from 11 through 199, taking $C$ to be the largest odd-order subgroup without requiring sign symmetry for this calculation. This gives 637 pairs $(q,b)$ with $h=a$ and 611 with $h=-a$. The character estimates are separate mathematical arguments.
