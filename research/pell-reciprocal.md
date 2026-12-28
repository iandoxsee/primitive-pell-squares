# From reciprocal roots to the full sign symmetry test

**Proposed proof for independent review.** Ian Doxsee used Astra extensively for the mathematics, exploration, code and writing. The argument uses the [signature identity](pell-rank.md) and the [independent finite check](pell-symmetry.md#4-what-was-checked). It does not settle the unrestricted conjecture or claim priority.

**Theorem.** For a prime $q>7$, write $m=(q-1)/2=hn$ with $h$ a power of two and $n$ odd. Suppose

$$
2^j\equiv-1\pmod n\quad\text{for some } j\ge0. \tag{1}
$$

Then every multiplier preserving the entire [Pell sign list](pell-symmetry.md) is $1$ or $-1$ modulo $q$. In particular $L_{p^a q^b}$ is nonsquare for every smaller odd prime $p$ and all positive exponents $a,b$.

For example, $q=41$ gives $m=20$, $n=5$ and $2^2\equiv-1\bmod5$. When $n=1$ the condition is automatic. For $n>1$ one can check whether the orders of 2 at all its prime divisors have the same positive 2-adic valuation. This is equivalent to (1), since passage to odd prime powers only multiplies the order by an odd factor. If the orders are $2^a b_i$ with $a>0$ and all $b_i$ odd, then $2^{a-1}\operatorname{lcm}_i b_i$ works as the exponent.

~~~text
A sign function with 14 changes around the circle

Interval index       0 1 2 3 4 5 6 7 | 8 9 10 11 12 13 14 15
Sign                 + − + − + − + − | − +  −  +  −  +  −  +

Odd symmetry order       Sample one or two copies. The largest
                         Fourier coefficients limit the rotations.
Symmetry order four      Sample four copies. A small lattice cell
                         lets us prescribe their signs separately.
~~~

No lower bound on the rank of circular-unit signatures is required. We use the fact that inversion permutes the roots of each irreducible factor of $X^m+1$ under (1). This permits a direct argument with the individual multiplicities, including when $m$ is even.

## 1. Removing the product of two signature factors

The [C++ replay](pell-symmetry-replay.cpp) handles primes through $10^7$, so suppose $q>10^7$. Let $G=\mathbb F_q^\times$ and $H=G/\{1,-1\}$. Use the notation of the [rank calculation](pell-rank.md). In particular $X$ is a generator of $G$ or its image in $H$, $[a]$ denotes the element represented by $a$, $Z=1+X^m$, $C$ is the indicator of the first half $1,\ldots,m$, and $D$ in $R=\mathbb F_2[H]=\mathbb F_2[X]/(Z)$ satisfies

$$
ZD=(1+X)C\quad\text{in }\mathbb F_2[G]=\mathbb F_2[X]/(Z^2).
$$

Writing $D^*(X)=D(X^{-1})$, the rank identity (4) implies that a symmetry $c$ forces

$$
(1+[c])(1+[8])D D^*=0\quad\text{in }R. \tag{2}
$$

Indeed multiply that identity by $1+[c]$, drop invertible group elements, and cancel one $Z$ by passing from $G$ to $H$.

Work over an algebraic closure of the field of two elements. There $Z=(1+X^n)^h$ has $n$ distinct roots of multiplicity $h$. At each root $\xi$ let the order of vanishing of a polynomial be truncated at $h$, so it depends only on the element of $R$. The orders for $D$ and $D^*$ are identical. In fact inversion takes $\xi$ to $\xi^{2^j}$ by (1), and Frobenius preserves multiplicities for polynomials with coefficients in the field of two elements.

An extra symmetry gives one of two situations, by taking powers in the cyclic group of symmetries.

* **Odd prime order.** Let $c$ have odd prime order. Equation (2) forces $A=(1+[c])(1+[8])D$ to have order at least $h/2$ at every root. For $h=1$ this says $A=0$. Otherwise let $u^2=-1$ modulo $q$, so $[u]=X^{m/2}$ in $H$. Then $1+[u]$ has order $h/2$ at every root, giving $(1+[u])A=0$.
* **Order four.** Write $u$ for a symmetry of order four. Since $-1$ is then a symmetry, the [sign reversal rule](pell-rank.md#1-two-intervals-in-the-multiplicative-group) excludes $q\equiv5\bmod8$. Hence $q\equiv1\bmod8$ and $4\mid h$. Equation (2) at $c=u$ now forces $(1+[8])D$ to have order at least $h/4$ at every root, as $1+[u]$ contributes $h/2$. Let $v$ have order eight modulo $q$. Its class has order four in $H$, so $1+[v]$ has order $h/4$ at every root. Consequently
$$
(1+[v]+[v]^2+[v]^3)(1+[8])D=0
$$
by $(1+[v])^3=1+[v]+[v]^2+[v]^3$.

## 2. Turning the vanishing into a circle problem

On $\mathbb R/\mathbb Z$ use
$$
g(x)=\operatorname{sgn}\frac{\sin(16\pi x)}{\sin(2\pi x)}
$$
off multiples of $1/16$, and put $g(0)=1$. Other endpoint values are immaterial. This even function has the signs in the diagram above. At nonzero residues $t$ its bit is $C(t)+C(8t)$ modulo two.

Whenever $P D=0$ in $R$, lifting to $G$ gives $(1+X)P C=0$. Thus $P C$ is a constant bit because $X$ generates $G$. In making these translations we can freely replace a factor $1+[a]$ by $1+[a^{-1}]$, which differs by a unit. Use the same observation for $(1+[v])^3$.

For a symmetry of odd prime order this gives
$$
H(ct)=H(t)\quad(t\in\mathbb F_q),\qquad
H(t)=
\begin{cases}
g(t/q)&h=1,\\
g(t/q)g(ut/q)&h\ge2 .
\end{cases} \tag{3}
$$
Indeed the ratio on nonzero residues is constant and cannot be negative since $c$ has odd order. The equality at zero follows by definition. For a symmetry of order four the conclusion is that
$$
g(t/q)g(vt/q)g(v^2t/q)g(v^3t/q)\quad\text{is constant for }t\ne0. \tag{4}
$$

## 3. The largest Fourier coefficients rule out (3)

Use dimension $d=1$ or $2$ respectively. Put $w=(1)$ or $(1,u)$ and $G_d(x)=\prod_{j=1}^d g(x_j)$ on the torus. The sample points $tw/q$ are the image modulo $\mathbb Z^d$ of the lattice $P=\mathbb Z^d+\mathbb Zw/q$. Its covolume is $1/q$. It has an orthogonal basis with side $s=1/q$ in dimension one and $s=1/\sqrt q$ in dimension two.

For the latter claim $qP$ consists of the integer pairs satisfying $y\equiv ux\bmod q$. Every squared length is divisible by $q$, and the lattice is closed under rotation by a right angle. Since its covolume is $q$, Minkowski's convex body theorem on a disk of radius just below $\sqrt{2q}$ supplies a vector of squared length $q$. This vector and its rotation form a basis by the determinant. Divide by $q$ to get the claim.

For $k\bmod q$ define the discrete coefficient
$$
a(k)=q^{-1}\sum_{t=0}^{q-1} H(t)e^{-2\pi i kt/q}.
$$
Choose an integer vector $z$ with $z\cdot w\equiv k\bmod q$ in the centered fundamental box of the dual lattice of $P$. Indeed this congruence describes a coset of the dual lattice. If $e_j$ are unit vectors along the chosen orthogonal basis, then $|sz\cdot e_j|\le1/2$.

We claim that
$$
\left|a(k)\prod_j\operatorname{sinc}(\pi s z\cdot e_j)-\widehat G_d(z)\right|<0.006, \tag{5}
$$
where $\operatorname{sinc}(x)=\sin(x)/x$ with value one at zero. Extend the sample values as constants on their centered lattice cells. Integrating the exponential over these cells gives exactly the first term. To bound the integral of the absolute error, fix an offset $y$ in a centered cell. Every coordinate of the sample points runs uniformly over the $q$ grid points. A change after shifting by $y$ requires crossing one of the 14 jumps in some coordinate. For coordinate $j$ at most a fraction $14(|y_j|+1/q)$ can do this. Averaging uniformly over the cell, $\mathbb E|y_j|\le s/\sqrt{12}$ by the second moment of an orthogonal box. As the signs differ by at most two, the error is at most
$$
28d(s/\sqrt{12}+1/q)<0.006.
$$

Direct integration of the sixteen intervals gives $\widehat g(n)=0$ for even $n$ and
$$
\widehat g(n)=\frac{2\tan(\pi n/16)}{\pi n}
$$
for odd $n$. Thus $0.45<|\widehat g(7)|<0.46$, and $|\widehat g(n)|<0.36$ away from $n=\pm7$. For instance use $3.14<\pi<22/7$ and $1-x^2/2<\cos x<1-x^2/2+x^4/24$, $x-x^3/6<\sin x<x$ at $x=\pi/16$ to bound $\cot x$. For positive odd $n\le5$ use monotonicity of $\tan x/x$ and $\cot(3\pi/16)<16/(3\pi)$. For $|n|\ge9$ use $|\widehat g(n)|\le 7|\widehat g(7)|/|n|$.

It follows that the exact sets of large coefficients are
$$
\begin{array}{c|c|c}
d&\text{threshold}&\{k:|a(k)|\text{ exceeds the threshold}\}\\ \hline
1&0.40&\{\pm7\}\\
2&0.18&\{\pm7\pm7u\}.
\end{array}
$$
Here are the estimates. For $\|z\|<100$ the sinc product exceeds $0.998$ by $\sin x/x\ge1-x^2/6$. The continuous Fourier coefficient factors over coordinates. A vector with all coordinates $\pm7$ exceeds the threshold even after the error, while all others are bounded by $(0.36\cdot0.46^{d-1}+0.006)/0.998$ in (5). The indicated small vectors lie in the interior of the box. For $\|z\|\ge100$, some coordinate has absolute value above 70, giving an upper bound
$$
\big(0.046\cdot0.46^{d-1}+0.006\big)/(2/\pi)^d
$$
by the sinc bound on the whole box. This is below the threshold in both dimensions.

Equation (3) forces multiplication by $c$ to preserve the set of large coefficients. In dimension one this gives $c=\pm1$. In dimension two the set is the single coset $7(1+u)\{1,u,-1,-u\}$, giving $c^4=1$. Both contradict odd prime order.

## 4. A four-dimensional lattice rules out (4)

Now put $w=(1,v,v^2,v^3)$ and again $P=\mathbb Z^4+\mathbb Zw/q$. It is closed under the rotation
$$
T(x_0,x_1,x_2,x_3)=(-x_3,x_0,x_1,x_2)
$$
since $v^4=-1$. The ball of radius $1/32$ has volume $\pi^2/(2\cdot32^4)>16/q$. Minkowski gives a nonzero $y\in P$ of length strictly below $1/32$. Its four rotations $T^j y$ for $0\le j<4$ are linearly independent. Indeed all entries are rational and $X^4+1$ is irreducible over $\mathbb Q$, so a nonzero polynomial in $T$ of degree below four is invertible.

Expand any target vector in this basis and round each coefficient to the nearest integer. By Cauchy–Schwarz the error in any given coordinate is at most $\|y\|$, since the four coordinate entries are a signed permutation of $y$ and the four rounding errors have Euclidean length at most one. Thus the sample points on the torus come within $1/32$ in every coordinate of each target.

Choose first the center of the first sign interval in each coordinate. Then move the first target coordinate to the center of the second interval. Neither target can be reached within the strict bound by the zero sample, and the products of the four signs at the two resulting samples are opposite. This contradicts (4), finishing the proof.

## 5. Optional checks

Run **python3 pell-reciprocal.py** for the [rational estimate checks](pell-reciprocal.py). The script also counts 2,232 primes satisfying (1) among the 9,588 primes from 11 through 100,000. This finite proportion does not give a limiting density. Passing an odd prime as an argument instead directly tests the powers of two in (1), which may require a long search. The proof for small primes uses the separate C++ replay in Section 1.
