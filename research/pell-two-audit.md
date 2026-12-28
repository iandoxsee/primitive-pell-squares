# Audit of the two-prime Pell theorem involving 2

**Internal check of a proposed proof.** Ian Doxsee used Astra extensively to develop, audit and document these results. This is a separate computational check and a record of mathematical checks. External expert review and priority research remain outstanding.

The shortest route checked here combines the large-index argument of [the prime-2 note](pell-two.md) with the small-index argument of [the companion note](pell-companion.md). It avoids the more general first-exponent theorem.

~~~text
An odd multiplier q ≥ 3 and a positive index v
  ├── v ≥ 64 and q ≤ v      trace estimate
  ├── v ≥ 64 and v < q
  │     ├── q < 1024        230,400 direct character checks
  │     └── q ≥ 1024        shifted coefficient proof
  └── v ≤ 63                logarithmic bound and 9,387 lifting stages
~~~

No primality of $q$ is used here. The desired primitive factors are obtained by restricting $q$ to an odd prime and putting $v=2^{a-1}q^{b-1}$.

## 1. Independent finite verification

Build and run [the check](pell-two-audit.cpp) with assertions enabled. The optional sanitizer additionally checks for undefined integer operations.

~~~sh
g++ -std=c++17 -O2 -fsanitize=undefined pell-two-audit.cpp -o audit
./audit
~~~

~~~text
General quotients 230400
All 63 initial tests and 9387 lifting stages passed.
~~~

This calculation uses no primality assumptions on the auxiliary moduli $d$. For every odd $d>1$ a Jacobi symbol $-1$ excludes an integer square, even if $d$ is composite. Testing the product $X_vX_{vq}$ covers any square quotient. For a period $T$ the checker computes $\alpha^T=A+B\sqrt2$ modulo $d$ and directly requires

$$
 B=0\pmod d,\qquad (A/d)=1.
$$

Then $X_{n+T}\equiv AX_n\pmod d$, so all characters repeat, including zeros.

For $1\le v\le63$ the initial search takes all odd candidates modulo 55440, testing only $d$ satisfying the displayed check with $T=55440v$. The surviving candidates must be 1 modulo 27720 for odd $v$. For even $v$ they must be $\pm1$ modulo 27720, or modulo 13860 when $v=16$. Negating the multiplier for even $v$ preserves $X_{vq}$, so we have $Q=\pm q$ equal to 1 modulo a known $M$.

The lifting calculation keeps $M$ as a list of factors. It adjoins each odd $r$ from 13 to 900 coprime to $M$. For an even divisor $k<5000$ of $M$, use only $d$ with verified period $T=vkr$. Every $Q\equiv1\pmod M$ lies in a class $1+kt$ modulo $kr$ with $0\le t<r$. The program visits those classes by repeated multiplication by $\alpha^{vk}$, recording excluded nonzero differences $kt\bmod r$. Once all nonzero classes are excluded we append $r$ to the list. No assumption is made that $Q$ is coprime to $r$. Integer division by two counts the sum of binary logarithms rounded down separately for each factor. That sum is at least 1000, so $M\ge2^{1000}>e^{620}+1$. The analytic bound then forces $Q=1$.

## 2. Mathematical checks

* In the trace estimate the last binomial coefficient has the unique lowest valuation when the truncation index is at least two. All the strictly positive powers receive a trace factor of valuation one. The constant, if present, receives no such factor. The three short cases at multipliers 3, 5 and 7 need the separate calculations in the prime-2 note.
* The shifted-coefficient proof uses $n-S-J\ge2h+1$ and $q-n\ge2h+2$. These ensure the small geometric tails on the entire row. The interpolation polynomial selects $+h$ and hence the output has leading term $-z^h g$. The denominator bound for the row and errors together is $4^{n+S}$. The lower bound $|g|\ge4^{-n}$ concerns the single surviving coefficient. No assumption about cancellation among neighboring coefficients is needed.
* In the small-index proof the field generator $2X_v\alpha^{-N}$ is integral since $\alpha$ is a unit. The quadratic order has relative discriminant ideal $(8X_v)$ if the extension is nontrivial. Its norm gives a bound independent of $q$. The omitted logarithm of each unit is the negative sum of the retained ones, giving $h(\eta_j)\le s b_j$. The determinant estimate and Cramer's rule use the ordinary complex logarithms, with the factor $2^{-s}$ in the determinant.
* The statement of [Bérczes, Evertse and Győry](https://arxiv.org/pdf/1301.7168v1), Lemmas 3.5, 3.9 and Proposition 3.10, was checked for the regulator, height floor and complex-place convention. With $4\le d\le8$ there are at most five factors. The complex normalized logarithm is twice the ordinary logarithm. The constant in the companion note is a weakening. The lower bound there uses a coefficient smaller than $e^{329}$ before it is relaxed to $e^{600}$. On the other side $\log |\Lambda|\le\log3-2N\log\alpha+3\alpha^{-2N}<-N$ already at $N=3$, with increasing slack thereafter.

The audit relies on the cited theorems. The finite program does not check those theorems or the analytic arguments.
