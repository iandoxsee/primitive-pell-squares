# Adversarial review of the proposed Pell classification

**Current version** · [PDF](../primitive-pell-squares.pdf) · [TeX](../paper/main.tex)

**Internal assessment of the earlier draft.** The [consolidated manuscript](pell-manuscript.md) ([PDF](pell-manuscript.pdf)) gives a candidate proof for every index. We tried to falsify the reductions, rederived the local and global formulas, and wrote separate programs for the finite steps. No counterexample or missing case emerged in this pass. Mathematical and programming errors remain possible. The reviewers here were separate Astra 6.3 runs within one project. This is not an external referee report. [Source comparison](pell-literature.md)

## Minimal replay of the consolidated proof

From this directory run the two commands below with ordinary Python 3.10 or later and assertions enabled. Both use only the standard library. The programs also run consistency checks beyond those necessary for the proof.

~~~sh
python3 review/check-basics.py
python3 review/check-sparse.py --short
~~~

| Computation | Earlier proof map | Consolidated version |
|---|---|---|
| Sign scaling | Graph of 1,536 states | Local proof in Section 2 |
| Floor identity | 690 generators, 5,520 comparisons | 915 generators, 7,328 comparisons including eight base cases |
| Prime-2 quotients above the cutoff | 230,400 direct character tests, plus estimates | Estimates alone for $v\ge27$ |
| Smaller quotients | 63 starting checks and 9,387 lift stages | 26 starting checks and 1,326 lift stages |
| Higher exponents over 30 | Closure of 30 residue classes | Four explicit rows at 13, 71 and 83 |
| Equal levels for two odd primes | 1,024 initial triples on an alternative route | Replaced by the local contradiction in Section 6 |

The two generator counts differ because the second implementation builds a different transversal, uses right multiplication, and includes both directions of one shear. It checks the two formulas at the transformed columns directly. The earlier calculation propagates their changes along a word. Both calculations give 3,072 residue matrices.

## What we tried to break

* [Quadratic signs and floor sums](review/basics-review.md) · [code](review/check-basics.py). We checked orientation at negative indices, coprimality of odd support, local square classes over two, negative summation limits, and generation of the kernel. The new scaling proof expresses the difference under scaling by 5 modulo eight as a single bit depending on the lower right entry and determinant. A second pass checked the norm computation at 5 and 7. The direct Jacobi comparisons covered 8,283 unit and 1,918 nonunit positions.
* [Associated quotients and prime powers](review/sparse-review.md) · [code](review/check-sparse.py). We rechecked the denominator of the trace approximation, the shifted coefficient operator and its tail, field degree, regulator and complex normalization in the logarithm estimate. Scalar recurrences with explicitly checked periods reproduce both lifting ranges. The reduced proof obtains $q<e^{235}$ and a final modulus of at least 354 bits. Our [literature review](pell-literature.md) identifies a prior square-class result covering this branch.
* [Even indices](review/even-review.md) · [code](review/check-even.py). We rederived the signed reciprocity constants, the fourth-root orientation over $\mathbb Q(\zeta_8)$, cancellation in pairs of lifts, and the four-row certificate for 30. Further checks covered 1,000 low-power tests, 3,312 higher-power signs and 704 lift aggregates. The latter included 336 nonunit positions.
* **Odd indices.** We expanded the five relations before eliminating terms. The homogeneous operator $1+P+P^3$ becomes $1+U^3+U^{-3}$ for $P=U+U^{-1}$ over the two-element field. It forces period nine, so the possible common period three must be treated. The zeros at $0,1,-1$ settle this case. The inhomogeneous operator identity was checked by expansion, including the five hits when the smaller prime is 3 and the separate residue 10 modulo 15. The consolidated argument tracks the two-prime correction explicitly even for nonunit positions.
* **Projective and analytic steps.** See the independent derivation and tests below. The second audit of the path argument also reproduced the correction and checked the two-prime parities, exact logarithm and cusp argument.

## Reconstructing the obstruction

An error of a factor of two, a missing integral endpoint, or an equality of logarithms only modulo $2\pi i$ could invalidate Section 5. Here are the checks that matter.

**Constant term.** With edge vectors $u,v$ and positive linear form $L$, the coefficients of the two geometric factors at orders $-1,0,1$ are $1/L(u),1/2-s,L(u)B_2(s)/2$ and similarly for $v,t$. Thus $B_2(s)$ is multiplied by $L(u)/(2L(v))$. The $s$ coordinate is determined by the second denominator on the edge. This order of the two ratios is essential for summing adjacent terms. At $s=1,t=0$ the product term is $-1/4$. At a single integral coordinate pairing opposite shifts cancels its contribution. The edge and whole-cone sums of the product terms are consequently $-Y/n+k f/4$ and $-S+f s(a,C)+f/4$.

**Path error.** At $g=\gcd(c,n)$ the Bernoulli contribution, before its integer multiplicity, is $f(\mu(n/g)g-n)/12$. The parenthesis is even. When $8\nmid f$ there are precisely two primes, both 3 modulo four. Then the parenthesis is a multiple of four. The error is therefore zero modulo four in either case. For the two-prime correction to $j_T$, the refined path has even length and both endpoints have denominator divisible by $n$. Summing $[p\nmid cd]$ over the edges gives zero modulo two, even when some interior denominators are nonunits.

**Exact logarithm.** An independent check of the logarithmic formula starts with the standard transformations for $S:z\mapsto-1/z$ and $T:z\mapsto z+1$. The logarithm for $S$ is exact by evaluation at $i$, and that for $T$ follows from the product. For positive lower left entry $c$ write $M=T^q M_0$ with $M_0=\left(\begin{smallmatrix}r&b_0\\c&d\end{smallmatrix}\right)$ and $0\le r<c$. If $r=0$, then $M_0=ST^d$. Otherwise $SM_0$ has smaller positive lower left entry. On principal branches
$$
\log((rz+b_0)/i)-\log((M_0z)/i)=\log((cz+d)/i)+\pi i/2.
$$
Both logs on the left have imaginary part strictly between $-\pi/2$ and $\pi/2$, and their quotient before taking logs is $cz+d$ in the upper half-plane. Dedekind reciprocity and $rd-b_0c=1$ give $\Phi(M)=q+\Phi(SM_0)+3$. This proves the required lift by induction. Divisibility of $R(M)-R(M')$ by 16 makes $\exp(\pi i(R(M)-R(M'))/8)=1$ exactly.

**Cusps and series.** The argument for positive rational dilations of $\Delta$ is included in Section 5. The bounded-denominator assertion follows separately from the integral basis of cusp forms or from the newform argument in [the longer note](pell-doubling.md). In the expansion in $X=e^{\pi i z}$, the linear coefficient of $V$ is $\mu(n)-\varphi(n)$. An early draft gave $1-\varphi(n)$, which was correct for two primes only among the two- and three-prime cases. The corrected value is odd for every squarefree modulus under consideration. As $X=(e^{2\pi i z/(2n)})^n$, changing to the cusp parameter simply inserts zeros between coefficients.

## Additional checks

~~~sh
python3 review/check-even.py
python3 check-pell-path.py
python3 review/check-sparse.py
~~~

[The new projective checker](check-pell-path.py) evaluates the cotangent sum by a finite trace. At a nontrivial $n$th root $z$, $1+(2/n)\sum_{i=1}^{n-1} i z^i=(z+1)/(z-1)$. The sum over primitive roots of their $j$th powers is $\sum_{r\mid(n,j)}r\mu(n/r)$. This gives exact rational values for $T$ independently of the divisor formula in Section 4. The checker computes $D$ by its sawtooth definition, the Pell signs by direct Jacobi symbols, and the endpoint Dedekind sums by reciprocity. It tests the **full** path identity including its rational Bernoulli correction after inserting extra mediants. A separate polynomial expansion recovers the square root recursively without using binomial coefficients.

| Diagnostic | Passed |
|---|---:|
| Projective representatives across 14 moduli | 5,312 |
| Affine comparisons with literal signs, included above | 3,396 |
| Original, subdivided and halved paths | 840 |
| Series coefficients at positive degree | 448 |

One initial version of the new diagnostic transposed the wrong coordinate on exchange. The correct rule is $j(c,d)=j(2d,c)$, from symmetry and simultaneous unit scaling. The manuscript used the correct rule. All reported counts are from the corrected run.

The [earlier proof map](pell-classification.md) and its [driver](check-pell-classification.py) remain available for comparison. The most useful next independent review would reproduce Section 3 without taking either implementation's local-character table on trust, then check Sections 4–7 with particular attention to noninvertible coordinates and the passage from the path identity to the logarithmic multiplier. The finite programs do not verify these deductions.
