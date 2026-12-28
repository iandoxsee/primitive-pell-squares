# Squares among the primitive factors of the Pell sequence

**Ian Doxsee · Working draft for independent review**

**Abstract.** We propose a computer-assisted proof that the only square primitive Pell factors at indices greater than one occur at 7 and 30. A quadratic symbol removes repeated odd prime factors from a necessary condition. We express its sign by Dedekind sums and compare the effect of doubling on two projective sums. A short system of equations forces either a local contradiction or the vanishing of all the doubling differences modulo four. The latter conclusion would make a fractional power of an eta quotient modular on a congruence subgroup, contrary to its Fourier denominators. Two finite computations enter this version, one for a floor identity and one for associated Pell quotients.

**Status.** Astra was used extensively in the mathematical development, programming, audit and writing. The checks are internal. No claim of priority, independent expert validation or formal verification is made.

## 1. The problem and structure of the proof

Write $\alpha=1+\sqrt2$, $\beta=1-\sqrt2$, $\alpha^j=X_j+\sqrt2 P_j$. Thus $P_0=0$, $P_1=1$, $X_0=X_1=1$ and each sequence satisfies $u_{j+2}=2u_{j+1}+u_j$. Define
$$
L_N=\prod_{d\mid N}P_{N/d}^{\mu(d)}.
$$
Here $\mu$ denotes the Möbius function. For $N>1$, Binet's formula and cyclotomic factorization give $L_N=\Phi_N(\alpha,\beta)$, the homogeneous cyclotomic polynomial. This is an algebraic integer fixed by conjugation, since $\Phi_N$ is symmetric for $N>1$. It is positive by the product above. We have $P_N=\prod_{d\mid N}L_d$ and $L_1=1$.

**Theorem (proposed).** For every integer $N\ge2$,
$$
L_N\text{ is a square}\quad\Longleftrightarrow\quad N\in\{7,30\}.
$$

Robinson's question is recorded by Guy and discussed by Guo and Tao in connection with domino recurrences. The elementary examples are
$$
L_7=P_7=169,\qquad L_{30}=\frac{X_{15}X_1}{X_3X_5}=\frac{275807}{7\cdot41}=961.
$$
Guo and Tao express $L_N$ for $N>2$ as the square of a product of real algebraic numbers constructed from domino modes. Our conclusion would decide when that product is integral. We make no deduction here about whether $qL_N$ can be a square for a prime $q\mid N$.

Write $N=2^a M$ with $M$ odd, $n=\operatorname{rad}(M)$, $k=\omega(n)$ and $w=M/n$. The parameter $k$ counts the different odd primes.

| Case | Argument | Possible $N>1$ |
|---|---|---|
| $k\le1$ | Trace, coefficient estimate and lifting in Appendix A | 7 |
| $k\ge2$, $a=0$ | Period nine or a local contradiction | None |
| $k\ge2$, $a=1$ | Period ten or a local test, then four residue tests | 30 |
| $k\ge2$, $a\ge2$ | Invariance from paired signs or lifts | None |

Le's 2002 summary reports the square-class result needed for the first row, under Ribenboim's conventions. We include a separate argument to make the proof independent of that reading of the earlier papers. Sections 2–3 produce the signs. Sections 4–5 establish a common obstruction without assuming any Pell square. Sections 6–8 apply it. Congruences of rational numbers modulo powers of two use the valuation at two. Brackets around a condition denote its indicator.

## 2. Quadratic signs and scaling

For an odd positive integer $m$ let $A_m$ denote the unique choice of $\pm m$ congruent to 1 modulo four. Then $A_{uv}=A_u A_v$. The main point is to scale the first coordinates of two rows simultaneously even when their common multiplier shares factors with their entries.

Use $K=\mathbb Q(\zeta)$, $\zeta=(1+i)/\sqrt2$, $\alpha=1+\sqrt2$, $\beta=-1/\alpha$ and $\alpha^j=X_j+\sqrt2P_j$. Fix $j\equiv1\pmod4$, with either sign, and put $l=(j-1)/2$. Since $l$ is even, $\alpha^{-l}=\beta^l$. Thus
$$
\alpha^{-l}\frac{\alpha^j-i}{\alpha-i}
=\frac{\alpha\alpha^l-i\beta^l}{\alpha-i}
=X_l+(1+i)P_l=P_{l+1}+iP_l=:G_j.
$$
The Gaussian norm is $P_{l+1}^2+P_l^2=P_j$, by addition of indices. In particular it is positive and odd even if $j<0$.

If a Gaussian prime divides both $G_j$ and $\overline{G_h}$, extend it to a prime of $K$. The residue characteristic is odd. The identity just proved and its complex conjugate imply $\alpha^j=i$ and $\alpha^h=-i$. Raising to the powers $h$ and $j$ respectively yields $i=-i$, since $j,h\equiv1\pmod4$. All the powers here are legitimate because $\alpha$ is a unit. Thus for any product $G$ of these factors, $G$ and $\bar G$ are coprime in $\mathbb Z[i]$. If $G\bar G$ is a square, unique factorization makes $G$ a square times a Gaussian unit. Each Gaussian unit has a square root in $K$. This argument permits repeated factors and shared primes among the factors of $G$.

Write $B(u,v)=\alpha^u-\zeta^v$ and denote the product of quadratic residue symbols of $B(V)$ at $B(W)$ by $S(V,W)$, including all prime-ideal multiplicities. At a common odd prime of the two elements, the order of $\zeta$ would divide $\det(V,W)$. Its order remains eight because $\zeta^4=-1$. Consequently odd determinant suffices, without any coprimality condition on the first coordinates.

For $k$ even, the nontrivial automorphism of $K/\mathbb Q(i)$ sends $\alpha^k$ to $\alpha^{-k}$ and $\zeta$ to $-\zeta$. Hence
$$
N_{K/\mathbb Q(i)}B(k,1)
=1-i+2\sqrt2\zeta P_k=(1-i)(1+2iP_k).
$$
The character of a lower-field element restricts from a residue extension of degree $f$ as its original character to the power $f$. This accounts for the residue-degree weight in the relative ideal norm. The quotient by $1+2iP_k$ identifies $i$ with $2P_k$ and has cardinality $M=1+4P_k^2$. Indeed the substitution gives a surjection to $\mathbb Z/M\mathbb Z$ and the cardinality is the Gaussian norm. At each odd $p\mid M$ the local factor therefore has residue degree one and length $v_p(M)$. The character of $G_j$ is precisely
$$
\left(\frac{P_{l+1}+2P_kP_l}{M}\right).
$$
At $k=0$ the odd support is empty, giving sign $+1$.

### Reciprocity, locality and periodicity

Normalize $\nu(\pi)=1$ for $\pi=1-\zeta$. The translated cyclotomic polynomial is Eisenstein at two, giving the unique dyadic place with $\nu(2)=4$ and residue field $\mathbb F_2$. When at least one coordinate is odd, the valuation of $B(u,v)$ is 1 for $v$ odd, 2 for $4\mid v$, and 3 for $v\equiv2\pmod4$. For the first case use $\alpha\equiv1\pmod{\pi^2}$. For the others $u$ is odd, $\alpha^2-1=2\alpha$ and $1\pm i=\sqrt2\zeta^{\pm1}$. This proves the valuation claim also for negative exponents. Directly $\nu(\alpha^8-1)=\nu(576+408\sqrt2)=14$, so changing either entry by a multiple of eight changes $B$ by an element of valuation at least 14. The quotient of the two values lies in $1+\pi^{11}\mathcal O$ in the completion. It is square by Hensel's lemma since $11>2\nu(2)$.

The quadratic Hilbert product formula and the tame formula now give
$$
S(V,W)S(W,V)=(B(V),B(W))_\pi.
$$
The archimedean places are complex, and the odd places contribute just the two indicated characters by disjointness. Likewise the odd character of a fixed element supported only at two, including a unit, against $B(W)$ is its Hilbert pairing with $B(W)$ at $\pi$. Both assertions depend only on the indicated rows modulo eight. For $V\mapsto V+rW$ the correction is the character of $\zeta^{rd}$ against $B(W)$, with $W=(w,d)$. This follows by substituting $\alpha^w=\zeta^d$ at denominator primes and uses only residue-field equalities even when the denominator has higher valuation.

For $A_m=\pm m\equiv1\pmod4$, $m$ positive odd, the ordinary sign is therefore
$$
F_m(t)=S((A_m,2),(8t,1)).
$$
The factor $\alpha^{-l}$ is square. The correction from $\alpha-i$ is trivial since its absolute norm is 8 and the denominator row agrees modulo eight with $(0,1)$, whose element has no odd prime factors. To vary the denominator by eight copies of the numerator one must swap, add and swap back. The two swap corrections agree and the addition factor is 1. The remaining change in the second coordinate is a multiple of eight. This proves periodicity modulo $m$ on the entire integer line, including negative positions and zero.

### A direct proof of the scaling identity

For $V=(u,v)$, $W=(w,d)$ with $\delta=ud-wv$ odd, set
$$
\Psi(V,W)=[d\text{ even and } d\not\equiv2\delta\pmod8].
$$
For an odd signed integer $c\equiv5\pmod8$ put $V^*=(cu,v)$ and similarly for $W^*$. We claim
$$
S(V,W)S(V^*,W^*)=(-1)^{\Psi(V,W)}. \tag{A}
$$
For $c\equiv1\pmod8$ the analogous difference is always zero by the row reduction below. Formula (A) has zero bit when $d=1$, giving exactly $F_{mn}(A_n t)=F_m(t)$ without a gcd hypothesis.

**Local estimate.** Write $r_V=B(V^*)/B(V)$. For local square classes one can use $c=5$ by the local calculation above. Since $\nu(\alpha^4-1)=10$, $r_V$ belongs to $1+\pi^7\mathcal O$ for this representative, and it is square if $v$ is odd, by the bound $10-1=9>8$.

Every $r=1+R$ with $\nu(R)\ge7$ pairs trivially with $1+t$ for $\nu(t)\ge2$. If $r$ is nonsquare, the norm of $1+b(\sqrt r-1)$ is $1-2b-Rb^2$. The map $b\mapsto-(t+Rb^2)/2$ takes $\pi^{-2}\mathcal O$ into itself and raises the valuation of a difference by at least $7-2-4=1$. Completeness gives a fixed point, so $1+t$ is a norm. This establishes the Hilbert-symbol assertion, which also holds trivially for square $r$.

**Addition.** The difference of addition corrections is trivial. If $d$ is even the multiplier is square, while for $d$ odd the local ratio $r_W$ is square. Also $\Psi$ is unchanged under $V\mapsto V+rW$.

**Swap.** Its difference bit must be $\Psi(V,W)+\Psi(W,V)$. If $v,d$ are odd both local ratios are squares. Otherwise exactly one is even, and by symmetry take $v$ even and $d$ odd. The quotient of the two swap factors is the Hilbert pairing $(r_V,B(W))_\pi$. As $\sqrt2=\zeta-\zeta^3\equiv\pi^2\pmod{\pi^3}$,
$$
B(w,d)/\pi \equiv 1+\big(w-\tbinom d2\big)\pi
\equiv (1-\zeta^{d+2w})/\pi\pmod{\pi^2}.
$$
The local estimate permits replacing $B(W)$ by $1-\zeta^L$ for $L=d+2w$.

Choose $a=\pm1$ congruent to $u$ modulo four. Multiplication by five permutes the two residues $a,-3a$ modulo eight. Thus $r_V$ is represented up to squares by $B(a,v)B(-3a,v)$. Both $B(a,v)$ and $1-\zeta^L$ have only dyadic support. By reciprocity the desired sign reduces to the character of $1-\zeta^L$ at the odd support of $B(-3a,v)$.

* For $4\mid v$ the absolute norm of $B(-3a,v)$ is $4\cdot7^2$. Since the order of 7 modulo eight is two, there is one odd prime of degree two and valuation one. Modulo that prime $5\sqrt2=\zeta^v=\pm1$, so $\sqrt2=\pm3$ modulo seven. The norm of $1-\zeta^L$ from $\mathbb F_{49}$ to $\mathbb F_7$ is $2-(\zeta^L+\zeta^{-L})=2\pm3$. Both possibilities are nonsquares. This agrees with $\Psi(W,V)=1$.
* For $v\equiv2\epsilon\pmod8$, $\epsilon=\pm1$, the absolute norm is $8\cdot5^2$. Again the sole odd prime has degree two and valuation one. In the residue field, $\zeta^{2\epsilon}=\alpha^{-3a}=-2a$, giving $\zeta^2=-2a\epsilon$. The norm from $\mathbb F_{25}$ to $\mathbb F_5$ is $1-\zeta^{2L}$, a nonsquare precisely for $\zeta^{2L}=-2$. This is equivalent to $a L\equiv\epsilon\pmod4$. Since $\delta\equiv aL\pmod4$, the condition is exactly $v\not\equiv-2\delta\pmod8$.

In both fields the quadratic character is the character of the finite-field norm. This proves the swap claim.

**Termination.** Apply swaps and additions to both matrices until $u=0$ in the original, as permitted by the Euclidean algorithm. The scaled first column follows the same operations and also starts with zero there. The first element $1-\zeta^v$ then has no odd support, so after one last swap both symbols are 1. The swapped state has $\Psi=0$ because $v$ is odd. The addition and swap calculations telescope to (A). For $c\equiv1\pmod8$ all corrections coincide by §2 and the same termination applies.

### Removing repeated prime powers

For odd $N>1$ put $R=\operatorname{rad}(N)$, $w=N/R$. In the Möbius formula only divisors of $R$ contribute. Changing each denominator factor to a numerator multiplies the value by an integer square. Consequently a square $L_N$ forces $\prod_{m\mid R}P_{wm}$ square. For odd indices $P_{-j}=P_j$ and $A_{wm}=A_w A_m$. Apply the Gaussian argument above to the oriented product and take the common denominator row $(8A_w t,1)$. The scaling identity gives
$$
1=\prod_{m\mid R}F_{wm}(A_wt)=\prod_{m\mid R}F_m(t).
$$
For $R=pq$, $F_1=1$ and substituting $A_p t$ in the three-sign identity gives $F_q(A_p t)=F_q(t)$, and conversely with $p,q$ exchanged. No invertibility of $w$ modulo $R$ is assumed. In particular at arbitrary $t$ the sign for modulus $m$ reduces to modulus $m/g$ at position $t/A_g$, where $g=\gcd(m,t)$. Replacing $A_g$ by $g$ here can change a bit.

## 3. A floor identity and Dedekind sums

Write $F_q(t)=(-1)^{f_q(t)}$ with $f_q(t)$ a bit. The assertion for odd $q>0$ and $\gcd(q,t)=1$ is
$$
f_q(t)\equiv\sum_{q/8<i<3q/8}
\left(1+\left\lfloor\frac{32it}q\right\rfloor+
\left\lfloor\frac{64it}q\right\rfloor+
\left\lfloor\frac{128it}q\right\rfloor\right)\pmod2.
$$
For $a=1,3$ write $L_a(x)=\lfloor(ax-1)/8\rfloor$ and $D_a(x,y)=\sum_{i=1}^{L_a(x)}\lfloor yi/x\rfloor$, taking $D_a(0,y)=0$. An upper limit $m<0$ means the negative of the sum from $m+1$ to zero. Put $D=D_1+D_3\bmod2$. For positive coprime $x,y$ the two floor sums with interchanged arguments partition the $L_a(x)$ by $L_a(y)$ rectangle because $i<ax/8$ implies $yi/x<ay/8$, and the line has no positive lattice point in the rectangle. For $X,Y>0$ coprime, set $b=[8\mid X]$. Reversing the sum gives
$$
\begin{aligned}
L_a(-X)&=-1-L_a(X)-b,\\
D_a(X,-Y)&=-D_a(X,Y)-L_a(X),\\
D_a(-X,Y)&=-D_a(X,Y)-bL_a(Y),\\
D_a(-X,-Y)&=D_a(X,Y)+L_a(X)+b(L_a(Y)+1).
\end{aligned}
$$
Thus $D(x,y)+D(y,x)=\sum_{a=1,3}L_a(x)L_a(y)\bmod2$. The endpoint term when $8\mid X$ is valid because $Y$ is odd. Thus for both entries negative the rectangle formula loses exactly one at each $a$, which cancels in the bit. If one coordinate vanishes the other is $\pm1$ and both sides of the bit identity vanish. The shear $y\mapsto y+nx$ adds $n\sum_a L_a(x)(L_a(x)+1)/2$, also valid at zero. Shifting $x$ by 16 changes $L_a$ by $2a$, and the sum of the two triangular numbers changes by an even integer. Both correction rules therefore use only residues modulo 16.

Set $x=A_q$, $y=8t$ with $\gcd(q,t)=1$. For $h=4,8,16$ each $(x,hy)$ is primitive. Since $x$ is odd, the right side of the proposed formula is
$$
L_3(x)-L_1(x)+\sum_{h=4,8,16}D(x,hy)\pmod2,
$$
including $x<0$ by the displayed reversal rules. If $G=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\Gamma(16)$, its action on $(x,hy)$ uses $\left(\begin{smallmatrix}a&b/h\\hc&d\end{smallmatrix}\right)$, an integral unimodular matrix. The total change in the floor bit depends only on $G$ and the initial column modulo 16. The same holds for the symbol bit since the second column $(2,1)^T$ returns modulo eight and the intervening corrections are local. Each of the three matrices acting on the scaled columns may be written as a word of shears and swaps by Euclidean reduction. The change of the difference is therefore constant on each initial residue class.

Primitive columns agreeing modulo 16 lie in the same $\Gamma(16)$ orbit. Complete them to determinant-one matrices and adjust one second column by a multiple of its first to match the other second column modulo 16. The quotient sends one primitive column to the other and belongs to the kernel. It thus suffices to show equality at one base per class and its images under a generating set of the kernel. The preceding change rule makes the inverse transformations valid as well.

**Finite certificate.** [check-basics.py](review/check-basics.py) uses only the Python standard library. It evaluates both rules without a precomputed sign table. To compute the correction factors, the possible first coordinates of residue representatives run from $-4$ to 3. Norms are computed using $X_u,P_u$. For odd $v$ they are $4X_u^2-2$ if $u$ is even and $2(2P_u-\chi_2(v))^2$ otherwise, where $\chi_2(v)=(2/v)$ interpreted by $v\bmod8$. For even $v$ the norms are $4X_u^2$ or $8P_u^2$ according as $4\mid v$ or not. These follow by pairing $\zeta^v$ with $\zeta^{-v}$ first. At an odd prime $p$ the residue degree in $K$ is the order of $p$ modulo eight, hence one or two. The exponent of the prime ideal is the norm exponent divided by this degree when a single orbit occurs. The script enumerates the roots of $z^4=-1$ in $\mathbb F_p$ or $\mathbb F_{p^2}$ and checks a single Frobenius orbit for each odd support. For a residue field of size $Q$ the character of a primitive eighth root is $(-1)^{(Q-1)/8}$. Thus unit corrections for odd second entries use the odd part of the absolute norm modulo 16, since each relevant residue size is 1 or 9 modulo 16.

The upper unit shear and the quarter turn generate the full integral special linear group by Euclidean reduction. Write $\Gamma(m)$ for the subgroup of determinant-one integer matrices congruent to the identity modulo $m$. For the kernel $\Gamma(16)$, the script uses **right** multiplication by a quarter turn and both unit shears in the top row. For any edge $U=VE$ it takes $U\bar U^{-1}$, where the bar selects the representative of the residue matrix. Along a word the resulting factors telescope, proving generation of the kernel. Including inverses is automatic by reversing edges. The script finds 3,072 residue matrices and 915 distinct nonidentity generators. It evaluates both sides directly at the eight bases with $x=1,-3,5,-7$ and $y=8,-16$ (using $y=0$ instead of $-16$ for $x=1$), and at every generator image. This avoids the original floor-change code. It computes the symbol by reducing until the **denominator** has first entry zero. All 7,328 comparisons agree.

### Converting to Dedekind sums

Use $((v))=\{v\}-1/2$ for nonintegers, zero at integers, and $s(x,q)=\sum_{i\bmod q}((i/q))((xi/q))$ for $q>0$. Put $\ell(q)=[q\equiv3\bmod4]$ and $e(q)=[q\equiv\pm3\bmod8]$ for odd $q$. Both are additive on products modulo two. The functions $B_q(v)=q s(v,q)+(q-1)/4$ and $J_q(v)=B_q(v)-B_q(v/2)$ will always take unit arguments, with division interpreted modulo $q$.

Let $m=(q-1)/2$ for odd $q>1$, with all multipliers in this paragraph units. Write $J(u)$ for those $i\in[1,m]$ with $ui\bmod q>m$ and $N(u)=|J(u)|$. Multiplication by $u$ permutes the pairs $\{i,-i\}$, including those where $i$ is a nonunit. Therefore
$$
2|J(u)\cap J(v)|=N(u)+N(v)-N(v/u).
$$
In particular $N$ is additive modulo two. The interval $I=(q/8,3q/8)\cap\mathbb Z$ equals $J(2)\mathbin{\triangle}J(4)$. The three floors in each summand detect membership in $J(16t),J(32t),J(64t)$ modulo two. Doubling the bit and using the intersection identity gives, modulo four,
$$
2f_q(t)\equiv 2|I|+3(N(2)+N(4))+N(4t)-N(32t).
$$
For clarity, the discarded term is $2(-N(8t)+N(32t)+N(64t)-N(4t))$, divisible by four by additivity. For $q\equiv1,3,5,7\pmod8$ the constant $2|I|+3(N(2)+N(4))$ is respectively $0,1,-1,0$ modulo four. This uses $N(2)=m-\lfloor q/4\rfloor$ and $N(4)=\lfloor q/4\rfloor-\lfloor q/8\rfloor+m-\lfloor3q/8\rfloor$. In particular the correction at $q\equiv3\pmod8$ has the stated sign.

For $r_i=xi\bmod q$ the full permutation of nonzero residues gives
$$
q^2(s(1,q)-s(x,q))=\tfrac12\sum_{i=1}^{q-1}(i-r_i)^2=\sum_{i=1}^{m}(i-r_i)^2.
$$
Replacing the representatives by $2,4,\ldots,2m$ preserves the last sum pairwise up to permutation. The residue of $2ix$ is odd precisely for $r_i>m$. Squares modulo four now give $N(x)$. Thus, with $e(q)=[q\equiv\pm3\pmod8]$,
$$
q^2(s(32t,q)-s(4t,q))
\equiv 2f_q(t)+e(q)-2[q\equiv3\pmod8]\pmod4.
$$
The expression on the left including the factor $q^2$ is an integer. In particular there is no division by a nonunit at two when $3\mid q$. Equivalently $B_q(32t)-B_q(4t)\equiv2f_q(t)+e(q)$ for $B_q(v)=q s(v,q)+(q-1)/4$. Also $f_q(-t)+f_q(t)\equiv e(q)\pmod2$ by complementation of both counts. Use the scaling in Section 2 at nonunit positions, giving $e(q/\gcd(q,t))$ for the latter bit. The convention $s(v,1)=0$ makes the empty case valid.


## 4. Two sums on projective positions

Assume $k\ge2$ from now until Appendix A. Identify pairs related by multiplying both coordinates by the same unit modulo $n$. We write $c/d$ for the position $[c:d]$ even for nonunit $d$, and $c$ for $[c:1]$. For $[c:d]$ modulo $n$ with $\gcd(c,d,n)=1$ let
$$
D(c,d)=n\sum_{x\bmod n}^* ((cx/n))((dx/n)),\quad
T(c,d)=\frac{\varphi(n)}4+\frac14\sum_{x\bmod n}^* C(cx/n)C(dx/n),
$$
where stars restrict to units, $C(y)=\cot(\pi y)$ and both functions are zero at integers. For $V=D,T$ put $j_V[c:d]=(V(c,d)-V(c,2d))/2\pmod2$.

Put $a_0=\gcd(c,n)$, $b_0=\gcd(d,n)$, $c=a_0u$, $d=b_0v$ with $u,v$ units, and $w_0=n/(a_0 b_0)$. For $A\mid a_0$, $B\mid b_0$, $m\mid w_0$, put $y_{AB}=(a_0/A)u/((b_0/B)v)$ modulo $m$ and $\lambda=\mu(n/(ABm))$. The [divisor formulas](pell-many.md#1-two-sums-on-projective-positions) follow by inclusion-exclusion over $ABm$ and summing lifts over each residue modulo $m$. Indeed at denominator $ABm$ the two arguments are $(a_0/A)u x/(Bm)$ and $(b_0/B)v x/(Am)$. The lifts at fixed $x$ modulo $m$ are independent by the Chinese remainder theorem. The sawtooth distributions give factor 1, the cotangents give $AB$ by multiplication, including zero arguments by oddness. The coefficients of $s(y_{AB},m)$ in $D,T$ are therefore $n\lambda$ and $ABm\lambda$ respectively, by the finite cotangent formula for $s$. The only additional term is $\varphi(n)/4$ in $T$.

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
by inclusion-exclusion and $B_m(1)=2B_m(2)=(m^2-1)/12$. The last identity follows from $2\cot(2z)\cot z=\cot^2 z-1$ and the finite Fourier formula below, or directly at $m=1$. Its valuation is at least four, so $j[1:1]=j[2:1]=0$.

For completeness the finite Fourier transform of the sawtooth on residues modulo $m$, with positive exponential, is $-i C(t/m)/2$ at frequency $t\ne0$ by geometric summation and zero at frequency zero. Pairing opposite frequencies gives $4m s(y,m)=\sum_{x\bmod m}C(x/m)C(yx/m)$ for unit $y$. The parity $J_m(y)\equiv e(m)\pmod2$ used above follows from the crossing count and Gauss's lemma for the Jacobi symbol. In particular $B_m(1)=(m^2-1)/12$ and all $B_m$ at units are integral at two by Section 3.

We need the following equation, for $c,d,c-d$ nonzero modulo $n$ and $\gcd(c,d,n)=1$,
$$
j[c:d]+j[d:c]+j[c-d:d]+j[c-d:c]=0.
$$
For a unit $x$, put $A=C(cx/n)$, $B=C(-dx/n)$, $E=C((c-d)x/n)$, $V=C(2cx/n)$ and $W=C(-2dx/n)$. Addition and duplication give
$$
AB-AE-BE=1,\qquad VB+WA+EW+VE-3AB=2VW-2AB-1.
$$
These follow by substituting $E=(AB-1)/(A+B)$ and $V=(A^2-1)/(2A)$ and likewise for $W$. The nonzero hypotheses and oddness of $n$ ensure valid divisions. Summing, the $VW$ terms cancel the corresponding $AB$ terms by permuting the units. Thus
$$
\begin{aligned}
T(c,-d)&=T(c-d,-d)+T(c-d,c),\\
3T(c,-d)&=T(c,-2d)+T(-d,2c)+T(c-d,-2d)+T(c-d,2c).
\end{aligned}
$$
Subtract the second right side from the first right side plus $2T(c,-d)$. Divide by two and use negation invariance of $j$ to obtain the equation.

## 5. At least one doubling bit must be nonzero

**Lemma.** For every squarefree odd $n$ with at least two prime divisors, $j_T$ is nonzero somewhere. The proof uses a rational path and a modular unit. The argument with roots of eta quotients has close precedents in Ogg and Lägeler. The particular path congruence and correction below link that method to the Pell signs.

### Summation over a rational path

Use $k$ locally for the number of edges in a path, and $a$ for a numerator. Let $a/C$ be a reduced fraction with $C>0$ divisible by $n$. Take a decreasing path from infinity to $a/C$ with vertices represented by column vectors

$$
u_0=(1,0),\quad u_1=(a_1,c_1),\ldots,\quad u_k=(a,C)
$$

with $c_i>0$ for $i>0$ and $\det(u_{i-1},u_i)=1$. Such a path exists by the Euclidean algorithm. For example, when $C>1$ choose $0<C'<C$ with $aC'\equiv-1\pmod C$, take the preceding vertex $((aC'+1)/C,C')$, and recurse. Put $u_{i-1}+u_{i+1}=b_i u_i$ for $0<i<k$. Define

$$
S(a,C)=\sum_{r\mid n}\mu(n/r)s(a,C/r),\qquad
Y=\sum_{i=1}^k D(c_{i-1},c_i).
$$

We use $f=\varphi(n)$. We will prove the path congruence

$$
Y\equiv n\big(S(a,C)-f s(a,C)\big)+nf(k-1)/4\pmod4. \tag{1}
$$

Congruences for rationals here refer to the valuation at two. In particular odd denominators are invertible.

For a vector $u=(A,B)$ let $L(u)=A+TB$ with $T$ large enough that all the $L(u_i)$ are positive. For a shift $(x/n,0)$ consider the points of $(x/n,0)+\mathbb Z^2$ in the cone $su+tv$ with $s>0,t\ge0$, for each consecutive pair $u,v$. Sum $\exp(-z L(su+tv))$ over those points, $z>0$. The half-open conventions partition the whole cone from $u_0$ to $u_k$. Compare constant terms at $z=0$, which exist as Laurent coefficients since each sum is a finite combination of products of geometric series.

In a fundamental parallelogram use coordinates $0<s\le1$, $0\le t<1$. Each point contributes

$$
(s-1/2)(t-1/2)+
\frac{L(u)}{2L(v)} B_2(s)+\frac{L(v)}{2L(u)} B_2(t)
$$

to the constant term, where $B_2(t)=t^2-t+1/6$. This follows by multiplying the expansions of $e^{-s w}/(1-e^{-w})=1/w+(1/2-s)+B_2(s)w/2+O(w^2)$ at $w=zL(u)$ and its second-coordinate counterpart.

Use the **sum over all unit shifts $x$ minus $f$ copies of the unshifted sum**. On an edge the determinant is one, so $s,t$ are respectively $c_i x/n,-c_{i-1}x/n$ modulo one. In the shifted sums the product term totals $-D(c_{i-1},c_i)/n$. Indeed at an integral coordinate the other is nonintegral, and its contributions cancel between $x$ and $-x$. The unshifted product is $-1/4$. The weighted product terms over all edges therefore give $-Y/n+k f/4$.

Put $h(c)=\sum_{x\text{ unit}}B_2(\{cx/n\})$. The weighted $B_2$ terms at either outer vertex vanish since $h(0)=h(C)=f/6$. Those at each interior vertex give $b_i(h(c_i)-f/6)/2$ by the identity for $u_{i-1}+u_{i+1}$.

In the whole cone the parallelogram coordinates are $t=j/C$, $s\equiv x/n-aj/C\pmod1$ for $0\le j<C$. The $B_2$ contributions cancel between shifted and unshifted sums since $n\mid C$ and $a$ is coprime to $C$. In the product term a single integral coordinate makes zero net contribution after pairing $(x,j)$ with $(-x,-j)$ in the respective residue classes. The only double integral case is $x=j=0$ for the unshifted sum. Thus the unshifted sum of products is $-s(a,C)-1/4$. The sum of products over unit shifts is $-S(a,C)$ since

$$
\sum_{x\text{ unit}}((aj/C-x/n))=\sum_{r\mid n}\mu(n/r)((raj/C)),
$$

and summing $((j/C))((raj/C))$ over $j$ gives $s(a,C/r)$ by grouping modulo $C/r$.

Equating the two calculations gives

$$
Y=n(S(a,C)-f s(a,C))+nf(k-1)/4+
\sum_{i=1}^{k-1} b_i\frac n2\left(h(c_i)-f/6\right).
$$

For $g=\gcd(c,n)$ the Bernoulli multiplication formula gives $nh(c)=f\mu(n/g)g/6$, by summing over the units modulo $n/g$ with equal multiplicities. Thus each last factor is $f(\mu(n/g)g-n)/12$.

If $8\mid f$ the parenthesis is even, as needed. Otherwise both prime factors are 3 modulo four and $\mu(n/g)g\equiv n\equiv1\pmod4$, again sufficient. This proves (1).

### Halving the path

Suppose $j_T$ vanishes everywhere. Take $M=\left(\begin{smallmatrix}a&b\\ C&d\end{smallmatrix}\right)\in\Gamma(2n)$ with $C>0$. The matrix name $M$ is local to this section. In the path above subdivide each edge with two odd numerators by inserting the vector sum. Both new determinants equal one. Adjacent numerators now have opposite parity, so the edge count is even since the first and last numerators are odd. Divide every fraction by two, using $(a_i/2,c_i)$ for even numerators and $(a_i,2c_i)$ for odd numerators. The new path still has all determinants one and goes to $a/(2C)$.

Exactly one denominator doubles on each edge. Its contribution to the change in $Y$ is twice the Section 4 correction $j_D+j_T$ modulo four, by symmetry. For each prime $p\mid n$, adjacent denominators $u,v$ cannot both vanish modulo $p$. Thus $[p\nmid uv]\equiv1+[p\mid u]+[p\mid v]\pmod2$. On summing along the path every interior denominator occurs twice, both endpoints are divisible by $p$, and the length is even. The corrections therefore sum to zero. The two values of $Y$ agree modulo four.

Write $M'=\left(\begin{smallmatrix}a&b/2\\2C&d\end{smallmatrix}\right)$, and for $r\mid n$ put $M_r=\left(\begin{smallmatrix}a&rb\\C/r&d\end{smallmatrix}\right)$ and likewise $M'_r$. For matrices with positive lower left entry use

$$
\Phi(M)=(a+d)/C-12s(a,C),\qquad
R(M)=\sum_{r\mid n}\mu(n/r)\Phi(M_r)-f\Phi(M).
$$

Since $\sum_{r\mid n}\mu(n/r)r=f$, we have $R(M)=-12(S(a,C)-f s(a,C))$. Equation (1) gives

$$
R(M)-R(M')\equiv0\pmod {16}. \tag{2}
$$

The $\Phi$ values are integers by the classical Dedekind eta transformation formula (or the integrality of the Rademacher function).

### A contradiction at infinity

Use the Dedekind eta function and put

$$
V(z)=\left(\frac{\eta(z/2)}{\eta(z)}\right)^f
\prod_{r\mid n}\left(\frac{\eta(rz)}{\eta(rz/2)}\right)^{\mu(n/r)}.
$$

Use the canonical logarithm $\log\eta(z)=\pi i z/12+\sum_{j\ge1}\log(1-e^{2\pi i jz})$ on the upper half-plane. In the **logarithmic** Dedekind transformation formula (Lägeler, equation (1.1)) the additive term for $M$ with $C>0$ is $\pi i\Phi(M)/12$ in addition to $\tfrac12\log((Cz+d)/i)$. The latter cancels between each numerator and denominator since $M'_r$ acts on $rz/2$ as $rM(z)/2$. Thus

$$
\log V(Mz)-\log V(z)=\frac{\pi i}{12}(R(M)-R(M')) .
$$

By (2), $W=\exp(\tfrac32\log V)$ is invariant under $M$. This also covers $C<0$ by inversion. For $C=0$ in $\Gamma(2n)$ the action is translation by a multiple of $2n$, and the eta exponents give zero net change since $\sum_{r\mid n}\mu(n/r)r=f$. Thus $W$ is invariant under $\Gamma(2n)$. It is holomorphic on the upper half-plane and meromorphic at the cusps. For the latter, $W^{16}=V^{24}$ is a quotient of products of the modular discriminant at rational dilations, hence meromorphic at every cusp, and $W$ is single-valued on punctured cusp neighborhoods by invariance.

More explicitly, for a positive rational dilation $t$ and cusp matrix $\gamma$, choose $\rho\in\mathrm{SL}_2(\mathbb Z)$ with $\rho\infty=t\gamma\infty$. Then $\rho^{-1}\operatorname{diag}(t,1)\gamma$ is upper triangular with positive rational slope, so $\Delta(tz)$ transformed at the cusp in weight 12 is a constant times $\Delta(uz+v)$ for rational $u>0,v$. This gives a Laurent expansion with finite principal part for the quotient in fractional powers of the local variable. Invariance of $W$ makes it single-valued there, and $W^{16}$ of finite pole order gives a polynomial growth bound for $W$. The same argument for the inverse makes $W$ a modular unit.

Put $N_0=2n$. By the integral basis theorem for congruence cusp forms (Shimura, Theorem 3.52, as applied in Lägeler, Lemma 6.1), the rational expansion of $W$ in $e^{2\pi i z/N_0}$ must have bounded denominators. Indeed multiply by a sufficiently high power of $\Delta$ to obtain a cusp form, solve a nonsingular finite coefficient minor in an integral basis, then divide back by that power of $\Delta$, whose inverse has integral Laurent coefficients. The rational expansion and its contradiction follow directly.

Take $X=e^{\pi i z}=(e^{2\pi i z/N_0})^n$. The eta product gives $V\in 1+X\mathbb Z[[X]]$ with linear coefficient $\mu(n)-f$, which is odd. Indeed the ratio at $r$ contributes $\prod_{j\ge1}(1+X^{rj})$ after its leading power, and all leading powers cancel. Thus $W^2=V^3$ has odd linear coefficient and $W$ has rational coefficients with constant term one. In the binomial series of $(1+(V^3-1))^{1/2}$ the term of degree index $j$ has strictly smaller coefficient valuation at two than all earlier binomial terms in degree $j$, because the successive binomial valuations decrease by $1+v_2(j)$ and the linear coefficient is odd. Consequently the coefficient of $X^j$ in $W$ has valuation $-j-v_2(j!)$, unbounded below. This contradicts bounded denominators and proves the nonvanishing assertion.

## 6. Odd indices with at least two prime factors

Suppose $a=0$ and $L_N$ is square. Put $R=e(p)e(q)$ if $n=pq$, and $R=0$ if $k\ge3$. With $\lambda(c,d)=[\gcd(cd,n)=1]$, we claim
$$
T(8c,d)-T(c,d)\equiv 2R\lambda(c,d)\pmod4. \tag{6.1}
$$

By Section 4 it suffices to compare the three successive doubling bits in the affine chart. Write $c=a_0u$ as there, $d=1$, and choose $4z\equiv u\pmod n$. The divisor formula and the crossing identity of Section 3 give
$$
D(8c,1)-D(c,1)\equiv n\sum_{A\mid a_0,\ m\mid n/a_0}\mu(n/(Am))
\big(2f_m((a_0/A)z)+h(m)\big),
$$
where $h(m)=e(m)-2[m\equiv3\bmod8]=(\chi_{-1}(m)-\chi_{-2}(m))/2$ and $\chi_s(m)=(s/m)$ is the Jacobi symbol. All sign arguments here are units modulo $m$. By scaling, $\sum_{A,m}f_m(A_{a_0/A}z)=\sum_{A,m} f_{Am}(A_{a_0}z)=0$ modulo two. Dropping the signed representatives therefore contributes $\sum_{A,m}\ell(a_0/A)e(m)$ to half the difference modulo two.

When $a_0>1$ the $h$ sum cancels by summation over $A$. When $a_0=1$, the sum for each character is $\prod_{p\mid n}(\chi_s(p)-1)$. If $k\ge3$ this is divisible by eight and the preceding sign correction sums to zero by degree. This proves (6.1) in that case since $j_D=j_T$.

If $n=pq$ and $a_0=1$, the contribution of $h$ to half the difference modulo two is
$$
\ell(p)\ell(q)+(\ell(p)+e(p))(\ell(q)+e(q)).
$$
If $a_0=p$ the only contribution is the sign correction $\ell(p)e(q)$, and similarly for $q$. If $a_0=n$ both sums vanish. Passing from $D$ to $T$ adds the Section 4 correction three times, once per doubling. This cancels the cross terms exactly, leaving $R$ on units and zero elsewhere. This proves (6.1).

Consequently the bit $j=j_T$ obeys
$$
j(c/d)+j(2c/d)+j(4c/d)=R\lambda(c,d). \tag{6.2}
$$
Indeed the three differences telescope starting at $c/2$, which has the same unit status. Shifting the equation also gives $j(8c/d)=j(c/d)$. Write $\lambda(c/d)=\lambda(c,d)$ and $\lambda(c)=\lambda(c,1)$.

### Five rows

Let $t\ne0,1,-1\bmod n$, $A=t$, $B=t-1$, $C=t+1$, and $K(c/d)=j(c/d)+j(d/c)$. Then (6.2) gives
$$
j(c/(2d))=K(c/d)+R\lambda(c/d).
$$
The following table applies the four-term relation. The coordinates and differences are nonzero modulo $n$ and the pairs are valid since $2$ is a unit and $A,B,C$ have pairwise unit differences.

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
using pointwise multiplication for $\sigma$. When $n=pq$, its support is precisely the four positions $(0,\pm1),(\pm1,0)$ in the two prime coordinates. Adding the equations uses $K(A)=W(t/2)+R\rho(t)$, which follows from (6.2). We obtain
$$
PW=SW+RH,\qquad (1+S+S^2)W=R\rho.
\tag{3}
$$
At zero the first formula holds by evenness, and at $\pm1$ it follows from $W(1)=W(2)=0$ and $W(1/2)=R$.

### A period of nine when $R=0$

In this case $PW=SW$. Since $P^2S=SP$, we have $P^3W=S^2W$. Hence $(1+P+P^3)W=0$, or $(1+U^3+U^{-3})W=0$. Multiplication by $U^3(1+U^3)$ shows that nine is a period. Since $n$ is squarefree, $\gcd(9,n)$ divides three. The values at $0,1,-1$ all vanish, so $W=0$ everywhere. The affine reduction shows $j=0$ on every projective pair. This contradicts Section 5.

### An impossible local pattern when $R=1$

Here $n=pq$ with $p<q$ both 3 or 5 modulo eight. Equation (3) gives $S^3W=W$ since $S\rho=\rho$. Applying $S$ and $S^3$ respectively to the first equation of (3) and using $P^2S=SP$ gives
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

The only other possibility is $n=15$. At $t=10$ the four terms on the right in (4) are $1,0,1,1$ respectively. Again the sum is odd. This settles all odd indices with at least two different primes.

## 7. Even indices and their sign equations

Return to $N=2^a M$ with $a\ge1$, and assume $L_N$ is square. For $\gcd(t,d)=1$ put $x=4t$. A useful signed form of Section 3 is
$$
2 f_{|d|}(t)+e(|d|)\equiv H_x(d):=s(8x,d)-s(x,d)\pmod4,\qquad d\equiv1\pmod4
$$
with $s(v,-d)=-s(v,d)$. Indeed for $d<0$ we have $|d|\equiv3\pmod4$, so $[|d|\equiv3\pmod8]=e(|d|)$, and negating $2f$ preserves it modulo four. This sign matters when a parameter crosses zero.

By $P_{2u}=2P_u X_u$ and Möbius inversion,
$$
L_N=\prod_{m\mid n} X_{2^{a-1}wm}^{\mu(n/m)} .
$$
The factors 2 cancel because $n>1$. Multiplying by the square of the denominator product shows that a square forces the unsigned product of all these $X$'s to be square.

### Twice an odd index

For $j=A_{wm}$, $X_j\equiv1\pmod8$ by $X_{j+4}=17X_j+24P_j$, including negative indices. Hence $\prod_j X_j$ has the positive sign if its absolute value is square. For $U=\prod_j(\alpha^j-1)$ in $\mathbb Z[\sqrt2]$ the norm is a positive square, since each factor has norm $-2X_j$ and the number of factors is even. An odd prime dividing both $U$ and its conjugate would give $\alpha^j=1$ and $\alpha^l=-1$ for odd signed $j,l$, impossible on raising to $l,j$. Thus all odd valuations are even. At $\sqrt2$ each factor has valuation one by the odd geometric sum, also for negative powers by inversion. The ring is norm Euclidean by rounding the coefficients. Its units are $\pm\alpha^l$, as one sees by reducing a positive unit to $[1,\alpha)$ and bounding the conjugate by 1. A unit of positive norm is therefore square in $K$, so $U$ is square there.

Define $(-1)^{f'_m(t)}=F'_m(t)=S((A_m,0),(8t,1))$. Its period $m$ follows by swapping, changing $8t$ by $8A_m$ and swapping back. At the odd denominator primes $\alpha^{16t}=i$, so $F'_m(t)=F_{|A_m+16t|}(t)$. The extra factor $i$ is a square in $K$. The signed denominator index scales by $A_u$ when $(m,t)$ becomes $(um,A_u t)$. This proves companion scaling. Testing $U$ at position $A_w t$ now gives $\sum_{m\mid n} f'_m(t)=0$ modulo two.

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

Here $h=1$. Define $(-1)^{b_m(t)}=\prod_{r=\pm t}S((A_m,A_m),(8r,1))$, counting both factors even for $t=0$. With $j=A_m$, $x=4t$ and $d_\pm=j\pm2u x$, $u\equiv1\pmod4$, the choice $u=2-j$ realizes the two symbols as $F_{|d_\pm|}(\pm t)$. At their denominator primes the extra factor is $\zeta^{2-j}$, trivial by the local reciprocity fact. Both determinants are odd.

At unit positions take $t>0$ by symmetry. Subtract the second signed congruence above from the first. Since $d_\pm\equiv j\pmod8$, the constants cancel and the result is $H_x(d_+)+H_x(d_-)$, regardless of the signs of $d_\pm$. The half-shift rule twice gives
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

### Higher powers and paired lifts

Take $a\ge3$. Test the oriented product at $B(A_s,2)$ for any odd positive $s$, and put $l=A_s$. The rows $(hj,j),(l,2)$ have odd determinant. Choose $v$ with $hj+vl=8b$. Necessarily $v$ is even and $v\equiv2\pmod4$ exactly when $h=2$. Adding $v$ times the second row to the first contributes a square power of $i$. The new first row is $(8b,j+2v)$ with second entry 1 or 5 modulo eight. The swap correction depends only on these residues and $l\bmod8$, so its product is 1 by the even multiplicities proved above.

In class 5 the automorphism $\zeta\mapsto\zeta^5$ fixes $i$ and takes $\alpha$ to $-\alpha^{-1}$. It sends the denominator to $B(-8b,1)$ and the numerator to $-i\alpha^{-l}B(l,2)$. The additional unit has trivial symbol by Section 2. Thus the ordinary sign has argument $(-1)^{e(wm)+[h=2]}h A_{wm}/8$ modulo $s$. By the signed formula or the crossing congruence, reversing the position changes its bit by $e(s/\gcd(s,wm))$, where ordinary scaling removes the gcd. At zero this is $e(1)=0$.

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

## 8. Closing the even cases

For $a\ge3$, Section 7 and inclusion-exclusion $D(t,1)=n\sum_{m\mid n}\mu(n/m)s(t,m)$ give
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

For $a=1$ there is a single calculation for all $k\ge2$. Define $R=e(p)e(q)$ for $n=pq$ and $R=0$ otherwise. In the same affine divisor formula put $8z\equiv u\pmod n$. Adding the two bit numerators at $c$ and $4c$ pairs each $J_m$ with its value at four times the argument. Each pair sum is even, so the odd weights disappear modulo four. Section 7 gives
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

### A four-residue certificate for 3 and 5

Write $w=3^i5^j$ with $i,j\ge0$ and $Z(w)=X_w X_{3w} X_{5w} X_{15w}$. A square at $30w$ forces $Z(w)$ square. For $w=1$, $X_{15}=275807=31^2 X_3 X_5$, so $L_{30}=31^2$. For odd $w$ one has $Z(-w)=Z(w)$.

The following table can be checked by the recurrence starting with $X_0=X_1=1$. The factors column lists $X_w,X_{3w},X_{5w},X_{15w}$ in that order modulo $p$. Each pair $(X_h,X_{h+1})$ is $(s,s)$ modulo the indicated prime, so $X_{u+h}=s X_u$ and $Z$ has period $h$ modulo that prime. The final column consists of nonzero nonsquares, verified by raising to $(p-1)/2$ or listing the squares.

| $p$ | $h$ | $s$ | $w$ | Factors | $Z(w)\bmod p$ |
|----|----|----|----|----------------------|-------------|
| 13 | 14 | $-1$ | 3 | $(7,2,12,6)$ | 7 |
| 13 | 14 | $-1$ | 5 | $(2,12,6,11)$ | 11 |
| 71 | 70 | $1$ | 15 | $(43,6,41,43)$ | 28 |
| 83 | 84 | $-1$ | 57 | $(24,7,16,81)$ | 19 |

Since $7\nmid w$ and $w$ is odd, the first two rows force $w\equiv\pm1\pmod7$. Choose its sign so that $w'\equiv1\pmod7$. If $5\mid w$, then $w'\equiv15\pmod{70}$ and the third row excludes it. Otherwise $w=3^i$. The order of 3 modulo 7 is six, with $3^3\equiv-1$, so $3\mid i$. For $i>0$ the signed value is $w'=(-27)^{i/3}$. Since $-27\equiv57$ and $57^2\equiv57\pmod{84}$, the last row excludes it. This accounts for every exponent without a search.

Together with Appendix A this proves the proposed theorem, subject to the two finite verifications specified below.

## Appendix A. At most one distinct odd prime

Write $\alpha=1+\sqrt2$, $\beta=1-\sqrt2$ and $\alpha^n=X_n+P_n\sqrt2$. Then $X_n$ is odd by the recurrence, $X_n^2-2P_n^2=(-1)^n$, and $P_{2n}=2X_nP_n$. In the Möbius product only squarefree divisors contribute. Thus $L_1=1$, $L_{2^a}=2X_{2^{a-1}}$ for $a\ge1$, and for an odd prime $p$ and positive $a,b$,

$$
L_{p^b}=\frac{P_{p^b}}{P_{p^{b-1}}},\qquad
L_{2^ap^b}=\frac{X_{vp}}{X_v},\qquad v=2^{a-1}p^{b-1}.
$$

The pure powers of two have valuation one. At an odd prime, $P_p=y^2$ implies $X_p^2+1=2y^4$. [Ribenboim, §2.3](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf) states Ljunggren's result with the first coordinate doubled. Its positive solutions give $(X_p,y)=(1,1),(239,13)$, at indices 1 and 7. The sequence $X_n$ increases strictly for $n\ge1$.

For $b\ge2$ put $v=p^{b-1}$ and $x=X_v>1$. Dividing the difference of $p$th powers with root sum $2x$ and product $-1$ gives $4x^2+1$ for $p=3$, and $(8x^3+5x)^2-(x^2-1)$ for $p=7$. Both fall strictly between consecutive squares. For 7 the subtracted quantity is positive and less than $2(8x^3+5x)-1$.

The other odd prime powers and the small multipliers in the even branch admit the following common trace check.

### Trace check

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

### A coefficient estimate for odd $q\ge21$ and $v\ge27$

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

### A logarithmic bound for $1\le v\le26$

Suppose $X_N=X_v y^2$ where $N=vq$, $q$ is odd and at least three. Let $K=\mathbb Q(i,\sqrt2)$, $w=1+\epsilon\alpha^{-2N}=2X_v y^2\alpha^{-N}$ and $F=K(\sqrt w)$. The field is totally imaginary of degree $d=4$ or $8$. When the extension is quadratic, $\sqrt{2X_v\alpha^{-N}}$ is an integral generator over $K$. Its order has relative discriminant ideal $(8X_v)$ since $\alpha$ is a unit. Using $|\Delta_K|=256$ and the tower formula gives

$$
|\Delta_F|\le256^2(8X_v)^4=2^{28}X_v^4<e^{128}
$$

for $v\le26$, including the trivial extension. This uses $X_v<\alpha^v$, $\log\alpha<1$, $\log2<0.7$. The same bound with $e^{320}$ holds through 63.

Put $u=1+\sqrt w$ with the positive square root at the chosen place. Its product with $1-\sqrt w$ is a unit, so $u$ is a unit. At any embedding both factors have absolute value at most $3\alpha^N$, and their product has modulus at least $\alpha^{-2N}$. Hence $|\log|\tau(u)||\le4N$. At the chosen place $0<|u/2-1|<\alpha^{-2N}/2$.

We use [Bérczes, Evertse and Győry, arXiv:1301.7168v1](https://arxiv.org/pdf/1301.7168v1), Lemmas 3.5 and 3.9 and Proposition 3.10. Here are the details of the constants.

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

### Finite verification

Use the first command for this proof. The second reproduces the larger ranges of the earlier draft.

~~~sh
python3 review/check-sparse.py --short
python3 review/check-sparse.py
~~~

A square quotient makes $X_vX_{vq}$ an integer square. A negative character rules this out. Zero is always retained. For the original direct range $64\le v<q<1024$ with odd $q$, the script uses recurrence tables modulo primes through 157, ending each table at the return of $(X_n,X_{n+1})$ to $(1,1)$. There are $\sum_{j=1}^{480}(2j-1)=230400$ pairs.

The starting calculation uses the same tables for selected primes under 200,000. The actual period must divide $55440v$. All odd classes modulo 55440 outside the desired conclusion are eliminated. The conclusion is $q\equiv1\bmod M$ for odd $v$ and $q\equiv\pm1\bmod M$ for even $v$, with $M=27720$ except $M=13860$ for $v=16$. Since $X_{-n}=(-1)^n X_n$, we can choose $Q=\pm q$ with $Q\equiv1\bmod M$ while preserving $X_{vQ}$.

For a new prime $r\nmid M$ and even $k\mid M$ consider $a_t=X_{v+vkt}$. The step $vk$ is even, so the exact recurrence is

$$
a_{t+2}=2X_{vk}a_{t+1}-a_t.
$$

The new script checks directly modulo each trial prime $p$ that $(a_r,a_{r+1})$ equals $(a_0,a_1)$ or its negative, permitting the latter only when $-1$ is a square. The recurrence is reversible. Thus the character repeats for every integer $t$, including negative ones. If $\delta=(Q-1)\bmod r$ then $t\equiv \delta k^{-1}\bmod r$. Every nonzero $\delta$ is eliminated, including $\delta=-1$. Consequently $Q\equiv1\bmod Mr$. Use even $2\le k<5000$ dividing $M$. Try $p=h-1,h+1,2h+1$ with $h=kr$, and additionally $h=kr^2$ when $r\le63$. Retain primes by sieving. The tested period justifies each exclusion independently of the choice of candidates. Sieve primality and the final modulus comparison use exact integer arithmetic.

For $v\le26$, the 51 primes from 13 through 263 give minimum modulus greater than $2^{350}>e^{235}+1$. For $v\le63$, the 149 primes from 13 through 900 give minimum modulus greater than $2^{1200}>e^{620}+1$. Either calculation in its respective range forces $Q=1$, contradicting $q\ge3$.

## Verification and references

Run the following commands from the dominoes directory with Python 3.10 or newer, using the standard library with assertions enabled.

~~~sh
python3 review/check-basics.py
python3 review/check-sparse.py --short
~~~

The first program verifies the finite comparison of the quadratic sign and the floor sum in Section 3. The second gives the covering congruences in Appendix A. See the [audit and optional tests](pell-audit.md) for independently implemented checks of the earlier version and for the exact scope of the computations.

* R. K. Guy, *Unsolved Problems in Number Theory*, 2nd ed., 1994, p. 18, as cited in [Guo and Tao, Section 3](https://arxiv.org/abs/2605.28195). See also [OEIS A008555](https://oeis.org/A008555).
* P. Ribenboim, [Pell numbers, squares and cubes](https://doi.org/10.5486/PMD.1999.1987), 1999, Sections 2 and 3. M. Le, [On Ribenboim's problem concerning Pell sequences](https://zbmath.org/6173945), 2002, pp. 510–516. The latter attribution is based on the indexed summary.
* A. Bérczes, J.-H. Evertse and K. Győry, [arXiv:1301.7168v1](https://arxiv.org/abs/1301.7168v1), Lemmas 3.5 and 3.9 and Proposition 3.10.
* H. Rademacher and E. Grosswald, *Dedekind Sums*, 1972. G. Shimura, *Introduction to the Arithmetic Theory of Automorphic Functions*, 1971, Theorem 3.52.
* A. P. Ogg, *Diophantine equations and modular forms*, 1975, pp. 14–27. A. Lägeler, [The values of Dedekind sums](https://arxiv.org/abs/2612.03767), especially Section 1.3, equation (1.1) and Lemma 6.1.

[Detailed source comparison and search limits](pell-literature.md)
