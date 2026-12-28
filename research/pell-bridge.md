# All pairs of distinct primes in the Sylvester–Pell square problem

**Proposed computer-assisted proof for independent review.** Ian Doxsee used Astra extensively for the mathematics, search, code, internal review and writing. We make no claim of priority. The [one-prime symmetry conjecture](pell-symmetry.md) remains open. The argument uses the conditions at both primes together.

Write $P_0=0$, $P_1=1$, $P_{i+2}=2P_{i+1}+P_i$ and $L_m=\prod_{d\mid m}P_{m/d}^{\mu(d)}$.

**Theorem.** For all distinct primes $p,q$ and all positive integers $a,b$, $L_{p^a q^b}$ is nonsquare. This concerns ordinary squares. A prime times a square is a separate problem.

~~~text
Prime pair                          Argument
2 and an odd prime                  Associated Pell quotients
One ±1 and one ±3 modulo eight      Weight rule
Both ±3 modulo eight                Matched levels, or Section 5 for 3
Both ±1 modulo eight                Sections 1–4

Main step for the last row
Pell square → invariance under 8 → five equations → period 9
           → invariance under 2 → impossible by Dedekind eta
~~~

* With one prime equal to 2, use the [prime-2 theorem](pell-two.md) or the [associated Pell proof](pell-companion.md) and [audit](pell-two-audit.md).
* For an odd pair from different rows of the partition $\{\pm1\},\{\pm3\}$ modulo eight, use the [weight rule](pell-weights.md). The weights are one and a power of two greater than one.
* If both primes are $\pm3$ modulo eight and neither is 3, use [the level-two calculation](pell-matched.md) in the equal-level proof. Section 5 handles the excluded prime 3.
* For the main argument take $p,q\equiv\pm1\bmod8$ and put $n=pq$.

## 1. A necessary system on the product of two projective lines

Use the integer $D(c,d)$ of the [doubling argument](pell-doubling.md) for pairs with $\gcd(c,d,n)=1$. Write $[c:d]$ for such a pair up to multiplying both coordinates by the same unit. Equivalently we have one projective point modulo each prime. A zero coordinate modulo just one prime is allowed.

Suppose a square occurs. The doubling note gives
$$
D(8c,d)\equiv D(c,d)\pmod4\quad\text{for every pair},\qquad
D(2c,d)\not\equiv D(c,d)\pmod4\quad\text{for some pair}.
$$
Form the bit
$$
j[c:d]=\frac{D(c,d)-D(c,2d)}2\bmod2.
$$
The numerator is even. In the unit case this follows from the formula for $D$ in Section 1 of that note, the crossing congruence and Gauss's lemma for the Jacobi symbol, since 2 is a square at both primes. When just one coordinate is a unit, the formulas there give the same conclusion, and when neither is a unit $D$ vanishes. Zero modulo $n$ in either coordinate gives zero as well. Interchange of coordinates preserves $D$, which also handles doubling the first coordinate.

The bit is nonzero somewhere by the doubling obstruction. Negating either coordinate preserves it because $D$ changes sign. Multiplication of either coordinate by 8 preserves it by the first equality. Telescoping gives
$$
j[c:d]+j[2c:d]+j[4c:d]=0.
\tag{1}
$$
Indeed $D(c,2d)=D(c/2,d)$ since 2 is a unit. Also $j[d:c]=j[2c:d]$ by symmetry of $D$ and reduction modulo two.

## 2. A four-term equation including nonunits

We claim
$$
j[a:b]+j[b:a]+j[a-b:b]+j[a-b:a]=0
\tag{2}
$$
when $\gcd(a,b,n)=1$ and none of $a,b,a-b$ is zero modulo $n$. The nonunit cases are important for the last step below.

For coordinates nonzero modulo $n$ put
$$
T(c,d)=\frac{(p-1)(q-1)}4+
\frac14\sum_{x\in(\mathbb Z/n)^\times}
\cot(\pi cx/n)\cot(\pi dx/n).
$$
We can replace $D$ by $T$ in the definition of $j$. To see this, consider the possibilities in turn.

* For $c,d$ units, removing nonunit summands from the ordinary cotangent sum gives $B_n(c/d)-B_p(c/d)-B_q(c/d)$ in the notation of the doubling note. In the comparison with $D$ the constant disappears on differencing, and the two coefficients that change do so by even numbers multiplying even differences.
* If $d$ is a unit and $c/d=pu\bmod n$ then $T(c,d)=pB_q(u)-B_q(pu)$. Indeed sum the second cotangent over all lifts of each nonzero residue $x$ modulo $q$, using $\sum_{k=0}^{p-1}\cot(z+k\pi/p)=p\cot(pz)$, then remove the lift divisible by $p$. The constants agree since $(p-1)(q-1)/4$ is the normalization. The difference from $D$ is $(p-1)B_q(pu)$, which again has zero difference modulo four on doubling. The same reasoning applies after exchanging the primes or the coordinates.
* If the two coordinates are divisible by different primes, the cotangent sum vanishes by separation, so $T$ is constant on doubling and $D=0$.

The [cotangent calculations for equation (4)](pell-dedekind.md#2-exact-relations-at-a-prime-level) apply to the sum defining $T$. They are pointwise identities followed only by permuting the summation set by multiplication by two. In particular for $c,d,c+d$ nonzero modulo $n$ they give
$$
\begin{aligned}
T(c,d)&=T(c+d,d)+T(c+d,c),\\
3T(c,d)&=T(c,2d)+T(d,2c)+T(c+d,2d)+T(c+d,2c).
\end{aligned}
$$
The added constant is one fourth the number of summands, just as in the prime calculation. Subtraction shows that the four differences defining the bits at $[c:d],[d:c],[c+d:d],[c+d:c]$ sum to zero before division by two. Take $c=a,d=-b$ and use invariance of the bits under negation. This proves (2).

## 3. Five equations give an additive recurrence

Use $j(a/b)$ to mean $j[a:b]$. This notation does not require inverting a nonunit. Write $K(a/b)=j(a/b)+j(b/a)$ and $w(t)=j(t/1)$, including $w(0)=0$. By (1) and interchange,
$$
j(2a/b)=j(b/a),\qquad j(a/(2b))=K(a/b).
\tag{3}
$$
For $t\not\equiv 0,\pm1\bmod n$ set $A=t$, $B=t-1$, $C=t+1$. Apply (2) at five pairs. We give the entire cancellation. Each right column entry equals zero, after applying (3) and ignoring minus signs. A single letter as argument means denominator 1.

| Pair | Sum of bits |
|---|---|
| $(C,2)$ | $j(1/C)+K(B)+j(B/C)$ |
| $(C,2A)$ | $j(A/C)+K(B/A)+j(B/C)$ |
| $(B,-1)$ | $K(B)+j(A)+j(A/B)$ |
| $(C,1)$ | $K(C)+j(A)+j(A/C)$ |
| $(A,1)$ | $K(A)+j(B)+j(B/A)$ |

For example $C-2A=-B$, so the second row begins with $j(C/(2A))+j(2A/C)=K(C/A)+j(C/A)=j(A/C)$. The remaining two terms are $j(B/(2A))+j(B/C)$. All pairs are valid since 2 is a unit and $A,B,C$ have pairwise differences that are units. No input or difference in (2) vanishes modulo $n$.

Adding and expanding $K$ leaves $j(B)+j(C)+K(A)=0$. Consequently
$$
w(t-1)+w(t+1)=w(t/2).
\tag{4}
$$
At zero use evenness. For $t=\pm1$, observe that
$$
T(1,1)=2T(1,2)=\frac{(p^2-1)(q^2-1)}{12}
$$
by the unit formula and the three-term identity. This is divisible by eight. Thus $w(1)=w(2)=0$, and $w(1/2)=K(1)=0$. These give (4) at both remaining positions.

## 4. A period of nine

Apply (4) at $t/2$, then at $t-2$ and $t+2$. This gives
$$
w(t/4)=w(t-3)+w(t-1)+w(t+1)+w(t+3).
$$
Equation (1) gives $w(t/4)+w(t/2)+w(t)=0$. Using (4) again leaves
$$
w(t-3)+w(t)+w(t+3)=0.
$$
Add the same relation at $t+3$ to get $w(t-3)=w(t+6)$. Thus 9 is a period. Since $3\nmid n$, this makes $w$ constant and hence zero.

This covers all pairs with second coordinate a unit. Interchange using $j[d:c]=j[2c:d]$ covers those with first coordinate a unit. When neither is a unit the bit vanishes by separation. This contradicts the [doubling obstruction](pell-doubling.md).

## 5. When one prime is 3 and the other is 3 or 5 modulo eight

Take $p=3$, $q>3$ prime with $q\equiv\pm3\bmod8$, and $n=3q$. Use **only** the cotangent sum $T$ from Section 2. Work modulo powers of two in the rationals with odd denominator. In particular $B_m(1)=(m^2-1)/12$ is allowed even at multiples of 3. Its differences at unit arguments are 2-integral by [the sum-of-squares identity](pell-dedekind.md#1-counting-crossings) with the factor $m$ odd.

Let $b_m(t)$ be the bit of the sign at $t$ and $e_m=[m\equiv\pm3\bmod8]$. For units $t$ the crossing identity gives
$$
B_m(32t)-B_m(4t)\equiv m(2b_m(t)+e_m-2[m\equiv3\bmod8])
\equiv 2b_m(t)+e_m\pmod4 .
$$
Also $B_m(2t)-B_m(t)\equiv e_m\bmod2$ by Gauss's lemma. This last identity follows by differencing the sum-of-squares formula and applying the parity rule for crossing counts.

Assume a square. Define $\lambda(a/b)$ to be 1 when both coordinates are units and 0 otherwise. For nonzero coordinates modulo $n$ we have
$$
T(8a,b)-T(a,b)\equiv 2\lambda(a/b)\pmod4.
$$
For two units use $T=B_n-B_p-B_q$ and $b_n=b_p+b_q\bmod2$ from the [sign identities](pell-symmetry.md), with $e_n=0$, $e_p=e_q=1$. If $a/b=pu$ and $b$ is a unit, use $T=pB_q(u)-B_q(pu)$. After rescaling the input by four the difference becomes $p-1+2(b_q(t)-b_q(pt))$. Multiplication by the signed $A_p$ preserves the sign and negation reverses it since $e_q=1$. Thus the difference is zero modulo four whether $p$ is 1 or 3 modulo four. This works with the primes exchanged. Exchange of coordinates works too since scaling one coordinate is equivalent to inverse scaling of the other. When neither is a unit, $T$ is constant by separation.

Now define $j(a/b)=(T(a,b)-T(a,2b))/2\bmod2$, with bit zero if a coordinate is zero modulo $n$. The division is legitimate by the doubling parities in each of the same formulas for $T$. Negation still preserves $j$, and (2) still holds by its cotangent proof. Equation (3) becomes
$$
j(2a/b)=j(b/a),\qquad j(a/(2b))=K(a/b)+\lambda(a/b).
$$
For the second equality telescope three differences as in (1), now obtaining $\lambda(a/b)$ in place of zero.

Repeat the five rows. The first row adds the corrections $\lambda(C)+\lambda(B)$ and the second adds $\lambda(C/A)+\lambda(B/A)$. The other three are unchanged. Write $l(t)=[\gcd(t,n)=1]$. Therefore
$$
w(t-1)+w(t+1)=w(t/2)+l(t)+(1+l(t))(l(t-1)+l(t+1)).
$$
We only need $t\equiv1\bmod3$. For these inputs the total correction is 1. Indeed if $l(t)=0$ then $q\mid t$, so $l(t-1)=0$ and $l(t+1)=1$. At $t=1$ the identity holds separately because $w(1)=w(2)=0$ by the value of $T(1,1)$ as before, while $w(1/2)=1$.

Sum over the $q$ positions $t\equiv1\bmod3$. The arguments $t+1$ and $t/2$ each run once through the class 2 modulo three, so those two sums cancel. The sum over $t-1$ is zero by pairing opposites and using $w(0)=0$. The $q$ corrections sum to one. This contradiction completes the last case.

## Reproduction and review

For Sections 1–5 the finite proof inputs are the [scaling](pell-symmetry.py) and [floor](pell-floors.py) checks. They depend on the [local reciprocity computations](pell-levels-local.py). The scaling calculation with multiplier 5 modulo eight is only needed here for Section 5. Run the scripts as documented in the linked notes. The [optional checker](pell-bridge.py) tests the four-term relation on the full projective product and checks the extra terms at 3 and performs small binary linear-algebra checks. The [path checker](pell-doubling.py) tests the analytic argument's rational path formula on examples. For the extension to odd indices with more prime divisors, see [the many-prime argument](pell-many.md). The finite checks cannot validate the full mathematical proof. The other branches at the start have their own proof dependencies.
