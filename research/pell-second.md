# Excluding the second exponent with a differential operator

**Proposed theorem for independent checking.** For $a\ge3$, a prime $p>10^6 a^8$ and **every $b\ge2$**, the Sylvester–Pell primitive factor $L_{ap^b}$ is not a square. The main case is $b=2$. A separate small-prime certificate covers $a=3,\ldots,100$ at exponent two. Together with the [first exponent and higher exponents](pell-prime.md), this would give **all prime powers times each of those 98 multipliers**, with the sole square at index 30. This proof was developed with extensive use of Astra. The general Sylvester–Pell problem remains open here.

The earlier trace approximation can leave an error larger than the spacing of the rational approximants. We use several neighboring approximations. Integer differential operators cancel the first terms of the error while preserving a common denominator. We then need to show that the surviving term has not become exponentially small.

~~~text
If a square exists, each error lies on a grid of step 4^(-n).
        |
        +-- cancel the first a-1 powers of the small parameter
        +-- at power a, retain one shifted coefficient
        +-- use a backwards recurrence to keep it nonzero
        |
After clearing denominators the result lies strictly between -1 and 1,
and cannot be zero.
~~~

## 1. A window of dyadic errors

Let $\alpha=1+\sqrt2,\ \beta=1-\sqrt2$ and $\Phi_a$ be the ordinary cyclotomic polynomial. Set

$$
f=\varphi(a),\quad F(X)=\Phi_a(-X),\quad
Q=\alpha^{2p^{b-1}},\quad z=1/Q<5^{-p},\quad J=f(p-1)/4.
$$

Here $J$ is integral. Since $p\nmid a$, dividing the two homogeneous evaluations of $\Phi_a$ at the powers $p^b$ and $p^{b-1}$ gives

$$
\sqrt{L_{ap^b}}=Q^J H(z),\qquad
H(X)=F(X^p)^{1/2}F(X)^{-1/2}=\sum_{j\ge0} c_j X^j .
$$

Use the branches with constant one, positive along the interval in question. The denominators of $c_j$ divide $4^j$, by the binomial expansion of the square root of a series over the integers with constant one. All roots of $F$ have absolute value one. Expanding its linear factors with exponents $\pm1/2$ shows $|c_j|\le(j+1)^{2f}$, since every individual binomial coefficient has absolute value at most one and there are $2f$ factors including the substituted ones.

Suppose the displayed square root is an integer $y$. For $n>2J$ put

$$
E_n=y(Q^{n-J}+Q^{J-n})-c_n-\sum_{i=1}^n c_{n-i}(Q^i+Q^{-i}).
$$

The powers paired with their reciprocals have integral trace. Thus $4^n E_n$ is an integer. On the other hand, with $c_j=0$ at negative indices,

$$
E_n=\sum_{l\ge1}(c_{n+l}-c_{n-l})z^l+yz^{n-J}.
$$

Set $h=a$, $S=2h(f/2+1)-1\le 2a^2$, and $B=\lfloor (f+1)p/2\rfloor$. We will only use

$$
 B-2a-h-fS\le n\le B.
$$

Throughout this window $n-2J>p/3$, $n<ap$, and for $|l|\le h$ the value $\lfloor(n+l)/p\rfloor$ is $f/2$. All follow from $p>10^6a^8$. Uniformly in the window,

$$
E_n=\sum_{l=1}^h(c_{n+l}-c_{n-l})z^l+R_n,
\qquad |R_n|\le p^{9a}z^{h+1}.
$$

Indeed the majorant $(n+l+1)^{2f}z^l$ decreases by a factor of at least two per step for $l\ge h+1$. Its first coefficient is below $p^{4a}$, using $n+h+2<p^2$. The same estimate handles $c_{n-l}$. Also $H(z)<2$ by the linear factors, so the extra term is below $2z^{n-2J}$.

## 2. Removing all but one shift

Write $b_j=[X^j]F(X)^{1/2}$ and $U=F(X)^{-1/2}$. For an integer $\mu$ put $U_\mu=X^\mu U$, a formal Laurent series. In the window the truncated part of $E_n$ above is the coefficient of $X^n$ in

$$
\sum_{l=1}^h z^l \sum_{j=0}^{f/2} b_j
\left(U_{pj-l}-U_{pj+l}\right).
$$

The $S+1$ shifts $\mu=pj\pm l$ are distinct. Retain $\mu=-h$ and enumerate all other shifts as $\lambda_0,\ldots,\lambda_{S-1}$ in any order. With $\theta=X\,d/dX$, apply successively

$$
\mathcal D_k=2F\theta+(1-2k)(\theta F)-2\lambda_k F
\qquad(0\le k<S).
$$

The derivative in parentheses acts only on $F$. The elementary identity

$$
\mathcal D_k(F^k U_\mu)=2(\mu-\lambda_k)F^{k+1}U_\mu
$$

shows exactly what survives. Write $g_j=[X^j]F^{S-1/2}$ and
$V=\prod_{k=0}^{S-1}2(-h-\lambda_k)$, a nonzero integer. At index $n_0-h$ for $B-2a\le n_0\le B$, the transformed truncated series is

$$
z^h Vg_{n_0}.
$$

The **same operation on the actual $E_n$** at that index is an integer linear combination of entries of the window. Indeed a single operator uses only the current coefficient and the previous $f$ with integer weights. Denote the output by $W$. We have $4^{ap}W\in\mathbb Z$. For a bound on the error, each row has sum of absolute values at most $2^f(10ap)<p^{2a}$, by the coefficient bound $\sum|F_j|\le2^f$ and $k<S$, $|\lambda_k|\le ap$. In particular, with $P=p^{100a^4}$,

$$
|W-z^h Vg_{n_0}|\le Pz^{h+1},\qquad |V|\le p^{2S}.
$$

This coefficient argument only uses a finite window. It is independent of the behavior of $E_n$ outside it.

## 3. Why some retained coefficient is large enough

We show that for at least one $n_0$ in the indicated range,

$$
P^{-1}\le |g_{n_0}|,\qquad |Vg_{n_0}|\le P .
$$

For the upper bound expand $F^S F^{-1/2}$. The first polynomial has coefficient sum in absolute value at most $2^{fS}$. The remaining coefficients are bounded by $(B+1)^f$ up to index $B$.

For the lower bound use $s=a/\operatorname{rad}(a)$. The polynomial $F$ is a polynomial in $X^s$ with linear term in that variable equal to $\pm1$, by $\Phi_a(X)=\Phi_{\operatorname{rad}(a)}(X^s)$ and the squarefree cyclotomic linear coefficient. Choose a multiple $m_*$ of $s$ between $10a^3$ and $11a^3$. In the expansion of $F^{S-1/2}$, the terms $\binom{S-1/2}{j}$ have strictly decreasing 2-adic valuations because their consecutive ratios have valuation $-1-v_2(j)$. Thus the contribution at $j=m_*/s$ to $g_{m_*}$ has uniquely lowest valuation. The coefficient is nonzero, and $4^{m_*}g_{m_*}$ is integral by $F^S F^{-1/2}$. Hence $|g_{m_*}|\ge4^{-m_*}$.

Since $F$ divides $1-X^{2a}$, the polynomial
$D(X)=(1-X^{2a})\theta F/F$ has constant coefficient zero, leading coefficient $-f$ at degree $2a$ and all coefficients bounded by $f$ in absolute value. This follows by expanding the logarithmic derivative over the roots. Write $t=S-1/2$. Comparing coefficients in the differential equation for $F^t$ gives

$$
(m+2a)g_{m+2a}=(m-tf)g_m+
t\sum_{j=1}^{2a-1}D_j g_{m+2a-j}.
$$

For $m\ge m_*$ the coefficient $m-tf$ is greater than $m/2$. Consequently

$$
|g_m|\le (1+10a^4/m)\max_{1\le i\le2a}|g_{m+i}|.
$$

Apply this backwards from the block $B-2a+1,\ldots,B$. The total growth factor is at most $\exp(10a^4(1+\log B))\le p^{30a^4}$. The lower bound at $m_*$ proves the required assertion.

## 4. The contradiction

Choose that $n_0$ for the operation in Section 2. Then

$$
0< z^h(P^{-1}-Pz)\le |W|\le 2P z^h<4^{-ap}.
$$

For the numerical inequalities use $400a^4\log p<p/10$ for $p>10^6a^8$, checked at the lower endpoint and then by monotonicity of $\log p/p$. Now $P^2 z<1$ and $2P(4/5)^{ap}<1$. This contradicts $4^{ap}W\in\mathbb Z$. It proves the large-prime result.

## 5. The remaining primes at exponent two

For $3\le a\le100$ the preceding theorem leaves $p\le10^{22}<e^{60}$. The [finite sweep](pell-prime.md#5-independent-sweep-and-prime-powers) includes all cases $p\le100$ since then $ap^2\le10^6$. For $p>100$ compare $G_a(C_{p^2})$ with $G_a(C_p)$ in the notation and period calculation of the [first-exponent proof](pell-prime.md#3-certifying-all-primes-up-to-an-exponential-ceiling). Their quotient is $L_{ap^2}$. A square requires matching characters whenever both residues are nonzero.

An important difference is that the initial sieve on units modulo 720720 can leave **more than two residues**, in particular for 6, 10 and 30. What it certifies for every multiplier is $p\equiv\pm1\bmod 48048$, where $48048=720720/15$. Start the subsequent lifting from this smaller modulus. The checker uses the same congruence for $p$ and then squares its representative for the numerator. Negating the representative has no effect. All runs finish after adjoining primes 17 through 97. The sum of their binary floors is 97, so the resulting modulus exceeds $e^{61}$. This is too large for $p$ to be $1$ or $-1$ modulo it.

Run from the repository root with Python 3, SymPy and a C++17 compiler supporting 128-bit integers. Leave assertions enabled.

~~~sh
python3 dominoes/pell-plan.py > pell-plan.txt
g++ -O3 -std=c++17 dominoes/pell-second.cpp -o pell-second
./pell-second < pell-plan.txt
~~~

The program must print 98 rows and exit normally. It uses 60 as its logarithmic ceiling instead of the larger first-exponent bounds. This is a separate argument for exponent two. No assumption is made that passing the ordinary-prime check automatically handles a repeated prime.
