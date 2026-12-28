# Review of the quadratic signs in the Sylvester–Pell classification

*Internal audit using Astra extensively. This is a separate derivation within the project. External review is still pending.*

**Finding.** I found no invalid inference in the passage from an odd-index square to the simultaneous Pell sign constraints, or from those signs to the arithmetic Dedekind congruences. Both finite certificates used for these steps pass an independent implementation. Section 3 below also gives a proof of sign scaling without the state search.

This review covers [the twin-symbol note](../pell-twin-symbol.md) §§1–3, [the symmetry note](../pell-symmetry.md) §§1 and 3, [the floor note](../pell-floors.md) §§1–3 and the arithmetic parts of [the Dedekind note](../pell-dedekind.md) §§1–2. Section 7 checks the separate single-prime branch of the [classification](../pell-classification.md). The later projective equations, even-index orientations, modular-period interpretation, twisted values and eta argument are outside this verdict. Neither the one-prime symmetry conjecture nor the recognition of a modular form enters the results reviewed here.

## 1. Orienting the factors and evaluating the symbol

Use $K=\mathbb Q(\zeta)$, $\zeta=(1+i)/\sqrt2$, $\alpha=1+\sqrt2$, $\beta=-1/\alpha$ and $\alpha^j=X_j+\sqrt2P_j$. Fix $j\equiv1\pmod4$, with either sign, and put $l=(j-1)/2$. Since $l$ is even, $\alpha^{-l}=\beta^l$. Thus
$$
\alpha^{-l}\frac{\alpha^j-i}{\alpha-i}
=\frac{\alpha\alpha^l-i\beta^l}{\alpha-i}
=X_l+(1+i)P_l=P_{l+1}+iP_l=:G_j.
$$
The Gaussian norm is $P_{l+1}^2+P_l^2=P_j$, by addition of indices. In particular it is positive and odd even if $j<0$.

If a Gaussian prime divides both $G_j$ and $\overline{G_h}$, extend it to a prime of $K$. The residue characteristic is odd. The identity just proved and its complex conjugate imply $\alpha^j=i$ and $\alpha^h=-i$. Raising to the powers $h$ and $j$ respectively yields $i=-i$, since $j,h\equiv1\pmod4$. All the powers here are legitimate because $\alpha$ is a unit. Thus for any product $G$ of these factors, $G$ and $\bar G$ are coprime in $\mathbb Z[i]$. If $G\bar G$ is a square, unique factorization makes $G$ a square times a Gaussian unit. Each Gaussian unit has a square root in $K$. This argument permits repeated factors and shared primes among the factors of $G$.

Write $B(u,v)=\alpha^u-\zeta^v$ and denote the odd-prime symbol of $B(V)$ at $B(W)$ by $S(V,W)$, including all prime-ideal multiplicities. At a common odd prime of the two elements, the order of $\zeta$ would divide $\det(V,W)$. Its order remains eight because $\zeta^4=-1$. Consequently odd determinant suffices, without any coprimality condition on the first coordinates.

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

## 2. Reciprocity, locality and periodicity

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

## 3. A direct proof of the scaling identity

Here is a replacement for the graph in §3 of the symmetry note. For $V=(u,v)$, $W=(w,d)$ with $\delta=ud-wv$ odd, set
$$
\Psi(V,W)=[d\text{ even and } d\not\equiv2\delta\pmod8].
$$
For an odd signed integer $c\equiv5\pmod8$ put $V^*=(cu,v)$ and similarly for $W^*$. I claim
$$
S(V,W)S(V^*,W^*)=(-1)^{\Psi(V,W)}. \tag{A}
$$
For $c\equiv1\pmod8$ the analogous difference is always zero by the row reduction below. Formula (A) has zero bit when $d=1$, giving exactly $F_{mn}(A_n t)=F_m(t)$ without a gcd hypothesis.

**Local estimate.** Write $r_V=B(V^*)/B(V)$. For local square classes one can use $c=5$ by §2. Since $\nu(\alpha^4-1)=10$, $r_V$ belongs to $1+\pi^7\mathcal O$ for this representative, and it is square if $v$ is odd, by the bound $10-1=9>8$.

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

## 4. Removing repeated prime powers

For odd $N>1$ put $R=\operatorname{rad}(N)$, $w=N/R$. In the Möbius formula only divisors of $R$ contribute. Changing each denominator factor to a numerator multiplies the value by an integer square. Consequently a square $L_N$ forces $\prod_{m\mid R}P_{wm}$ square. For odd indices $P_{-j}=P_j$ and $A_{wm}=A_w A_m$. Apply §1 to the oriented product and take the common denominator row $(8A_w t,1)$. Sections 2–3 give
$$
1=\prod_{m\mid R}F_{wm}(A_wt)=\prod_{m\mid R}F_m(t).
$$
For $R=pq$, $F_1=1$ and substituting $A_p t$ in the three-sign identity gives $F_q(A_p t)=F_q(t)$, and conversely with $p,q$ exchanged. No invertibility of $w$ modulo $R$ is assumed. In particular at arbitrary $t$ the sign for modulus $m$ reduces to modulus $m/g$ at position $t/A_g$, where $g=\gcd(m,t)$. Replacing $A_g$ by $g$ here can change a bit.

## 5. Signed floor sums and the finite proof

Write $F_q(t)=(-1)^{f_q(t)}$ with $f_q(t)$ a bit. The assertion for odd $q>0$ and $\gcd(q,t)=1$ is
$$
f_q(t)\equiv\sum_{q/8<i<3q/8}
\left(1+\left\lfloor\frac{32it}q\right\rfloor+
\left\lfloor\frac{64it}q\right\rfloor+
\left\lfloor\frac{128it}q\right\rfloor\right)\pmod2.
$$
For $a=1,3$ write $L_a(x)=\lfloor(ax-1)/8\rfloor$ and $D_a(x,y)=\sum_{i=1}^{L_a(x)}\lfloor yi/x\rfloor$, taking $D_a(0,y)=0$. An upper limit $m<0$ means the negative of the sum from $m+1$ to zero. Put $D=D_1+D_3\bmod2$. The rectangle argument for positive coprime $x,y$ works because $i<ax/8$ implies $yi/x<ay/8$, and the line has no positive lattice point in the rectangle. For $X,Y>0$ coprime, set $b=[8\mid X]$. Reversing the sum gives
$$
\begin{aligned}
L_a(-X)&=-1-L_a(X)-b,\\
D_a(X,-Y)&=-D_a(X,Y)-L_a(X),\\
D_a(-X,Y)&=-D_a(X,Y)-bL_a(Y),\\
D_a(-X,-Y)&=D_a(X,Y)+L_a(X)+b(L_a(Y)+1).
\end{aligned}
$$
The endpoint term when $8\mid X$ is valid because $Y$ is odd. Thus for both entries negative the rectangle formula loses exactly one at each $a$, which cancels in the bit. If one coordinate vanishes the other is $\pm1$ and both sides of the bit identity vanish. The shear $y\mapsto y+nx$ adds $n\sum_a L_a(x)(L_a(x)+1)/2$, also valid at zero. Shifting $x$ by 16 changes $L_a$ by $2a$, and the sum of the two triangular numbers changes by an even integer. Both correction rules therefore use only residues modulo 16.

Set $x=A_q$, $y=8t$ with $\gcd(q,t)=1$. For $h=4,8,16$ each $(x,hy)$ is primitive. Since $x$ is odd, the right side of the proposed formula is
$$
L_3(x)-L_1(x)+\sum_{h=4,8,16}D(x,hy)\pmod2,
$$
including $x<0$ by the displayed reversal rules. If $G=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\Gamma(16)$, its action on $(x,hy)$ uses $\left(\begin{smallmatrix}a&b/h\\hc&d\end{smallmatrix}\right)$, an integral unimodular matrix. The total change in the floor bit depends only on $G$ and the initial column modulo 16. The same holds for the symbol bit since the second column $(2,1)^T$ returns modulo eight and the intervening corrections are local. The change of the difference is therefore constant on each initial residue class.

Primitive columns agreeing modulo 16 lie in the same $\Gamma(16)$ orbit. Complete them to determinant-one matrices and adjust one second column by a multiple of its first to match the other second column modulo 16. The quotient sends one primitive column to the other and belongs to the kernel. It thus suffices to show equality at one base per class and its images under a generating set of the kernel. The preceding change rule makes the inverse transformations valid as well.

**Review of the supplied code.** In `pell-levels-local.py` the polynomial $1+x-x^3$ represents $\alpha$, and its inverse is $\alpha-2$. The resultant is the absolute norm. The odd part has at most one prime divisor in the chosen representatives. The irreducible gcd with $x^4+1$ proves there is just one prime ideal over that prime in the support, since $\mathcal O_K=\mathbb Z[\zeta]$ and the polynomial is separable at odd primes. Dividing the norm exponent by the gcd degree recovers the valuation. Euler's criterion in that quotient is appropriate. The packed test `i & 9` selects precisely the primitive rows modulo two. The swap, terminal and unit indices are disjoint. The proof computations use the actual local characters, independent of the exploratory elimination procedure `reduce_labels` in `pell-levels.py`.

In `pell-symmetry.py`, `prove_scaling` checks the accumulated bit on both transitions at all reached states and checks all possible terminal rows with first coordinate zero. The residue zero test is applied only as a condition on a potential terminal row. Actual Euclidean reduction ends at an exact zero. The comparison is valid for reverse steps by consistency. In `pell-floors.py`, `word` verifies its reconstructed operation product, `rowbit` follows the transformed second column as well as the first, and `floorbit` implements a top shear by two swaps enclosing a bottom shear. Left multiplication uses kernel generators $\overline{EV}^{-1}EV$ in the correct order. I reproduced the reported 1,536 states, 128 terminal rows, 690 generators and 5,520 generator comparisons.

**Independent certificate.** [check-basics.py](check-basics.py) uses only the Python standard library. It imports no functions or tables from the proposed proof. The possible first coordinates run from $-4$ to 3. Norms are computed using $X_u,P_u$. For odd $v$ they are $4X_u^2-2$ if $u$ is even and $2(2P_u-\chi_2(v))^2$ otherwise, where $\chi_2(v)=(2/v)$ interpreted by $v\bmod8$. For even $v$ the norms are $4X_u^2$ or $8P_u^2$ according as $4\mid v$ or not. These follow by pairing $\zeta^v$ with $\zeta^{-v}$ first. The script enumerates the roots of $z^4=-1$ in $\mathbb F_p$ or $\mathbb F_{p^2}$ and checks a single Frobenius orbit for each odd support. Unit corrections for odd second entries use the odd part of the absolute norm modulo 16, since each relevant residue size is 1 or 9 modulo 16.

For the kernel, the script uses **right** multiplication by a quarter turn and both unit shears in the top row. For any edge $U=VE$ it takes $U\bar U^{-1}$, where the bar selects the representative of the residue matrix. Along a word the resulting factors telescope, proving generation of the kernel. Including inverses is automatic by reversing edges. The script finds 3,072 residue matrices and 915 distinct nonidentity generators. It evaluates both sides directly at the eight bases with $x=1,-3,5,-7$ and $y=8,-16$ (using $y=0$ instead of $-16$ for $x=1$), and at every generator image. This avoids the original floor-change code. It computes the symbol by reducing until the **denominator** has first entry zero. All 7,328 comparisons agree.

## 6. Arithmetic conversion to Dedekind sums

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
The difference on the left is an integer. In particular there is no division by a nonunit at two when $3\mid q$. Equivalently $B_q(32t)-B_q(4t)\equiv2f_q(t)+e(q)$ for $B_q(v)=q s(v,q)+(q-1)/4$. Also $f_q(-t)+f_q(t)\equiv e(q)\pmod2$ by complementation of both counts. Use §4 at nonunit positions, giving $e(q/\gcd(q,t))$ for the latter bit. The convention $s(v,1)=0$ makes the empty case valid.

The cotangent identities in §2 of the Dedekind note follow by substituting $d=(ab-1)/(a+b)$, $v=(a^2-1)/(2a)$, $w=(b^2-1)/(2b)$. In particular $vb+wa+dw+vd-3ab=2vw-2ab-1$. For odd composite modulus and a sum restricted to unit multipliers, the same pointwise identity requires only that the two original arguments and their sum be nonzero modulo the modulus. Each cotangent is then finite, neither $a$ nor $b$ vanishes, and $a+b\ne0$. Doubling permutes the summation set. This justifies that use of the identities beyond prime level. The prime-level integrality in §2 uses $q\ge5$, as stated. It need not be imposed on the arithmetic crossing congruence.

## 7. Other checks and scope

The [single-prime argument](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#2-a-nonsquare-estimate-for-every-higher-odd-prime-power) is consistent. For exponent one it invokes Ljunggren's theorem on $x^2+1=2y^4$ as an external result. In higher powers $v=p^{b-1}$ is odd, so the quotient for $p=3,7$ follows by the recurrence for the divided difference with sum $2X_v$ and product $-1$. In the latter case $A=8X_v^3+5X_v$ satisfies $0<X_v^2-1<2A-1$. In the remaining cases the trace completion has its uniquely lowest two-adic valuation at the last term, since the coefficients drop by $1+v_2(i)$ at step $i$ and the final trace has valuation zero or one. When the final exponent is odd, $p\ge11$ and $J\ge2$ suffice. The stated error bound is below $4^{-J}$ because $4\cdot 2^{(p-1)/2}<\alpha^p$ at $p=5$ and the right side grows faster. The squarefree and higher-power arguments are separate.

The twin-specific representative tests in §§4–8 of the twin note are unnecessary for this sign reduction. I replayed the supplied Python check of its 80 signs, 2,500 signature comparisons and sieve. I also replayed the Dedekind script on its 8,150 unit positions. Independently, the final diagnostic in [check-basics.py](check-basics.py) compares literal Jacobi symbols to the local rule and the scaled floor formula for every position at odd moduli 1 through 201. It checks 8,283 units and 1,918 nonunits, using the crossing and Dedekind congruences on the units. These bounded diagnostics supplement the kernel proof.

Run from the directory containing this review with assertions enabled.

```sh
python3 check-basics.py
```
