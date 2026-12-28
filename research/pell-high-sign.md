# Pell signs when the index is divisible by eight

**Proposed result for independent review.** Ian Doxsee used Astra extensively in the mathematics, computation and writing. We make no claim of priority. The proof uses the [ordinary sign list](pell-symmetry.md) and the [orientation argument for four times an odd index](pell-four-sign.md).

Let $a\ge3$, $h=2^{a-2}$ and $M$ be odd with at least two distinct prime factors. Write $R=\operatorname{rad}(M)$ and $w=M/R$. For positive odd integers use $A_u=\pm u\equiv1\bmod4$ and $e(u)=[u\equiv\pm3\bmod8]$. Let $F_s=(-1)^{f_s}$ be the ordinary Pell sign list modulo $s$.

**Proposition.** Suppose $L_{2^a M}$ is square. For every positive odd $s$ we have
$$
\prod_{m\mid R}F_s\left((-1)^{e(wm)+[h=2]} h A_{wm}/8\right)=1. \tag{1}
$$
Positions are taken modulo $s$, with division by eight interpreted modulo $s$. Equivalently,
$$
\sum_{m\mid R} f_s(h A_{wm}/8)
\equiv\sum_{m\mid R}(e(wm)+[h=2])e(s/\gcd(s,wm))\pmod2. \tag{2}
$$
The right side agrees for two positive odd lifts $s,s'$ with $s\equiv s'\bmod M$ and $s\equiv\pm s'\bmod8$. No coprimality between $s$ and $M$ is required.

## 1. Orientation

Set $\alpha=1+\sqrt2$, $\zeta=(1+i)/\sqrt2$, $K=\mathbb Q(\zeta)$ and $z=\alpha^h/\zeta$. Use the list of indices $j=A_{wm}$ for $m\mid R$. By $P_{2k}=2P_k X_k$ and Möbius inversion, a square $L_{2^aM}$ implies $\prod_j X_{2hj}$ square. Now $(z^4)^j-1=-2\alpha^{2hj}X_{2hj}$. Thus $\prod_j(1-z^j)$ is square in $K$ by [the fourth-root argument](pell-four-sign.md#1-orientation). All its hypotheses continue to hold. In particular $v(1-z)=1/4$ for $v(2)=1$ since $v(\alpha^h-1)\ge1/2$, and $v(1-z^8)\ge7/2$ since $\alpha^8-1$ divides $\alpha^{8h}-1$.

The product of the factors $-\zeta^j$ is square, so $\prod_j(\alpha^{hj}-\zeta^j)$ is square as well. Put $k=A_s$. Taking the symbol at the odd primes of $\alpha^k-i$ gives
$$
\prod_j S((hj,j),(k,2))=1. \tag{3}
$$
We use the row notation of the [reciprocity proof](pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember). The determinant is odd since $j,k$ are odd.

## 2. Changing the numerator

For each $j$ choose an integer $l$ with $hj+lk=8b$ for an integer $b$. It is even since $h$ is even. Add $l$ times the second row of (3) to the first. This does not change the symbol, since the multiplier $i^l$ is square. The new rows are
$$
(8b,v),\quad (k,2),\qquad v=j+2l.
$$
Here $v$ is 1 or 5 modulo eight. Indeed $l\equiv -hj k^{-1}\bmod4$, so $l\equiv2\bmod4$ precisely when $h=2$. Hence
$$
[v\equiv5\bmod8]\equiv e(wm)+[h=2]\pmod2.
$$
Swap the rows. By Hilbert reciprocity the correction depends only on the two rows modulo eight. Its product over $j$ is 1 since each residue class of $j$ modulo eight occurs evenly often, as in the orientation argument.

If $v\equiv1\bmod8$, the resulting sign is $F_s(b)$. If $v\equiv5\bmod8$, apply the automorphism $\zeta\mapsto\zeta^5$, which fixes $i$ and sends $\alpha$ to $-\alpha^{-1}$. It takes the denominator to $\alpha^{-8b}-\zeta$ and the numerator to
$$
-\alpha^{-k}-i=-i\alpha^{-k}(\alpha^k-i).
$$
The unit $-i\alpha^{-k}$ contributes trivial symbol against the new denominator. By [the local reciprocity fact](pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember) we can replace its denominator row by $(0,1)$, which has only dyadic support. Thus the sign is $F_s(-b)$. Since $b\equiv hj/8\bmod s$, this proves (1).

## 3. Removing the position signs

At a unit position the [crossing identity](pell-dedekind.md#1-counting-crossings) gives
$$
f_s(-t)+f_s(t)\equiv e(s)\pmod2.
$$
Indeed negation replaces each crossing count $N(u)$ by $(s-1)/2-N(u)$, reversing the difference of the two counts. At a general position put $g=\gcd(s,t)$. By [ordinary scaling](pell-symmetry.md#3-proof-of-the-reduction) the right side becomes $e(s/g)$, including the zero position. This proves (2) since $h$ is a power of two. The lift assertion follows from $wm\mid M$ and $e(s/g)\equiv e(s)+e(g)\bmod2$.

In fact the right side in (2) is zero for three or more distinct odd primes. As $m$ ranges over divisors of $R$, each of the two factors is an affine function modulo two of the bits $[p\mid m]$ for $p\mid R$. In the second factor the bit for $p$ has coefficient $e(p)[v_p(s)\ge v_p(M)]$. Every monomial in the product involves at most two bits, so it sums to zero if there are at least three bits. For $R=pq$ only the cross term survives, giving
$$
e(p)e(q)\big([v_p(s)\ge v_p(M)]+[v_q(s)\ge v_q(M)]\big)\bmod2.
$$

## 4. Optional verification by Jacobi symbols

Run **python3 pell-high-sign.py** with assertions enabled and SymPy installed. The [checker](pell-high-sign.py) evaluates the original symbols using the relative norm to $\mathbb Q(i)$. For $j\equiv1\bmod4$ this norm is
$$
N_{K/\mathbb Q(i)}(\alpha^{hj}-\zeta^j)
=(1-i)(1+(-1)^{[j\equiv5\bmod8]}2iP_{hj}).
$$
Indeed the other factor is $\alpha^{-hj}+\zeta^j$ since $hj$ is even. Away from two, $\alpha^k-i$ generates the extension of the Gaussian ideal of $G_k=P_{u+1}+iP_u$ with $u=(k-1)/2$, by the [ordinary Gaussian factorization](pell-twin-symbol.md#1-keeping-track-of-one-gaussian-factor). The quotient by $G_k$ has order $P_s$ and uses $i=-P_{u+1}/P_u$ modulo $P_s$ by coprimality of consecutive Pell numbers. The checker divides out the symbol of $1-i$, independent of $j$, and compares the remaining Jacobi symbol to the sign in (1).
