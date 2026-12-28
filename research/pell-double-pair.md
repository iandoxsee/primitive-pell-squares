# Twice an odd number with two distinct prime divisors

**Proposed proof for independent review.** Ian Doxsee used Astra extensively for the discovery, checking and writing. This note builds on the [companion signs](pell-xsign.md), [five equations for twice an odd index](pell-double-odd.md), [cotangent identities](pell-bridge.md), and [Dedekind eta obstruction](pell-doubling.md). Some inputs have computer-assisted proofs with finite checks. We make no claim of priority.

**Theorem.** For odd primes $p<q$ and positive integers $a,b$, the primitive Pell factor $L_{2p^a q^b}$ is square if and only if $2p^a q^b=30$.

~~~text
The two primes modulo eight                  Argument
At least one in {1,7}                       Period ten and the eta obstruction
Both in {3,5}, larger prime at least 11      An impossible local pattern
3 and 5                                      Three elementary residue tests
~~~

Section 4 below treats the last line. For the first two lines put $n=pq$, work with rational congruences allowing odd denominators and suppose $L_{2p^a q^b}$ is square.

## 1. The bit that changes under multiplication by four

Let $e(m)=[m\equiv\pm3\bmod8]$ for odd $m$, and $R=e(p)e(q)$. Use the companion sign bits $f'_m(t)$ from the [sign formula](pell-xsign.md). They are unchanged by negation. Equations (1) and (2) of that note give
$$
\begin{aligned}
f'_n(t)&=f'_p(t)+f'_q(t)\pmod2,\\
2f'_m(t)&\equiv J_m(32t)+J_m(8t)+g(m)\pmod4
\qquad (\gcd(t,m)=1),\\
B_m(x)&=m s(x,m)+(m-1)/4,\qquad J_m(x)=B_m(x)-B_m(x/2),\\
g(m)&=(m^2-1)/24-e(m).
\end{aligned}
$$
Here $s$ is the ordinary Dedekind sum and $J_m(x)\equiv e(m)\bmod2$. Substituting the signed multiple $A_p t$ in the first equality and using scaling gives $f'_q(pt)=f'_q(t)$, and similarly $f'_p(qt)=f'_p(t)$. Each $g(m)$ is even, and
$$
g(n)-g(p)-g(q)\equiv2R\pmod4.
$$
Indeed $(p^2-1)(q^2-1)/24$ vanishes modulo four and $e(n)=e(p)+e(q)-2R$.

Use the cotangent sum $T(c,d)$ of [Section 2 of the bridge](pell-bridge.md#2-a-four-term-equation-including-nonunits) on pairs with $\gcd(c,d,n)=1$. As there, write $c/d$ for projective coordinates, even when $d$ is a nonunit. Define
$$
j(c/d)=\frac{T(c,d)-T(c,2d)}2\pmod2,
\qquad \lambda(c/d)=[\gcd(cd,n)=1],
$$
setting $j$ to zero if either coordinate vanishes modulo $n$. We claim
$$
j(4c/d)=j(c/d)+R\lambda(c/d).
\tag{1}
$$

* When both entries are units, set $x=c/d$. Then $T=B_n(x)-B_p(x)-B_q(x)$, so $2j$ comes from the same combination of the $J_m$. This is even by their parities. Adding the combinations at $x$ and $4x$ and using $8t=x$ gives (1) by cancellation of the three sign bits and the formula for $g$.
* When $d$ is a unit and $c/d=pu$ with $u$ a unit modulo $q$, the [cotangent lift formula](pell-bridge.md#2-a-four-term-equation-including-nonunits) gives $T=pB_q(u)-B_q(pu)$. Thus $2j$ comes from $pJ_q(u)-J_q(pu)$, again even. Adding the expressions at $u$ and $4u$ gives zero modulo four since $f'_q(pt)=f'_q(t)$, $p$ is odd and $g(q)$ even. Interchange the primes for the other case.
* If neither entry is a unit, $T$ is constant by separation and $j=0$. Interchanging the coordinates handles all remaining positions, because $T$ is symmetric and invariant under common unit scaling. In particular $j(d/c)=j(2c/d)$.

Negation of either entry preserves $j$. Also $j(1)=j(2)=0$, since $T(1,1)=2T(1,2)=(p^2-1)(q^2-1)/12$ is divisible by 16.

## 2. How the correction enters the five equations

Put $K(c/d)=j(c/d)+j(d/c)$ and write $j(c)=j(c/1)$. As in the [cotangent calculation](pell-bridge.md#2-a-four-term-equation-including-nonunits), for nonzero coordinates and nonzero difference modulo $n$,
$$
K(c/d)+j((c-d)/d)+j((c-d)/c)=0.
$$
For $t\ne0,1,-1\bmod n$ set $A=t,B=t-1,C=t+1$. Apply this identity at
$$
(C,2),\quad(C,2A),\quad(B,-1),\quad(C,1),\quad(A,-1).
$$
Every coordinate and difference is nonzero and the pairs are valid since the three residues have pairwise unit differences. These are the five rows of [Section 3 for twice an odd index](pell-double-odd.md#3-five-equations-and-a-period-of-ten), with
$$
j(c/(2d))=j(d/c)+R\lambda(c/d)
$$
by (1). Thus the first two rows gain respectively $R(\lambda(C)+\lambda(B))$ and $R(\lambda(C/A)+\lambda(B/A))$. Here $\lambda(C)$ abbreviates $\lambda(C/1)$. The other three rows are unchanged. Adding gives
$$
j(B)+j(C)+K(A)=R(1+\lambda(A))(\lambda(B)+\lambda(C)).
$$

On functions modulo $n$ over the two-element field let $U$ shift the argument by one, $P=U+U^{-1}$ and $(S W)(t)=W(t/2)$. Define
$$
W(t)=j(t),\qquad \rho(t)=[\gcd(t,n)=1],\qquad
\sigma=(1+\rho)P\rho,\qquad H=\rho+\sigma,
$$
with pointwise multiplication in the definition of $\sigma$. Thus $\sigma$ is supported on the four Chinese remainder positions $(0,\pm1),(\pm1,0)$ modulo $(p,q)$. Since $K(A)=W(t)+W(t/2)+R\rho(t)$, the last identity and (1) become
$$
(1+P)W=SW+RH,\qquad S^2W=W+R\rho.
\tag{2}
$$
These hold also at zero by evenness and at $\pm1$ by $W(1)=W(2)=0$, $W(1/2)=R$.

## 3. The two possibilities for the correction

We have $P^2S=SP$ by direct evaluation. Apply $S$ to the first equation in (2), then substitute both equations to obtain
$$
L W=R G,\qquad L=P+P^2+P^3,\qquad G=(1+P^2)H+SH+\rho.
\tag{3}
$$

**At least one prime is $1$ or $7$ modulo eight.** Here $R=0$. Multiplying $L$ by $U^3$ gives $(1+U)(1+U^5)$, a divisor of $1+U^{10}$. Hence $W$ has period ten. Since $n$ is odd, $\gcd(n,10)$ divides five. The values at $0,\pm1,\pm2$ vanish, so $W$ is identically zero. Interchange of coordinates and separation give $j=0$ on every projective pair. This contradicts the [two-prime eta obstruction](pell-eta-pair.md).

**Both primes are $3$ or $5$ modulo eight.** Here $R=1$ and we may assume $q\ge11$. Apply $S^2$ to the first equation in (2). Using $P^4 S^2=S^2 P$, $S\rho=\rho$ and both equations gives
$$
(P^4+P)W=H+S^2 H+P^4\rho.
$$
But $P^4+P=(1+P)L$. Substituting (3) eliminates $W$:
$$
(1+P)G+H+S^2 H+P^4\rho=0.
\tag{4}
$$

Evaluate at any $t\equiv5\bmod q$. Every term involving $\sigma$ vanishes there. Indeed these terms arise from $\sigma(t+i)$ for $|i|\le3$, $\sigma((t+i)/2)$ for $|i|\le1$, or $\sigma(t/4)$. A nonzero term would force $t\bmod q$ to lie among $0,\pm1,\ldots,\pm4$. Therefore (4) reduces to
$$
(1+P+P^2+P^3+P^4)\rho(t)=0.
$$
Expanding gives the sum of $\rho(t+i)$ over $i=0,\pm2,\pm3,\pm4$. At all seven positions the $q$-component is a unit. Choose $t$ modulo $p$ independently as follows.

| Smaller prime | $t\bmod p$ | Offsets among the seven giving zero |
|---|---|---|
| 3 | 1 | $2,-4$ |
| 5 | 2 | $-2,3$ |
| At least 11 | 5 | None |

The remaining number of ones is odd in each row. This contradicts (4) for the stated range.

## 4. The exceptional pair 3 and 5

Write $w=3^{a-1}5^{b-1}$. If $w=1$ then $L_{30}=X_{15}/(X_3X_5)=31^2$. Otherwise a square requires $X_w X_{3w} X_{5w} X_{15w}$ to be square by Möbius inversion. Generate all residues of $w$ modulo 840 by starting with 3 and 5 and closing under multiplication by 3 and 5. This gives 30 classes. At each prime $281,13,83$ we have $X_{840}=X_{841}=1$ modulo the prime, so the recurrence repeats with period dividing 840. Test the product by Euler's criterion, discarding only nonzero nonsquares. These primes successively exclude 22, 7 and 1 of the remaining classes, exhausting them. The function **check_pair_3_5** in the [verifier](pell-double-pair.py) implements this finite proof step.

## 5. Checks

Run **python3 pell-double-pair.py** with assertions enabled. In addition to the required check in Section 4, the [checker](pell-double-pair.py) compares the change in $j$ on multiplication by four with companion sign bits calculated by the shifted floor formula at 1,223 affine positions across seven moduli. It also checks the five four-term identities where applicable, the full corrected recurrence at $n=15$, the three choices of contradiction position and the comparison with sawtooth doubling when both primes are $1$ or $7$ modulo eight. These arithmetic checks are separate from the proof inputs in the linked notes.
