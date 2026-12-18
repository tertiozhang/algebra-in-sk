# Decide whether two polynomial prime lists match infinitely often

[Program](prime_orbits.py) · [The finite branch and its SK certificate](prime_polynomials.md) · [Searching pairs](prime_formula_search.md) · [Two SK readers](prime_rotations.md)

Give two nonzero integer polynomials $P,Q$ and a positive integer $D$. Count positive integers $t$ where $P(t)/D$ and $Q(t)/D$ are nonzero integers with equal prime supports. Negative values are allowed and signs are ignored. We decide whether this set is infinite. The finite branch does not enumerate the solutions.

For two rational-coefficient polynomial cards $X=x/d,Y=y/e$, the inputs to this test are the products $X(X+1),Y(Y+1)$ cleared to the common denominator $\operatorname{lcm}(d,e)^2$. A reduced fraction with denominator $h$ gives a product with its successor of reduced denominator $h^2$, so testing integrality of the products suffices. With positive leading coefficients, positivity and any fixed lower bound on the two nonconstant entries hold eventually.

## Three cases

Mark each distinct complex root of just one polynomial, ignoring multiplicities. This can be done by squarefree parts and gcds. Let $E$ consist of the primes dividing $D$ or either polynomial's content (the gcd of its coefficients). Put

$$
M=D\prod_{p\in E}p.
$$

Call a residue modulo $M$ good if both values are divisible by $D$ and, for each $p\in E$, the two values agree on divisibility by $pD$. This check includes the primes removed when dividing by $D$. All statements about residues below exclude the finitely many actual zeros of $PQ$.

* **Two or more marks.** Only finitely many hits by the [fixed-prime argument](prime_polynomials.md). This needs a theorem about prime divisors of polynomial values.
* **No marks.** Outside $E$ the same primitive factors occur on both sides, possibly with different multiplicities. Gauss's lemma gives the factorizations over the integers. Thus the good residues describe all hits. One good residue suffices for infinitely many.
* **One mark.** It is rational by conjugacy. Write its primitive linear factor as $L=aT+b$, $a>0$, and let $Q_0$ be the polynomial on the side without this factor. Form the nonzero integer
  $N=a^{\deg Q_0}Q_0(-b/a)$.
  Use the primes dividing $N$ and not $a$ as an alphabet $\mathcal A$.

In the last case a hit is equivalent to a good residue **and** all primes of $L(t)$ belonging to $\mathcal A$. Necessity follows because a prime dividing $L(t)$ cannot divide $a$ and must occur on the opposite side before division by $D$. Indeed a divisor of $D$ is already present there, and for a prime outside $D$ we can use the support equality. Modulo that prime we have $N\equiv a^{\deg Q_0}Q_0(t)$. For sufficiency the same congruence puts all primes of the extra factor on the opposite side, shared factors cover each other, and goodness handles contents and the denominator.

## Why the machine answers an infinite question

For large positive $t$, $L(t)>0$. Read a word of primes as a product starting at 1 and keep only its residue $z$ modulo $aM$. Mark a reachable state as accepting exactly when $a\mid z-b$ and $(z-b)/a$ is good modulo $M$. These tests depend only on the state. A long word need not list its primes in any particular order.

There are infinitely many hits precisely when an accepting state can return to itself by a nonempty word.

* Repeating such a word makes the actual positive product grow strictly. It eventually passes the lower bound on $t$ and avoids every zero. The accepted residue stays fixed.
* Arbitrarily large products require arbitrarily long words over this finite alphabet. A sufficiently long accepted word visits some state twice. **Multiplications commute**, so the intervening loop can be slid past the remaining suffix to the final state. In a general directed graph the cycle might have to occur earlier.

At residue $z$ an individual prime $r$ admits a positive return power exactly when

$$
\gcd\big(r,aM/\gcd(z,aM)\big)=1.
$$

Cancel $\gcd(z,aM)$ and use the finite group of units of the reduced modulus. If a product returns, each prime it uses must be a unit there. Thus trying single letters is complete. The program returns a prefix and a repeatable word. A one-off acceptance can fail this test. For $P=T,Q=1$ the empty product hits at 1 but there is no letter to repeat.

## A four-state example

Let $X=t(t-1)/2-1$, $Y=t^2-1$, $t\ge3$. Their products are

$$
X(X+1)=(t-2)(t+1)t(t-1)/4,\quad Y(Y+1)=(t-1)(t+1)t^2.
$$

Both are even. A prime of $t-2$ can divide $t-1,t,t+1$ only if it is 2 or 3, and either such prime is covered. Thus equality holds exactly when $t-2=2^i3^j$ with $i,j\ge0$. For $t=5n+1$ the restriction becomes $2^i3^j\equiv-1\bmod 5$. Since $3\equiv2^{-1}$ and 2 has order 4, the answer is $i-j\equiv2\bmod 4$. For example $t=6$ gives 14 and 35, with common list 2, 3, 5, 7.

The generic construction on the substituted polynomials has 80 reachable residues modulo 200. Refining states by outputs and successors leaves exactly four classes. Each difference modulo 4 can be reached by twos, and two distinct differences are distinguished by enough extra twos to make just the first equal to 2. [An SK term](prime_rotations.md) accepts the two exponents directly.

## Checks and limits

`python3 -B research/prime_orbits.py` checks 512 periodic and 448 single-root inputs and 53,760 direct support comparisons. Of the 960 decisions, 814 predict infinitely many hits. A second graph procedure independently asks whether a graph with $n$ reachable states accepts a path of some length from $n$ to $2n-1$. A path of length at least $n$ contains a repeat. If arbitrarily long paths exist, a shortest one of length at least $n$ must be shorter than $2n$, since otherwise a loop of length at most $n$ could be removed. Prefixes and loops are replayed separately.

The proof gives a terminating mathematical procedure. The implementation caps the residue graph and loop search, reporting exhaustion as unknown with an exception. Factoring the fixed integers can still be expensive. Python computes the polynomial data and the graph. The SK programs execute selected resulting predicates. No general complexity bound for efficient factorization or claim of priority is intended.
