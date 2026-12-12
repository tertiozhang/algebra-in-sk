# Multiplying triangular pairs and the price of forgetting order

[Try the dot diagrams](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangular-pairs) · [SK definitions and reductions](../book/en/natural-numbers.md#how-do-you-multiply-two-pairs-of-triangles) · [Reproducible checks](triangular_pairs.py)

Write $T_a=a(a+1)/2$ and $V(a,b)=T_a+T_b$ for nonnegative integers $a,b$. Keep the **indices** as a pair. There is a commutative, associative multiplication $\diamond$ on all ordered pairs satisfying

$$
V(P\diamond Q)=m+n+4mn,\qquad m=V(P),\quad n=V(Q).
$$

Consider the product of one dot and three dots under this rule.

| Left indices | Right indices | Product indices | Output dots |
| --- | --- | --- | --- |
| $(1,0)$ | $(2,0)$ | $(1,5)$ | $1+15=16$ |
| $(1,0)$ | $(0,2)$ | $(3,4)$ | $6+10=16$ |

Swapping the right input preserved its value. It changed even the **unordered** output. What information can we consistently drop? We give three answers.

* Requiring a quotient that identifies all swaps forces us to identify every pair with the same total.
* Alternatively we can choose an order before multiplying. Sorting by size breaks associativity. A choice based on the prime factors restores it.
* Requiring chosen representatives to be closed under the original product has a cost. With just the two prime labels 5 and 13, four ordered generators suffice. **Every such closed choice needs infinitely many generators.**

The tools used here are classical. We reconstruct them as operations on pairs, derive the statements about lost information and test the SK implementation. We make no priority claim.

## Transporting multiplication to row counts

A Gaussian integer is $x+iy$ with $x,y$ integers and $i^2=-1$. Its norm is $x^2+y^2$. Take the multiplicative monoid of Gaussian integers of odd norm modulo the four units $1,i,-1,-i$. Two representatives differ by a quarter turn or a multiple of it. Each class has exactly one representative with $x>|y|$, since the coordinates have opposite parity. In this sector the two maps

$$
(a,b)\longmapsto (x,y)=(a+b+1,a-b),\qquad
(x,y)\longmapsto \left(\frac{x+y-1}{2},\frac{x-y-1}{2}\right)
$$

are inverse bijections. The coordinates in the second map are nonnegative integers. Direct calculation gives $x^2+y^2=4V(a,b)+1$. Transporting the Gaussian product back through this bijection proves associativity, commutativity, cancellation and the total formula by multiplicativity of the norm. The identity is $(0,0)$. Swapping a pair is conjugation, written $\bar P$.

### Computing the product with natural numbers

Take inputs $(a,b)$ and $(c,d)$. Set $w=ad+bc$, $e=ac$, $f=bd$ and

$$
r=a+c+e+w-f,\qquad t=b+d+f+w-e.
$$

For the unrotated Gaussian product $u+iv$, expansion gives $u+v=2r+1$ and $u-v=2t+1$. Both odd coordinates must be positive for the selected representative. At most one is negative because $r+t=a+b+c+d+2w$. A quarter turn suffices whenever one is negative.

| Condition | Corrected indices |
| --- | --- |
| $r,t\ge0$ | $(r,t)$ |
| $r<0$ | $(t,-r-1)$ |
| $t<0$ | $(-t-1,r)$ |

This explains the asymmetry in the SK helper `Gap`. Negative $r$ contributes $-r-1$ after the turn because $-(2r+1)=2(-r-1)+1$. Build two stacks by Church iteration. `K` is the empty stack and `Push p` exposes its tail `p` to the second handler. `Read` converts the remaining stack to a Church number. On input `Gap m n h l`, `Cancel` discards one node from each side until one side is empty. If the right side is empty first, return `h` applied to $m-n$. Otherwise the final test has already exposed the tail on the right. Return `l` applied to $n-m-1$. Each recursion strictly decreases the pair of lengths. The last fallback `I` in `Fit` would require two negative differences and is unreachable on these inputs.

See the [complete symbol definitions](../book/en/natural-numbers.md#take-one-from-each-stack). Bracket abstraction in [clock_bit.py](clock_bit.py) compiles the definitions to applications of S and K. The closed `Times` term takes two encoded pairs directly. No Gaussian arithmetic is called by that term. We read both projections as Church numbers, with fresh symbols for the step and the seed. Pair equality means equality of the two readings in order. It does not require syntactically identical SK trees.

## Generating all ordered pairs

Let $N=4n+1$. Gaussian integers have unique factorization up to units, by Euclidean division with the norm. An odd rational prime $p\equiv1\pmod4$ splits into two nonassociate conjugate primes. A prime $q\equiv3\pmod4$ stays prime and has Gaussian norm $q^2$. See [Conrad, The Gaussian Integers, Theorems 9.7 and 9.10](https://kconrad.math.uconn.edu/math5230f12/handouts/Zinotes.pdf#page=32).

Factor $N=\prod p^{e_p}\prod q^{f_q}$ with these two types kept separate.

1. If any $f_q$ is odd, there is no pair. Otherwise include $f_q/2$ copies of the diagonal pair $((q-1)/2,(q-1)/2)$ for each $q$.
2. For each $p$ choose a pair $P_p$ of norm $p$ whose first index is larger. Include $j$ copies of $P_p$ and $e_p-j$ copies of $\bar P_p$ for each possible choice $0\le j\le e_p$.
3. Multiply with $\diamond$. Every ordered pair occurs exactly once, because the chosen multiplicities are precisely its Gaussian prime exponents. The empty product gives $(0,0)$.

Thus the number of ordered pairs is zero in the obstructed case and $\prod_p(e_p+1)$ otherwise. This also recovers [Ewell, Theorem 2](https://fq.math.ca/Scanned/30-2/ewell.pdf#page=1). His difference between the counts of divisors congruent to 1 and 3 modulo 4 factors into $e_p+1$ at each split prime and $1-1+\cdots+(-1)^{f_q}$ at each inert prime.

The host uses trial division and rejects the entire input if there is an odd inert exponent. To split a surviving $p$ it seeks a square root of $-1$ using $z^{(p-1)/4}\bmod p$. A quadratic nonresidue gives one by Euler's criterion. The Gaussian gcd of $p$ and $r+i$ has norm $p$ for such a root $r$. Indeed $p$ divides $(r+i)(r-i)$, but neither factor is divisible by $p$. Exactly one of the two primes above $p$ divides $r+i$. Euclidean division rounds both quotient coordinates to the nearest integers, so the remainder norm is at most half the divisor norm.

The search saves a combinatorial factor. For $5^d$ it generates $d+1$ exponent choices instead of $2^d$ ordered sequences of choices. `Pick P j l` uses Church numbers as counts of applications of `Times P` and `Times (Swap P)`. With $P=(1,0)$ and $j+l=3$ it yields the four pairs $(6,4),(2,7),(7,2),(4,6)$ for 31. This measures the number of candidates after factorization. It says nothing about the total runtime of finding the factors.

### Minimum number of positive triangles

Allow $T_0=0$ as padding when counting pairs. Empty triangles do not contribute to the minimum. Zero needs no terms. For positive $n$ check whether $8n+1$ is an odd square, the one-term test. Otherwise the criterion above decides whether two suffice. If both tests fail, the minimum is three.

The last step invokes the three-square theorem. Since $8n+3$ is 3 modulo 8, it is a sum of three odd squares. Subtract 1 from each square and divide each result by 8 to obtain three triangular numbers. None is zero when the first two tests failed. See [Danilkin and Chevalier, Three Squares Theorem](https://isa-afp.org/entries/Three_Squares.html) for a formal proof including the odd-square case. This theorem is imported mathematics. The SK reducers do not prove it.

`shortest` tries a largest term $T_k$ with $n/3\le T_k\le n$ and checks the remainder with the two-term criterion. At least one such choice works by the theorem. The first witness found suffices. Factorization, enumeration and this outer search run in Python. SK computes triangular numbers, swaps, products, selected exponent choices and orientation decisions.

## The least equivalence compatible with multiplication

Call two pairs **unordered-equal** when they agree up to swapping. Given $P,Q$, there are at most two possible unordered products, represented by $P Q$ and $P\bar Q$ (we suppress $\diamond$). Conjugating both factors just conjugates the answer.

If these two products are equal as ordered pairs, cancellation gives $Q=\bar Q$. If one product is the conjugate of the other, cancellation gives $P=\bar P$. The converse holds in each case. **The split is ambiguous exactly when both inputs have unequal entries.** The example for 16 shows why unordered equality is not a congruence.

Now require an equivalence relation compatible with multiplication that identifies every pair with its swap. In any product we can replace each $P_p$ individually by $\bar P_p$. The factorization above then identifies all products of the same norm. Equality of totals is itself a congruence by the total formula. It is therefore the smallest congruence containing all swaps. It still separates 0 from 1. The resulting monoid of totals is freely generated under $m+n+4mn$ by the values $(p-1)/4$ and $(q^2-1)/4$ for the two types of primes.

## Choosing an order that survives multiplication

We can instead **choose** an ordered representative of each unordered pair. For this construction we require the representatives to be closed under $\diamond$. This gives an associative multiplication on the unordered inputs by lifting each to its representative, multiplying and forgetting order again. It is a choice of multiplication, not an induced quotient of the original one.

The tempting rule “put the larger index first after each multiplication” fails even on already sorted inputs. Put $A=(1,0)$, $D=(2,0)$ and write $*$ for the product followed by this sort. Then

$$
(A*A)*D=(11,5),\qquad A*(A*D)=(12,2).
$$

The totals are $66+15=78+3=81$. Under the original ordered product both groupings give $(8,9)$, or $36+45$. The [SK counterexample](../book/en/natural-numbers.md#can-we-always-put-the-larger-pile-first) reads both coordinates of all four results.

For each split prime associate to a pair the difference

$$
\delta_p=\#P_p-\#\bar P_p.
$$

These finitely supported vectors add under multiplication and change sign under swapping. The zero vector means a diagonal pair. Choose a priority order on split primes. Keep the representative whose first nonzero difference is positive, keeping the unique diagonal representative in a tie. The sum of two such vectors is again allowed. At the first place where either is nonzero neither is negative and at least one is positive. Consequently the chosen representatives are closed. Either smallest prime first or largest prime first works, since each vector has finite support.

Example. $W=A\bar D=(3,4)$ has differences $+1$ at 5 and $-1$ at 13. The smaller-prime convention keeps $W$. The larger-prime convention flips it. Multiplying its unordered class by that of $A$ now gives $(11,5)$ or $(12,2)$ respectively. Both conventions are associative, but they compute different splits.

The SK term `Decide j l v` returns `I` if $j>l$, `Swap` if $j<l$ and the next operator `v` if $j=l$. It consumes multiplicities supplied by the host and produces an operation. Applied to a pair, this operation either keeps or reverses it. To check this independently, `orient` divides both Gaussian coordinates by their ordinary gcd. This removes diagonal prime factors and matched conjugates. If anything remains, every prime in its norm splits, and just one side of that prime occurs. A Gaussian divisibility test at the chosen prime determines the orientation without enumerating the other pairs of that total.

### Which choices are closed?

There is an exact description. Closed choices of one representative for each swap orbit correspond to **translation-invariant total orders** on the additive group of finitely supported integer vectors indexed by split primes.

For a vector $v$, form $R(v)$ using $v_p$ copies of $P_p$ when $v_p>0$ and $-v_p$ copies of $\bar P_p$ when $v_p<0$. Every ordered pair with difference vector $v$ has a unique expression $R(v)D$ with $D$ diagonal. Indeed, match off as many conjugate prime factors as possible at each prime. The matched factors and all inert primes give $D$. Every diagonal is fixed by the swap and is therefore chosen.

In a closed choice, choosing $R(v)$ forces every $R(v)D$ to be chosen. Choosing $R(-v)$ rules out every $R(v)D$ for $v\ne0$, since $R(-v)D$ is its distinct swap. The decision thus depends only on $v$. Let $H$ be the set of chosen vectors. It contains 0 and precisely one of $v,-v$ for every nonzero $v$. Closure gives $H+H\subseteq H$. Declare $v\le w$ when $w-v\in H$. The three properties give reflexivity, totality with antisymmetry, and transitivity, respectively. Adding the same vector on both sides changes no comparison.

Conversely the nonnegative vectors of any such order choose exactly one representative per orbit and are closed under addition. This proves the correspondence. The priority rules above are two examples. The classification concerns a **fixed** choice of representatives whose products already belong to the chosen set.

### The cost of a closed choice

**Proposition.** Restrict the ordered monoid to pairs whose norms have no prime factors outside 5 and 13. Choose exactly one representative of each swap orbit, and require the chosen set to be closed under the ordered product. Every such submonoid needs infinitely many generators.

**Proof.** The full ordered monoid here is free on four generators $X,\bar X,Y,\bar Y$. Name the two chosen prime representatives $X$ over 5 and $Y$ over 13. The other two prime representatives are excluded, as are all their positive powers separately, since the corresponding powers of $X$ and $Y$ are already chosen.

Consider just the two kinds of mixed words

$$
U(a,b)=X^a\bar Y^b,\qquad W(a,b)=\bar X^a Y^b
$$

with nonnegative exponents, not both zero. They are swaps of each other. For every $(a,b)$ precisely one is chosen. A product giving a $U$ word can involve only $U$ words and the identity, since prime exponents cannot cancel. The same holds for $W$.

Suppose a finite generating set exists. For each of its nonidentity $U$ words we have $a>0$. Their slopes $b/a$ have a finite maximum $R$ attained by some $U(a,b)$. There is at least one such generator because $X$ must be generated. Every generated $U$ slope is a weighted average of generator slopes and is at most $R$.

A chosen $W(c,d)$ with $c>0$ must have $d/c>R$. Indeed, if $bc\ge ad$, the two products

$$
U(a,b)^c,\qquad W(c,d)^a Y^{bc-ad}
$$

would both be chosen and be distinct swaps of each other. There must be some $W$ generator with $c>0$, since every rational slope above $R$ requires a $W$ word. Their finite minimum slope $S$ therefore satisfies $S>R$. Adding any $Y$ factors can only increase that slope. Choose a rational strictly between $R$ and $S$. Neither of its two words can be generated, a contradiction.

This also forces infinitely many irreducibles. Every nonidentity factor has norm greater than one, so repeated nontrivial factorization terminates. If only finitely many irreducibles existed they would generate the chosen set. For the smaller-prime convention a concrete infinite family is $X\bar Y^b$ for $b\ge0$. A proper split would leave a nonempty factor consisting only of $\bar Y$ copies, which the convention excludes.

Thus, on the very same two prime labels, keeping order takes four generators, forgetting everything except the total takes two, and keeping exactly one representative per swap orbit **with closure** takes infinitely many. The last statement assumes closure under the original product. It does not cover every conceivable operation one could invent on unordered pairs.

## Reproduction and limits

```sh
python3 -B research/triangular_pairs.py
node research/check_symbols.js
```

* An independent table of all ordered triangular pairs up to total 10,000 contains 15,704 pairs. All agree with the prime construction, including multiplicities. Among the 10,001 targets, the counts needing zero through three positive terms are 1, 140, 4,694 and 5,166. Each returned shortest sum is checked directly.
* For indices 0 through 4, 625 products agree with Gaussian multiplication and the flip criterion. The 15,625 triples pass associativity on ordered pairs. Two prime priorities each pass 15,625 triple checks on chosen representatives.
* Two independent SK reducers verify 883 readings with a peak of 16,114 contractions. They include products on indices 0 through 2, all generated words at totals through 41, two-level orientation choices with exponents 0 through 2, powers of 5 through exponent 4 and the sorted counterexample. The routine limit is 500,000 contractions per reading. No run in this sample reached it.
* The interactive diagram runs the SK operations for eight choices on each side and both orders of the right input. The JavaScript check independently calculates all 128 expected products with coordinates and quarter turns. The dots are drawn from the returned row counts.

The operation, prime construction, proof and choice of counterexample search space are human-directed. The size-sorting failure was found by enumerating triples of sorted small pairs, then checked in SK. No minimality claim about the counterexample or the program size is made. The finite runs check the implementation. The algebraic arguments cover arbitrary indices.
