# Finitely many Sylvester–Pell squares with one unrestricted prime

**Proposed general theorem for audit.** Let $S_0$ be any fixed finite set of primes. Among indices whose prime divisors include **at most one prime outside $S_0$**, only finitely many $L_m$ can be squares. The assertion is effective. The outside prime is free to vary and so are all exponents, including its own. The finiteness claim does not identify the squares for arbitrary $S_0$.

For example, it gives a finite problem if the allowed indices are $2^i3^j5^k p^l$ with $p$ arbitrary. There is no fixed list of allowed primes containing all these indices. Our [explicit small-multiplier result](pell-result.md) has a different advantage, identifying the squares exactly for the range stated there.

The proof below strengthens the [shifted-coefficient argument](pell-second.md). We used Astra extensively. We have not checked publication priority or obtained independent review.

## 1. The uniform estimate

Let $r\ge2$ be squarefree, let $p$ be an odd prime outside $r$, and suppose $\operatorname{rad}(m)=rp$. Put $v=m/(rp)$. We claim

$$
v\ge 10^6 r^8 \quad\Longrightarrow\quad L_m\text{ is not a square}.
$$

The important feature is that the bound is **independent of $p$**. The exponent and constants are generous.

~~~text
m = r · p · v     with rad(m) = r · p

       large v    →   uniform estimate below
       small v    →   finitely many choices of a = r · v
                                  |
                           first-exponent bound
                                  |
                         finitely many primes p
~~~

Set $d=2\varphi(r)$, $2\le d\le 2r$. If $dp\le v$, use the [trace estimate](pell-prime.md#extending-the-prime-to-arbitrary-powers) with radical $rp$. Indeed $4\mid\varphi(rp)$ unless $r=2$ and $p\equiv3\bmod4$, and the separate estimate there for radical $2p$, $v\ge\max(64,p)$ covers this case. We can therefore take $p>v/d$.

Put $T=\alpha^v$ with $\alpha=1+\sqrt2$, $\tau=(-1)^v$ and $z=1/T<2^{-v}$. Let

$$
F(X)=\Phi_r(\tau X^2),\qquad J=d(p-1)/4.
$$

The ordinary cyclotomic polynomial gives $F$ of degree $d$, dividing $1-X^{4r}$, with constant term 1 and coefficient $\pm1$ at $X^2$. The even exponents allow $r=2$ as well. The homogeneous identity for $L_m$ gives

$$
\sqrt{L_m}=T^J H(z),\qquad H(X)=F(X^p)^{1/2}F(X)^{-1/2}
=\sum c_n X^n .
$$

Use branches with constant one. Assume the square root is an integer $y$.

## 2. Retaining a gap in the error

Define

$$
h=\lceil3dp/v\rceil,\quad S=(4h+1)(d/2+1)-1,\quad
B=\lfloor(d+1)p/2\rfloor,\quad A=1+\log v .
$$

The number $S$ counts the shifts to be removed. We will use

$$
3dp/v\le h\le4dp/v,\quad p/v\le S\le68r^2p/v,\quad
100r^2 S A < p/10 .
$$

The last inequality follows from $6800r^4(1+\log v)/v<1/10$, maximized in this range at $r=2,v=10^6\cdot2^8$. Also $dp\le Sv$, $\log p\le SA$.

Define, on the window $B-4r-h-dS\le n\le B$,

$$
E_n=y(T^{n-J}+\tau^{n-J}T^{J-n})-c_n-
\sum_{i=1}^n c_{n-i}(T^i+\tau^i T^{-i}).
$$

Each $4^n E_n$ is integral. Throughout the window $n-2J>p/3>2h+1$ and $\lfloor(n\pm l)/p\rfloor=d/2$ for $1\le l\le2h$, using $4r+3h+dS+2<p/6$. As in the [second-exponent proof](pell-second.md#1-a-window-of-dyadic-errors),

$$
E_n=\sum_{l=1}^{2h}(c_{n+l}-\tau^l c_{n-l})z^l+R_n,\qquad
|R_n|\le e^{10r S A} z^{2h+1}.
$$

For details, $|c_j|\le(j+1)^{2d}$ by expanding the linear factors. The majorant for the tail starting at $2h+1$ decreases geometrically by a ratio below $1/2$, since $n>p/3$ and $z<2^{-v}$. Its first coefficient is at most $(dp+1)^{2d}$, and $H(z)<2$ by the linear factors. These give the displayed bound, using $\log(dp+1)\le 1+\log S+\log v\le2SA$.

We will keep the term at $h$ and cancel through $2h$. The extra $h$ terms matter because $p$ can be arbitrarily large compared with $v$.

## 3. An integer-valued polynomial instead of a product of unnormalized differences

Write $U_\mu=X^\mu F^{-1/2}$ and $b_j=[X^j]F^{1/2}$. The truncated expression is the coefficient of $X^n$ in

$$
\sum_{l=1}^{2h} z^l\sum_{j=0}^{d/2} b_j
(U_{pj-l}-\tau^l U_{pj+l}).
$$

To remove the unwanted shifts take the following intervals of integers:

* $[-2h,-h-1]$ and $[-h+1,2h]$,
* $[pj-2h,pj+2h]$ for $1\le j\le d/2$.

These disjoint intervals cover the unwanted shifts and also some unused ones. Their total length in integers is $S$. For each interval beginning at $a$ with length $b$ take the polynomial $\binom{Y-a}{b}$. Their product $P(Y)$ has degree $S$, takes integer values on integers, and $P(-h)$ is a nonzero integer.

Write $\theta=X\,d/dX$. Use the operator

$$
\mathcal B V=4^S F^{S-1/2}P(\theta)(F^{1/2}V).
$$

On $U_\mu$ the output is $4^S P(\mu) X^\mu F^{S-1/2}$. Thus when we apply this to the truncated expression the coefficient at $n_0-h$, for $B-4r\le n_0\le B$, is exactly

$$
4^S P(-h) z^h g_{n_0},\qquad g_n=[X^n]F^{S-1/2}.
$$

### Why the operator has small integer rows

Writing $\partial^{[i]}=(d/dX)^i/i!$, the Newton expansion gives

$$
P(\theta)=\sum_{k=0}^S \Delta^k P(0)\, X^k\partial^{[k]},
$$

where $\Delta$ denotes forward difference. The coefficients are integers. By the product rule, a term differentiating $F^{1/2}$ exactly $i\le k$ times uses the polynomial

$$
4^S F^{S-1/2}\partial^{[i]} F^{1/2}.
$$

It is integral of degree at most $dS-i$. To see this expand $F(X+Y)^{1/2}$ around $F(X)$ and take the coefficient of $Y^i$. Only binomial indices $j\le i$ occur and $4^S\binom{1/2}{j}$ is integral. The remaining factor is $F^{S-j}$ times the corresponding coefficient of $(F(X+Y)-F(X))^j$. Including $X^k\partial^{[k-i]}$ on the input, we use indices between the output index minus $dS$ and the output index. Therefore the output on the actual errors is an integer linear combination of entries in the window.

Here are explicit bounds for the absolute row sum.

1. For $0\le j\le S$ and $j=-h$, $|P(j)|\le(4ev)^S$. Indeed each factor of length $b$ has numerator factors bounded by $4dp$, and $b!\ge(b/e)^b$ with $b\ge h\ge dp/v$. Thus $|\Delta^kP(0)|\le(8ev)^S$.
2. Differentiating a monomial of index at most $dp$ contributes at most $(e dp/S)^S\le(ev)^S$ by $\binom{dp}{u}\le(e dp/u)^u$ for $u\le S$.
3. The polynomial above has coefficient absolute sum at most $4^S2^{S+d}2^{dS}$. Indeed factor $F$ into $d$ linear factors of constant one. Distributing $i$ divided derivatives among them gives at most $2^{i+d}$ choices, each with binomial coefficients of magnitude at most one and remaining polynomial factors of total degree at most $dS$ with roots of modulus one.

Multiplying these bounds and allowing $(S+1)^2$ terms gives row sum below $e^{20rSA}$. The factorials in the first two bounds remove a possible cost of order $S\log p$.

## 4. A coefficient that survives

There is an $n_0\in[B-4r,B]$ with

$$
|g_{n_0}|\ge e^{-60r^2 S A}.
$$

Use $m_*=8rS$, which is even and well below $B-4r$. In the variable $X^2$ the polynomial $F$ has linear coefficient $\pm1$. The same strictly decreasing 2-adic valuations of $\binom{S-1/2}{j}$ as in the [earlier coefficient argument](pell-second.md#3-why-some-retained-coefficient-is-large-enough) show that $|g_{m_*}|\ge4^{-m_*}$.

Set $t=S-1/2$ and $D(X)=(1-X^{4r})\theta F/F$. The logarithmic derivative gives $\deg D=4r$, leading coefficient $-d$ and all coefficients bounded by $d$. As before

$$
(m+4r)g_{m+4r}=(m-td)g_m+t\sum_{i=1}^{4r-1}D_i g_{m+4r-i}.
$$

For $m\ge m_*$ the denominator $m-td$ exceeds $m/2$, giving a backwards bound by the maximum of the next $4r$ terms times $1+24r^2 S/m$. The product of the growth factors through $B$ is at most $\exp(24r^2 S(1+\log(B/m_*)))\le\exp(24r^2 S A)$ since $B\le Sv$. This proves the assertion. For an upper bound one has $|g_{n_0}|\le2^{dS}(dp+1)^d$ by expanding $F^S F^{-1/2}$.

## 5. Clearing denominators

Apply the operator to the actual errors at $n_0-h$ and call the output $W$. Then $4^{dp}W$ is integral. Put $P_0=\exp(100r^2SA)<e^{p/10}$. The estimates give

$$
P_0^{-1}\le |4^S P(-h)g_{n_0}|\le P_0,\qquad
|W-4^SP(-h)g_{n_0}z^h|\le P_0 z^{2h+1}.
$$

Since $z^h<2^{-3dp}$, we get $0<|W|\le2P_0z^h<4^{-dp}$, a contradiction. This proves the uniform estimate.

### Checking the operator

Run `python3 dominoes/pell-operator-test.py` with SymPy from the repository root. This [small regression test](pell-operator-test.py) uses exact rational arithmetic for eight choices of radical and sign. It constructs a row by direct convolution, checks integrality and verifies the predicted surviving coefficient on a truncated input. These are tests of the algebra only. The small examples do not satisfy the large-parameter hypotheses.

## 6. Finiteness

Fix $S_0$. If all prime factors are in $S_0$, or the only outside prime is two, there are finitely many possible radicals. The earlier [trace estimates](pell-prime.md#extending-the-prime-to-arbitrary-powers) bound $v$ for each, with pure prime powers covered separately. If there is a single outside odd prime $p$, take $r$ to be the product of the inside primes actually present. The case $r=1$ is a prime power. Otherwise the uniform estimate leaves only finitely many $v$ for each $r$. Thus $m=ap$ with $a=rv$ in a fixed finite list.

If $p\mid a$, there are only finitely many choices. For $p\nmid a$ and $a\ge3$ use the [bounded-field logarithmic estimate](pell-prime.md#1-the-bounded-field-behind-a-putative-square), enlarging its explicit $S$ to satisfy its two sufficient inequalities if necessary. For $a=2$, $L_{2p}$ is the associated Pell number $(\alpha^p+\beta^p)/2$, nonsquare for odd primes by the classical result recorded in [Ribenboim, §2.7](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf). This proves the stated effective finiteness.

The constants here would make exhaustive computation impractical for most choices of $S_0$. The theorem says nothing uniform when two distinct outside primes are both allowed to vary.
