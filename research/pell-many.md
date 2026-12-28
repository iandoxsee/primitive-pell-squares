# An obstruction for every odd index with at least three prime divisors

**Proposed proof for independent review.** Ian Doxsee used Astra extensively in discovering the argument, auditing it, coding the checks and writing this note. It uses the computer-assisted [Pell sign reduction](pell-symmetry.md) and [floor formula](pell-floors.md), the [crossing identity](pell-dedekind.md), and the [Dedekind eta obstruction](pell-doubling.md). In particular, the sign and floor proofs include finite checks needed for this argument. We make no claim of priority.

**Theorem.** Let $N$ be a positive odd integer with at least three distinct prime divisors. Then the primitive Pell factor
$$
L_N=\prod_{d\mid N} P_{N/d}^{\mu(d)}
$$
is nonsquare. Arbitrary positive exponents and the prime 3 are allowed.

~~~text
A hypothetical square at N
    ↓ remove exponents by scaling the sign list
All projective positions agree after multiplication by eight
    ↓ a five-equation identity forces an additive period of nine
All projective positions agree after multiplication by two
    ↓ the eta obstruction
Contradiction
~~~

The new issue with three or more primes is that a projective position can have **neither** coordinate a unit and still contribute a nonzero sum. The reduction below brings even those positions into one affine chart.

## 1. Two sums on projective positions

Set $n=\operatorname{rad}(N)$, $k=\omega(n)\ge3$ and $f=\varphi(n)$. All congruences of rationals are in $\mathbb Z_{(2)}$, so odd denominators are allowed. In particular the factor 3 in a Dedekind sum denominator is harmless.

Take a pair $(c,d)$ with $\gcd(c,d,n)=1$, and identify pairs related by multiplication by a common unit modulo $n$. Use $((x))=\{x\}-1/2$ and $K(x)=\cot(\pi x)$ at nonintegers, setting both functions to zero at integers. Define
$$
\begin{aligned}
D(c,d)&=n\sum_{x\bmod n}^{*} ((cx/n))((dx/n)),\\
T(c,d)&=\frac f4+\frac14\sum_{x\bmod n}^{*} K(cx/n)K(dx/n),
\end{aligned}
$$
where stars denote summation over units. Write
$$
a=\gcd(c,n),\quad b=\gcd(d,n),\quad w=n/(ab),\quad
c=au,\quad d=bv\pmod n
$$
with $u,v$ units modulo $n$. Such lifts exist since $n$ is squarefree. The factors $a,b,w$ are pairwise coprime. For $A\mid a,B\mid b,m\mid w$ set
$$
t_{AB}=\frac{(a/A)u}{(b/B)v}\pmod w,\qquad
\lambda_{ABm}=\mu(n/(ABm)).
$$
Use $s(t,m)$ for the ordinary Dedekind sum, with $s(t,1)=0$. Then
$$
D(c,d)=n\sum_{A,B,m}\lambda_{ABm}s(t_{AB},m),\qquad
T(c,d)=\frac f4+\sum_{A,B,m}\lambda_{ABm}ABm\,s(t_{AB},m).
\tag{1}
$$

Indeed, inclusion-exclusion replaces the unit restriction by summing over all $x$ modulo each $ABm\mid n$ with weight $\lambda_{ABm}$ and that new denominator. For a fixed residue $x$ modulo $m$, the two arguments of the sawtooths become
$$
\frac{(a/A)u x}{Bm},\qquad \frac{(b/B)v x}{Am}.
$$
Their lifts are independent by the Chinese remainder theorem and their respective numerators have unit multipliers modulo $Bm,Am$. Summing each sawtooth over the lifts gives one sawtooth at denominator $m$. For $K$ the corresponding sums acquire factors $B,A$ by the cotangent multiplication formula, valid also at integral arguments with our zero convention by pairing opposite residues. The cotangent expression for $s$ now gives (1).

For odd $m$, write $B_m(t)=m s(t,m)+(m-1)/4$. These values are 2-integral by $B_m(1)=(m^2-1)/12$ and the [sum-of-squares identity](pell-dedekind.md#1-counting-crossings). Formula (1) gives 2-integrality of $D,T$ since $4\mid f$. Explicitly the constant in $D$ when written using $B_m$ is
$$
-\frac14\sum_{A,B,m}\lambda_{ABm}\frac nm(m-1)
$$
which vanishes for $ab>1$ and equals $\mu(n) f/4$ otherwise. For $T$ the constant is $\tfrac14(f-\sum\lambda_{ABm}AB(m-1))$, equal to zero if $w>1$ and $f/4$ if $w=1$.

There is a useful simplification. Choose $y$ a unit modulo $n$ satisfying $y=u/(bv)\bmod w$, taking any unit if $w=1$. Replacing $B$ by $b/B$ in the divisor sum gives
$$
D(au,bv)=\mu(b)D(ab y,1).
\tag{2}
$$
In fact the terms on the right with divisor $A(b/B)$ of $ab$ have argument $(a/A)B y=t_{AB}\bmod w$. This identity applies even when neither coordinate is a unit, and doubling $d$ replaces $y$ by $y/2$.

## 2. The square hypothesis implies invariance under eight

Let $f_m(t)$ be the bit of $F_m(t)$, equal to one at a negative sign. Write $\chi_d(m)=\left(\frac{d}{m}\right)$ for the Jacobi symbol. Put
$$
\epsilon(m)=\frac{1-\chi_2(m)}2,\qquad
\ell(m)=\frac{1-\chi_{-1}(m)}2.
$$
Both bits are additive modulo two on products. For units $t$ the [crossing formula](pell-dedekind.md#1-counting-crossings) gives
$$
\begin{aligned}
m\big(B_m(32t)-B_m(4t)\big)
&\equiv 2 f_m(t)+h(m)\pmod4,\\
h(m)&=\epsilon(m)-2[m\equiv3\bmod8]
=\frac{\chi_{-1}(m)-\chi_{-2}(m)}2,\\
f_m(-t)&=f_m(t)+\epsilon(m)\pmod2.
\end{aligned}
\tag{3}
$$
The last line follows by replacing each crossing count by its complement. All formulas include $m=1$ with both bits zero.

We repeatedly use the following cancellation. In a sum over all subsets of $k$ primes, a polynomial of degree less than $k$ in the membership bits has even sum modulo two. Each monomial omits some variable and thus occurs an even number of times.

Suppose $L_N$ is square. First take the chart $d=1$, so $b=1$, $w=n/a$. By (1) and (3),
$$
D(8au,1)-D(au,1)
\equiv n\sum_{A\mid a,m\mid w}\mu(n/(Am))
\big(2 f_m((a/A)u/4)+h(m)\big)\pmod4,
\tag{4}
$$
since $m^2\equiv1\bmod4$. The sum of $h(m)$ vanishes if $a>1$ by summing over $A$. If $a=1$, each character $\chi$ in its expression gives
$$
\sum_{m\mid n}\mu(n/m)\chi(m)=\prod_{p\mid n}(\chi(p)-1),
$$
divisible by $2^k$, sufficient even after division by two.

Write $A_s=(-1)^{\ell(s)}s$ for a signed odd integer, distinguished by its subscript from the divisor $A$. The [sign reduction and scaling](pell-symmetry.md#3-proof-of-the-reduction), evaluated at the integer $A_a z$ for $z\equiv u/4\bmod n$, give
$$
0=\sum_{A\mid a,m\mid w} f_{Am}(A_a z)
=\sum_{A\mid a,m\mid w} f_m(A_{a/A}z)\pmod2.
$$
By (3) removing the signs changes this by $\sum_{A,m}\ell(a/A)\epsilon(m)$, a sum of degree at most two in the $k$ divisor bits. Hence the sign contribution to (4) vanishes as well. Using (2) gives
$$
D(8c,d)\equiv D(c,d)\pmod4
\tag{5}
$$
on every projective position.

## 3. The bit for doubling

Write $\Delta D(c,d)=D(c,d)-D(c,2d)$ and similarly for $T$. For a unit $t$ we have
$$
B_m(t)-B_m(t/2)\equiv\epsilon(m)\pmod2
$$
by the crossing identity and Gauss's lemma for the Jacobi symbol. From (1), $\Delta D$ is even since $\sum_{A,B,m}\epsilon(m)=0\bmod2$. Moreover
$$
\frac{\Delta D-\Delta T}2
\equiv\sum_{A,B,m}\frac{n/m-AB}2\epsilon(m)
\equiv\sum_{A,B,m}\ell(n/(ABm))\epsilon(m)=0\pmod2.
$$
Indeed $AB$ is odd and the last sum has degree at most two in the divisor bits. Consequently
$$
j[c:d]=\frac{\Delta D(c,d)}2=\frac{\Delta T(c,d)}2\pmod2
$$
is a well-defined bit. It is zero when either coordinate vanishes modulo $n$. By (2) we have $j[au:bv]=j[ab y:1]$.

By symmetry of $D$, negation of a coordinate, projective scaling and (5),
$$
j[-c:d]=j[c:d],\qquad
j[d:c]=j[2c:d],\qquad j[8c:d]=j[c:d].
$$
Telescoping and (5) give
$$
j[c:d]+j[2c:d]+j[4c:d]=0.
$$
For $c,d,c-d$ nonzero modulo $n$, the cotangent argument of [Section 2 of the bridge](pell-bridge.md#2-a-four-term-equation-including-nonunits) gives
$$
j[c:d]+j[d:c]+j[c-d:d]+j[c-d:c]=0.
$$
It applies because the three arguments times a unit are still nonzero modulo $n$, the constant in $T$ is one fourth of the number of summands, and doubling permutes the units.

Finally $j[1:1]=0$. Indeed $B_m(2)=B_m(1)/2$ for odd $m>1$ by the cotangent three-term relation at 1, and both vanish for $m=1$. Thus
$$
D(1,1)-D(1,2)=\frac n{24}\sum_{m\mid n}\mu(n/m)(m-1/m)
=\frac{f(n-\mu(n))}{24}.
$$
This is zero modulo four. If $16\mid f$, the extra even factor suffices. Otherwise $v_2(f)=3$, which here forces three primes all congruent to 3 modulo four, so $n\equiv\mu(n)\bmod4$.

## 4. Contradiction

The five rows of [Section 3 of the bridge](pell-bridge.md) now apply. They require only that $2$ is a unit and that $t,t+1,t-1$ are nonzero modulo $n$, since these residues have pairwise unit differences. For $J(t)=j[t:1]$ they yield
$$
J(t+1)+J(t-1)=J(t/2).
$$
As there, $J(0)=J(1)=J(2)=J(4)=0$ extends the recurrence across the three excluded positions, and the shift calculation in Section 4 gives $J(t+9)=J(t)$.

Here 3 may divide $n$. Since $n$ is squarefree, $\gcd(9,n)$ is either 1 or 3. In the latter case $0,1,-1$ represent every residue modulo three and all three have value zero. Thus in both cases $J$ is identically zero. Equation (2) then makes every projective bit zero.

This forces $D(2c,d)\equiv D(c,d)\bmod4$ on all pairs, by interchanging coordinates. The [doubling obstruction](pell-doubling.md) rules this out for the present odd squarefree $n$ with $8\mid f$. This proves the proposed theorem.

## 5. Checks

Run **python3 pell-many.py** with assertions enabled. The [optional checker](pell-many.py) covers all 5,088 projective positions at $n=105,165,231,385,1001,1155$. It compares the sawtooth definition to the divisor formula, checks the affine reduction, the doubling congruences, the four-term equation and the comparison of the eightfold difference with the signed floor bits. These tests use exact rational arithmetic. An additional floating-point check compares the cotangent expression with the rational formula for $T$. The small examples do not replace the finite proofs in the underlying sign and floor arguments or the analytic input to the doubling obstruction.
