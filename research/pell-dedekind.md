# Dedekind sums and the Pell symmetry test

**Proposed result for independent review.** Ian Doxsee used Astra extensively for exploration, derivation, code and writing. This note connects the [Pell signs](pell-symmetry.md), [floor formula](pell-floors.md) and [modular periods](pell-periods.md). We make no priority claim. The general symmetry conjecture remains open.

## 1. Counting crossings

Take an odd integer $q>1$ and write $m=(q-1)/2$. For a unit $x$ modulo $q$ let $N(x)$ count those $1\le i\le m$ for which the least positive residue of $xi$ exceeds $m$. Use the Dedekind sum

$$
s(x,q)=\sum_{i=1}^{q-1}(i/q-1/2)(\{xi/q\}-1/2).
$$

Let $f_q(t)$ be 1 for a negative Pell sign and 0 for a positive sign. Then for every unit $t$,

$$
2f_q(t)+e(q)\equiv 2[q\equiv3\bmod8]+N(4t)-N(32t)\pmod4,\qquad
e(q)=[q\equiv\pm3\bmod8]. \tag{1}
$$

Writing $C$ for the [imaginary integral of the weight-two form of level 32](pell-periods.md), we get for every unit $x$

$$
\frac{C(x/q)}{C(1/5)}\equiv N(2x)-N(16x)
\equiv q^2\big(s(16x,q)-s(2x,q)\big)\pmod4. \tag{2}
$$

~~~text
q = 17, position t          1         7
N(4t)                       4         5
N(32t)                      4         3
difference modulo 4         0         2
Pell sign                   +         −
~~~

To prove (1), let $J(u)$ be the set counted by $N(u)$. For any units $u,v$,

$$
2|J(u)\cap J(v)|=N(u)+N(v)-N(v/u).
$$

Indeed multiplication by $u$ permutes the sign pairs, and the last term counts where the two signs differ. In particular $N$ is additive modulo two on products. The interval $I=\{q/8<i<3q/8\}$ is the symmetric difference of $J(2)$ and $J(4)$. Thus twice the bit in the floor formula equals, modulo four,

$$
2|I|+\sum_{j=4}^6\big(N(2)+N(4)+2N(2^jt)-N(2^{j-1}t)-N(2^{j-2}t)\big).
$$

By additivity modulo two this simplifies to $2|I|+3(N(2)+N(4))+N(4t)-N(32t)$. Here $N(2)=m-\lfloor q/4\rfloor$, $N(4)=\lfloor q/4\rfloor-\lfloor q/8\rfloor+m-\lfloor3q/8\rfloor$, and $|I|\equiv e(q)\bmod2$. Substitution gives (1).

The period formula uses the signed denominator $A_q=\pm q\equiv1\bmod4$. Replacing it by $q$ negates the period for $q\equiv3\bmod4$, as $C$ is odd. This cancels precisely the extra term $2[q\equiv3\bmod8]$ since the period quotient has parity $e(q)$. This gives the first congruence of (2) upon taking $2t\equiv x\bmod q$ and using periodicity of $C$.

For the second let $r_i$ be the least positive residue of $xi$. Expanding squares and pairing $i,q-i$ gives

$$
q^2(s(1,q)-s(x,q))=\sum_{i=1}^m(i-r_i)^2. \tag{3}
$$

Modulo four this counts differences in parity. We can choose representatives $2,4,\ldots,2m$ instead of $1,\ldots,m$ in this last sum, since each sign pair makes the same contribution from either member. The residue of $2ix$ is odd exactly when $r_i>m$, giving $N(x)$ as required. This proves (2). The purely arithmetic statements (1) and (3) are independent of the modular-period argument.

## 2. Exact relations at a prime level

Assume now that $q\ge5$ is prime. Define

$$
B(t)=q s(t,q)+(q-1)/4,\qquad D(t)=-q B(t).
$$

The following are equalities of integers, with arguments read modulo $q$. The last two apply when $t\ne-1$, and $u=t^{-1}$.

$$
\begin{aligned}
B(1)&=(q^2-1)/12,\\
B(u)&=B(t),\qquad B(-t)=m-B(t),\\
B(t)&=B(t+1)+B(1+u),\\
3B(t)&=B(t/2)+B(2t)+B((t+1)/2)+B((u+1)/2).
\end{aligned} \tag{4}
$$

The last two are a three-term Manin relation and a Hecke relation at 2. They hold unchanged for $D$ by scaling. Also

$$
D(t)\equiv N(t)+(q^2-1)/12,\qquad
B(t)\equiv (q^2-1)/4-qN(t) \pmod4. \tag{5}
$$

In particular a multiplier $c$ preserves the whole Pell list **if and only if**

$$
D(t)-D(8t)-D(ct)+D(8ct)\equiv0\pmod4 \tag{6}
$$

for every nonzero residue $t$. The same test works with $B$. This equivalence follows directly by differencing (1) and reindexing, since position 0 is fixed. By Gauss's lemma $D(t)$ has prescribed parity, even for squares modulo $q$ and odd for nonsquares. Thus (4) through (6) can be tested as linear constraints on the second bit of each $D(t)$ over the field of two elements.

**Proof.** The direct sum of squares gives $s(1,q)=(q-1)(q-2)/(12q)$. Inversion and negation follow by changing variables. The value $B(1)$ is integral and (3) is divisible by $q$ as an integer because $\sum_{i=1}^m i^2=m(m+1)q/6$ is divisible by $q$. This proves integrality of all $B(t)$. Equation (3) gives $D(t)-D(1)\equiv N(t)\bmod4$. Since $(q+1)(q^2-1)/12$ is divisible by 4, we obtain the first congruence in (5). The second follows by multiplying by $-q$ and using $q^2\equiv1\bmod4$ and $4\mid(q+3)(q^2-1)/12$.

For the remaining relations write $c_x=\cot(\pi x/q)$. The finite Fourier expansion gives

$$
4q s(t,q)=\sum_{x=1}^{q-1} c_x c_{tx}.
$$

Indeed the discrete transform with positive exponential of the function $i/q-1/2$ for $1\le i<q$, extended by zero at 0, is $-i_{\mathbb C}c_x/2$ at nonzero frequencies by geometric summation, where $i_{\mathbb C}^2=-1$. Pairing opposite frequencies gives the identity. Equivalently, putting $\xi=\exp(2\pi i/q)$, one has

$$
B(t)=m-\sum_{x=1}^{q-1}\frac{1}{(1-\xi^x)(1-\xi^{tx})}
$$

by $1/(1-\xi^x)=(1+i_{\mathbb C}c_x)/2$.

For $t\ne-1$ and nonzero $x$ set $a=c_x$, $b=c_{tx}$, $d=c_{(t+1)x}$, $v=c_{2x}$ and $w=c_{2tx}$. The addition and duplication formulas give

$$
ab-ad-bd=1,\qquad
vb+wa+dw+vd-3ab=2vw-2ab-1.
$$

For example substitute $d=(ab-1)/(a+b)$, $v=(a^2-1)/(2a)$ and $w=(b^2-1)/(2b)$. Summing the first identity gives the three-term relation after adding the constant in $B$. In the second identity $vw$ and $ab$ sum to the same number since doubling permutes the nonzero residues. The four positive terms on the left give the four sums on the right of (4) in order $t/2,2t,(u+1)/2,(t+1)/2$, using inversion if needed. The constant $-1$ sums to $1-q$, exactly cancelled by the normalization of $B$. This proves (4).

## 3. A congruence for odd twists

Let $\chi$ be any odd character of prime modulus $q\ge5$. Put $B_{1,\chi}=q^{-1}\sum_{a=1}^{q-1}a\chi(a)$. Denote the level-32 modular form of the [period proof](pell-periods.md) by $f$ and the Gauss sum by $\tau(\chi)$. Then

$$
\frac{\tau(\chi)L(f,\overline\chi,1)}{iC(1/5)}
\equiv q^2(\overline\chi(16)-\overline\chi(2))B_{1,\chi} B_{1,\overline\chi}
\pmod{8\mathbb Z[\chi]}. \tag{7}
$$

Indeed multiplying (2) by $\chi(x)$ and summing doubles the modulus because the errors at $x$ and $-x$ agree after weighting. Section 1 of the period proof evaluates the left side and the definition of $s$ gives $\sum_x \chi(x)s(x,q)=B_{1,\chi}B_{1,\overline\chi}$ directly. This gives a Bernoulli-number version of the twist obstruction. It does not prove the required nondivisibility in general.

## 4. Checks

Run **python3 pell-dedekind.py** in this directory with assertions enabled. The [optional verifier](pell-dedekind.py) checks 8,150 reduced positions for odd moduli from 3 through 199, using the floor formula for the sign side. At all 44 prime levels from 5 through 199 it checks the exact relations and (7) using only integer arithmetic. For the twists, a primitive root $g$ lets the script represent all odd characters by $\chi(g)=X$ in $\mathbb Z[X]/(X^m+1)$. It uses representatives of the periods modulo four chosen to be exactly odd under reflection, so the weighted sum is valid modulo eight. This check relies on (1) of the period proof to supply the periods modulo four. It does not independently evaluate analytic L-values.
