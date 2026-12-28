# A joint bound for the two orders

**Proposed refinement for review.** Ian Doxsee used Astra extensively for the derivation and writing. Use the notation of the [circular-unit rank argument](pell-rank.md) and the [Dedekind sum identities](pell-dedekind.md).

Let $q>7$ be prime. Suppose $c$ preserves the Pell signs. Put $H=\mathbb F_q^\times/\{\pm1\}$, $m=(q-1)/2$, and let $e,s$ be the orders of $8,c$ in $H$. Then at least one of $e,s$ is odd and the circular-unit signature deficiency $\delta$ satisfies
$$
2\delta \ge m-\frac me-\frac ms+\frac{m}{\operatorname{lcm}(e,s)}.
$$
If $s$ is a prime dividing $e$, the right side is $m-m/s$. For coprime orders it is $m(1-1/e)(1-1/s)$.

~~~text
All m positions in H
    ↓ remove vectors fixed by 8
    ↓ remove vectors fixed by c
    ↑ count back those fixed by both
The remaining dimension cannot exceed twice the deficiency.
~~~

If both orders were even, $\langle8\rangle$ and $\langle c\rangle$ in the full multiplicative group would both have order divisible by four. Their intersection would contain an element $u$ of order four. Since $u$ is a symmetry, $E(t)=B(ut)-B(t)$ modulo four is invariant under multiplication by 8 and thus by $u$. But then
$$
2 E(t)=B(-t)-B(t)=m-2B(t)\pmod4.
$$
The left side is constant by Legendre parity and the right side is not.

On $V=\mathbb F_2[H]$ let $T_a$ denote multiplication by $1+[a]$ and $K_a$ its kernel. This kernel consists of vectors fixed by $a$, one free bit per orbit. If $a$ has odd order, summing the translates over its subgroup is a projection onto $K_a$ with kernel $\operatorname{im}T_a$. Indeed the sum kills that image and the dimensions match. It commutes with every translation. For $a,b$ equal to $8,c$ in either order with $a$ of odd order, this projection therefore splits $K_b$ as
$$
(K_a\cap K_b)\oplus (\operatorname{im}T_a\cap K_b).
$$
Consequently the rank of $T_bT_a$ is $m-\dim K_a-\dim K_b+\dim(K_a\cap K_b)$. The intersection is fixed by the joint subgroup of order $\operatorname{lcm}(e,s)$.

By equation (4) of the rank argument, the symmetry implies $T_bT_a D D^*=0$ in $V$. The inverse power of 8 in that equation makes no difference because a monomial is a unit. Multiplication by $D D^*$ loses at most $2\delta$ dimensions. Its image lies in the kernel of $T_bT_a$, proving the bound.

This refinement gives a necessary condition only. A general upper bound on the signature deficiency strong enough to finish the argument remains unavailable here.
