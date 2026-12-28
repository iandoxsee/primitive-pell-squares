# Audit of the indices with at most one odd prime divisor

*Internal audit using Astra extensively. This is a separate derivation within the project. External review is still pending.*

**Finding.** I found no gap in this part of the [proposed classification](../pell-classification.md). For $N>1$ with at most one odd prime divisor the only square is $L_7=13^2$. The argument below also gives a shorter verification for the associated Pell quotient. The original finite ranges and the reduced ranges both passed a [separate calculation](check-sparse.py).

The shortening comes from changing the two truncation parameters in [the coefficient argument](../pell-two.md). It covers **all $v\ge27$** without any direct search. For the remaining $v$, a smaller discriminant bound shortens the modular lifting. The argument still invokes Ljunggren's theorem, standard results about units and lattices, and explicit estimates of Bérczes, Evertse and Győry. This is an internal mathematical and computational review. It does not address indices with two or more distinct odd prime divisors.

| Finite work | Original ranges | Reduced ranges |
|---|---:|---:|
| Direct pairs $(v,q)$ | 230,400 | 0 |
| Starting congruence checks | 63 | 26 |
| Lifting stages | 9,387 | 1,326 |
| Minimum final modulus in bits | 1,244 | 354 |

## 1. Reduction and odd prime powers

Write $\alpha=1+\sqrt2$, $\beta=1-\sqrt2$ and $\alpha^n=X_n+P_n\sqrt2$. Then $X_n$ is odd by the recurrence, $X_n^2-2P_n^2=(-1)^n$, and $P_{2n}=2X_nP_n$. In the Möbius product only squarefree divisors contribute. Thus $L_1=1$, $L_{2^a}=2X_{2^{a-1}}$ for $a\ge1$, and for an odd prime $p$ and positive $a,b$,

$$
L_{p^b}=\frac{P_{p^b}}{P_{p^{b-1}}},\qquad
L_{2^ap^b}=\frac{X_{vp}}{X_v},\qquad v=2^{a-1}p^{b-1}.
$$

The pure powers of two have valuation one. At an odd prime, $P_p=y^2$ implies $X_p^2+1=2y^4$. [Ribenboim, §2.3](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf) states Ljunggren's result with the first coordinate doubled. Its positive solutions give $(X_p,y)=(1,1),(239,13)$, at indices 1 and 7. The sequence $X_n$ increases strictly for $n\ge1$.

For $b\ge2$ put $v=p^{b-1}$ and $x=X_v>1$. Dividing the difference of $p$th powers with root sum $2x$ and product $-1$ gives $4x^2+1$ for $p=3$, and $(8x^3+5x)^2-(x^2-1)$ for $p=7$. Both fall strictly between consecutive squares. For 7 the subtracted quantity is positive and less than $2(8x^3+5x)-1$.

The other odd prime powers and the small multipliers in the even branch admit the following common trace check. It verifies the sign convention in [the prime-power estimate](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#2-a-nonsquare-estimate-for-every-higher-odd-prime-power) and the constant term in [the associated Pell estimate](../pell-two.md#1-why-the-four-cases-suffice).

## 2. Trace check

Let $q$ be odd, $T=\alpha^v$, $\epsilon=(-1)^v$, $z=T^{-2}$ and $J=(q-1)/2$. For $X_{vq}/X_v$ take $\sigma=\epsilon$. For $P_{vq}/P_v$ with odd $v$ take $\sigma=1$. Each positive square root is

$$
y=T^J\sqrt{1+\sigma z^q}\,(1+\sigma z)^{-1/2}.
$$

Both quotients are integers by symmetric division of the corresponding sum or difference of powers. For the sum this uses odd $q$.

Assume $v\ge q\ge5$ and $q\ne7$. Put $c_i=(-\sigma)^i4^{-i}\binom{2i}{i}$ and $r=\lfloor J/2\rfloor$. Retain $0\le i\le r$ in the denominator expansion. Replace $T^k$ by $T^k+\epsilon^kT^{-k}=2X_{vk}$ for $k=J-2i>0$ and keep $1$ for $k=0$. The rational sum $A$ obtained this way satisfies

$$
|y-A|\le 2T^{J-2q}+\frac{2T^{-1}}{1-z}<4/T<4^{-r}.
$$

The numerator error uses $|\sqrt{1+\sigma z^q}-1|\le z^q$. The other errors sum the omitted terms and added conjugates in steps of two. The last strict inequality uses $4\cdot4^r\le4\cdot 2^{(q-1)/2}<2^q<T$.

The coefficient valuation drops by $1+\nu_2(i)$ at step $i$. Each positive trace adds one to the valuation and the constant adds zero. Therefore the last summand has uniquely lowest valuation. It is negative for $r\ge2$, and for $q=5$ the last term is a half-integer. Since $4^rA$ is integral, $y$ cannot be an integer.

For $X_{vq}/X_v$ with $v\ge27$ and $q=3,7$ put $D=2X_v>4$. The quotients are respectively

$$
D^2-3\epsilon,\qquad
H^2+7D^2/4-7\epsilon,\quad H=D^3-7\epsilon D/2.
$$

The first misses $D^2$ by three, less than either adjacent square gap. In the second $H$ is integral and $0<7D^2/4-7\epsilon<2H+1$. This finishes all odd powers and, in particular, all associated quotients for $v\ge27$ and odd $3\le q\le19$.

## 3. Shorter coefficient argument for every odd $q\ge21$ and $v\ge27$

Here $\sigma=\epsilon$. Set

$$
h=\lfloor(q-5)/16\rfloor,\quad S=4h,\quad n=J+6h+1.
$$

Then $h\ge1$, $16h+5\le q\le16h+19$, $n\le14h+10$, $n-S-J=2h+1$ and $q-n\ge2h+2$. Also $z<2^{-67}$ since $\alpha^4=17+12\sqrt2>32$.

Suppose $y$ is integral. For $n-S\le m\le n$ take

$$
E_m=y(T^{2m-J}+\epsilon^J T^{J-2m})
   -c_m-\sum_{i=1}^m c_{m-i}(T^{2i}+T^{-2i}).
$$

Both parentheses are integral traces, so $4^n E_m$ is integral. The first product with $y$ starts with $z^{-m}(1+\epsilon z)^{-1/2}$ after removing the numerator square root. Its nonpositive powers cancel exactly. Consequently

$$
E_m=\sum_{\ell=1}^{2h}(c_{m+\ell}-c_{m-\ell})z^\ell+R_m,
\quad
|R_m|\le2z^{q-m}+2z^{m-J}+2z^{2h+1}/(1-z)<6z^{2h+1}.
$$

Here the second error covers the conjugate in the first trace. The two tails use $|c_i|\le1$.

Let $F=1+\epsilon x$, $U=F^{-1/2}$, $\theta=x\,d/dx$, and define

$$
B(t)=\binom{t+2h}{3h}\binom{2h-t}{h},\qquad
\mathcal D=F^{S-1/2} B(\theta) F^{1/2}.
$$

On the integers from $-2h$ through $2h$, $B$ has value one at $h$ and zero elsewhere. The operator sends $x^t U$ to $B(t)x^tF^{S-1/2}$. The row giving its coefficient at $x^n$ only uses positions $n-S,\ldots,n$, with denominators dividing $4^S$ and sum of absolute weights at most $2^{25h+n}$. To verify these assertions expand $B(t)=\sum_i b_i\binom ti$ by differences. On $0\le t\le S$ the binomial tops, after negative-top reflection, are at most $6h$ and $3h$. Hence the integers $b_i$ have modulus at most $2^{9h+i}\le2^{13h}$. By the product rule the terms of the operator are

$$
b_i\binom{1/2}{j}\epsilon^j x^jF^{S-j}\binom\theta{i-j},
\qquad 0\le j\le i\le S.
$$

The polynomial factor has degree $S$ and coefficient norm at most $2^S$. The half-binomial has modulus at most one and denominator dividing $4^j$ by $F^{1/2}=FU$. The diagonal binomials have nonnegative top at most $n$ and modulus at most $2^n$. Finally $(S+1)^2\le2^{2S}$, giving the stated bound.

Apply this row to the $E_m$ to get $W$. Their truncated parts are coefficients of $\sum_{\ell=1}^{2h}z^\ell(x^{-\ell}-x^\ell)U$. Only the negative summand at $\ell=h$ survives, giving

$$
4^{n+S}W\in\mathbb Z,\quad
|W+z^hg|<6\cdot 2^{25h+n} z^{2h+1},
\qquad g=[x^{n-h}]F^{S-1/2}.
$$

The nonintegral exponent gives $g\ne0$. The identity $F^{S-1/2}=F^S U$ gives $2^{-2n}\le |g|\le2^S$. Dividing the error by $z^h$ gives less than $2^{-2n}$ because

$$
3+25h+3n\le67h+33<67(h+1).
$$

Thus $W\ne0$. Yet $|W|<z^h(2^S+1)<4^{-n-S}$ since $2n+3S+1\le40h+21\le61h<67h$. This contradicts integrality after scaling.

The original parameters $h=\lceil q/64\rceil$, $n=\lceil3q/5\rceil$ for $q\ge1024$ and $v\ge64$ also work. In fact $n-S-J\ge2h+1$, $q-n\ge2h+2$, $h\le q/60$, $n\le0.601q$. The same coarse row bound suffices since $z<2^{-160}$, $3+25h+3n<160(h+1)$ and $2n+3S+1<160h$. This bypasses rounded exponential estimates in the original calculation.

## 4. Checking the logarithmic bound and reducing it for $1\le v\le26$

Follow [the companion proof, §§2–3](../pell-companion.md#2-a-bounded-degree-field-for-small-v). Suppose $X_N=X_v y^2$ where $N=vq$, $q$ is odd and at least three. Let $K=\mathbb Q(i,\sqrt2)$, $w=1+\epsilon\alpha^{-2N}=2X_v y^2\alpha^{-N}$ and $F=K(\sqrt w)$. The field is totally imaginary of degree $d=4$ or $8$. When the extension is quadratic, $\sqrt{2X_v\alpha^{-N}}$ is an integral generator over $K$. Its order has relative discriminant ideal $(8X_v)$ since $\alpha$ is a unit. Using $|\Delta_K|=256$ and the tower formula gives

$$
|\Delta_F|\le256^2(8X_v)^4=2^{28}X_v^4<e^{128}
$$

for $v\le26$, including the trivial extension. This uses $X_v<\alpha^v$, $\log\alpha<1$, $\log2<0.7$. The same bound with $e^{320}$ holds through 63.

Put $u=1+\sqrt w$ with the positive square root at the chosen place. Its product with $1-\sqrt w$ is a unit, so $u$ is a unit. At any embedding both factors have absolute value at most $3\alpha^N$, and their product has modulus at least $\alpha^{-2N}$. Hence $|\log|\tau(u)||\le4N$. At the chosen place $0<|u/2-1|<\alpha^{-2N}/2$.

I used [Bérczes, Evertse and Győry, arXiv:1301.7168v1](https://arxiv.org/pdf/1301.7168v1), Lemmas 3.5 and 3.9 and Proposition 3.10. Here are the details of the constants.

* With $s=d/2-1\le3$, use ordinary log moduli from one embedding of each complex pair, dropping the last coordinate. The unit lattice determinant is $R=2^{-s}R_F\le e^{64}128^8$ by Lemma 3.5. The factor $2^{-s}$ accounts for the complex-place normalization.
* Let $b_j$ be successive minima for the sup norm, achieved by units $\eta_j$ with independent vectors. Minkowski's second theorem gives $\prod b_j\le R$. Their sublattice has determinant $IR\le s!\prod b_j$, so index $I\le6$. Consequently $u^I=\xi\prod\eta_j^{m_j}$ with $\xi$ torsion. Cramer's rule gives $|m_j|\le4Ns!\prod_{i\ne j} b_i/R\le4Ns!/b_j$.
* The omitted logarithm is minus the sum of the others. Thus $h(\eta_j)\le s b_j$ for absolute logarithmic height. Lemma 3.9 gives $h(\eta_j)\ge8^{-4}$, and each height is at least the proposition's floor $m(d)$ since the individual degree is at most $d$. Thus $B=\max(3,I,|m_j|:1\le j\le s)$ satisfies $\log B\le\log N+20$.
* Apply Proposition 3.10 to $\Lambda=\xi\,2^{-I}\prod\eta_j^{m_j}-1=(u/2)^I-1$. It cannot vanish since a unit cannot have $I$th power $2^I$. The height factors for $\xi$ and 2 are at most one. The full product is at most $8^3R$. There are at most five bases and the infinite-place multiplier is $2/\log2$. The proposition bounds $2\log|\Lambda|$ at this complex place.

Weakening the resulting lower bound gives

$$
\log|\Lambda|>-36(128e)^{17}(\log8)^2\,8^3e^{64}128^8\log B
>-e^{225}(\log N+20).
$$

The log of the coefficient is below $4+17\cdot6+6+9+64+8\cdot5=225$. On the other side $|(1+t)^I-1|\le I|t|e^{I|t|}$ at $t=u/2-1$ gives

$$
\log|\Lambda|<\log3-2N\log\alpha+3\alpha^{-2N}<-N.
$$

The last inequality holds at $N=3$ and improves thereafter. Since $N/(\log N+20)$ is increasing and $e^{10}>255$, we have $q\le N<e^{235}$. For the original range through 63, replacing $e^{64}128^8$ by $e^{160}320^8$ gives a log coefficient below 329, validating the draft's weaker $e^{620}$ cutoff.

## 5. Finite verification

Run either calculation with Python 3.10 or newer and assertions enabled.

~~~sh
python3 check-sparse.py --short
python3 check-sparse.py
~~~

A square quotient makes $X_vX_{vq}$ an integer square. A negative character rules this out. Zero is always retained. For the original direct range $64\le v<q<1024$ with odd $q$, the script uses recurrence tables modulo primes through 157, ending each table at the return of $(X_n,X_{n+1})$ to $(1,1)$. There are $\sum_{j=1}^{480}(2j-1)=230400$ pairs.

The starting calculation uses the same tables for selected primes under 200,000. The actual period must divide $55440v$. All odd classes modulo 55440 outside the desired conclusion are eliminated. The conclusion is $q\equiv1\bmod M$ for odd $v$ and $q\equiv\pm1\bmod M$ for even $v$, with $M=27720$ except $M=13860$ for $v=16$. Since $X_{-n}=(-1)^n X_n$, we can choose $Q=\pm q$ with $Q\equiv1\bmod M$ while preserving $X_{vQ}$.

For a new prime $r\nmid M$ and even $k\mid M$ consider $a_t=X_{v+vkt}$. The step $vk$ is even, so the exact recurrence is

$$
a_{t+2}=2X_{vk}a_{t+1}-a_t.
$$

The new script checks directly modulo each trial prime $p$ that $(a_r,a_{r+1})$ equals $(a_0,a_1)$ or its negative, permitting the latter only when $-1$ is a square. The recurrence is reversible. Thus the character repeats for every integer $t$, including negative ones. If $\delta=(Q-1)\bmod r$ then $t\equiv \delta k^{-1}\bmod r$. Every nonzero $\delta$ is eliminated, including $\delta=-1$. Consequently $Q\equiv1\bmod Mr$. The candidate primes are selected as in the draft, but the period checks require no splitting rule. Sieve primality and the final modulus comparison use exact integer arithmetic.

For $v\le26$, the 51 primes from 13 through 263 give minimum modulus greater than $2^{350}>e^{235}+1$. For $v\le63$, the 149 primes from 13 through 900 give minimum modulus greater than $2^{1200}>e^{620}+1$. Either calculation in its respective range forces $Q=1$, contradicting $q\ge3$.

## 6. Code review of the original checks

Both original Python scripts passed. Both C++ checks passed with undefined-behavior sanitization and assertions enabled. From the directory containing this report the runs can be repeated as follows.

~~~sh
python3 ../pell-two.py
python3 ../pell-companion.py
for src in pell-two-audit pell-companion-replay
do
    g++ -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all \
        "../$src.cpp" -o "/tmp/$src"
    "/tmp/$src"
done
~~~

* [pell-two.py](../pell-two.py) uses binary powering of $1+\sqrt2$. Its general loop visits all odd multipliers, including composites. The additional counts were 1,558 small cases, 30,792 small-multiplier base cases and 150 operator identities. The operator samples are diagnostics.
* [pell-companion.py](../pell-companion.py) uses $X_{2j+1}=2X_jX_{j+1}-(-1)^j$ together with doubling. Split primes have period dividing $p-1$. For inert primes Frobenius exchanges the roots, giving period dividing $2(p+1)$. At $p\equiv1\bmod8$, the two half-period powers have the same sign, a square modulo $p$. The trial-divisor list extends beyond $\sqrt{40000000}$. The optional [C++ replay](../pell-companion-replay.cpp) uses floating-point logs for its final size check. Both Python calculations check the product exactly.
* [pell-two-audit.cpp](../pell-two-audit.cpp) permits odd composite moduli. Its period condition $\alpha^T=A+B\sqrt2$ with $B=0$ and Jacobi symbol $(A/d)=1$ modulo $d$ is sufficient by multiplicativity. A Jacobi value $-1$ excludes a square. The lift removes the difference $kt\bmod r$, so witnesses obtained for different $k$ refer to the same residue variable. Its factor list computes divisibility modulo $k$ exactly, and summing the individual floor binary logs gives a valid lower bound. In both C++ programs the largest trial modulus is below $40{,}000{,}000$. The quadratic products are bounded by three times its square, within signed 64-bit range, and the index products are below $300{,}000{,}000$.

The finite calculations verify the congruences. The trace, operator and logarithm arguments are needed to pass from those finite checks to the unrestricted result.
