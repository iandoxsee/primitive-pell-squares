# Paired traces give a quadratic bound for primitive Pell squares

**Proposed theorem for independent review.** Suppose $\operatorname{rad}(m)=rp$ where $p$ is an odd prime, $r>2$ is squarefree and $p\nmid r$. Put $v=m/(rp)$, $f=\varphi(r)$ and $d=2^{\omega(r)}$, the number of divisors of $r$. We claim

$$
f\ge 10000,\qquad (d+11)(1+\log f)\le 0.018 f,\qquad
v\ge f^2
\quad\Longrightarrow\quad L_m\text{ is not a square}.
$$

Here $L_m$ is the [primitive Pell factor](pell-result.md). The first two conditions hold for every $f\ge10^6$ and for prime $r\ge10001$. Indeed $d\le5 f^{1/3}$ by multiplying $2/(q-1)^{1/3}$ over the primes $q\mid r$ and retaining only factors above one, at $2,3,5,7$. The bounds follow by substitution and monotonicity.

For example **$L_{p q^3}$ cannot be square for any prime $q\ge10001$ and any other odd prime $p$**. Neither the ratio $p/q$ nor the size of $p$ is restricted. The earlier [uniform proof](pell-support.md) required $v\ge10^6 r^8$. We use Astra extensively in this investigation. No priority claim is intended.

~~~text
          0                  J                  2J
          |------------------|-------------------|
                 n                       2J−n
                 ↓                         ↓
           direct terms             reflected terms
                 |                         |
                 +----same list of shifts--+
                              |
                 retain one shift at a time
                              |
             two outputs cancel the unknown coefficient
~~~

## 1. A pair of trace approximations

Set $\alpha=1+\sqrt2$, $Q=\alpha^{2v}$, $z=1/Q$, $\tau=(-1)^v$, $J=f(p-1)/4$, an integer. The polynomial $F(X)=\Phi_r(\tau X)$ is reciprocal and monic of even degree $f$, with constant coefficient one and linear coefficient $\pm1$. By the homogeneous cyclotomic identity,

$$
\sqrt{L_m}=Q^J H(z),\qquad
H(X)=\sqrt{F(X^p)/F(X)}=\sum_{i\ge0}c_i X^i .
$$

Indeed $\Phi_m(X)=\Phi_{rp}(X^v)$, $\Phi_{rp}(X)=\Phi_r(X^p)/\Phi_r(X)$, and the Pell ratio $(1-\sqrt2)/(1+\sqrt2)$ equals $-\alpha^{-2}$. The branches of all formal powers used here have constant term one. Assume the square root is an integer $y$.

The denominators of $c_i$ divide $4^i$, since $H^2$ is an integer polynomial with constant term one. The valuations $v_2(c_i)=-i-v_2(i!)$ strictly decrease. In the binomial expansion the term with index $i$ is the unique term of least valuation, because the linear coefficient of $H^2$ is $\pm1$. The same facts hold for $b_i=[X^i]F^{1/2}$.

When $p<4(f+10)+1$, the [single trace argument](pell-prime.md#extending-the-prime-to-arbitrary-powers) suffices with its constants before rounding. To spell this out, truncate $Q^J H(z)$ through index $J$ and add $c_iQ^{i-J}$ for $i<J$. This is a rational number at distance at least $4^{-J}$ from every integer, by the valuations above and the integral traces $Q^j+Q^{-j}$. For $\rho=9/10$ one has $\sum|c_i|\rho^i<e^{16}$ by majorizing the cyclotomic product for $H$ by $\prod_{j\ge1}(1-\rho^j)^{-1}$. The logarithm of the latter is at most $\pi^2/(6\log(1/\rho))$. The total error is at most $2e^{16}\rho^{-J-1}/Q<4^{-J}$ since $J\le f(f+10)$ and $v\ge f^2$. This is impossible.

Now suppose $p\ge4(f+10)+1$. For $0\le n\le2J$ write $n'=2J-n$ and set

$$
C_n=c_n+\sum_{i=1}^n c_{n-i}(Q^i+Q^{-i}),\qquad
E_n=y(Q^{n-J}+Q^{J-n})-C_n-C_{n'}.
$$

Thus $4^{\max(n,n')}E_n$ is integral. With $c_i=0$ at negative indices,

$$
E_n=\sum_{l\ge1}(c_{n+l}-c_{n-l}+c_{n'+l}-c_{n'-l})z^l.
$$

The equality uses both terms in the trace of the assumed integer square root. The two halves now have exactly the same form.

## 2. Parameter choices

Write

$$
L=\left\lfloor\frac{p-1}{2(f+10)}\right\rfloor\ge2,\quad
h=L-\lfloor L/12\rfloor,\quad S=(f+2)L-1,\quad A=1+\log f,\quad M=fp.
$$

We will combine entries $E_n$ using integer rows of length $fS+1$. Take two consecutive integers $j,k=j+1$ on either side of $(J+fS/2+h)/p$, taking the floor and its successor. For $i=j,k$ put $N_i=pi-h$. Then

$$
|N_i-J-fS/2|\le p,\qquad
B=J+fS/2+p\le2J.
$$

Indeed $p\le2(f+10)(L+1)\le4fL$ and $J-fS/2\ge4fL+f/2$. Thus $[N_i-fS,N_i]\subseteq[0,2J]$, every input index and its reflection are at most $B$, and $0\le j<k\le f/2$ since $h<p$. We also have

$$
B\le f^2(L+1/2)+13 fL
   \le f^2h(1.25+15/f).
$$

For the last inequality $(L+1/2)/h\le1.25$ follows directly for $2\le L<12$, and from $h\ge11L/12$ for $L\ge12$.

Let $E_n^*$ be the sum through $l=L$ in the expansion of $E_n$. The product formula for $F$ has $d$ factors $(1-(\tau X)^a)^{\pm1}$. Binomial coefficients with exponent $\pm1/2$ have magnitude at most one. Consequently $|c_u|\le(u+1)^{2d}$, and $|b_u|\le(u+1)^d$. In particular

$$
|E_n-E_n^*|\le8(M+L+2)^{2d}z^{L+1}\le e^{SA}z^{L+1}.
$$

For the first bound the successive ratios of the majorants $(M+l+1)^{2d}z^l$ are at most $e^{2d/M}z<1/2$. For the second use $M+L+2\le5 f^2 L$, $S\ge fL$, $d\le5f^{1/3}$.

## 3. Why the reflected shifts coincide

Put $U_\mu=X^\mu F(X)^{-1/2}$ expanded at zero. The direct part of $E_n^*$ is the coefficient of $X^n$ in

$$
V(X)=\sum_{l=1}^{L}z^l\sum_{a=0}^{f/2} b_a
       (U_{pa-l}-U_{pa+l}).
$$

Indeed $n+l\le 2J+L<p(f/2+1)$, so no higher $a$ contributes. The reflected part is the coefficient of $X^n$ in $X^{2J}V(1/X)$, expanded at infinity. Keep these two expansions separate.

For either expansion use the [integer-valued operator](pell-support.md#3-an-integer-valued-polynomial-instead-of-a-product-of-unnormalized-differences)

$$
\mathcal B_P V=4^S F^{S-1/2}P(\theta)(F^{1/2}V),\qquad
\theta=X\,d/dX.
$$

At infinity use $F(X)^{1/2}=X^{f/2}F(1/X)^{1/2}$. The operator is the same polynomial differential operator at both ends, as shown in Section 4. In particular a single finite row acts on the sum of the coefficients.

On a direct term $U_\mu$ the output is $4^S P(\mu) X^\mu F^{S-1/2}$. On a reflected term $X^{2J}U_\mu(1/X)$ the formula at infinity is identical with $\mu$ replaced by

$$
2J+f/2-\mu=pf/2-\mu .
$$

The shift set $\{pa\pm l:0\le a\le f/2,\ 1\le l\le L\}$ is invariant under this reflection. It has $S+1$ distinct integers because $2L<p$.

For $i=j,k$ choose a degree $S$ polynomial $P_i$ vanishing at every shift except $N_i=pi-h$. Begin with the intervals $[pa-L,pa-1]$ and $[pa+1,pa+L]$ for each $a$. Delete $N_i$, splitting its interval in two. Over the remaining nonempty intervals with starting points $u$ and lengths $b$, multiply $\binom{Y-u}{b}$. This product is integer-valued on all integers and $P_i(N_i)\ne0$.

Apply its row at $N_i$ to $E^*$, obtaining

$$
4^S P_i(N_i) z^h A_i,\qquad
A_i=b_i-b_{f/2-i}G,\qquad
G=[X^{fS-f/2}]F(X)^{S-1/2}\quad\text{at zero}.
$$

The direct coefficient is the constant term one after removing $X^{N_i}$. The reflected coefficient is the constant term of $F^{S-1/2}$ at infinity, equal to $G$ by reciprocity. Its minus sign comes from the reflected shift $p(f/2-i)+h$.

The same $G$ occurs twice. Therefore

$$
A_j b_{f/2-k}-A_k b_{f/2-j}
=b_j b_{f/2-k}-b_k b_{f/2-j}\ne0.
$$

The two factors of the second product have strictly lower 2-adic valuations than the respective factors of the first. The absolute value of this determinant is at least $4^{-f}$ since the indices in each product sum to at most $f$. By $|b_a|\le(f+1)^d$ for $a\le f/2$, at least one $|A_i|\ge4^{-f}/(2(f+1)^d)\ge e^{-SA}$. No bound from below on the high coefficient $G$ is required.

## 4. Finite integer rows and their size

Write $P=P_i$. The Newton expansion

$$
P(\theta)=\sum_{k=0}^S\Delta^kP(0)\, X^k\partial^{[k]},
\qquad \partial^{[k]}=(d/dX)^k/k!
$$

has integral coefficients in the divided derivative basis. By the product rule the remaining polynomial factors are

$$
D_a=4^S F^{S-1/2}\partial^{[a]}F^{1/2}
=4^S\sum_{b=0}^a\binom{1/2}b F^{S-b}
       [Y^a](F(X+Y)-F(X))^b .
$$

They are integral and have degree at most $fS-a$. This identity follows by Taylor expansion with either choice of local square root, provided the two half powers are consistent. The term $X^k D_a\partial^{[k-a]}$ at $N_i$ therefore takes input indices only in $[N_i-fS,N_i]$. On these nonnegative input indices all the divided derivative multipliers are integers.

We give explicit real bounds so the dependence on the size of $p$ is clear. Use $\|\cdot\|_1$ for absolute coefficient sum.

* For $0\le u\le S$, every numerator factor in $P(u)$ has magnitude at most $M$. The factorials in the denominator give
  $|P(u)|\le L 2^L (eM/L)^{S+1}\le e^{4SA}$.
  Indeed before the deletion there are $f+2$ intervals of length $L$. Splitting one replaces $L!$ by $(L-h)!(h-1)!$, losing at most $L2^L$. Use $M/L\le4 f^2$. Thus $|\Delta^k P(0)|\le e^{5SA}$.
* Divided derivatives on the input contribute at most $(eM/S)^S\le e^{2SA}$ since $fL\le S\le M$ and $\binom{M}{u}\le(eM/u)^u$ for $1\le u\le S$.
* The product formula truncated at degree $f$ gives $\|F\|_1\le(f+1)^d$. The coefficient of $Y^a$ in $F(X+Y)$ has norm at most $\|F\|_1\binom fa$. In the expression for $D_a$ one may bound the coefficient in the $b$th power by $\|F\|_1^b\binom{fb}a$. Consequently
  $\|D_a\|_1\le 4^S(S+1)\|F\|_1^S(ef)^S\le e^{(d+2)SA}$.

Allowing $(S+1)^2\le e^{SA}$ terms, the absolute row sum is at most $e^{(d+10)SA}$.

## 5. Contradiction and applications

Choose the row with $|A_i|\ge e^{-SA}$. Let $W$ be its output on $E$. The truncated output has magnitude at least $e^{-SA}z^h$, and the error is at most $e^{(d+11)SA}z^{L+1}$. Also $|E_n|\le e^{SA}z$ by the same tail bound starting at one. For a sharper upper bound on $W$, apply the row to the tail **starting at $h$**. All orders $l<h$ are killed separately because neither their direct nor reflected shifts equal $N_i$. Thus $|W|\le e^{(d+11)SA}z^h$.

The assumptions give $(d+11)SA\le0.020 f^2h$ using $S\le(f+2)L$ and $L/h\le12/11$. Since $L+1-h\ge h/12$ and $-\log z=2v\log\alpha>1.762 f^2$, the error is strictly below the lower bound on the truncated output. Moreover

$$
0<|W|\le \exp((0.020-1.762)f^2h)<4^{-B},
$$

using $\log4<1.387$ and $B\le f^2h(1.25+15/f)$. But $4^B W$ is an integer since $B$ is integral and the row has integer entries. This contradiction proves the bound.

**Two unrestricted primes.** There are effectively only finitely many squares $L_{p^a q^b}$ for distinct primes with $a,b\ge1$ and $a+b\ge4$. If one prime is below 10001, use [finiteness on fixed support plus one prime](pell-support.md#6-finiteness). If both exponents are at least two and the primes are large, $v\ge pq$ and the single trace argument applies since $v\ge\varphi(pq)/4$. Otherwise choose as $r$ the prime with exponent at least three. Then $v\ge r^2$, as required. This leaves $pq$ and $p^2q$ open.

**A fixed set and two extra primes.** Fix a finite set of primes $S_0$. If there are exactly two primes outside it and at least one of them occurs to exponent at least four, then again only effectively finitely many squares occur. Indeed take that prime $q$ in $r=q r_0$, where $r_0$ is the product of the primes from $S_0$ occurring in the index. Then $v\ge q^3$ dominates $\varphi(qr_0)^2$ for all sufficiently large $q$, uniformly over the finitely many $r_0$. Bounded $q$ and the possibility that the other prime is 2 are covered by the earlier one-extra-prime theorem.

**Exact coefficient check.** Run the [regression program](pell-next-test.py) with Python 3 and SymPy from the repository root.

~~~sh
python3 dominoes/pell-next-test.py
~~~

It uses the full $\Phi_{rp}$ to generate the input series and direct convolution to construct each row. Ten small cases check both signs, both halves of the trace, vanishing beyond the asserted row length and the determinant identity, including a case with $h<L$. These cases check the algebra only. They lie outside the large-parameter hypotheses.

## 6. Real Lehmer ratios with unit product

Use the [Lehmer notation](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/lucas-density.md#1-statement) $D=A-4Q$, $|Q|=1$ and $AD>0$. Define $Q'=\operatorname{sgn}(A)Q$ and

$$
\lambda=\frac{\sqrt{|A|}+\sqrt{|A|-4Q'}}2>1.
$$

The same conclusion holds for the absolute value of the homogeneous cyclotomic factor $C_m$ in that note. More precisely, retain the assumptions on $r,p,f,d$ above and replace the lower bound on $v$ by

$$
v\log\lambda\ \ge\ f^2\log(1+\sqrt2).
$$

Then $|C_m|$ is not a square. This includes the Fibonacci sequence with $v\ge2f^2$. In fact $\lambda^2+\lambda^{-2}=|A|-2Q'$ is an integer at least 3, so $\lambda\ge(1+\sqrt5)/2$.

To see this, when $A<0$ multiply both roots by $-i$ to make them real. By homogeneity this leaves the absolute value unchanged. After a possible interchange and simultaneous negation the roots are $\lambda,Q'/\lambda$. At these real roots the factor is positive by pairing the conjugate roots of unity. In Sections 1–5 replace the **trace base** there denoted $Q$ by $\lambda^{2v}$, and $\tau$ by $(Q')^v$. Every required sum $\lambda^{2vi}+\lambda^{-2vi}$ is integral by the recurrence with trace $|A|-2Q'$ and determinant one. The same series for the positive square root follows from $\varphi(m)=4vJ$. The only numerical requirement on the trace base is that its logarithm exceed $1.762 f^2$, guaranteed by the new inequality. No claim for nonunit root products is made by this argument.
