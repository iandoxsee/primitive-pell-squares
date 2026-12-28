# Review of the even rows with at least two odd primes

*Internal audit using Astra extensively. This is a separate derivation within the project. External review is still pending.*

**Finding.** I found no failure in the seven even-row arguments, conditional on the ordinary sign and eta inputs listed below. The only exceptional index in these rows is 30. Section 6 gives a shorter hand check of the prime pair 3 and 5. The independent [arithmetic checks](check-even.py) are supplementary.

The review covers [the companion sign](../pell-xsign.md), [two primes](../pell-double-pair.md), [at least three primes](../pell-double-odd.md), the [sign](../pell-four-sign.md) and [deduction](../pell-four.md) for four times an odd index, and the [sign](../pell-high-sign.md) and [deduction](../pell-high.md) for higher powers. I checked how these arguments use the ordinary sign input, the comparison of projective sums, and the hypotheses of the eta obstructions. This review does not certify the finite proof of ordinary scaling, the floor formula or the analytic eta argument.

## 1. Inputs and conventions

Let $N=2^a M$ with $a\ge1$, $M$ odd, $n=\operatorname{rad}(M)$, $k=\omega(n)\ge2$ and $w=M/n$. For positive odd $m$ write $A_m=\pm m\equiv1\pmod4$, $e(m)=[m\equiv\pm3\pmod8]$, $\ell(m)=[m\equiv3\pmod4]$. The map $m\mapsto A_m$ is multiplicative. The two bits are additive under multiplication modulo two. Congruences of rationals below are at 2. In particular an uncancelled factor of 3 in a denominator is harmless.

Use $\alpha=1+\sqrt2$, $\alpha^j=X_j+P_j\sqrt2$, $\zeta=(1+i)/\sqrt2$, $K=\mathbb Q(\zeta)$. Put $B(u,v)=\alpha^u-\zeta^v$. Write $S(V,W)$ for the product of the quadratic characters of $B(V)$ at the odd primes of $B(W)$ weighted by valuation. The [local reciprocity facts](../pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember) used here are that odd determinant prevents common odd support, the swap factor depends only on the rows modulo eight, and the symbol of a fixed unit against $B(W)$ depends only on $W\bmod8$. In particular the last symbol is trivial at $W=(8t,1)$ since $B(0,1)=1-\zeta$ has only dyadic support.

I take as inputs [ordinary scaling](../pell-symmetry.md#3-proof-of-the-reduction) and the [crossing congruence](../pell-dedekind.md#1-counting-crossings). Thus $F_m(t)=S((A_m,2),(8t,1))=(-1)^{f_m(t)}$ has period $m$, $F_{um}(A_u t)=F_m(t)$, and for $t$ prime to $m$, with $x=4t$,
$$
2f_m(t)+e(m)-2[m\equiv3\pmod8]
\equiv s(8x,m)-s(x,m)\pmod4.
$$
Here $s$ is the Dedekind sum with sawtooth zero at integers. The factor $m^2$ from the crossing formula can be removed since differences at unit arguments are integral at two by the sum-of-squares identity. Put $B_m(x)=m s(x,m)+(m-1)/4$ and $J_m(x)=B_m(x)-B_m(x/2)$. Then $J_m(x)\equiv e(m)\pmod2$ by the same identity and Gauss's lemma. All terms are zero for $m=1$.

A useful signed form is
$$
2 f_{|d|}(t)+e(|d|)\equiv H_x(d):=s(8x,d)-s(x,d)\pmod4,\qquad d\equiv1\pmod4
$$
with $s(v,-d)=-s(v,d)$. Indeed for $d<0$ we have $|d|\equiv3\pmod4$, so $[|d|\equiv3\pmod8]=e(|d|)$, and negating $2f$ preserves it modulo four. This sign matters when a parameter crosses zero.

By $P_{2u}=2P_u X_u$ and Möbius inversion,
$$
L_N=\prod_{m\mid n} X_{2^{a-1}wm}^{\mu(n/m)} .
$$
The factors 2 cancel because $n>1$. Multiplying by the square of the denominator product shows that a square forces the unsigned product of all these $X$'s to be square.

## 2. Orientation and the two low powers

### Twice an odd index

For $j=A_{wm}$, $X_j\equiv1\pmod8$ by $X_{j+4}=17X_j+24P_j$, including negative indices. Hence $\prod_j X_j$ has the positive sign if its absolute value is square. For $U=\prod_j(\alpha^j-1)$ in $\mathbb Z[\sqrt2]$ the norm is a positive square, since each factor has norm $-2X_j$ and the number of factors is even. An odd prime dividing both $U$ and its conjugate would give $\alpha^j=1$ and $\alpha^l=-1$ for odd signed $j,l$, impossible on raising to $l,j$. Thus all odd valuations are even. At $\sqrt2$ each factor has valuation one by the odd geometric sum, also for negative powers by inversion. The ring is norm Euclidean by rounding the coefficients. Its units are $\pm\alpha^l$, as one sees by reducing a positive unit to $[1,\alpha)$ and bounding the conjugate by 1. A unit of positive norm is therefore square in $K$, so $U$ is square there.

Define $F'_m(t)=S((A_m,0),(8t,1))$. Its period $m$ follows by swapping, changing $8t$ by $8A_m$ and swapping back. At the odd denominator primes $\alpha^{16t}=i$, so $F'_m(t)=F_{|A_m+16t|}(t)$. The signed denominator index scales by $A_u$ when $(m,t)$ becomes $(um,A_u t)$. This proves companion scaling. Testing $U$ at position $A_w t$ now gives $\sum_{m\mid n} f'_m(t)=0$ modulo two.

For unit $t$, take a large positive representative, $j=A_m$, $x=4t$ and $d=j+4x>0$. To check the reciprocity calculation, let
$$
R(v,d)=\frac{v^2+d^2+1}{12vd}.
$$
For $v>0$ the signed reciprocity constant is $-\operatorname{sgn}(d)/4$ in addition to $R(v,d)$. It cancels within $H_x(d)$ and in each weighted reverse application below. The half-shift rule at $4\mid l$ is
$$
s(y+l/2,l)+s(y,l)=3s(y,l/2)-s(y,l/4).
$$
Indeed the even indices give $2s(y,l/2)$, and the odd indices give $s(y,l/2)-s(y,l/4)$ by sawtooth duplication and grouping lifts. In fact this requires no coprimality.

Applying reciprocity, this shift at $l=8x$, and reverse reciprocity gives coefficients $(-1,3,-1,-1)$ on $s(v,j)$ for $v=(8x,4x,2x,x)$. The rational remainder is
$$
R(8x,d)-R(x,d)+R(j,8x)-3R(j,4x)+R(j,2x)+R(j,x)
=\frac{-7j^2-16jx-8x^2+7}{24jd}.
$$
Since $4\mid x$ and $jd\equiv1\pmod4$, this is $(m^2-1)/24$ modulo four. On the sum with coefficients adding to zero, replacing $s(v,j)$ by $B_m(v)$ multiplies by $j\equiv1\pmod4$ and does not change its residue. The result differs from $-J_m(8x)-J_m(2x)$ by $2(B_m(4x)-B_m(x))$, zero modulo four. The two $J$ terms have equal parity and their sum can be negated. Consequently
$$
2f'_m(t)\equiv J_m(32t)+J_m(8t)+g(m),\qquad
g(m)=(m^2-1)/24-e(m).
$$
The constant is even. Negation of $t$ preserves the bit, first at units and then by scaling at $t$ with $g_0=\gcd(t,m)$ using $(m/g_0,t/A_{g_0})$.

### Common orientation for $a\ge2$

Put $h=2^{a-2}$, $z=\alpha^h/\zeta$ and $j=A_{wm}$. Since $X_{-2hj}=X_{2hj}$ and $1-z^{4j}=2\alpha^{2hj}X_{2hj}$, the product over $j$ has even odd-prime valuations. At any odd prime dividing some $1-z^j$, the residue of $z$ has odd order. For every index $l$, the factor $1+z^l+z^{2l}+z^{3l}$ is then nonzero, including when $z^l=1$. Thus $U=\prod_j(1-z^j)$ has even odd-prime valuations.

At the unique prime above 2 normalize $v(2)=1$. We have $v(1-z)=1/4$ and $v(1-z^8)\ge7/2$ by $\alpha^8=577+408\sqrt2$. The indices occupy classes 1 and 5 modulo eight, each with even multiplicity. If both occur, toggling a prime whose signed representative is 5 interchanges the classes and $2^{k-1}$ is even. Pair indices $j,l$ in each class. Since $v(1-z^l)=1/4$ for odd signed $l$, the ratio $(1-z^j)/(1-z^l)$ differs from 1 by valuation at least $13/4>2$. Hensel's lemma makes each ratio square, hence $U$ is locally square.

For clarity, the normal closure of $K(\sqrt U)$ is obtained over $K$ by adjoining the conjugate square roots, so its Galois group over $\mathbb Q$ is a 2-group. It is unramified outside 2, since at every odd place a square root of a unit gives at most an unramified extension. A proper inertia subgroup above 2 would lie in an index-two subgroup, which is normal and hence contains all conjugates of inertia. The fixed quadratic field would be unramified at every finite prime, impossible by its discriminant. Therefore 2 is totally ramified, which precludes a nontrivial intermediate quadratic extension split above 2. Thus $U$ is square in $K$. So too is $\prod_j(\alpha^{hj}-\zeta^j)$ since $\prod_j(-\zeta^j)$ is square.

### Four times an odd index

Here $h=1$. Combine the two symbols for $(A_m,A_m)$ at positions $\pm t$ into the bit $b_m(t)$. With $j=A_m$, $x=4t$ and $d_\pm=j\pm2u x$, $u\equiv1\pmod4$, the choice $u=2-j$ realizes the two symbols as $F_{|d_\pm|}(\pm t)$. At their denominator primes the extra factor is $\zeta^{2-j}$, trivial by the local reciprocity fact. Both determinants are odd.

At unit positions take $t>0$ by symmetry. Subtract the second signed congruence of Section 1 from the first. Since $d_\pm\equiv j\pmod8$, the constants cancel and the result is $H_x(d_+)+H_x(d_-)$, regardless of the signs of $d_\pm$. The half-shift rule twice gives
$$
s(j+2x,8x)+s(j-2x,8x)=-3s(j,4x)+8s(j,2x)-3s(j,x).
$$
The rational part from the first reciprocity application is
$$
Q_u=\frac7{12}\left[\left(x-\frac1{8x}\right)\frac{2j}{j^2-4u^2x^2}-\frac{j}{4x}\right].
$$
Indeed $d_\pm\equiv j\pm2x\pmod{8x}$. If $v_2(x)=r\ge2$, the difference of the reciprocal denominators inside $Q_u-Q_1$ has valuation at least $5+2r$, so $v_2(Q_u-Q_1)\ge1+r$. Reverse reciprocity gives coefficients $(-3,8,-5)$ on $s(v,j)$ at $v=(4x,2x,x)$ and rational remainder modulo four
$$
Q_1+3R(j,4x)-8R(j,2x)+5R(j,x)
=\frac{x(-15j^2+4x^2+7)}{12j(4x^2-j^2)}\equiv0.
$$
The parenthesis is divisible by eight. The coefficients reduce to $(1,0,-1)$ because their changes are multiples of four **on differences** of sums. This proves
$$
2b_m(t)\equiv B_m(4x)-B_m(x)\pmod4.
$$
The argument works for every allowed $u$. For arbitrary $t$ remove $g_0=\gcd(t,m)$ by dividing $j,t,d_+,d_-$ by $A_{g_0}$ at fixed $u$ and applying ordinary scaling. This proves independence of $u$ even when it changes with the index, and hence scaling of $b_m$. At zero both symbols are positive. The orientation above applied at $\pm A_w t$ yields $\sum_{m\mid n} b_m(t)=0$ modulo two.

## 3. Higher powers and paired lifts

Take $a\ge3$. Test the oriented product at $B(A_s,2)$ for any odd positive $s$, and put $l=A_s$. The rows $(hj,j),(l,2)$ have odd determinant. Choose $v$ with $hj+vl=8b$. Necessarily $v$ is even and $v\equiv2\pmod4$ exactly when $h=2$. Adding $v$ times the second row to the first contributes a square power of $i$. The new first row is $(8b,j+2v)$ with second entry 1 or 5 modulo eight. The swap correction depends only on these residues and $l\bmod8$, so its product is 1 by the even multiplicities proved above.

In class 5 the automorphism $\zeta\mapsto\zeta^5$ fixes $i$ and takes $\alpha$ to $-\alpha^{-1}$. It sends the denominator to $B(-8b,1)$ and the numerator to $-i\alpha^{-l}B(l,2)$. The additional unit has trivial symbol by Section 1. Thus the ordinary sign has argument $(-1)^{e(wm)+[h=2]}h A_{wm}/8$ modulo $s$. By the signed formula or the crossing congruence, reversing the position changes its bit by $e(s/\gcd(s,wm))$, where ordinary scaling removes the gcd. At zero this is $e(1)=0$.

Set $s=wb$ and $s'=wb'$ for positive odd $b,b'$ with $b'\equiv b\pmod n$, $b'\equiv-b\pmod8$. Then $\gcd(s,wm)=w\gcd(b,m)$ and similarly for $s'$. The reversal changes are equal, even if $w$ shares primes with $b$. After scaling by $w$ we obtain
$$
\sum_{m\mid n}\left(f_b(h A_m/8)+f_{b'}(h A_m/8)\right)=0\pmod2.
$$
Division by eight is modular at each odd modulus.

For any $t\bmod n$ choose one positive $b\equiv t\pmod n$ per odd class modulo $2^a$. Pair opposite classes and arrange $b'\equiv-b\pmod{2^{a+4}}$ by CRT. No odd class is its own opposite here. For each $m\mid n$ let $g=\gcd(t,m)$, $u=m/g$, $r=b/g$, $X=2^{a-3}u$ and $\delta=A_u/u$. Then $\gcd(r,8X)=1$ and scaling gives
$$
2f_b(h A_m/8)\equiv \delta(s(8X,r)-s(X,r))-e(r)+2[r\equiv3\pmod8].
$$
This remains true at $r=1$. Reciprocity and $s(gv,gd)=s(v,d)$ give
$$
s(8X,r)-s(X,r)=s(b,2^{a-3}m)-s(b,2^a m)
+\frac7{12}\left(\frac Xr-\frac{r+1/r}{8X}\right).
$$
The common-factor identity follows by grouping lifts of the first sawtooth over residues modulo $d$. In the pair $r,r'=b'/g$, the bit correction constants cancel exactly. Both $r+r'$ and $1/r+1/r'$ have valuation at least $a+4$ and the largest denominator valuation is $a+2$, so the rational remainders cancel modulo four. The resulting **pair** sum is even. Only now may one discard $\delta$, change signs and insert $\mu(n/m)$. Summing gives
$$
\sum_{m\mid n}\mu(n/m)\sum_b\left(s(b,2^a m)-s(b,2^{a-3}m)\right)\equiv0\pmod4.
$$

For fixed $m$, let $L_0=s(t,m)$ and $L_i$ sum the lifts at odd classes modulo $2^i m$ congruent to $t\pmod m$. The half-shift rule gives $L_2=3L_1-L_0$, $L_i=3L_{i-1}-2L_{i-2}$ for $i\ge3$, hence $L_i=(2^i-1)L_1-(2^{i-1}-1)L_0$ for $i\ge1$. The displayed inner sum is $L_3-4L_0$ when $a=3$, and $L_a-8L_{a-3}$ otherwise. In both cases it equals $7(L_1-L_0)$. Finally at denominator $2m$ the even summands from $b,b+m$ give $2s(t,m)$ and the odd ones $s(t,m)-s(2t,m)$ by duplication. The even numerator contributes $s(t/2,m)$ after dividing out two. Thus $L_1-L_0=2s(t,m)-s(2t,m)-s(t/2,m)$, including nonunits.

## 4. The projective comparison

For $[c:d]$ modulo $n$ with $\gcd(c,d,n)=1$ let
$$
D(c,d)=n\sum_{x\bmod n}^* ((cx/n))((dx/n)),\quad
T(c,d)=\frac{\varphi(n)}4+\frac14\sum_{x\bmod n}^* C(cx/n)C(dx/n),
$$
where stars restrict to units, $C(y)=\cot(\pi y)$ and both functions are zero at integers. For $V=D,T$ put $j_V[c:d]=(V(c,d)-V(c,2d))/2\pmod2$. I use the [general eta obstruction](../pell-doubling.md) when $k\ge3$, where $8\mid\varphi(n)$, and the [two-prime obstruction](../pell-eta-pair.md) when $k=2$. Their needed conclusion is that $j_T$ cannot vanish identically, using the following comparison for $k\ge3$.

Write $c=du_0$ only if $d$ is a unit. For general pairs instead put $a_0=\gcd(c,n)$, $b_0=\gcd(d,n)$, $c=a_0u$, $d=b_0v$ with $u,v$ units, and $w_0=n/(a_0 b_0)$. For $A\mid a_0$, $B\mid b_0$, $m\mid w_0$, put $y_{AB}=(a_0/A)u/((b_0/B)v)$ modulo $m$ and $\lambda=\mu(n/(ABm))$. The [divisor formulas](../pell-many.md#1-two-sums-on-projective-positions) follow by inclusion-exclusion over $ABm$ and summing lifts over each residue modulo $m$. The two lifts are independent by CRT. The sawtooth distributions give factor 1, the cotangents give $AB$ by multiplication, including zero arguments by oddness. The coefficients of $s(y_{AB},m)$ in $D,T$ are therefore $n\lambda$ and $ABm\lambda$ respectively, by the finite cotangent formula for $s$. The only additional term is $\varphi(n)/4$ in $T$.

The bit numerators are sums of $J_m(y_{AB})$ with respective weights $(n/m)\lambda$ and $AB\lambda$. All are odd weights. Their parity is $\sum_{A,B,m}e(m)=0$ since $k\ge2$ and this is a linear function summed over the full Boolean cube. On subtracting and dividing by two,
$$
j_D+j_T=\sum_{A,B,m}\ell(n/(ABm))e(m)
=\begin{cases}
0 & k\ge3,\\
e(p)\ell(q)[p\nmid cd]+e(q)\ell(p)[q\nmid cd] & n=pq.
\end{cases}
$$
The first equality uses $(n/m-AB)/2\equiv\ell(n/(ABm))\pmod2$. The degree is at most two, and for $k=2$ only the mixed term survives. This comparison is unchanged on doubling either coordinate.

Replacing $B$ by $b_0/B$ in the $D$ sum proves $D(c,d)=\mu(b_0)D(a_0 b_0 y,1)$ with $y\equiv u/(b_0v)\pmod{w_0}$ a unit modulo $n$. This works also for $w_0=1$. The corresponding $j_D$ values agree, and so do $j_T$ by the comparison, because $\gcd(cd,n)=a_0 b_0$. Multiplication of $c$ by 2 or 4 multiplies the affine argument by the same factor.

Write $j=j_T$. Common unit scaling, symmetry and negation give $j[d:c]=j[2c:d]$ and $j[-c:d]=j[c:d]$. At zero coordinates both differences vanish. Also
$$
T(1,1)=2T(1,2)=\frac1{12}\prod_{p\mid n}(p^2-1)
$$
by inclusion-exclusion and $B_m(1)=2B_m(2)=(m^2-1)/12$. Its valuation is at least four, so $j[1:1]=j[2:1]=0$.

The [four-term cotangent identity](../pell-bridge.md#2-a-four-term-equation-including-nonunits) gives
$$
j[c:d]+j[d:c]+j[c-d:d]+j[c-d:c]=0
$$
whenever $c,d,c-d$ are nonzero modulo $n$. To check the domain, use the addition and duplication formulas at $c,-d$ times each summation unit. None of the three angles is a pole and no cotangent being doubled is zero, since $n$ is odd. The three-term relation gives $T(c,-d)=T(c-d,-d)+T(c-d,c)$, and the sum of the four terms with doubled second coordinates is $3T(c,-d)$ by duplication and permutation of the units. Hence the four differences sum to zero before division by two. No coordinate inverse modulo $n$ is needed.

## 5. Deductions on all projective positions

For $a\ge3$, Section 3 and inclusion-exclusion $D(t,1)=n\sum_{m\mid n}\mu(n/m)s(t,m)$ give
$$
2D(t,1)-D(2t,1)-D(t/2,1)\equiv0\pmod4.
$$
This is precisely $j_D[2t:1]=j_D[t:1]$.

For $a=2$ use the affine divisor formula with $c=a_0u$, $4z\equiv u\pmod n$. The difference $D(4c,1)-D(c,1)$ is a sum of the even differences $B_m(4(a_0/A)u)-B_m((a_0/A)u)$ with odd weights. Modulo four it equals
$$
2\sum_{A,m} b_m((a_0/A)z)=2\sum_{A,m} b_{Am}(A_{a_0} z)\equiv0.
$$
Evenness removes the positional sign, scaling restores the divisor $A$, and $Am$ runs once through all divisors of $n$. Applying this at $c=t/2$ gives $j_D[2t:1]=j_D[t:1]$ again, by telescoping the differences at $2t,t$.

In both cases Section 4 now makes $j$ invariant under doubling and hence interchange at every pair. The four-term relation at $(t+1,t)$ for $1\le t\le n-2$ forces $j[t:1]=j[t+1:1]$. The endpoint value is zero. Affine reduction implies $j=0$ everywhere, contradicting the appropriate eta obstruction.

For $a=1$ there is a single calculation for all $k\ge2$. Define $R=e(p)e(q)$ for $n=pq$ and $R=0$ otherwise. In the same affine divisor formula put $8z\equiv u\pmod n$. Adding the two bit numerators at $c$ and $4c$ pairs each $J_m$ with its value at four times the argument. Each pair sum is even, so the odd weights disappear modulo four. Section 2 gives
$$
2j_D[c:1]+2j_D[4c:1]\equiv
\sum_{A,m}\big(2f'_{Am}(A_{a_0} z)-g(m)\big)\pmod4.
$$
The sign sum vanishes as before. For $a_0>1$ each even $g(m)$ has even multiplicity. For $a_0=1$, $(m^2-1)/24$ is additive modulo four on odd products, since $(u^2-1)(v^2-1)/24$ has valuation at least three. Expanding the XOR of the bits $e(p)$ modulo four now gives $g(m)/2$ modulo two as the sum of the selected $g(p)/2$ and all selected pair products $e(p)e(q)$. Its sum is $R$. By affine reduction and the comparison,
$$
j[4c:d]=j[c:d]+R\lambda(c,d),\qquad \lambda(c,d)=[\gcd(cd,n)=1].
$$
This derivation includes pairs with neither coordinate invertible.

Write $j(c/d)=j[c:d]$ as projective notation, $K(c/d)=j(c/d)+j(d/c)$, and abbreviate denominator 1. Then $j(c/(2d))=j(d/c)+R\lambda(c,d)$. For $A=t$, $B=t-1$, $C=t+1$ nonzero modulo $n$, the four-term identity gives the following rows over $\mathbb F_2$.

| Pair | Left side | Right side |
|---|---|---|
| $(C,2)$ | $K(C)+j(1/B)+j(B/C)$ | $R(\lambda(C,1)+\lambda(B,1))$ |
| $(C,2A)$ | $K(C/A)+j(A/B)+j(B/C)$ | $R(\lambda(C,A)+\lambda(B,A))$ |
| $(B,-1)$ | $K(B)+j(A)+j(A/B)$ | 0 |
| $(C,1)$ | $K(C)+j(A)+j(A/C)$ | 0 |
| $(A,-1)$ | $K(A)+j(C)+j(C/A)$ | 0 |

The differences of $A,B,C$ are units and each displayed pair has nonzero entries and difference. Write $W(t)=j(t)$, $\rho(t)=[\gcd(t,n)=1]$, $U$ for shift by one, $P=U+U^{-1}$, $SW(t)=W(t/2)$ and $H=\rho+(1+\rho)P\rho$. Adding the rows gives
$$
(1+P)W=SW+RH,\qquad S^2W=W+R\rho .
$$
Here $K(A)=W(t)+W(t/2)+R\rho(t)$. The equations also hold at zero and $\pm1$ by evenness, $W(0)=W(1)=W(2)=0$, and $W(1/2)=R$.

Use $SP=P^2 S$ and apply $S$ to the first equation. Substitution gives
$$
LW=RG,\qquad L=P+P^2+P^3,\qquad G=(1+P^2)H+SH+\rho .
$$
For $R=0$, $U^3 L=(1+U)(1+U^5)$ divides $1+U^{10}$. Thus $W$ has period dividing $\gcd(10,n)$, which divides 5. The known zeros at $0,\pm1,\pm2$ cover all residue classes. This contradicts the eta obstruction by affine reduction.

For $R=1$ apply $S^2$ to the first equation and use $S^2 P=P^4 S^2$, $S\rho=\rho$. Since $P^4+P=(1+P)L$, one obtains
$$
(1+P)G+H+S^2 H+P^4\rho=0.
$$
Here $n=pq$, $p<q$, and both primes are 3 or 5 modulo eight. For $q\ge11$ choose $t\equiv5\pmod q$. The function $H+\rho$ is supported only on CRT positions $(0,\pm1),(\pm1,0)$. Its occurrences have arguments $t+i$ for $|i|\le3$, $(t+i)/2$ for $|i|\le1$, or $t/4$. Thus a nonzero occurrence would force $t$ modulo $q$ into $0,\pm1,\ldots,\pm4$, impossible. Substitution leaves $\sum_i\rho(t+i)=0$ for $i=0,\pm2,\pm3,\pm4$. The $q$-components are all units. For $p=3$ choose $t\equiv1\pmod p$, which loses only $2,-4$. For $p=5$ choose $t\equiv2\pmod p$, losing only $-2,3$. For $p\ge11$ choose $t\equiv5\pmod p$, losing none. In each case the sum is odd. The only remaining pair is $(3,5)$.

## 6. A four-residue certificate for 3 and 5

Write $w=3^i5^j$ with $i,j\ge0$ and $Z(w)=X_w X_{3w} X_{5w} X_{15w}$. A square at $30w$ forces $Z(w)$ square. For $w=1$, $X_{15}=275807=31^2 X_3 X_5$, so $L_{30}=31^2$. For odd $w$ one has $Z(-w)=Z(w)$.

The following table can be checked by the recurrence starting with $X_0=X_1=1$. Each pair $(X_h,X_{h+1})$ is $(s,s)$ modulo the indicated prime, so $X_{u+h}=s X_u$ and $Z$ has period $h$ modulo that prime. The final column consists of nonzero nonsquares, verified by raising to $(p-1)/2$ or listing the squares.

| $p$ | $h$ | $s$ | $w$ | $(X_w,X_{3w},X_{5w},X_{15w})\bmod p$ | $Z(w)\bmod p$ |
|---|---|---|---|---|---|
| 13 | 14 | $-1$ | 3 | $(7,2,12,6)$ | 7 |
| 13 | 14 | $-1$ | 5 | $(2,12,6,11)$ | 11 |
| 71 | 70 | $1$ | 15 | $(43,6,41,43)$ | 28 |
| 83 | 84 | $-1$ | 57 | $(24,7,16,81)$ | 19 |

Since $7\nmid w$ and $w$ is odd, the first two rows force $w\equiv\pm1\pmod7$. Choose its sign so that $w'\equiv1\pmod7$. If $5\mid w$, then $w'\equiv15\pmod{70}$ and the third row excludes it. Otherwise $w=3^i$. The order of 3 modulo 7 is six, with $3^3\equiv-1$, so $3\mid i$. For $i>0$ the signed value is $w'=(-27)^{i/3}$. Since $-27\equiv57$ and $57^2\equiv57\pmod{84}$, the last row excludes it. This accounts for every exponent without a search.

## 7. Reproduction and limits

Run `python3 check-even.py` in the directory of this report with assertions enabled. It uses only the standard library. It checks the four-residue certificate by listing squares, then checks 1,000 paired low-power cases, 3,312 higher-power signs including 640 nonunits, and 704 paired-lift aggregates including 336 nonunits.

For the low powers it substitutes $\zeta=\alpha^{8t}$ at the denominator primes, then takes the relative norm of the denominator to $\mathbb Q(\sqrt2)$. Its odd factor is $\sqrt2 X_{8t}-1$ and the residue substitution is $\sqrt2=2X_{8t}$ modulo $2X_{8t}^2-1$. This compares integer Jacobi symbols with direct finite sawtooth sums. The higher-power comparison uses the Gaussian norm computation in the sign note against the real quadratic computation of ordinary signs. The paired lifts compare exact sums computed by Euclidean reciprocity to defining sawtooth sums for $D$, with direct crossing counts on small lifts. These sample checks do not establish the field-theoretic or analytic inputs.
