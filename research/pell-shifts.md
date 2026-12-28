# A sum-of-divisors bound for primitive Pell squares

**Proposed theorem for independent review.** Let $N$ be the odd part of $\operatorname{rad}(m)$, with at least two prime factors. Put

$$
v=m/\operatorname{rad}(m),\qquad
d=\sum_{a\mid N,\ a<N}a,\qquad K=2^{\omega(N)}.
$$

We claim $L_m$ is not a square if

$$
N\ge1500d,\qquad v\ge1.58d,\qquad
\text{either } d\ge10^6 \text{ or } (K=4,\ d\ge20000).
$$

Here $L_m$ is the [primitive Pell factor](pell-result.md). In particular let $p,q$ be distinct primes at least 10001. Then $N=pq$ gives $d=p+q+1$. This rules out:

* $m=4p^2q$ whenever $p\ge4q$,
* $m=8p^2q$ whenever $p\ge q$,
* every $m$ with the same odd radical and $v\ge1.58(p+q+1)$.

For example the second family has $v=4p$. If $p,q$ are comparable, $v$ can be much smaller than the quadratic bound in the [paired trace proof](pell-next.md). The case $m=p^2q$ still lies below this new threshold. We used Astra extensively. We have not determined priority.

~~~text
Assume a square
     ↓
Trace errors have bounded denominators
     ↓
Differentiate in the variable X + 1/X to cancel h error terms
     ↓
A long interval of outputs must vanish
     ↓
The product rule forces vanishing at lower derivative orders
     ↓
A square-root series with nonzero coefficients would have a zero
~~~

## 1. A sparse series and an exact identity

Write $\alpha=1+\sqrt2$, $Q=\alpha^{2v}$, $z=1/Q$, $x=Q+1/Q$, $J=\varphi(N)/4$. The last two quantities are integers. Set $\sigma=(-1)^v$ for odd $m$ and $\sigma=-(-1)^v$ for even $m$. By the cyclotomic identity and $\Phi_{2N}(X)=\Phi_N(-X)$,

$$
\sqrt{L_m}=Q^J H(z),\qquad
H(X)=\sqrt{\Phi_N(\sigma X)}=\sum_{n\ge0}c_n X^n.
$$

Indeed $L_m=\Phi_m(\alpha,1-\sqrt2)$ in homogeneous notation, and $(1-\sqrt2)/\alpha=-\alpha^{-2}$. All series powers here have constant term one. Define

$$
G(X)=\prod_{a\mid N,\ a<N}(1-(\sigma X)^a),\qquad
U(X)=\prod_{a\mid N,\ a<N}(1-(\sigma X)^a)^{\mu(N/a)/2}.
$$

Then $\deg G=d$, and $H=(1-(\sigma X)^N)^{1/2}U$, so the series agree through degree $N-1$. Also $4^n c_n$ is integral by the square-root binomial expansion, and $|c_n|\le(n+1)^K$ by the product for $H$.

Suppose the square root is an integer $y$. Put $t=X+X^{-1}$, $A=X-X^{-1}$ and $\theta=X\,d/dX$. Define $E(X)=\sum_{n\ge0}E_n X^n$ by

$$
E_n=y(Q^{n-J}+Q^{J-n})-c_n-\sum_{i=1}^n c_{n-i}(Q^i+Q^{-i}).
$$

Each $4^n E_n$ is integral, since the paired powers have integral trace. We will use two different properties of these errors.

First, with negative $c$ subscripts interpreted as zero,

$$
E_n=\sum_{l\ge1}(c_{n+l}-c_{n-l})z^l+H(z)z^{n-2J}.
$$

Second, at every index $1\le n\le N-2$ we have the **exact** coefficient equality

$$
[X^n](t-x)E=[X^n]A U.
$$

Indeed the trace of the $y$ term satisfies the order-two recurrence with trace $x$, while the series for the subtracted terms is $H(X)(1-X^2)/(1-xX+X^2)$. The replacement of $H$ by $U$ at the indicated indices uses the agreement through degree $N-1$.

## 2. Differentiating the antisymmetric shifts

Take

$$
h=\left\lfloor\frac{N}{2(d+10)}\right\rfloor,\qquad
D=A^{-1}\theta,\qquad R_j(V)=(2G A^2)^j A U\, D^j\left(\frac{V}{A U}\right).
$$

These are formal Laurent operations at $X=0$. We have $Dt=1$. In particular the operator $R_h$ kills

$$
V=\sum_{l=1}^h z^l (X^{-l}-X^l)U(X)
$$

exactly, because $(X^l-X^{-l})/A$ is a polynomial in $t$ of degree $l-1$. At each $2J+h+1\le n\le N-h-1$ the coefficient of $V$ equals the first $h$ terms in the expansion of $E_n$.

For locality and integrality put $B_j=R_j(V)$ for a general input $V$ and let $B_0=V$. The product rule gives

$$
B_{j+1}=2GA\,\theta B_j-
\left(2j A\theta G+2(2j+1)G\theta A+2GA\,\frac{\theta U}{U}\right)B_j.
$$

Here $\theta G,\theta A,\theta U$ inside the parentheses mean derivatives of the indicated factors alone. In particular

$$
2G\frac{\theta U}{U}
=\sum_{a\mid N,\ a<N}\mu(N/a)\left(-a(\sigma X)^a\right)
  \prod_{b\mid N,\ b<N,\ b\ne a}(1-(\sigma X)^b)
$$

is integral. One step uses Laurent polynomial coefficients supported in $[-1,d+1]$, a subset of $[-2,d+2]$. Thus $[X^k]R_h(V)$ is an integer linear combination of input coefficients at indices in

$$
[k-(d+2)h,\ k+2h].
$$

## 3. A forced zero interval

Take the interval of integer indices

$$
I=[2J+h+1+(d+2)h,\ N-h-1-2h].
$$

Its length in integers is $N-2J-(d+6)h-1\ge4h-1$ since $2J\le N/2$. Throughout this interval the entire input window lies in the range from Section 2.

We give bounds for the row sum. For a Laurent polynomial write $\|\cdot\|_1$ for its absolute coefficient sum. Then $\|G\|_1\le2^K$, $\|\theta G\|_1\le d\,2^K$, $\|2G\theta U/U\|_1\le d\,2^K$ and $\|A\|_1=\|\theta A\|_1=2$. At any needed intermediate index, $\theta B_j$ multiplies the coefficient by at most $N$ in magnitude. Since $hd\le N/2$, the row in each step has sum at most $40N\,2^K$ in absolute values. Hence the full row sum is at most $(40N\,2^K)^h$.

The discarded part of $E_n$ in the input window has absolute value at most $6(3N)^K z^{h+1}$. Indeed the first omitted coefficient is bounded by $2(N+h+2)^K$ and the successive majorants $2(N+l+1)^K z^l$ decrease by a ratio below $1/2$, since $K\le N$ and $z<e^{-1.762v}$. Also $|H(z)|<2$ by the product majorant $\prod_{a\ge1}(1-z^a)^{-1}$, and $n-2J\ge h+1$.

For clarity, the numerical estimates used below are

$$
h\ge0.499N/d,\qquad \log(40N)+K\log2\le0.0025d,\qquad
\log6+K\log(3N)\le0.0005dh .
$$

For the first use $d\ge20000$ and $d/N\le1/1500$. For the others use $N\le d^2$, since a proper divisor is at least $\sqrt N$. For $K=4$ substitute $d=20000$, $h\ge748$ and use monotonicity of $(\log d)/d$. For $d\ge10^6$ we have $K\le3N^{1/4}\le3\sqrt d$ by retaining only factors above one in $\prod_{p\mid N}2/p^{1/4}$, at $3,5,7,11,13$. Substitute $d=10^6$, $h\ge748$ and use the decrease of $(\log d)/\sqrt d$.

Applying the row to $E-V$ gives, for $k\in I$,

$$
|[X^k]R_h(E)|\le \exp(0.003dh)z^{h+1}<4^{-N}.
$$

Indeed $(1.762\cdot1.58-0.003)\cdot0.499>\log4$. Multiplication by $4^N$ gives an integer, so $R_h(E)$ vanishes throughout $I$.

## 4. Why the zeros are impossible

The last step uses the exact identity from Section 1 instead of estimating the first surviving coefficient. Write

$$
W_j=(2G A^2)^h A U\,D^j(E/(A U))
=(2G A^2)^{h-j}R_j(E),\qquad 0\le j\le h.
$$

The common multiplier is crucial. The product rule gives

$$
(2GA^2)^{h-j}R_j((t-x)E)=(t-x)W_j+jW_{j-1}
\qquad (1\le j\le h).
$$

At indices in $I$ the left side equals zero. Indeed the operator has support in $[-2h,(d+2)h]$ in shifts of the input powers. Thus one can replace $(t-x)E$ by $AU$ there and $D^j(1)=0$ for $j\ge1$. Since $W_h=R_h(E)$ vanishes on $I$, this relation forces $W_{h-1}$ to vanish on the interval with one index removed at each end. Descending to $W_0$ leaves at least $2h-1>2$ consecutive zeros.

At any interior index of these zeros, $(t-x)W_0$ therefore vanishes. But by the exact identity its coefficient there is that of

$$
2^h A^{2h+1} G^h U .
$$

This is impossible. The coefficients $u_n=[X^n]U$ have strictly decreasing 2-adic valuations $-n-v_2(n!)$. Indeed $U^2$ is an integral series with linear coefficient $\pm1$ since $N$ is squarefree. In the expansion of $(1+(U^2-1))^{1/2}$ the term of binomial index $n$ has uniquely lowest valuation in degree $n$. The Laurent polynomial $A^{2h+1}G^h$ has integral coefficients and its *lowest* power has coefficient $-1$. At any nonnegative output index the coefficient involving the highest $u_n$ therefore has uniquely lowest valuation. In particular the displayed series has no zero at the required index. This contradiction proves the claimed bound.

### Scope

The key comparison is the degree $d$ of the product over proper divisors against $N$, which controls how many derivatives fit in the interval. More generally the numerical constant $1.58$ can be replaced by any fixed $c>(\log4)/\log(1+\sqrt2)$ when $d$ and $N/d$ are both sufficiently large, because $h\sim N/(2d)$ and the logarithmic costs in Section 3 are $o(dh)$. This does not lower the threshold far enough for general $p^2q$. For two primes very different in size the [paired traces](pell-next.md) may give a better bound.

## 5. A refinement in the unbalanced two-prime case

For distinct odd primes $p,q$, set $f=q-1$. A separate adjustment to the [paired trace proof](pell-next.md) rules out $m=p^2q$ whenever

$$
f\ge10^6,\qquad p\ge0.79 f^2.
$$

To verify this, use **the notation of that proof** with $r=q$, $v=p$ and $d=2$. Then $L\ge0.39f$. Change only the retained index to $h=L-\lfloor L/1000\rfloor$. All its row, shift, determinant and tail estimates still apply since $11L/12\le h\le L$. The sharper numerical comparisons are

$$
B\le f^2(L+1/2)+13fL\le1.002 f^2h,
\qquad
(d+11)SA\le 13(f+2)L(1+\log f)\le0.0002 f^2 h.
$$

The last inequality follows by substituting $f=10^6$ and using monotonicity. The lower bound on the retained term still beats the tail since $(L+1-h)(-\log z)\ge0.001 h\cdot 1.762\cdot0.79 f^2>(d+12)SA$. The entire row output is strictly smaller than $4^{-B}$ since $1.762\cdot0.79-0.0002>1.002\log4$. This proves the refinement. Likewise for any fixed $c>(\log4)/(2\log(1+\sqrt2))$, choose $\epsilon>0$ with $2c(1-\epsilon)\log(1+\sqrt2)>\log4$ and $\epsilon<1/12$. Using $h=L-\lfloor\epsilon L\rfloor$ proves the analogous exclusion for $p\ge c f^2$ and all sufficiently large $f$. Indeed $B/(f^2 h)\le1/(1-\epsilon)+o(1)$ and $(d+12)SA/(f^2h)=o(1)$ uniformly in that range.

## Exact coefficient checks

Run the [replay program](pell-shifts-test.py) from the repository root with Python 3 and SymPy.

~~~sh
python3 dominoes/pell-shifts-test.py
~~~

Eight small cases check both signs, orders 2 through 4, and 322 output indices in total. The test builds $H$ from the full cyclotomic polynomial and uses rational arithmetic to check the trace recurrence, cancellation of the truncated shift sum, the product-rule identities for every derivative order, and the final nonzero coefficients. It uses an arbitrary trace amplitude for the exact identities. The examples check the algebra and lie outside the large-parameter hypotheses.
