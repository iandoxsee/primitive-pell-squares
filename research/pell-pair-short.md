# Prime pairs via one system of equations

**Proposed alternative proof for independent review.** Ian Doxsee used Astra extensively in finding, checking and writing this argument. It uses the [Pell sign test](pell-symmetry.md), the [crossing identity](pell-dedekind.md) and the [two-prime eta obstruction](pell-eta-pair.md). The sign and floor arguments have finite proof checks. No priority claim is made.

**Theorem.** For distinct primes $p,q$ and positive exponents $a,b$, $L_{p^a q^b}$ is nonsquare. If one prime is two, use the [associated Pell quotient theorem](pell-companion.md). Below take $p<q$ odd and $n=pq$. All odd pairs are treated directly, including those involving 3.

~~~text
A square at pᵃqᵇ
     ↓ eightfold change in a cotangent sum
Five equations on the product of two projective lines
     ↓
Zero correction                  Nonzero correction
A period of nine                 An impossible sum of local bits
     ↓
The eta obstruction
~~~

## 1. The signs

Put $e(m)=[m\equiv\pm3\bmod8]$, $R=e(p)e(q)$ and $B_m(x)=m s(x,m)+(m-1)/4$ for the ordinary Dedekind sum. All rational congruences allow odd denominators. For $m=p,q,n$ and unit $t$, the [crossing identity](pell-dedekind.md#1-counting-crossings) gives, with $f_m$ the bit of the ordinary Pell sign,
$$
\begin{aligned}
B_m(32t)-B_m(4t)
&\equiv m\big(2f_m(t)+e(m)-2[m\equiv3\bmod8]\big)
\equiv 2f_m(t)+e(m)\pmod4,\\
B_m(2t)-B_m(t)&\equiv e(m)\pmod2,\qquad
f_m(-t)=f_m(t)+e(m)\pmod2.
\end{aligned}
$$
The doubling parity uses Gauss's lemma for the Jacobi symbol. Negation complements the crossing counts.

Suppose $L_{p^a q^b}$ is square. By the [sign reduction](pell-symmetry.md), $f_n=f_p+f_q$ modulo two, and $f_q(A_p t)=f_q(t)$ with $A_p=\pm p\equiv1\bmod4$. The same holds with the primes exchanged.

## 2. A four-term equation including nonunits

Use projective pairs $[c:d]$, abbreviated $c/d$, with $\gcd(c,d,n)=1$ up to multiplying both coordinates by the same unit. Use the cotangent sum
$$
T(c,d)=\frac{(p-1)(q-1)}4+\frac14\sum_{x\bmod n}^{*}
\cot(\pi cx/n)\cot(\pi dx/n)
$$
over units when neither entry is zero modulo $n$, extending it by its constant term when one entry is zero. Write $\lambda(c/d)=[\gcd(cd,n)=1]$. Then
$$
T(8c,d)-T(c,d)\equiv 2R\lambda(c/d)\pmod4.
$$

* For $c,d$ units, $T=B_n(c/d)-B_p(c/d)-B_q(c/d)$ by removing the nonunit summands in the cotangent formula for $B_n$. Use Section 1 with $4t=c/d$. The sign bits cancel, leaving $e(n)-e(p)-e(q)=-2R$.
* For $d$ a unit and $c/d=pu$ with $u$ a unit modulo $q$, we have $T=pB_q(u)-B_q(pu)$. Sum the second cotangent over all lifts of each nonzero residue modulo $q$, using $\sum_{k=0}^{p-1}\cot(z+k\pi/p)=p\cot(pz)$, then remove the lift divisible by $p$. With $4t=u$ the change is $2(f_q(t)-f_q(pt))+(p-1)e(q)$. This vanishes by the signed multiplier property and the negation rule, whether $A_p=p$ or $-p$. One may exchange the primes.
* For a unit $c$ use symmetry and common scaling. If neither entry is a unit, the cotangent sum is zero by separation.

By the same formulas and the doubling parity, $T(c,d)-T(c,2d)$ is even. Put $j(c/d)=(T(c,d)-T(c,2d))/2\bmod2$. This bit is unchanged by negating either coordinate, since the nonconstant part changes sign. By symmetry and telescoping,
$$
j(d/c)=j(2c/d),\qquad
j(c/d)+j(2c/d)+j(4c/d)=R\lambda(c/d).
\tag{1}
$$
Also $j(0)=j(1)=j(2)=0$ where a single entry denotes denominator 1. Indeed $T(1,1)=2T(1,2)=(p^2-1)(q^2-1)/12$ is divisible by 16.

For $c,d,c+d$ nonzero modulo $n$, the [pointwise cotangent identities](pell-dedekind.md#2-exact-relations-at-a-prime-level) give
$$
\begin{aligned}
T(c,d)&=T(c+d,d)+T(c+d,c),\\
3T(c,d)&=T(c,2d)+T(d,2c)+T(c+d,2d)+T(c+d,2c).
\end{aligned}
$$
These use only that doubling permutes the units and that the normalizing constant is one fourth their number. Subtract the second identity from the sum of the first right side and $2T(c,d)$. Using negation to replace $d$ by $-d$, this gives
$$
j(c/d)+j(d/c)+j((c-d)/d)+j((c-d)/c)=0
\tag{2}
$$
for $c,d,c-d$ nonzero modulo $n$.

## 3. Five rows

Let $t\ne0,1,-1\bmod n$, $A=t$, $B=t-1$, $C=t+1$, and $K(c/d)=j(c/d)+j(d/c)$. Then (1) gives
$$
j(c/(2d))=K(c/d)+R\lambda(c/d).
$$
The following table applies (2). The coordinates and differences are nonzero modulo $n$ and the pairs are valid since $2$ is a unit and $A,B,C$ have pairwise unit differences.

| Pair | Sum equal to zero |
|---|---|
| $(C,2)$ | $j(1/C)+K(B)+j(B/C)+R(\lambda(C)+\lambda(B))$ |
| $(C,2A)$ | $j(A/C)+K(B/A)+j(B/C)+R(\lambda(C/A)+\lambda(B/A))$ |
| $(B,-1)$ | $K(B)+j(A)+j(A/B)$ |
| $(C,1)$ | $K(C)+j(A)+j(A/C)$ |
| $(A,1)$ | $K(A)+j(B)+j(B/A)$ |

Adding gives $j(B)+j(C)+K(A)=R(1+\lambda(A))(\lambda(B)+\lambda(C))$.

Set $W(t)=j(t)$, $\rho(t)=[\gcd(t,n)=1]$. On functions modulo $n$ in bits let $U$ shift the argument by one, $P=U+U^{-1}$, and $(SW)(t)=W(t/2)$. Write
$$
\sigma=(1+\rho)P\rho,\qquad H=\rho+\sigma
$$
using pointwise multiplication for $\sigma$. Its support is precisely the four positions $(0,\pm1),(\pm1,0)$ in the two prime coordinates. The table sum and (1) give
$$
PW=SW+RH,\qquad (1+S+S^2)W=R\rho.
\tag{3}
$$
At zero the first formula holds by evenness, and at $\pm1$ it follows from $W(1)=W(2)=0$ and $W(1/2)=R$.

## 4. A period of nine when $R=0$

In this case $PW=SW$. Since $P^2S=SP$, we have $P^3W=S^2W$. Hence $(1+P+P^3)W=0$, or $(1+U^3+U^{-3})W=0$. Multiplication by $U^3(1+U^3)$ shows that nine is a period. Since $n$ is squarefree, $\gcd(9,n)$ divides three. The values at $0,1,-1$ all vanish, so $W=0$ everywhere. Interchange and separation show $j=0$ on every projective pair. This contradicts the [two-prime eta obstruction](pell-eta-pair.md).

## 5. An impossible local pattern when $R=1$

Equation (3) gives $S^3W=W$ since $S\rho=\rho$. Applying $S$ and $S^3$ respectively to the first equation of (3) and using $P^2S=SP$ gives
$$
(1+P+P^3)W=G=(1+P^2)H+SH+\rho,\qquad
(P^8+P)W=H+S^3H.
$$
Let $Q=P^5+P^3+P^2+P$. Since $Q(1+P+P^3)=P^8+P$, the two equations imply
$$
0=QG+H+S^3H=Q(1+P^2)H+QS\sigma+\sigma+S^3\sigma.
\tag{4}
$$
Here $Q$ sums shifts by $\pm2,\pm5$, and $Q(1+P^2)$ sums shifts by $\pm2,\pm3,\pm4,\pm5,\pm7$.

Take $t\equiv0\bmod q$, $t\equiv x\bmod p$. If $q\ge11$, none of the ten shifts in the first term lands at $0,1,-1\bmod q$. Hence that term adds the ten indicators $[x+i=0\bmod p]$ for those shifts $i$, since it sums an even number of complements. In $QS\sigma$ only shifts $\pm2$ can contribute, and they cancel exactly the two indicators for these shifts. Finally $\sigma+S^3\sigma$ contributes the four indicators for $\pm1,\pm8$. Thus (4) says the number of offsets
$$
i\in\{\pm1,\pm3,\pm4,\pm5,\pm7,\pm8\},\qquad x+i\equiv0\pmod p
$$
is even. Choose $x=1$ for $p=3$ or $p\ge11$ and $x=2$ for $p=5$. The counts are respectively five, one and three, all odd.

The only other possibility is $n=15$. At $t=10$ the four terms on the right in (4) are $1,0,1,1$ respectively. Again the sum is odd. This completes the proof.

## 6. Checks

Run **python3 pell-pair-short.py** with assertions enabled. The [optional checker](pell-pair-short.py) covers 10,805 affine positions across all 45 pairs of odd primes through 31. It compares the eightfold change with the floor signs on units, checks the five-row cancellation using the actual corrections at each position, and verifies the operator identity and the local contradiction for $R=1$. These checks do not replace the proof computations in the [sign reduction](pell-symmetry.md) or [floor proof](pell-floors.md).
