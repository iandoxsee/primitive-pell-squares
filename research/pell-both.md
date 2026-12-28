# Both Pell signs occur at every prime above seven

**Proposed proof for independent review.** Ian Doxsee used Astra extensively in the discovery, checking and writing. This uses the [sign list](pell-symmetry.md), [floor formula](pell-floors.md) and [Dedekind note](pell-dedekind.md). No priority claim is made.

**Theorem.** For every prime $q>7$, the list $F_q(t)$ on **nonzero** residues contains both signs. In fact one can find opposite signs by testing $O(\log q)$ specified positions. At 7 all signs are positive.

~~~text
Prime        Two positions whose signs disagree
 17            1        7
 23           13        2
 31            1        3
 73           52       51
~~~

Thus no generator of the full multiplicative group preserves the sign list. Nonconstant lists may still admit other symmetries. A [separate argument](pell-three.md) uses this theorem to rule out certain symmetries of order three.

## 1. Moving the denominator

If $q\equiv\pm3\bmod8$, opposite positions have opposite signs by [the half-circle identity](pell-rank.md#1-two-intervals-in-the-multiplicative-group). This also follows by complementing each of the three indicators in the floor formula. Now let $j=A_q=\pm q\equiv1\bmod8$. Choose $r=1$ if $j\equiv1\bmod16$, and $r=-7$ otherwise. Write

$$
a=v_2(j-r)\ge4,\qquad h=2^a.
$$

These are finite since $q>7$. We test $F_q(t/r)$ at the following positive integers $t$, interpreting division modulo $q$.

* $t=2^k$ or $3\cdot2^k$ with $0\le k\le 2a-3$.
* $t=5\cdot2^k$ or $15\cdot2^k$ with $0\le k\le2$.

Choose a positive integer $Q>1$ with $rQ\equiv j\bmod 15\cdot2^{2a+6}$. Then $Q$ is prime to 30, $Q\equiv1\bmod16$ and $v_2(Q-1)=a$. We claim

$$
F_q(t/r)=F_Q(t) \tag{1}
$$

on all the test positions. Recall that $F_Q$ is defined also at composite moduli.

For $r=1$ this follows because the symbol $S((j,2),(8t,1))$ from [equation (3) of the scaling argument](pell-symmetry.md#3-proof-of-the-reduction) depends on $j$ only modulo $64t$. Indeed $\alpha^{64t}=1$ in the residue fields used by the symbol. All $64t$ here divide $15\cdot 2^{2a+6}$.

For $r=-7$ choose multiples $c,b$ of eight with $cj\equiv8t\bmod7$ and $bc\equiv-1\bmod7$, possible since $7\nmid t$. Put $d=-(1+bc)/7$, $y=(cj-8t)/7$. Then $8\mid y$ and $y/8\equiv t/r\bmod q$. Compare the matrices

$$
V=\begin{pmatrix}j&2\\y&1\end{pmatrix},\qquad
V_0=\begin{pmatrix}-7&2\\-c&1\end{pmatrix},\qquad
U=\begin{pmatrix}d&b\\c&-7\end{pmatrix}.
$$

The first two are congruent modulo eight, and $U$ has determinant one and is the identity modulo eight. Applying $U$ to both matrices makes the same change to both symbols by [row reciprocity](pell-eight.md#2-cancelling-the-reciprocity-steps). The initial symbol of $V_0$ is positive by the list at 7, checked directly by the verifier. Its transformed first column is $(1,0)^T$, also giving a positive symbol. The first column of $UV$ is $(-(j+8bt)/7,8t)^T$. The top entry is $Q$ modulo $64t$ since $8\mid b$ and $7\nmid64t$. This proves (1).

## 2. Consequences of equal signs

Write $N_Q(u)$ for the number of $1\le i<Q/2$ for which the least nonnegative residue of $ui$ modulo $Q$ is greater than $Q/2$. For the even arguments $u$ used below, all prime to $Q$,

$$
N_Q(u)=\sum_{l=1}^{u}(-1)^l\left\lfloor\frac{Ql}{2u}\right\rfloor. \tag{2}
$$

Indeed count integers in the intervals with endpoints $(2i-1)Q/(2u)$ and $2iQ/(2u)$ for $i=1,\ldots,u/2$. The endpoints are nonintegral. Therefore when $4\mid u$, the count modulo four is unchanged on adding $4u$ to $Q$. For $8\mid u$ even $2u$ suffices, since this adds $u/2$ to the count.

By [the crossing identity](pell-dedekind.md#1-counting-crossings), $F_Q(t)=+1$ exactly when $N_Q(4t)=N_Q(32t)\bmod4$. Here is a small table in words. The function **small_table** of [the verifier](pell-both.py) checks these statements for $1\le Q\le3840$ with $Q\equiv1\bmod16$ and $\gcd(Q,15)=1$.

1. $N_Q(4)=N_Q(32)\bmod4$.
2. When $Q\equiv2\bmod3$, at least one $t=i2^k$ with $i=1,3,5,15$ and $0\le k\le2$ gives unequal counts modulo four.
3. When $Q\equiv1\bmod3$, all six counts at $4,8,16,12,24,48$ vanish modulo four.

The indicated periods ($2u$ for $8\mid u$ and $4u$ otherwise) all divide 3840 for this table. If all test signs agree, they must therefore be positive, $Q\equiv1\bmod3$, and repeated multiplication of the six initial arguments by eight gives

$$
N_Q(h^2)\equiv N_Q(3h^2)\equiv0\pmod4. \tag{3}
$$

In detail, advance from exponent $l$ to $l+3$ by using $t=i2^{l-2}$ with $i=1,3$. Exponents 2, 3 and 4 cover all starting classes and the test range extends past the last step needed to reach $2a$.

## 3. The incompatible counts

Suppose $s$ is odd and positive and $Q=1+shb$ for a positive odd $b$. Then

$$
N_Q(sh^2)\equiv M(b^{-1})\pmod4,\qquad
M(z)=\#\{1\le u<h:u\text{ odd},\ zu\bmod2h>h\}. \tag{4}
$$

Here $b^{-1}$ is taken modulo $2h$. To see this write the floor in (2) as

$$
\left\lfloor\frac{bl}{2h}+\frac{l}{2sh^2}\right\rfloor.
$$

The sum from the first fraction alone vanishes modulo four. Each block of $2h$ terms has the same alternating sum, and the number of blocks $sh/2$ is divisible by four.

For the extra unit caused by the second fraction let $u=-bl\bmod2h$ in $[0,2h)$. Only $1\le u\le h$ can contribute, and one needs $l\ge shu$. For a fixed such $u$, let $r_u$ be the representative of $-ub^{-1}$ between 1 and $2h$. The indices are $l=r_u+2hk$ with $0\le k<sh/2$. The number that contribute is

$$
\begin{cases}
s(h-u)/2 & u\text{ even},\\
(s(h-u)-1)/2+[r_u>h]& u\text{ odd}.
\end{cases}
$$

For odd $u$, equality $r_u=h$ is impossible. The sign of each contribution is $(-1)^u$. Pairing each odd $u$ with $u+1$ gives $(1-s)/2-[r_u>h]$. The constant part vanishes modulo four on summing, and the remaining sum is $M(b^{-1})-h/2$, proving (4).

Finally $M(z)$ is 0 modulo four for $z\equiv\pm1\bmod8$ and 2 for $z\equiv\pm3\bmod8$. Here are elementary details. Represent pairs of odd residues modulo $2h$ up to sign by the odd numbers below $h$. Multiplication by $z$ permutes these pairs with $M(z)$ sign reversals. The reversal set is a union of pairs $u,h-u$, since $z(h-u)\equiv h-zu\bmod2h$. The underlying permutation also preserves this pairing. Under composition the number of reversals is the sum of the two counts minus twice the size of an intersection of paired sets, so $M$ is additive modulo four on products. Now $M(-1)=h/2\equiv0$ and $M(3)$ counts odd integers strictly between $h/3$ and $2h/3$. For $h=8,16$ this is 2, and increasing $h$ by 24 increases the count by four. These are the only two residues of the powers of two in question modulo 24. The units modulo $2h$ are generated by $-1$ and 3, since $v_2(3^{2^j}-1)=j+2$ for $j\ge1$ by successive squaring, and no power of 3 is $-1$ modulo eight. This proves the assertion.

Use (4) at $s=1$ and $s=3$, possible because $3\mid Q-1$. The two odd values of $b$ differ by a factor of three, so exactly one of the two counts is 2 modulo four. This contradicts (3).

Run **python3 pell-both.py** with SymPy installed. Alongside the proof table and list at 7, the script checks the witness construction on all primes above 7 through 100,000. These last checks are optional.
