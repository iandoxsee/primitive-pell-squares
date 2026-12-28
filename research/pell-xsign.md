# Dedekind signs for twice an odd index

**Proposed result for independent review.** Ian Doxsee used Astra extensively in deriving, testing and writing this argument. We make no claim of priority.

Let $P_j$ and $X_j$ be the Pell and associated Pell numbers defined by $\alpha^j=X_j+\sqrt2 P_j$ for $\alpha=1+\sqrt2$. The primitive Pell factor is $L_n=\prod_{d\mid n}P_{n/d}^{\mu(d)}$. We use the [ordinary Pell signs](pell-symmetry.md) and their [Dedekind congruence](pell-dedekind.md).

For every positive odd integer $m$ put $A_m=\pm m\equiv1\bmod4$. For any integer $t$ define
$$
F'_m(t)=S((A_m,0),(8t,1))=(-1)^{f'_m(t)}.
$$
Here $S$ is the quadratic symbol from [Section 3 of the sign-list proof](pell-symmetry.md#3-proof-of-the-reduction). The sign tests $\alpha^{A_m}-1$ at all odd prime ideals of $\alpha^{8t}-\zeta$, with multiplicities, in $\mathbb Q(\zeta)$ where $\zeta=(1+i)/\sqrt2$. The odd determinant guarantees a nonzero sign.

**Necessary condition.** If $M>1$ is odd, $R$ is its radical and $L_{2M}$ is a square, then for every integer $t$
$$
\prod_{m\mid R}F'_m(t)=1. \tag{1}
$$
The signs are periodic modulo $m$ and satisfy $F'_{mu}(A_u t)=F'_m(t)$ for every positive odd $u$.

**Evaluation.** For $\gcd(t,m)=1$ set $x=4t$, $e(m)=[m\equiv\pm3\bmod8]$, and
$$
B_m(v)=m s(v,m)+(m-1)/4,\qquad J_m(v)=B_m(v)-B_m(v/2),
$$
where $s$ is the Dedekind sum and division by two uses the inverse modulo $m$. Then
$$
2f'_m(t)\equiv J_m(8x)+J_m(2x)+g(m)\pmod4,
\quad g(m)=\frac{m^2-1}{24}-e(m)\equiv2\left\lfloor\frac{A_m}8\right\rfloor\pmod4. \tag{2}
$$
Rational congruences use the valuation at two, so odd denominators present no problem, including when $3\mid m$. The last congruence follows by considering $A_m$ modulo 16. At $m=1$ all sums are zero.

## 1. Reduction to ordinary Pell signs

Periodicity follows by subtracting $8A_m$ from the first entry of the denominator row. At every odd prime of the numerator we have $\alpha^{A_m}=1$, so the reversed symbol is unchanged. The swap correction depends only on the rows modulo eight by [Hilbert reciprocity](pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember). In particular $F'_m(0)=1$ since $1-\zeta$ has only dyadic support.

Write $j=A_m$ and $d=j+16t$. At the primes in the denominator $\alpha^{16t}=i$, so $\alpha^d-i=i(\alpha^j-1)$. As $i=\zeta^2$ and $d\equiv1\bmod4$,
$$
F'_m(t)=F_{|d|}(t).
$$
Replacing $m,t$ by $mu,A_u t$ replaces $d$ by $A_u d$. Thus the [ordinary scaling lemma](pell-symmetry.md#3-proof-of-the-reduction) gives the asserted scaling.

## 2. The square condition

Set $w=M/R$. By $P_{2k}=2P_k X_k$ and Möbius inversion, a square $L_{2M}$ makes $\prod_{m\mid R}X_{wm}$ square. In fact the signed product $\prod_{m\mid R} X_{A_{wm}}$ is also square. Its absolute value is the same and each signed factor is 1 modulo 8, since $X_{j+4}=17X_j+24P_j$ and $A_{wm}\equiv1\bmod4$. A negative odd square would be 7 modulo 8.

Consider $U=\prod_{m\mid R}(\alpha^{A_{wm}}-1)$ in $\mathbb Z[\sqrt2]$. Its norm is a positive square since for odd $j$ the norm of $\alpha^j-1$ is $-2X_j$ and there are evenly many factors. No odd prime ideal divides both $U$ and its conjugate. Otherwise $\alpha^j=1$ and $\alpha^h=-1$ there for two odd signed indices, giving opposite values for $\alpha^{jh}$. Consequently all odd valuations of $U$ are even. Its valuation at $\sqrt2$ is even too, because each odd signed power contributes exactly one by the geometric sum.

The ring $\mathbb Z[\sqrt2]$ is norm Euclidean by rounding both coefficients, and its units are $\pm\alpha^k$. For the latter fact, after adjusting sign and power one has a unit $u$ in $[1,\alpha)$. Its conjugate has absolute value at most 1, so the coefficient of $\sqrt2$ has absolute value less than $(\alpha+1)/(2\sqrt2)<2$. Checking $0,\pm1$ using the norm leaves only $u=1$. Thus $U$ is square times a unit of positive norm, which is square in $\mathbb Q(\zeta)$ since $-1=i^2$ and $\alpha$ has norm $-1$. Taking the symbols with common denominator $\alpha^{8A_w t}-\zeta$ and applying scaling proves (1).

## 3. Changing the denominator in the Dedekind formula

Choose $t>0$ in its residue class large enough for $d=j+16t$ to be positive. Put $x=4t$, so $d=j+4x$. The ordinary crossing identity and its sum-of-squares evaluation give
$$
2 f'_m(t)+e(m)\equiv s(8x,d)-s(x,d)\pmod4.
$$
Indeed $d\equiv j\bmod16$ is 1 modulo 4 and the factor $d^2$ multiplying the Dedekind difference can be dropped as it is 1 modulo 4. The difference is integral at two by the sum-of-squares identity.

Use the convention $s(h,-k)=-s(h,k)$. For $4\mid k$, $k>0$, and $h$ prime to $k$,
$$
s(h+k/2,k)=-s(h,k)+3s(h,k/2)-s(h,k/4).
$$
The even summands are unchanged. In the odd summands replace the shifted sawtooth via $((z+1/2))=((2z))-((z))$. The sum with doubled argument over all indices is $s(h,k/2)$ by grouping the two lifts of each residue, and its even part is $s(h,k/4)$.

Apply Dedekind reciprocity to both terms of $s(8x,d)-s(x,d)$, use the last identity at $h=j,k=8x$ and $s(d,x)=s(j,x)$, then apply reciprocity back to denominators $j$. This yields
$$
\begin{aligned}
s(8x,d)-s(x,d)
={}&-s(8x,j)+3s(4x,j)-s(2x,j)-s(x,j)\\
&+\frac{-16xj-8x^2-7j^2+7}{24jd}.
\end{aligned}
$$
For $j<0$ the constant in reciprocity has the opposite sign, which cancels because the four coefficients sum to zero. The final fraction is congruent modulo four to $-7(j^2-1)/24\equiv (m^2-1)/24$ modulo four since $4\mid x$ and $jd\equiv1\bmod4$.

In the four Dedekind terms the constants in the definition of $B_m$ cancel. The common multiplier $1/j$ can be dropped modulo four since $j\equiv1\bmod4$ and the differences are integral at two. The result is
$$
-B_m(8x)+3B_m(4x)-B_m(2x)-B_m(x)
\equiv -J_m(8x)-J_m(2x).
$$
Indeed the difference is $2(B_m(4x)-B_m(x))$, zero modulo four by the sum-of-squares identity and additivity of the crossing count modulo two. Both $J_m(8x)$ and $J_m(2x)$ have the same parity by that same additivity, so we may negate their sum. This proves (2). In particular $F'_m(-t)=F'_m(t)$ by oddness of the Dedekind sum, first at unit positions and then everywhere by scaling.

## 4. Optional verification

Run **python3 pell-xsign.py** with assertions enabled and SymPy installed. The [checker](pell-xsign.py) compares the formula with direct Jacobi symbols and tests the scaling identity. For $k=8t$ the relative norm of the denominator to $\mathbb Q(\sqrt2)$ is $\alpha^k\sqrt2(\sqrt2 X_k-1)$. Modulo the odd factor $\sqrt2 X_k-1$ one substitutes $\sqrt2=2X_k$ in $\mathbb Z/(2X_k^2-1)$. This gives the symbol by compatibility with ideal norms as in the [ordinary Jacobi calculation](pell-twin-symbol.md#2-the-test-and-its-integer-evaluation).
