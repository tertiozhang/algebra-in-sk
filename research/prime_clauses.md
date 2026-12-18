# How many alternatives does a divisibility law need?

[Decision procedure](prime_clauses.py) · [A checked three-way proof](prime_three.md) · [Lesson](../book/en/primes.md#alternatives)

Fix an integer $m>1$. Write $D(X)$ for $m\mid X$. Use nonempty products of variables with arbitrary repetitions, no constants, no other operations. A law is universally quantified over positive integer substitutions and has the form

$$
D(U_1)\land\cdots\land D(U_h)
\quad\Longrightarrow\quad
D(V_1)\lor\cdots\lor D(V_r).
$$

Count **r possible conclusions**, with $r\ge1$. The number of premises, variables and product lengths is unrestricted. We compare the sets of **universally true laws**. A pointwise test at a fixed integer could immediately tell $2\mid 2$ from $6\mid 2$.

* With a single conclusion, all squarefree divisors greater than one have the same laws.
* With two conclusions, 2 and 6 can be distinguished, but 6 and 30 still agree on every law.
* With three conclusions one can distinguish 6 from 30. Use $D(xyz)\Rightarrow D(xy)\lor D(xz)\lor D(yz)$. For 6 the two primes can occupy at most two chosen positions. For 30 take 2, 3 and 5.
* No fixed bound on r suffices for all divisors. With no bound on r one recovers exactly the multiset of exponents in the prime factorization, including multiplicities but ignoring the names of the primes.

## A directional criterion

Write $A$ and $B$ for the exponent multisets of m and n. Each occurrence belongs to one distinct prime. Say that a target exponent b can serve a request a when there exists a positive integer t with

$$
(a-1)t < b \le at,\qquad\text{equivalently}\qquad a=\lceil b/t\rceil .
$$

It suffices to try the smallest possible $t=\lceil b/a\rceil$. This relation includes equality.

**Theorem.** Every law with at most k alternatives that fails for m also fails for n if and only if every choice of at most k occurrences from A can be assigned to **distinct** occurrences from B serving their requests.

The direction matters. A failed law has all premises true but all conclusions false at one substitution. Transfer in both directions gives equality of the two theories at width k.

### Transferring failures

Take a counterexample for m. For each false conclusion, pick one prime at which its exponent falls below the required threshold. This selects at most k distinct primes. Match their exponents into B. For a selected prime of exponent a, multiply all its input valuations by t at the matching prime of exponent b. A product with old valuation v now has valuation tv there. It passes b exactly when it used to pass a. At unused primes of n give every variable the full required exponent. This preserves every true premise since products are nonempty, and every conclusion still has a failing prime. Multiply the chosen prime powers to obtain positive integer inputs.

### Constructing a law when transfer fails

For a list of requests $a_1,\dots,a_r$ introduce two variables $w_i,z_i$ per request. Use the following law.

$$
\left(\bigwedge_i D(w_i z_i^{a_i})\right)
\land\left(\bigwedge_{i<j}D(w_i w_j)\right)
\ \Longrightarrow\
\bigvee_i D\left(w_i^2(w_i z_i)^{a_i-1}\right).
$$

When $a_i=1$ the conclusion at i uses only $w_i^2$. This formula uses no numerical constant as a factor.

It has a counterexample for a divisor **exactly when the requests admit an assignment**.

1. Given a matching to distinct prime powers $q_i^{b_i}$ of the divisor N, take $w_i=N/q_i^{b_i}$ and $z_i=q_i^{t_i}$. Every pair $w_iw_j$ contains N as a divisor. The inequalities for t make each first premise true and each conclusion fail at its assigned prime.
2. Conversely, for each failed conclusion choose a failing prime with exponent b. Write c and d for its valuations in $w_i,z_i$. Then
   $$2c+(a_i-1)(c+d)< b\le c+a_i d\le a_i(c+d).$$
   Consequently $t=c+d>0$ serves the request. Also $2c<b$. Two failures cannot choose the same prime, since their two c values would add to less than b, contradicting the pair premise.

If a submultiset of A has no matching into B, the law for that submultiset fails for m by the identity assignment and holds for n. This gives a concrete separator and proves necessity.

## Reading the bounds

**One conclusion.** Take the union over exponents b of $\{\lceil b/t\rceil:t=1,\ldots,b\}$. Equality of these sets is necessary and sufficient for equality of single-conclusion theories. Thus 16 and 144 agree there. Their exponents are (4) and (4,2), both giving $\{1,2,4\}$. Adding exponent 3 instead gives 432. The law $D(z^3)\Rightarrow D(z^2)$ holds for 16 and fails for 432 at $z=12$.

**Squarefree.** With only exponents 1, matching counts primes. For r and s distinct primes with $r<s$, the minimum separating width is $r+1$. The familiar law with $r+1$ variables requiring some product omitting one factor to be divisible is a shorter separator. For the smaller divisor choose a position for each prime. At least one position is free to omit. For the larger divisor partition its primes into $r+1$ nonempty groups and multiply within each group. Omitting any group loses a prime.

**Unrestricted.** Mutual full assignments force equal cardinalities. Each matched exponent b is at least its request a. Summing in both directions forces equality on every matched pair. Conversely, equal multisets permit every transfer.

**Minimum width in one direction.** For each subset T of distinct labels in A, count $u(T)$ occurrences in A with these labels and $v(T)$ occurrences in B that can serve at least one label in T. The minimum is

$$
1+\min_{T:\ u(T)>v(T)} v(T).
$$

If no such T exists there is no separator in that direction. Indeed, choose any $v(T)+1$ of the indicated source occurrences. They have at most $v(T)$ available targets. Conversely [Hall’s marriage theorem](https://doi.org/10.1112/jlms/s1-10.37.26) gives a deficient subfamily of any unmatchable selection. Its set of labels T has the same available targets, so the selection contains at least $v(T)+1$ occurrences.

## Checks and scope

Run `python3 -B research/prime_clauses.py`. The program compares a direct local valuation enumeration against matching on 3,025 request and target pairs of lengths 1–3 with exponents 1–5. Valuations can be capped at the local threshold. For each prime it records the subset of conclusions failing there with every premise satisfied. Union across primes must cover every conclusion. The program separately compares the Hall count with first failure by injection search on 43,681 ordered pairs of profiles of lengths 1–4 with exponents 1–6. It constructs integer counterexamples for all feasible requests of length up to three with exponents through four for divisors 2–120.

The arguments here are external mathematical proofs. The [three-way proof](prime_three.md) is a checked SK term for one implication under stated premises. Its nine path tests do not prove the general lower bound. The omitting-one-factor law belongs to the existing theory of [n-absorbing ideals, Anderson and Badawi (2011)](https://doi.org/10.1080/00927871003738998). The matching result addresses all the indicated product clauses. We make no claim of priority. Adding constants, equality tests, addition or other quantifiers changes the language.
