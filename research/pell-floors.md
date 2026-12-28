# A floor formula for the Pell sign list

**Proposed computer-assisted proof for independent review.** Ian Doxsee used Astra extensively in deriving the formula, designing the finite proof, checking and writing it. No priority claim is made.

Let $q$ be a positive odd integer and $t$ an integer prime to $q$. Write $f_q(t)=0,1$ according as the [Pell sign](pell-symmetry.md) $F_q(t)$ is positive or negative. Then

$$
f_q(t)\equiv\sum_{q/8<i<3q/8}
\left(1+\left\lfloor\frac{32it}q\right\rfloor
+\left\lfloor\frac{64it}q\right\rfloor
+\left\lfloor\frac{128it}q\right\rfloor\right)\pmod2. \tag{1}
$$

This expression gives a sign by counting how often three residues fall in the first half of a circle. Indeed for each $i$ count the residues of $16it,32it,64it$ modulo $q$ that lie below $q/2$. Each such occurrence contributes one bit. For prime $q$ this computes the whole list except position zero, whose sign is positive by definition.

~~~text
q = 17, t = 7                       count below 17/2
 i      16it     32it     64it         in this row
 3        13        9        1              1
 4         6       12        7              2
 5        16       15       13              0
 6         9        1        2              2
                                            5   odd, so F₁₇(7) = −1
~~~

For noncoprime positions use the [scaling lemma](pell-symmetry.md#3-proof-of-the-reduction) first, dividing the modulus by the gcd and the position by its signed version. This matters for composite moduli.

## 1. Two elementary row operations

Use primitive integer columns $(x,y)^T$, so $\gcd(x,y)=1$. For $a=1,3$ let

$$
L_a(x)=\left\lfloor(ax-1)/8\right\rfloor,\qquad
D_a(x,y)=\sum_{i=1}^{L_a(x)}\left\lfloor yi/x\right\rfloor .
$$

For negative upper limit $m$ this means minus the sum from $m+1$ through 0. Set $D_a(0,y)=0$. Use the bit $D=D_1+D_3\bmod2$ and $T(u)=u(u+1)/2$.

Replacing $y$ by $y+nx$ changes $D$ by

$$
n\left(T(L_1(x))+T(L_3(x))\right)\pmod2
$$

by direct summation. The verifier performs an addition to the first coordinate using a swap, an addition to the second coordinate and another swap.

The swap rule is

$$
D(x,y)+D(y,x)\equiv
L_1(x)L_1(y)+L_3(x)L_3(y)\pmod2.
$$

For positive $x,y$ the two sums for a fixed $a$ partition the rectangle of positive lattice points up to $L_a(x),L_a(y)$ by the line through $(x,y)$. No point lies on it by coprimality. For signed inputs with both nonzero the integer formula for $D_a(x,y)+D_a(y,x)$ is $L_a(x)L_a(y)-[x<0,\ y<0]$. To check it for $X,Y>0$ use
$L_a(-X)=-1-L_a(X)-[8\mid X]$,
$D_a(X,-Y)=-D_a(X,Y)-L_a(X)$ and
$D_a(-X,Y)=-D_a(X,Y)-[8\mid X]L_a(Y)$,
obtained by reversing the summation. The extra constant cancels in $D$. At a zero coordinate the other is $\pm1$ and the bit identity holds directly.

Both changes use only residues modulo 16 since $L_a(x+16)=L_a(x)+2a$ and the two triangular-number changes together are even.

## 2. Comparing two rules under changes of column

Put $x=A_q=\pm q\equiv1\bmod4$ and $y=8t$. Write $P(x,y)$ for the bit of the symbol on rows $(x,2),(y,1)$ in [equation (3) of the sign-list proof](pell-symmetry.md#3-proof-of-the-reduction). Thus $P(x,y)=f_q(t)$. This notation is local to the proof.

The right side of (1) is

$$
B(x,y)=L_3(x)-L_1(x)+\sum_{h=4,8,16}D(x,hy)\pmod2.
$$

Indeed $x$ is odd, so replacing $x$ by $-x$ does not change this bit. Each column $(x,hy)^T$ is primitive.

Let $\Gamma(16)$ be the determinant-one integer matrices equal to the identity modulo 16. For $G$ in this group, compare the changes of $P$ and $B$ upon applying $G$ to the column.

* For $P$, apply the same row operations to the two-column matrix with second column $(2,1)^T$. Its second column returns to the same residues modulo eight, giving exactly the same roots of unity. By [quadratic reciprocity](pell-twin-symbol.md#3-what-the-reciprocity-steps-need-to-remember) the correction bits for a swap and a row addition depend only on the rows modulo eight. The [local calculation](pell-levels-local.py) supplies them. The determinant remains odd.
* For $B$ the initial two limits have unchanged parity. For each $h$, writing $G$ with rows $(a,b),(c,d)$, apply the matrix with rows $(a,b/h),(hc,d)$ to $(x,hy)^T$. This is integral of determinant one because $h$ divides 16. The changes in Section 1 depend only on the starting column modulo 16 and the word of operations.

Thus for each $G$, the difference of changes depends only on $x,y\bmod16$.

## 3. Why the computation suffices

Run **python3 pell-floors.py** with SymPy installed. The [verifier](pell-floors.py) uses the following finite reduction.

There are eight residue pairs, represented by $x=1,5,9,13$ and $y=8,16$. All representatives are primitive. Two primitive columns equal modulo 16 are in the same $\Gamma(16)$ orbit. Complete each to a determinant-one matrix by Bézout. Modulo 16 the second columns differ by a multiple of the common first column, as seen in the basis given by the first matrix. Adjust one second column by that multiple so the matrices agree modulo 16. Their quotient now gives the required transformation.

The rotations with rows $(0,1),(-1,0)$ and the shear with rows $(1,1),(0,1)$ generate the determinant-one integer matrices by Euclidean reduction. Starting at the identity, multiply on the left by either generator and keep one representative of each residue matrix modulo 16. There are 3,072 representatives. For each edge $V\mapsto EV$ include $\overline{EV}^{-1}EV$, where the bar denotes the chosen representative. These elements generate the kernel $\Gamma(16)$ by telescoping words, using reversed edges for inverse steps.

The script removes duplicates and the identity, decomposes every remaining matrix into row operations and checks the decomposition by multiplication. It checks equality at the eight representatives and agreement of the changes for all $690\cdot8=5520$ generator and residue pairs. Equality is therefore preserved on the whole orbit, including inverse steps. This proves (1) subject to the stated finite checks.

The [signature rank argument](pell-rank.md) uses this formula to give a necessary condition on an unexpected symmetry. The general symmetry conjecture remains open.
