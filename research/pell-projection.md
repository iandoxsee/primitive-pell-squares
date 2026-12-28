# Removing odd factors from the reciprocal condition

**Proposed proof for independent review.** Ian Doxsee used Astra extensively in the mathematics and writing. This extends the [reciprocal-root proof](pell-reciprocal.md). We make no priority claim. The bound is deliberately large to give an effective argument with elementary estimates.

Write $m=(q-1)/2=hn$ for a prime $q>7$, with $h$ a power of two and $n$ odd.

**Theorem.** Let $d\mid n$. Suppose
$$
2^j\equiv-1\pmod{n/d}\quad\text{for some }j\ge0,\qquad
q>(2^{165}d^{18})^{4d}.
$$
Then every multiplier $c$ preserving the [Pell sign list](pell-symmetry.md) satisfies $c^{2d}=1\bmod q$. In particular, at most $2d$ residues modulo $q$ can contain a smaller odd prime $p$ with $L_{p^a q^b}$ square for any positive exponents. If $d=1$ the separate reciprocal-root argument removes the size condition entirely.

~~~text
Start with the odd part n of (q−1)/2
           ↓  divide by an odd factor d
If powers of 2 reach −1 modulo n/d and q passes the size bound
           ↓
Only multipliers of order dividing 2d remain possible
~~~

The result allows $d$ to grow with $q$, for instance as slowly as a sufficiently small positive constant times $\log q/\log\log q$. The proof does not cover arbitrary $n$ since an admissible $d$ might have to be much larger.

## 1. Projecting the signature calculation

Use the notation and proof of [Section 1 of the reciprocal argument](pell-reciprocal.md#1-removing-the-product-of-two-signature-factors). In the cyclic group $H$ of order $m$ quotient by the subgroup $W$ of order $d$. The signature identity
$$
(1+[c])(1+[8])D D^*=0
$$
passes to its group algebra over the field of two elements. The roots there are the $(n/d)$-th roots of unity with multiplicity $h$. Thus the same argument applies to the projected factors. If $P D$ vanishes after projection, then $(\sum_{w\in W}[w])P D$ vanishes in the original group algebra, since its coefficients are the sums over cosets.

Suppose the image of the symmetry subgroup in $H/W$ is nontrivial.

* If the image has odd prime order factors, take a symmetry $c$ whose image has odd prime order. In the quotient we get $(1+[c])(1+[8])D=0$ for $h=1$, and $(1+[u])(1+[c])(1+[8])D=0$ for $h\ge2$, where $[u]$ has order two in $H$.
* Otherwise a symmetry has image of order two. Taking an odd power kills its component of odd order in $H$, so we have a symmetry $u$ of order four modulo $q$. As in the reciprocal proof $4\mid h$. Taking $v$ of order eight in the original multiplicative group gives $(1+[v]+[v]^2+[v]^3)(1+[8])D=0$ in the quotient.

Let $g(x)=\operatorname{sgn}(\sin(16\pi x)/\sin(2\pi x))$ on the circle away from the endpoints $j/16$ and put $g(0)=1$. For $v$ of exact order $2r$ modulo $q$ write
$$
H_r(t)=\prod_{j=0}^{r-1} g(v^jt/q).
$$
This is the sign product over the unique subgroup of order $r$ in $H$, independent of the choice of generator because $g$ is even. On lifting the displayed identities as above, [the circle interpretation](pell-reciprocal.md#2-turning-the-vanishing-into-a-circle-problem) gives these consequences.

1. In the first case $H_r(ct)=H_r(t)$ with $r=d$ for $h=1$, $r=2d$ otherwise. A possible constant ratio is positive since $c$ has odd order modulo $W$, and $W$ already preserves $H_r$. We have $c^{2r}\ne1$ since the image order is odd and greater than one.
2. In the second case $H_r$ is constant on nonzero residues for $r=4d$.

In both cases $q>(2^{129}r^{18})^r$. The next argument rules out both possibilities.

## 2. Any short sign product has few symmetries

**Lemma.** Suppose $2r\mid q-1$ and $q>(2^{129}r^{18})^r$. Then $H_r$ takes both signs on nonzero residues. Every multiplier preserving it satisfies $c^{2r}=1$.

Set $R=2^{64}r^8$, $B=rR$, $\varepsilon=1/(10^4r)$ and $L=4096r^2$. Let $\zeta$ be a primitive complex $2r$-th root. The map $\zeta\mapsto v$ gives a reduction $\mathbb Z[\zeta]\to\mathbb F_q$. If an algebraic integer in this ring reduces to zero and all its conjugates have absolute value at most $2B^2$, it is zero. Indeed its integer norm is divisible by $q$ and has absolute value at most $(2B^2)^r<q$. This observation also shows that $a v^i+b v^j\ne0$ for $0\le i<j<r$ and $|a|,|b|\le R$ unless $a=b=0$, since $\zeta^{j-i}$ is nonreal.

### A lower bound for variation

The $q$ points $(tv^j/q)_{0\le j<r}$ modulo one lie in the unit cube. Partition it into $(10^4r)^r<q$ equal subcubes. Subtract two points in one subcube to obtain a nonzero shift $s$ with all coordinate distances to zero at most $\varepsilon$. Taking a positive multiple if necessary, arrange that the largest such distance lies in $[\varepsilon/2,\varepsilon]$. Indeed for an initial maximum $a>0$ use the multiple $\lfloor\varepsilon/a\rfloor$. No coordinate wraps in the centered cube.

With $t$ uniform modulo $q$, compare the signs for $t$ and $t+s$. In a coordinate attaining the maximum, the probability of a change is at least $14(\varepsilon/2-1/q)$, counting the 14 disjoint intervals at jumps. For two different coordinates the probability both change is at most $(42\varepsilon)^2$. To verify this, use the Fejér kernel
$$
K_M(x)=\frac1M\left|\sum_{j=0}^{M-1}e^{2\pi i jx}\right|^2,\qquad M=1/\varepsilon.
$$
It is nonnegative, has integral one and frequencies of absolute value below $M$. On an interval of length $\varepsilon$ centered at zero it is at least $4M/\pi^2$ by the sine formula. Thus each change indicator is bounded by $3\varepsilon$ times a sum of 14 translates of the kernel, one centered on each possible crossing interval. The average over the sample of a product of kernels from different coordinates is exactly one, since the nonconstant frequencies cannot cancel by the norm observation above.

Consequently the probability of a change in that one coordinate alone exceeds
$$
14(\varepsilon/2-1/q)-(r-1)(42\varepsilon)^2>6\varepsilon .
$$
In particular $H_r$ cannot be constant off zero, as otherwise there would be at most two changed positions. Write $a(k)=q^{-1}\sum_t H_r(t)e^{-2\pi i kt/q}$. By Parseval applied to the difference at shift $s$,
$$
\sum_{k\ne0}|a(k)|^2>6\varepsilon.
$$

### Concentration at small algebraic integers

Use the periodic convolution $g_R=g*K_R$. It has absolute value at most one. Its mean absolute error on the $q$ grid points is bounded by
$$
28\int_{-1/2}^{1/2} (|y|+1/q)K_R(y)\,dy\le14/\sqrt R+28/q.
$$
Indeed a shift by $y$ can cross one of 14 jumps, and $y^2 K_R(y)\le1/(4R)$ by the sine formula. Replacing every factor in $H_r$ by $g_R$ therefore gives mean square error at most $30r/\sqrt R$, by telescoping products and using the absolute bound two on the difference.

The approximant has discrete Fourier support in the set $S$ of reductions of
$$
\alpha=\sum_{j=0}^{r-1}n_j\zeta^j,\qquad |n_j|<R,\quad n_j\in\mathbb Z.
$$
Each conjugate has absolute value at most $B$. By Parseval the sum of $|a(k)|^2$ outside $S$ is at most $30r/\sqrt R$.

If $c$ preserves $H_r$, multiplication by $c$ preserves the weights $|a(k)|^2$. Hence the sum of weights at positions which leave $S$ at least once during $k,ck,\ldots,c^Lk$ is at most $(L+1)30r/\sqrt R<6\varepsilon$. There is thus a nonzero $k$ with this entire run inside $S$.

### Lifting a geometric progression

Choose representatives $\alpha_i$ as above for $c^ik$, $0\le i\le L$. Every $\alpha_i$ is nonzero. The norm observation applied to $\alpha_{i+2}\alpha_i-\alpha_{i+1}^2$ gives an equality over the complex numbers. Therefore $\alpha_i=\alpha_0 z^i$ for $z=\alpha_1/\alpha_0$ in $K=\mathbb Q(\zeta)$.

We include the needed height estimate to make the argument explicit. Use the absolute logarithmic height $h_K$ given by the sum of $\log\max(1,|\cdot|_w)$ over the places of $K$, weighting by local degrees and dividing by $[K:\mathbb Q]$, with absolute values extending the usual ones on $\mathbb Q$. The product formula gives $h_K(1/x)=h_K(x)$ and hence
$$
L h_K(z)=h_K(\alpha_L/\alpha_0)\le 2\log B.
$$

Choose a prime $2r<p<4r$ by Bertrand's postulate. The cyclotomic automorphism $\sigma(\zeta)=\zeta^p$ acts as Frobenius at every prime over $p$, since $p$ does not divide the conductor. In particular it fixes every such place and induces the $p$-power map on its residue field. For each $w\mid p$,
$$
|\sigma(z)-z^p|_w\le p^{-1}\max(1,|\sigma(z)|_w)\max(1,|z|_w)^p .
$$
For integral $z$ locally this follows from reduction and unramifiedness. Otherwise apply the integral case to $1/z$. At other finite places omit the factor $p^{-1}$, and at infinite places replace it by 2. If $\sigma(z)\ne z^p$, the product formula yields
$$
(p+1)h_K(z)\ge\log(p/2).
$$
This contradicts the upper bound, since $\log B=64\log2+9\log r<54r$, $p+1\le4r$ and $\log(3/2)>0.4$. Thus $\sigma(z)=z^p$, and iterating the finite-order automorphism shows $z$ is a root of unity. The roots of unity in $\mathbb Q(\zeta_{2r})$ are the $2r$-th roots, so $z^{2r}=1$. Reducing $\alpha_1^{2r}=\alpha_0^{2r}$ gives $c^{2r}=1$, proving the lemma and the theorem.

## 3. When the projected-out subgroup can also be eliminated

The lemma works with **any nonempty subset** of the $r$ factors of $H_r$. In the variation argument prescribe the largest shift among the selected coordinates only, for instance by using the pigeonhole argument on those coordinates. All pair, error and frequency bounds remain upper bounds, and the lifting argument still gives $c^{2r}=1$. We exploit this to handle some $n$ where the reciprocal condition on all of $n$ fails.

**Corollary.** With the same size bound, suppose $n=d\ell^a$ for an odd prime $\ell\nmid d$ and $a\ge1$. Assume that 2 is primitive modulo $\ell^a$ and
$$
\gcd(\operatorname{ord}_d(2),\varphi(\ell^a))=1
$$
with order 1 at modulus 1. Then every symmetry is $\pm1$.

The theorem applies since inversion modulo $\ell^a$ is a power of 2. If there is an extra symmetry, on taking a power we obtain a symmetry $c$ whose image in $H$ has odd prime order dividing $d$. It lies in $W$. Regard roots of $X^n+1$ as characters of $H$ over an algebraic closure of the field with two elements. These characters are trivial on the subgroup of order $h$ and have components $(\psi,\chi)$ on $W$ and the subgroup of order $\ell^a$.

Choose a character $\psi$ of $W$ nontrivial at $c$, and a faithful $\chi$ of the cyclic group of order $\ell^a$. The factor $1+[c]$ has order of vanishing zero at this character. By the signature identity in Section 1, $(1+[8])D$ has order at least $h/2$ at one of $(\psi,\chi)$ and $(\psi^{-1},\chi^{-1})$. Indeed inversion exchanges the two orders for $D$ and $D^*$ and preserves the order for $1+[8]$. Relabel the pair so the lower bound holds at $(\psi,\chi)$.

Frobenius acts transitively on faithful characters of the $\ell^a$ factor because 2 is primitive there. The orbit size on $\psi$ divides $\operatorname{ord}_d(2)$, hence is coprime to the other orbit size. By the Chinese remainder theorem the same bound therefore holds for **every** pair consisting of a Frobenius conjugate of $\psi$ and any faithful character of the $\ell^a$ factor.

Take the element $E\in\mathbb F_2[W]$ which evaluates to 1 on the Frobenius orbit of $\psi$ and 0 on all other characters of $W$. It exists since $X^d+1$ has distinct roots and each Frobenius orbit is the root set of one irreducible factor. In $R$ it satisfies $E^2=E$, so at any character of $H$ where its value is zero, it has order at least $h$ by $E(1+E)=0$. The same property holds for $1+[b]$ at characters trivial on $b$ when $b$ has odd order, by separability of $X^{\operatorname{ord}(b)}-1$.

Let $b$ have order $\ell$ in $H$. Thus $1+[b]$ vanishes to order at least $h$ at every nonfaithful $\ell^a$ component. Put $V=1$ if $h=1$ and $V=1+[u]$ for $[u]$ of order two otherwise. The preceding multiplicities give
$$
(1+[b])EV(1+[8])D=0\quad\text{in }R.
$$
Lifting now gives a sign product indexed by the support of $EV$ or its inverse, invariant under $b$ up to a constant sign. This sign must be positive by odd order. The support is a nonempty subset of the subgroup of order $r=d$ or $2d$ respectively, since the two cosets of $W$ in the latter case are disjoint. The subset version of the lemma forces $b^{2r}=1$ modulo $q$, impossible since $\ell\nmid2d$. This proves the corollary.

## 4. Optional checks

Run **python3 pell-projection.py** for [some constant checks and examples](pell-projection.py). For each $1\le r\le8$ the script also takes the first prime $q>1000$ congruent to $1\bmod 2r$ and tests every nonempty subset of the $r$ factors for nonconstancy and the absence of multipliers outside the subgroup. All 502 subsets pass at these sample primes, which are much smaller than the sufficient bound. These experiments do not certify a lower threshold.
