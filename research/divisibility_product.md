# What divisibility remembers about arithmetic

[Beginner lesson](../book/en/natural-numbers.md#can-we-multiply-without-the-numbers) · [Run two decision trees](https://tertiozhang.github.io/algebra-in-sk/#numbers/order-product) · [Source and checks](divisibility_product.py)

Throughout, the order is divisibility on **all positive integers**, with its direction known. We assume an isomorphic copy of this particular order. A finite interval, a complete order and a black box answering individual comparisons give different access to information.

## A unique multiplication, many additions

The least element is 1. Its immediate successors (atoms) are the primes. Points having just one atom p below them form the chain p, p², … . Count how many of these points lie below x to get its p-coordinate. Every point has finite support and is determined by its coordinates. This follows from unique factorization. Every order automorphism therefore permutes the primes and preserves positions on their chains. Conversely any permutation of the primes extends to such an automorphism. Adding corresponding coordinates defines multiplication independently of the naming. In particular every isomorphism to the ordinary divisibility order gives the same product on the copy.

A characterization that does not mention coordinates is useful too. **For each a, multiplication by a is the unique order isomorphism T onto the upper cone of a with x dividing T(x) for all x.** Ordinary multiplication has both properties. For any other T, dividing all its values by a in ordinary coordinates gives an order automorphism σ. If σ moves p then pᵏ cannot divide a σ(p)ᵏ once k exceeds the p-coordinate of a. Hence σ fixes every prime. Dropping the condition on x would leave all prime permutations available. This proof also forces any cancellative commutative monoid law whose induced divisibility is exactly this order, since each translation has those properties.

Swapping 2 and 3 fixes 1 but moves 1+1. Even fixing finitely many parameters leaves addition undetermined. Choose two primes p < q outside the supports of those parameters. Their swap fixes p−1 and 1 but moves their sum. Transporting addition along the swap gives a different addition on the same order with the very same multiplication. See [Julia Robinson, *Definability and Decision Problems in Arithmetic*, §1](https://www.math.umd.edu/~laskow/713/Spring17/juliarobinson.pdf#page=3) for the prime permutation argument, and [Patrick Cegielski, *The Elementary Theory of the Natural Lattice Is Finitely Axiomatizable*](https://www.lacl.fr/cegielski/papers/Cegielski_1989.pdf#page=1) for the first-order setting. We claim no priority.

## Two limits on recovery

**No single first-order formula in divisibility and equality defines the graph of multiplication, even with finitely many fixed parameters.** Here is a finite-round argument. Choose a prime outside their supports. Write every point as a pair (exponent of this prime, remaining cofactor), ordered componentwise. Compare triples of exponents (N,N,2N) and (N,N,2N+1), all cofactors 1. Only the first triple is a multiplication fact. For formulas of quantifier depth r take N ≥ 2ʳ and match exponent zero on both sides as an extra marker.

With h rounds left, keep the same order and coincidences of the marked exponents. Each open gap has equal size on the two sides or at least 2ʰ−1 unused positions on each side. The final ray is infinite on both sides. Match a new exponent in either direction by copying its offset in equal gaps. In a large gap copy any distance of fewer than 2^(h−1)−1 unused positions to an endpoint, otherwise leave at least that many on both sides. The bound makes this possible. Reuse existing matches and copy the cofactor exactly. At h = 0 all atomic comparisons agree. Induction over Boolean connectives and quantifiers gives agreement through depth r, a contradiction. The construction on the whole order uses arbitrarily long finite chains.

**A finite comparison transcript need not name the product.** Suppose arbitrary opaque names enumerate a copy, with only individual divisibility queries and no complete list of predecessors. Ask for the name of p times p. In a purported terminating run include the input, output and every name touched. In ordinary coordinates remap the chosen prime's exponent e on this finite set by 0 ↦ 0 and e ↦ 2e−1 for e ≥ 1. This preserves and reflects every comparison, keeps p fixed, and leaves no named point in the set at p². Extend the injection to a bijection on the unused names. The same transcript cannot return the right name in both copies. The following calculation instead has a complete finite interval available.

## A number as a card of answers

Fix m and give the compiler only the finite order of its divisors. For each prime p below m, the chain of points with that sole atom has length k = vₚ(m). Store the answers to “does pⁱ divide x?” for 1 ≤ i ≤ k. The yes answers form a prefix of length a = min(vₚ(x),k). Two inputs have the same card exactly when their gcds with m agree. All possible cards occur already among the divisors of m.

For each chain the product card has prefix length min(k,a+b). The i-th answer is yes just when a+b ≥ i. Capping before or after adding makes no difference, so the operation respects card equality, is associative and commutative, and returns another usable card. Cards for all m together distinguish every positive integer. A single card can lose information, for instance 12 and 36 coincide at m = 12. Addition does not even descend to these cards at m = 6. The inputs 1 and 5 agree, but adding 1 gives 2 and 6.

The compiler derives chains from the relation and generates a closed SK term per finite order. A card hands Boolean selectors to an observer. Each question applies it to a slot selector. Each internal decision node compiles to a Boolean choosing its two child expressions. The term for the product invokes the appropriate trees for **all** slots. The separate yes/no problem below needs just the last answer on every chain. See the [lesson](../book/en/natural-numbers.md#can-we-multiply-without-the-numbers) for the case m = 12. Python supplies the order and generates the terms. The individual compiled terms contain no integer arithmetic primitives.

## How many questions decide whether m divides xy?

Count deterministic, adaptive yes/no questions on **one** input at a time. The order of the divisors of m is supplied. No direct comparisons of x with y or tests on the product are allowed. We count worst-case queries, not SK contractions, card construction or term size. The case m = 1 needs none.

**A general lower bound.** The M divisors of m give M boundary pairs (d,m/d). Any transcript leaves a rectangle of possible pairs since each question restricts only one input. If two distinct boundary pairs survive, their cross pairs survive too. At least one cross pair fails because distinct divisors cannot divide each other both ways. One last question cannot finish. A question on one side leaves a failing pair sharing that side with a successful boundary pair. In a tree of depth h, each node at depth h−1 therefore contains at most one boundary pair, padding early leaves if needed. Thus h ≥ 1+⌈log₂ M⌉. This proof even permits arbitrary unary yes/no predicates.

**Only prime-power questions.** On one chain of length k the bound is 1+⌈log₂(k+1)⌉. Binary search the k+1 possible prefix lengths on x, then ask if y reaches k−a, skipping a zero requirement. This attains the bound. The costs add across chains even if questions interleave. To see why, maintain on each chain its own rectangle and the optimal remaining worst-case depth. For any question in one chain a reply keeps that local depth at least its old value minus one, by the definition of optimal depth. If that value was one, choose a branch still containing a success. If it was greater than one, the retained branch is nonconstant and contains a success anyway. Ignore questions on settled chains by preserving a success. Independence keeps global success possible. Any unsettled chain also permits failure. Thus all depths must reach zero, and their sum decreases by at most one per query.

**Any divisor question.** Find the clipped divisor of x and ask once whether its missing complement divides y. Searching x chain by chain costs at most 1+Σ⌈log₂(k+1)⌉ including that last question. For a square-free product of r primes this gives the exact r+1 instead of 2r. To improve the search, try divisors that split the surviving x cards as evenly as possible. At remaining depth h reject any split leaving more than 2^(h−1) candidates on either side. Memoize the pools and start at ⌈log₂ M⌉. This constructs an upper bound. Lower bounds below allow unrestricted interleaving of the two inputs.

| m | M | Prime powers only | Axis search on x plus one, upper bound | Optimum with any divisor | Boundary lower bound |
|---|---:|---:|---:|---:|---:|
| 30 | 8 | 6 | 4 | 4 | 4 |
| 144 | 15 | 7 | 6 | 5 | 5 |
| 900 | 27 | 9 | 7 | 7 | 6 |

For 144 the first question “does 6 divide x?” separates eight candidates from seven. Four questions suffice to identify x's card and the fifth tests y. For 900 even the optimal count of questions for identifying a **promised boundary pair** plus one is insufficient. Five questions distinguish all 27 boundary pairs, yet six cannot decide the unrestricted problem.

The figures depend only on the unordered exponent list. Relabeling the divisor order transports both kinds of query and the decision problem. Thus the 900 example holds for the square of **any three distinct primes**. At the other extreme, whenever every chain length plus one is a power of two, the chain-by-chain upper bound and the general lower bound agree, since the logarithms add without rounding.

## Reproducible finite lower bound for 900

For a set U of possible input pairs, let C(U,h) mean a decision is possible with at most h more questions. A constant answer gives true. Otherwise zero budget gives false. At positive depth reject if more than 2^(h−1) boundary pairs remain, by the rectangle proof. Try every nonconstant legal split and accept exactly when both children accept at depth h−1 for some split. This is exhaustive by induction on h. Memoize U and h. In boundary-only mode the terminal condition is at most one pair and the capacity is 2ʰ. The input domain is finite without loss because all questions and answers factor through the two cards.

Here is the first cut by hand. If six questions sufficed, each answer to the first could retain at most 16 of the 27 boundary pairs. A question on x keeps a product of three factors in {1,2,3} on its yes side. Both sizes must be at most 16, forcing 12 = 2×2×3. By symmetry ask whether 6 divides x. On a no answer, 15 pairs remain. They must split 7 and 8 next. No divisor question on x does so. Its surviving exponents for 2 and 3 form the five points on the two coordinate axes of a three-by-three grid. An upper cone cuts out 0, 1, 2 or 5 of these, multiplied by 1, 2 or 3 choices for the exponent of 5. The only questions on y that fit are divisibility by 10 or 15. Checking later branches also requires the pairs off the boundary. The recurrence below can test all branches without assuming these symmetry reductions.

```python
from divisibility_product import feasible, interval
qs = list(interval(900))[1:]
assert feasible(900, qs, 5, boundary_only=True)
assert not feasible(900, qs, 6)
assert feasible(900, qs, 7)
```

Run the snippet from `research/`. The independent unpruned recurrence `minimax(900, qs)` also returns 7. It is slower and omitted from routine verification at 900. The decision tree search is finite evidence for these targets. It does not prove that identifying x first is optimal for all m.

Run `python3 -B research/divisibility_product.py`. Two reducers check 1,266 ordered pairs including m = 1, the two decisions and every product slot. They also check 280 triples at 6 and 12 and 72 products with renamed inputs. All 720 renamings of the six-point order are tested for axis extraction. The two-sided depth check covers all ten displayed targets, and unrestricted minimax checks both question sets through 144 among these targets. The browser suite `node research/check_symbols.js` checks all 1,265 displayed pairs against arithmetic. A path is a traversal of the generated decision tree, checked against the SK result. It is not a trace of primitive rewrites.

<a id="prime-product-addition"></a>
## Searching for addition with multiplication fixed

[Chinese notebook](../研究日志.md#prime-product-addition)

Represent a positive integer by a finite multiset of prime labels. The empty multiset is 1. Adjoin an absorbing 0 and keep multiplication as multiset union with multiplicity. Search for an addition $\oplus$ with identity 0, commutativity, associativity and distributivity of multiplication over addition. An implementation on lists must respect permutation of both inputs. A first question is whether every candidate satisfying strong enough tests is ordinary addition up to relabeling the primes.

### Even all universal laws leave room

Let $P$ consist of 0 and the integer polynomials with **positive leading coefficient**. Lower coefficients may have either sign. This is closed under ordinary addition and multiplication. By [unique factorization in the polynomial ring](https://stacks.math.columbia.edu/tag/0BC1), each nonzero element has a unique multiset of irreducible factors after normalizing their leading coefficients to be positive. The only remaining unit is 1. The normalized irreducibles form a countably infinite set, including the ordinary positive primes.

Choose a bijection from prime labels to these irreducibles. Extend it multiplicatively to a bijection $F$ and set $F(0)=0$. Define

$$
x\oplus y=F^{-1}(F(x)+F(y)).
$$

Multiplication on the labels stays exactly as given. Both operations respect the multiset quotient. For instance, map the labels $2,3,5,7,11,13,17$ to $2,3,X,X+1,5,X+2,X-1$ respectively. Extend arbitrarily on the remaining primes. Then $2\oplus3=11$, $5\oplus1=7$ and $17\oplus1=5$. Every nonzero element even has an additive predecessor because $p-1$ belongs to $P$ for every nonzero $p\in P$. But starting from 0 and adding 1 finitely many times gives only constant polynomials. It never reaches the label for $X$. Thus no isomorphism to the usual semiring exists.

Two limitations on tests follow.

* For any prescribed finite set of correct ordinary sums, choose $F$ to fix all primes occurring in their inputs and outputs. The resulting nonisomorphic addition agrees with **every** prescribed sum. The choice of $F$ depends on the sample.
* In the language $0,1,+,\times,=$ the two semirings agree on **all universal sentences**, including cancellation. For a finite tuple in $P$, substitute a sufficiently large positive integer for $X$. Every entry becomes nonnegative and every unequal pair of terms in the quantifier-free formula stays unequal, since a nonzero polynomial has finitely many roots. Equalities hold under evaluation. Any failure of a universal sentence would therefore occur already in the ordinary naturals. Conversely the constants form a copy of the naturals inside $P$.

The quantifiers matter. Every ordinary natural number is either twice some number or twice some number plus 1. The coefficient of $X$ rules out both forms for $X$ in $P$. This separates the example without characterizing ordinary addition by itself.

### A useful split for synthesis

Put $u_0=0$ and $u_{i+1}=u_i\oplus1$. Induction using the required laws gives $u_i\oplus u_j=u_{i+j}$ and $u_i u_j=u_{ij}$. These are constraints on entire families of table entries. In particular the values at prime indices determine the values at every positive composite index by the fixed multiplication.

If every label multiset and 0 occurs on this orbit, no value can repeat. A repetition would make the orbit eventually periodic and hence finite. Thus $i\mapsto u_i$ is a semiring isomorphism. Its multiplicative part can only permute the primes. Conversely every transported ordinary addition has this coverage. Coverage is a global criterion, not a conclusion from a bounded search.

The counterexample can be made computable. Order normalized irreducibles by degree plus sum of absolute coefficients, breaking ties lexicographically and honoring any finite assignments first. To test reducibility, remove the integer content and handle constants by integer factorization. For a primitive polynomial of degree $d>0$, pick $d+1$ distinct integers where it does not vanish. A polynomial divisor takes signed divisor values there. Interpolate all such finite tuples and check integer coefficients, proper degree and exact divisibility. This also gives a terminating factorization by recursion. With effective labels, the chosen correspondence and its inverse are then computable. This is an external construction and a possible reference for future SK synthesis. No SK adder was synthesized here.
