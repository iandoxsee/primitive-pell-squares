# The midpoint of a twin-prime Pell square would have over 100,000 digits

**Update.** A [later reciprocity proof](pell-twin-symbol.md) proposes to remove the size cutoff for all positive powers of twin primes. We retain this computation as a separate check.

**Proposed computer-assisted theorem for independent review.** Let $P_0=0,\ P_1=1,\ P_{j+2}=2P_{j+1}+P_j$. If $p,p+2$ are both prime and the [primitive Pell factor](pell-result.md)

$$
L_{p(p+2)}=\frac{P_{p(p+2)}}{P_pP_{p+2}}
$$

is square, then $p+1$ is divisible by

$$
D(232000),\qquad D(Y)=55440\prod_{13\le r\le Y,\ r\ {\rm prime}}r .
$$

In particular **both primes exceed $10^{100600}$**. This extends the [two-prime size bound](pell-pairs.md) for the remaining gap of two. It does not rule out arbitrarily large exceptions or address the infinitude of twin primes. We used Astra extensively in designing the argument, implementing the checks and preparing this note. No priority claim is made.

For [repeated prime factors](pell-twins-powers.md) a separate calculation treats all positive exponents simultaneously up to the same cutoff, and all twin pairs of any size at total exponent at least four.

## 1. Why look at the midpoint?

If the midpoint is $n=p+1$, the two indices are $n-1,n+1$ and their product is $n^2-1$. For **any even integer $n\ge4$**, define

$$
Q(n)=\frac{P_{n^2-1}}{P_{n-1}P_{n+1}}.
$$

This is an integer even for composite inputs. The Pell sequence has $\gcd(P_a,P_b)=P_{\gcd(a,b)}$ by the addition formula $P_{a+b}=P_a P_{b+1}+P_{a-1}P_b$, coprimality of successive terms and Euclidean reduction. Here $n-1$ and $n+1$ are coprime and each divides $n^2-1$.

The stronger scope of the [checker](pell-twins.cpp) is as follows.

~~~text
                 Q(n) is a square
                        |
        +---------------+---------------+
        |                               |
    3 divides n                   3 does not divide n
        |                               |
    n ≡ 0 modulo D(232000)        n ≡ 2 or −2 modulo D(120000)
        |                               |
    n > 10^100600                 n > 10^51908
~~~

For a twin pair above 3, the midpoint is divisible by 6 since one of the three consecutive numbers is divisible by 3. The pair 3,5 gives $Q(4)=1345$, a nonsquare. This proves the twin-prime consequence once the diagram is established.

## 2. A small starting modulus

Set $F(n)=P_{n-1}P_{n+1}P_{n^2-1}$. This differs from $Q(n)$ by an integer square factor. At every odd prime $\ell$, a negative quadratic character of $F(n)$ rules out a square. A zero is always allowed.

The checker uses a period $T$ at $\ell$ only after explicitly checking $(P_T,P_{T+1})=(0,1)\bmod\ell$. The trial periods $\ell-1$ for split primes and $2(\ell+1)$ otherwise come from the roots $1\pm\sqrt2$ and Frobenius. The proof only needs the explicit period checks. Extend the sequence backwards by its recurrence. Since $P_{-j}=(-1)^{j+1}P_j$, for even $n$ we have $F(-n)=F(n)$.

Start with $B=55440=2^4\cdot3^2\cdot5\cdot7\cdot11$ and $T=4B$. The verifier tests every even residue of $n$ modulo $T$ up to reflection, using odd primes at most 232000 whose trial periods divide $T$. The only survivors in $[0,T/2]$ are

$$
0,\quad 2,\quad 55440,\quad 110878,\quad 110880 .
$$

Thus for $3\mid n$ we have $n\equiv0\bmod B$. Otherwise $n\equiv\pm2\bmod B$, and we may replace $n$ by $-n$ to select $+2$.

## 3. An induction on primes

Work with the selected sign of $n$. Write $c=0$ or $2$ for its starting residue. At the step for a prime $r\ge13$, the inductive hypothesis is $n\equiv c\bmod D(r-1)$. We eliminate every nonzero value of $j=n-c\bmod r$. For $c=0$ reflection allows just $1\le j\le(r-1)/2$. For $c=2$ all $r-1$ departures are tested.

Choose even $k\mid D(r-1)$, so $r\nmid k$. A trial prime $\ell$ with Pell period dividing $kr$ sees the residue

$$
n\equiv c+kh\pmod{kr},\qquad h\equiv j k^{-1}\pmod r.
$$

The checker tries primes of the form $kr+1$ and $kr/2-1$ subject to its period checks. A trial prime only needs to exclude some remaining departures. If they all disappear, $n\equiv c\bmod D(r)$ follows by coprimality. There is no need to store simultaneous candidate lists modulo the huge product. Each row proves one conditional implication, so the calculations of different rows can be done in parallel.

### Evaluating all three Pell numbers

Write $\alpha=1+\sqrt2$ and $\alpha^i=X_i+P_i\sqrt2$. We have $X_i=P_{i+1}-P_i$ and $X_i^2-2P_i^2=(-1)^i$. In particular

$$
P_{n-1}P_{n+1}=X_n^2-P_n^2=1+P_n^2
$$

for even $n$. Compute in the ring modulo $\ell$ with the formal relation $(\sqrt2)^2=2$. Put

$$
b=\alpha^{kh},\quad e=\alpha^{k(h(j+2c)\bmod r)} .
$$

Then $\alpha^n=\alpha^c b$ and $\alpha^{n^2-1}=\alpha^{c^2-1}e$ in this ring, since $kh\equiv j\bmod r$ and $\alpha^{kr}=1$. The last identity follows from the explicit Pell pair check. Writing subscripts $X,P$ for the two coefficients gives

| $c$ | $P_n$ | $P_{n^2-1}$ |
|---:|---|---|
| 0 | $b_P$ | $e_X-e_P$ |
| 2 | $2b_X+3b_P$ | $5e_X+7e_P$ |

Here $\alpha^{-1}=-1+\sqrt2$, $\alpha^2=3+2\sqrt2$ and $\alpha^3=7+5\sqrt2$. The checker takes the character of $(1+P_n^2)P_{n^2-1}$ by Euler's criterion.

For speed the table of powers of $\alpha^k$ uses two pieces, one for exponents below 512 and one for multiples of 512. This covers every exponent below $r$ since $r<512^2$. The code uses unsigned 64-bit products for residue arithmetic, with $\ell\le800000001$. Even the sum in the constant coefficient of a ring product is bounded by $3\ell^2<2^{64}$. A reciprocal multiplication with a 128-bit intermediate estimates the quotient for reduction by $\ell$ or $r$ to within one from below, followed by one conditional subtraction.

## 4. Replay

Run from the repository root with a GNU-compatible C++17 compiler.

~~~sh
g++ -std=c++17 -O3 -fopenmp dominoes/pell-twins.cpp -o pell-twins
OMP_NUM_THREADS=2 ./pell-twins
~~~

OpenMP is optional. Omitting the compiler flag gives a serial run. The prime list up to 232000 also suffices for trial division of every candidate auxiliary prime because $\sqrt{800000001}<232000$. The digit counts are computed using integer limbs in base $10^9$.

~~~text
Base residues up to reflection: 0 2 55440 110878 110880
Zero branch
20594 lifts, largest trial prime 215297791, maximum trials in one lift 29
Modulus digits: 100601
Shifted branch
11296 lifts, largest trial prime 118694111, maximum trials in one lift 32
Modulus digits: 51909
~~~

The two modulus lengths give the bounds in the diagram. Both moduli are divisible by 3 and by 10, so each exceeds the corresponding leading power of ten by at least ten. Thus even the shifted case $n\ge D(120000)-2$ gives the stated inequality.

### What survives

The starting residues $0$ and $\pm2$ reflect an intrinsic limitation. At $n=0$ the extended Pell product $F(0)$ equals 1. At $n=\pm2$ it equals 25. Every finite collection of periodic character tests on $F$ therefore admits nonzero integer centers, however large, congruent to 0 modulo their joint period and 6. This observation addresses the tests alone. It gives no guarantee of twin primes at those centers. A proof of complete exclusion would need more than increasing a fixed finite list of such tests.
