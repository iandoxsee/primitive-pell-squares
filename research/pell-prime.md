# A prime of arbitrary size in Robinson's Sylvester–Pell problem

**Research draft for independent checking.** We used Astra extensively in deriving, testing and writing this argument. It uses a lower bound for logarithms, a lattice estimate, and a finite congruence calculation. No priority claim is made.

Let $\alpha=1+\sqrt2,\ \beta=1-\sqrt2$. The Pell numbers are $P_j=(\alpha^j-\beta^j)/(\alpha-\beta)$. For $m>2$ put

$$
L_m=\Phi_m(\alpha,\beta)=\prod_{d\mid m}P_{m/d}^{\mu(d)}
=\prod_{\substack{0<j<m/2\\(j,m)=1}}(6+2\cos(2\pi j/m)).
$$

Here $\Phi$ is the homogeneous cyclotomic polynomial. These are the primitive factors in the question attributed to Raphael Robinson in R. K. Guy, *Unsolved Problems in Number Theory*, second edition, A3. The question asks whether there are squares besides $L_7=13^2$ and $L_{30}=31^2$. See the [prior work on powerful indices](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/priority.md) and the [earlier cutoff](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/all-powers.md).

**Proposed result.** For $3\le a\le100$ and **any prime** $p$, $L_{ap}$ is a square only at $ap=30$. The multiplier $a$ can have several different prime divisors. See the [combined result](pell-result.md) for the extensions to all exponents, including the [remaining case at exponent two](pell-second.md). There is no upper bound on the primes covered by the statement.

~~~text
Suppose L(ap) is a square
          |
          +-- a quadratic extension has bounded discriminant
          |       -> a unit is exponentially close to 2
          |       -> a ceiling for log p
          |
          +-- small prime tests force p to be 1 or -1
                  modulo a number larger than that ceiling for p
~~~

The second line of reasoning uses the ceiling for $p$ itself after exponentiation. In particular, we do not enumerate primes up to that ceiling. The argument concerns squares of the whole primitive factor. A proof that some prime outside $ap$ occurs to odd valuation would additionally have to rule out a possible prime times a square.

## 1. The bounded field behind a putative square

Take an odd prime $p>a$, put $f=\varphi(a)$, $x=(\alpha/\beta)^p=-\alpha^{2p}$ and $\zeta=\exp(2\pi i/a)$. For $p\nmid a$ the factorization $\Phi_a(X^p)=\Phi_a(X)\Phi_{ap}(X)$ gives

$$
\prod_{(j,a)=1}(1-\zeta^j/x)
=\alpha^{-pf} L_a L_{ap}.
$$

Work in $K=\mathbb Q(\sqrt2,\zeta)$. Suppose $L_{ap}$ is a square. At a prime of $K$ away from $aL_a$ the primitive roots retain their order and are pairwise distinct after reduction. Only one factor on the left can have positive valuation, and the sum of the valuations is even. In particular $w=1-\zeta/x$ is integral with even valuation away from $a L_a$.

Set $F=K(\sqrt w)$, $d=[F:\mathbb Q]$ and

$$
D=\begin{cases}2f&8\mid a,\\4f&8\nmid a.\end{cases}
$$

Then $d\le D$, since $\sqrt2$ is already in the cyclotomic field for $8\mid a$. The field is totally imaginary. Its absolute discriminant satisfies

$$
|\Delta_F|\le(8a)^D(4aL_a)^{D/2}.
$$

Indeed $K$ lies in the cyclotomic field of conductor dividing $8a$, hence its root discriminant is at most $8a$ by the cyclotomic discriminant formula and the tower rule. Locally remove a square from $w$ to leave valuation zero or one. The discriminant of the resulting quadratic order divides the ideal of $4$ times the product of the primes of odd valuation, which divides the ideal of $4aL_a$. This also bounds the relative field discriminant. Apply the tower rule again.

Use natural logarithms. For any integer $z\ge1$ put $J(z)=\lceil 7\lceil\log_2 z\rceil/10\rceil\ge\log z$. Define

$$
t=D(1+J(8a)+\lceil f/3\rceil),\qquad r=D/2-1,\qquad m=r+2.
$$

Since $L_a<8^{f/2}$, we have $\log |\Delta_F|\le 2t$.

Choose the square root with positive real part at the displayed embedding. The algebraic integer $u=1+\sqrt w$ is a **unit** since $(1+\sqrt w)(1-\sqrt w)=\zeta/x$. Moreover

$$
0<|u/2-1|=\frac{1}{2|x||u|}\le\frac{\alpha^{-2p}}{2}.
$$

The lower bound below exploits the simultaneous facts that the discriminant bound is independent of $p$ and the distance to 2 decreases exponentially.

## 2. Explicit logarithmic bound

We use Lemmas 3.5, 3.9 and Proposition 3.10 of [Bérczes, Evertse and Győry, arXiv:1301.7168v1](https://arxiv.org/pdf/1301.7168v1), with their absolute logarithmic height $h$. Put

$$
S=2t+4D+rJ(8tD^2)+(4m+6)J(32D),\qquad H=S+2J(4S)+1.
$$

We claim $\log p < H$.

Write $s=d/2-1\le r$. Map units to the first $s$ of the $s+1$ complex places by $\log|\cdot|$, one embedding per conjugate pair. The omitted coordinate is minus the sum of the others. Dirichlet's unit theorem gives a full lattice of determinant $R=2^{-s}R_F$, with $R_F$ the usual regulator. By Lemma 3.5,

$$
R\le e^t(2t)^D.
$$

Choose independent unit vectors from the successive minima of the sup norm cube and denote the units by $\epsilon_i$ and their vector norms by $b_i$. Minkowski's second theorem gives $\prod_i b_i\le R$. The determinant bound by expansion gives index $I\le s!$ for their sublattice. The log vector of $u$ has sup norm at most $4p$. In fact all conjugates of $1\pm\sqrt w$ have magnitude at most $3\alpha^p$, and their product at each embedding has magnitude at least $\alpha^{-2p}$. Here $p>a\ge3$.

Thus, with a root of unity $\eta$ and rational integers $n_i$,

$$
u^I=\eta\prod_i\epsilon_i^{n_i},\qquad
|n_i|\le s!\,4p/b_i.
$$

The latter follows by Cramer's rule, replacing one column by the vector for $u$, dividing by $R$ and using the product bound. Since $h(\epsilon_i)\le s b_i$ and $h(\epsilon_i)\ge D^{-4}$ by Lemma 3.9, we can take $B=\max(3,I,|n_1|,\ldots,|n_s|)$ with

$$
\log B\le\log p+10D\log(32D).
$$

Empty products use the usual convention. Apply Proposition 3.10 to
$\Lambda=\eta\,2^{-I}\prod_i\epsilon_i^{n_i}-1=(u/2)^I-1$.
This is nonzero since $u$ is a unit and 2 is not. The number of factors is $s+2\le m$. Their height product with the floor in that proposition is bounded by $D^r R$, since the floor is at most one and is no larger than the height of each nontorsion unit. The complex absolute value squared is the normalized place value. Weakening the resulting lower bound gives

$$
\log|\Lambda|>-36(16eD)^{3m+2}(\log D)^2 D^r e^t(2t)^D\log B
\ \ge -e^S\log B .
$$

The parameter generator checks the following sufficient inequalities by integer arithmetic for every multiplier used here.

$$
4+(3m+2)J(44D)+2J(D)+rJ(D)+t+DJ(2t)\le S,\qquad
10DJ(32D)\le S^2.
$$

If $\log p\ge H$, then $p>e^S(4S)^2$, and $I\le s!\le e^S$. The elementary bound $|(1+z)^I-1|\le I|z|e^{I|z|}$ with $z=u/2-1$ gives $\log|\Lambda|<-p$. Hence $p< e^S(\log p+S^2)$. This fails already at $p=e^S(4S)^2$ and the ratio of the left side to the right side increases thereafter. This proves the claim.

The bounded-field argument also gives an effective bound for any other fixed $a\ge3$ by retaining the displayed logarithmic constants or increasing $S$ as needed. The modular step below is specific to the multipliers tested.

## 3. Certifying all primes up to an exponential ceiling

Let $C_e=\alpha^{2e}+\alpha^{-2e}$ and
$G_a(T)=\prod_{(j,a)=1,\ 0<j<a/2}(T+2\cos(2\pi j/a))$.
For odd $e$, $G_a(C_e)=\Phi_a(\alpha^e,\beta^e)$. In particular $G_a(6)=L_a$ and for a prime $p>a$ we have
$G_a(C_p)=L_a L_{ap}$.
Consequently the two values at $1,p$ must have equal quadratic characters at every odd trial prime where they are both nonzero. The generator obtains $G_a$ by pairing terms in $Z^{-f/2}\Phi_a(Z)$ and replacing $Z^j+Z^{-j}$ by its polynomial in $Z+Z^{-1}$, then changing signs as required.

For an odd trial prime $\ell$ a period of $C_e$ is

$$
P_\ell=\begin{cases}(\ell-1)/2& (2/\ell)=1,\\
\ell+1& (2/\ell)=-1.\end{cases}
$$

Indeed $\alpha$ is then in the prime field or satisfies $\alpha^\ell=-1/\alpha$. The values at $e$ and $-e$ agree. In the initial test we try primes below one million for which $P_\ell$ divides $720720v$ to compare the characters at odd inputs modulo 720720, where $v=a/\operatorname{rad}(a)$. To see this, $\Phi_a(X)=\Phi_{\operatorname{rad}(a)}(X^v)$. If the radical is greater than two, pairing its primitive roots expresses the result in terms of $C_{ve}$ and the fixed sign $(-1)^v$. For a power of two the homogeneous polynomial is $\alpha^{ve}+\beta^{ve}$, which can change sign. Indeed shifting by $720720$ multiplies $\alpha^{ve}$ by a square root of one. If $P_\ell$ divides $720720v/2$ the sign is unchanged. Otherwise $32\mid P_\ell$ since $16\mid720720$ and $v$ is even. This forces the split case and $\ell\equiv1\bmod4$, since $\ell\equiv-1\bmod32$ would already be split. Thus the quadratic character is unchanged even in this case.

Start with $M=720720$. For every multiplier, the tests at primes with eligible periods leave only $e\equiv\pm1\bmod M$ among units modulo $M$. We treat all primes up to 50,000 separately, so all candidates here are units. Choose the sign of $e=\pm p$ to give $e\equiv1\bmod M$.

Now take successive primes $q>13$. For every $j=2,\ldots,q-1$ the checker excludes $e\equiv j\bmod q$ under the prior condition $e\equiv1\bmod M$. It uses trial primes with $P_\ell\mid kq$ for some $k\mid M$. Since $q\nmid M$, a representative is $e=1+ks$ with $s\equiv(j-1)/k\bmod q$. The checker computes traces either by binary doubling or by the recurrence
$C_{1+k(s+1)}=C_k C_{1+ks}-C_{1+k(s-1)}$.
On success replace $M$ by $Mq$. This is a proof by induction over primes $q$. Checking lifts independently from the original $720720$ would miss useful tests.

Stop as soon as $2\sum_q\lfloor\log_2 q\rfloor>3(H+1)$. Then $\log M>H+1$ since $\log 2>2/3$. But $p<e^H$, and an integer between 2 and $M-2$ cannot be $1$ or $-1$ modulo $M$. This proves the claimed exclusion.

## 4. Reproduction

From the repository root, use Python 3 with SymPy and a C++17 compiler with 128-bit integer support. Keep assertions enabled.

~~~sh
python3 dominoes/pell-plan.py > pell-plan.txt
g++ -O3 -std=c++17 dominoes/pell-lift.cpp -o pell-lift
./pell-lift < pell-plan.txt
g++ -O3 -std=c++17 -fopenmp dominoes/pell-32.cpp -o pell-32
./pell-32 5000001
~~~

The third command prints $a,H$, the last prime $q$, the sum of binary floors, the largest number of tests used in one lifting stage, and CPU seconds. The first 5,000,000 indices suffice for the small primes, including all cases $p\mid a$. See the [finite calculation](#5-independent-sweep-and-prime-powers) below for the arithmetic test.

## 5. Independent sweep and prime powers

The [segmented sieve](pell-32.cpp) checks every index $3\le m<2^{32}$ except 7 and 30. All **4,294,967,291** passed. The largest auxiliary prime required was 379. This gives an odd prime outside $m$ occurring to odd order in $L_m$. It therefore also verifies the local hypothesis in the [irreducibility note](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/irreducibility.md) throughout this finite range. Run the following after compiling as above.

~~~sh
./pell-32 4294967296
~~~

The sieve records the distinct prime factors of each index in a block. There are at most nine since the first ten primes have product exceeding $2^{32}$. The resulting indices $m/d$ for squarefree $d\mid m$ are used to look up signs of Pell numbers modulo small primes. Nonzero quadratic characters are unchanged by inversion. Apply the [mixed-order test](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/support.md#4-certifying-all-exponents-at-once) and [prime-power test](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/three-primes.md#a-finite-calculation). Powers of two use the character of $2L_m$. This program uses the same number theory as the earlier ten-million test with a different implementation. No computational record is claimed.

### Extending the prime to arbitrary powers

In fact, for every $3\le a\le100$ and every prime $p$ we can exclude squares at $ap^b$ for **all $b\ge3$**, and also at $ap^2$ when

$$
\varphi(\operatorname{rad}(a))\le 4a/\operatorname{rad}(a).
$$

This particular estimate leaves the second exponent for the other multipliers, treated by the [operator argument](pell-second.md). Of course the known exception must be retained for the first exponent.

Here is a useful general bound. Put $r=\operatorname{rad}(m)$, $v=m/r$ and suppose $4\mid\varphi(r)$. Write $J_0=\varphi(r)/4$. Then

$$
v\ge\max(64,J_0)\quad\Longrightarrow\quad L_m\text{ is not a square}.
$$

The proof refines the [earlier trace approximation](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/all-powers.md#1-a-nonsquare-cutoff) and works for even indices as well. Put $T=\alpha^v$, $z=T^{-2}$. We have

$$
\sqrt{L_m}=T^{2J_0}\sum_{i\ge0}c_i z^i,\qquad
\sum_{i\ge0} c_i Z^i=\prod_{d\mid r}(1-(-1)^{vd}Z^d)^{\mu(r/d)/2}.
$$

The square of the series has integer coefficients and linear term $\pm1$. The binomial valuation argument in the earlier proof applies unchanged. Complete the terms $i<J_0$ to integral traces by adding the conjugate powers with the same coefficients and include $c_{J_0}$ once. The resulting rational has distance at least $4^{-J_0}$ from every integer.

Take $\rho=9/10$. Then $\sum |c_i|\rho^i<e^{16}$, since the logarithm of the majorant $\prod_{d\ge1}(1-\rho^d)^{-1}$ is
$\sum_{k\ge1}1/(k(\rho^{-k}-1))\le\pi^2/(6\log(1/\rho))<16$.
The discarded terms and added conjugates have combined absolute value below $2e^{16}\rho^{-J_0-1}T^{-2}$. This is below $4^{-J_0}$, since $2\log\alpha-\log(4/\rho)>0.27$ and $64\cdot0.27>16+\log(2/\rho)$. This proves the bound.

For $m=ap^b$, set $r_0=\operatorname{rad}(a)$. If $p\nmid a$, then $v=(a/r_0)p^{b-1}$ and $\varphi(r)=\varphi(r_0)(p-1)$. For $b=2$ the stated inequality gives $v\ge J_0$. For $b\ge3$, failure of $v\ge J_0$ requires $p\le25$ since $\varphi(r_0)\le100$. In that case $m=rv<2500\cdot625$. If $p\mid a$ then $r\le100$ and $J_0\le25$. In all cases with $v<64$ and $b\ge2$, $p<64$ and $m<6400\cdot64$. These are inside the finite test.

For completeness, when $4\nmid\varphi(r)$ the squarefree radical is $2$, an odd prime $q$, or $2q$ with $q$ odd. At powers of two $L_m=2X_{m/2}$ with $X_j=(\alpha^j+\beta^j)/2$ odd. For $r=q$ use the [prime-power proof](https://github.com/iandoxsee/polygon-tilings/blob/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes/README.md#2-a-nonsquare-estimate-for-every-higher-odd-prime-power). For $r=2q$ and $b\ge2$, $v\ge q$ except possibly when $p=2$ and $q\mid a$, in which case $q\le100$ and $v<q$ is already in the sweep.

Suppose then $r=2q$, $v\ge\max(q,64)$. Put $h=(q-1)/2$, $J_1=\lfloor h/2\rfloor$ and $\epsilon=(-1)^v$. We have

$$
L_m=\frac{T^q+\epsilon T^{-q}}{T+\epsilon T^{-1}},\qquad
\sqrt{L_m}=T^h(1+\epsilon z^q)^{1/2}(1+\epsilon z)^{-1/2}.
$$

Truncate the denominator series at $J_1$ and complete positive powers to traces using the conjugate $\epsilon/T$. The numerator error is at most $1/T$ and the two geometric tails together are below $3/T$. For odd $h$ the last trace has 2-adic valuation one. For even $h$ its constant replacement is one. Thus for $J_1\ge2$ the earlier valuation argument gives distance at least $4^{-J_1}$, greater than $4/T$ for $v\ge\max(q,64)$. For $q=5$ the constant term at $J_1=1$ has denominator two and the same argument applies. For $q=3,7$ put $W=T+\epsilon T^{-1}=2X_v$, a large even integer. Direct expansion gives

$$
L_m=\begin{cases}W^2-3\epsilon & q=3,\\
(W^3-7\epsilon W/2)^2+7W^2/4-7\epsilon & q=7.\end{cases}
$$

In each case the expression is strictly between adjacent squares. This completes the extension.
