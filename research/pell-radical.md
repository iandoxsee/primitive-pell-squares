# A smaller field for very unequal factors

**Proposed estimates for independent review.** Let $a\ge3$, let $q>a$ be a prime, and write $L_j$ for the [primitive Pell factor](pell-result.md). Write $\operatorname{sf}(n)$ for the product of primes of **odd** valuation in $n$. Put

$$
R=\operatorname{rad}(a),\quad\text{replacing }R=2\text{ by }4,\qquad
e=a/R,\quad D=4\varphi(R),\quad T=(8a)^{10D}.
$$

Then we propose

$$
\begin{aligned}
L_{aq}\ \text{square} &\ \Longrightarrow\ eq<T\operatorname{sf}(L_a),\\
qL_{aq}\ \text{square} &\ \Longrightarrow\ eq^2<T L_a .
\end{aligned}
$$

Here $eq$ means the product $e\cdot q$. In particular, if $eq\ge T L_a$ then an odd prime outside $aq$ has odd valuation in $L_{aq}$. As in the [earlier bound](pell-unbalanced.md), this uses the reduction at primes dividing the index. Only $q$ can occur from the index and $L_{aq}$ is odd.

### What changes at a repeated prime?

Take $a=p^2$ with $p$ odd and $q>p^2$. The [earlier proof](pell-unbalanced.md) gave $\log q<40p(p-1)\log(8p^2)$ for a square. Here we get

$$
\log q < p(p-1)\log(1+\sqrt2)+40(p-1)\log(8p^2)-\log p .
$$

Indeed $L_{p^2}=P_{p^2}/P_p< (1+\sqrt2)^{p(p-1)}$ by the odd-index Pell formula. Thus the new upper bound is of order $p^2$. For $q L_{p^2 q}$ square the same right side bounds $2\log q$. These are still very large ceilings. They leave comparable primes open.

~~~text
Index              Roots of unity used     Exponent of the Pell unit
p²q, earlier               p²                         q
p²q, here                   p                         pq
~~~

The main idea is to move repetitions from the conductor into the exponent. A second improvement is to count only prime ideals whose valuations remain odd after multiplying the two relevant factors. We used Astra extensively in this work. We make no priority claim.

## 1. A bound that works without a square assumption

Set $Z=\operatorname{sf}(L_a L_{aq})$, $z=\log Z$ and $M=eq$. We will show

$$
M<T Z(1+\log Z)^{D+2}.
$$

When $Z\le L_a$ we can omit the logarithmic factor. This gives the first square assertion immediately. For the second, $q\mid L_{aq}$ gives $q\mid L_a$ by reducing the cyclotomic polynomial at $aq$ in characteristic $q$. Thus if $q L_{aq}$ is square then $Z=\operatorname{sf}(L_a/q)\le L_a/q$, proving the claim.

Even without a square assumption, this implies

$$
\operatorname{sf}(L_{aq})>
\frac{M}{T\,\operatorname{sf}(L_a)(1+\log M)^{D+2}} .
$$

Indeed split at $Z=M$ and use $Z\le \operatorname{sf}(L_a)\operatorname{sf}(L_{aq})$. In particular for fixed $a$ the product of primes appearing to odd multiplicity grows at least as fast as a constant times $q/(1+\log q)^{D+2}$.

## 2. The discriminant cost

Let $\alpha=1+\sqrt2$, $\beta=1-\sqrt2$, $x=(\alpha/\beta)^M$, $f=\varphi(R)$, and $\zeta$ a primitive $R$th root of unity. The identity $\Phi_a(X)=\Phi_R(X^e)$ follows by absorbing repeated prime factors one at a time. Since $q\nmid a$, $\Phi_a(X^q)=\Phi_a(X)\Phi_{aq}(X)$. Hence

$$
\prod_{(j,R)=1}w_j=\alpha^{-Mf}L_a L_{aq},\qquad
w_j=1-\zeta^j/x
$$

with one factor for each unit class modulo $R$. Work in $K=\mathbb Q(\sqrt2,\zeta)$ of degree $b\le2f$. The $w_j$ are integral and nonzero. Away from primes dividing $2R$, no prime ideal can divide two different $w_j$, since the roots remain distinct. Consequently if $\mathfrak b_j$ is the product of the prime ideals away from $2R$ where $w_j$ has odd valuation, then $\prod_j\mathfrak b_j$ divides $(Z)$ in $K$. Indeed ramification is confined to $2R$, so the parity of a rational integer's valuation is unchanged at the other primes. Some $j$ satisfies

$$
N\mathfrak b_j\le Z^{b/f}\le Z^2 .
$$

Adjoin $\sqrt{w_j}$ for that $j$ to obtain $F$, allowing a trivial extension. Its degree is at most $D$ and it is totally imaginary since $R\ge3$. The root discriminant of $K$ is at most $8R$ by cyclotomic containment. As in the [first-exponent argument](pell-prime.md#1-the-bounded-field-behind-a-putative-square), after local square removal the relative discriminant divides $(8R)\mathfrak b_j$. The factor 8 allows both the quadratic-order factor 4 and a residual odd valuation over 2. Thus with $L=\log(8a)$,

$$
|\Delta_F|\le (8R)^{D+b}Z^2,\qquad
\tfrac12\log|\Delta_F|\le t=z+DL.
$$

## 3. Tracking the logarithm estimate

The unit $u=1+\sqrt{w_j}$, with the positive-real-part choice of the square root, satisfies $0<|u/2-1|\le\alpha^{-2M}/2$. Its other conjugates obey the same size estimates as in the [explicit logarithmic proof](pell-prime.md#2-explicit-logarithmic-bound) with $M$ in place of the large prime. That step uses the exponent only through the bounds on $u$ and its conjugates, and $M$ need not be prime. In particular it gives $\log M<S+2\log(4S)+1$ if, with $r=D/2-1$ and $m=r+2$,

$$
\begin{aligned}
4+(3m+2)\log(44D)+2\log D+r\log D+t+D\log(2t)&\le S,\\
10D\log(32D)&\le S^2 .
\end{aligned}
$$

These sufficient conditions are the real-valued version before integer rounding, as in the [distributed estimate](pell-unbalanced.md#2-a-simple-uniform-constant). They use the unit-lattice and logarithmic lower bound there as inputs. More precisely, [Bérczes, Evertse and Győry, arXiv:1301.7168v1](https://arxiv.org/pdf/1301.7168v1), Lemmas 3.5, 3.9 and Proposition 3.10, give the regulator bound, the height floor and the logarithm bound. At the complex place the normalized modulus is the square of the ordinary modulus and $N(v)=2$. The field degree in that proposition is at most $D$, and the product involves at most $m$ factors including the root of unity and 2. The factor $36$ in the linked proof covers $12\cdot2/\log 2$ even before dividing by two for the complex normalization.

Take $S=z+9DL+D\log(1+z)$, dropping the final term if $Z\le L_a$. Indeed $D\ge8$, $D\le4a$, $\log(44D)\le 2L$ and $\log D\le L$. In general $2t\le2DL(1+z)\le(8a)^2(1+z)$. When $Z\le L_a$, use $z\le a\log(8)/2$ to get $2t\le(8a)^2$ directly. After separating $z$ and the optional $D\log(1+z)$, the first left side is bounded by $4+(6.5D+12)L<9DL$. The second inequality holds already for $S=9DL$.

In general $S\le9DL(1+z)$, and $2\log(36DL)+1<DL$ since $DL>25$. Hence $\log M<z+10DL+(D+2)\log(1+z)$. For $Z\le L_a$ we have $S=z+9DL\le a\log(8)/2+36aL$. Here $2\log(4S)+1<8L\le DL$ since $4S\le (8a)^3$ for $a\ge3$. This proves both bounds.

## Reproduction and limits

Run the [checker](pell-radical.py) using Python 3.10+ with SymPy and assertions enabled. It tests 98 polynomial identities, 90 homogeneous products by exact Pell arithmetic and numerical inequalities for 998 multipliers. The tests do not certify the number-field estimates. Independent review should focus on the use of parity away from $2R$ and the constants inherited from the logarithmic argument.
