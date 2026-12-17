# Which sums can coexist with ordinary multiplication?

[Change the target](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-addition) · [Reproduce the experiments](prime_addition.py) · [Beginner lesson](../book/en/natural-numbers.md#prime-addition)

**Result.** On the nonnegative integers keep ordinary multiplication, 0 and 1. Require ⊕ to make an abelian group with identity 0, and require multiplication to distribute over ⊕. For any two distinct primes p and q,

```text
there exists such an addition with p ⊕ q = m
    exactly when m is positive and gcd(m,pq) = 1.
```

Each target can use a different addition. For one fixed addition the sum is unique. We impose neither compatibility with the usual order nor the usual successor. This is a deduction using standard ring theory, with no claim of priority.

## A forced cancellation

Let u be the additive inverse of 1. Multiplying 1 ⊕ u = 0 by u gives u ⊕ u² = 0. The unique inverse of u is 1, so u² = 1. Only 1 has that square among nonnegative integers. Consequently 1 ⊕ 1 = 0 and x ⊕ x = 0 for every x. In ring terminology the characteristic is two. The labels 2 and 3 retain their ordinary multiplicative meanings even though adding 1 to itself now gives 0.

If p ⊕ q = m, then q = p ⊕ m. If p divides m, say m = pt, then q = p(1 ⊕ t), contradicting distinct primality. The same argument excludes divisibility by q. It also excludes zero.

## Constructing a solution without searching addition tables

Use polynomials over the two-element field, where repeated monomials cancel in pairs. Both F₂[X] and F₂[X,Y] have unique factorization by the [polynomial UFD theorem](https://stacks.math.columbia.edu/tag/0BC1). Their only unit is 1. In each, the irreducibles form a countably infinite set. Countability follows from finite descriptions. For infinitude, one plus the product of any nonempty finite list of irreducibles has an irreducible factor outside the list.

Match ordinary primes bijectively to irreducibles, extend by products, and send 0 to the zero polynomial. This gives a bijection F. The same prime multiplicities on the two sides guarantee F(ab) = F(a)F(b). Pull back polynomial addition by F. All group and distributive laws follow by applying F.

For an admissible m, first reserve distinct irreducibles in F₂[Y] for its prime factors, preserving multiplicity. They remain irreducible in two variables because degrees in X add in a product. Call their product M, using M = 1 if m = 1. Now reserve

```text
F(p) = X,     F(q) = X + M.
```

This choice is forced once F(p) and M are fixed. The second polynomial is irreducible. A factorization would have one factor of X-degree zero, and it must divide the leading coefficient 1 in F₂[Y]. Both reservations are new and distinct. Complete the bijection by matching the remaining lists in order. Then X + (X + M) = M, proving sufficiency on the whole carrier.

For 2 ⊕ 3 = 25 take F(5)=Y and F(3)=X+Y². For 35 take F(5)=Y, F(7)=Y+1 and F(3)=X+Y²+Y. These choices are separate. In **every** realization with m = 2 ⊕ 3 the following consequences hold.

```text
4 ⊕ 9 = (2 ⊕ 3)² = m²      (the two cross terms cancel)
6 ⊕ 9 = 3(2 ⊕ 3) = 3m
```

## SK realization

A finite polynomial P acts on a predicate f of two Church numerals. At (i,j) it takes the parity of f(i+a,j+b) over the monomials XᵃYᵇ in P. The predicate can be any total Boolean test on these inputs. We identify actions when they have the same polynomial support.

```text
B      := S (K S) K
I      := S K K
N      := S B
False  := K I
Xor    := [a b] a (b False K) b
Empty  := K (K (K False))
X      := [f] B f N
Y      := B X
Add    := [p q f i j] Xor (p f i j) (q f i j)
Mul    := B
Delta  := [a b i j] Equal a i (Equal b j) False
Coeff  := [p a b] p (Delta a b) 0 0
```

The final two zeros are Church zeros. K and False are the two selectors. The [equality operator](strong_divisibility.py) uses the earlier three-way comparison. [Bracket abstraction](clock_bit.py) eliminates the names. The empty support gives Empty and the constant polynomial 1 acts as I.

X increments the first input, Y the second. Pointwise Xor adds supports by symmetric difference. Composition B applies all shifts from one polynomial to all shifts from the other. The offsets add and equal contributions cancel in pairs, which is exactly polynomial multiplication. This proves closure and compatibility of both operations. Coeff queries the predicate that singles out one offset. Equal supports give identical answers on all predicates, and any distinct supports have a distinguishing Delta test. Commutativity is an equality of these actions, not of SK syntax.

The browser and Python use finite degree bounds obtained from the input expressions. A sum has degree at most the larger input bound and a product at most their sum. This proves that all coefficients outside the tested triangle vanish. It would be unsound to infer unrestricted equality from the same probes on arbitrary SK terms.

## Two genuinely different structures

Even the value 2 ⊕ 3 = 1 permits nonisomorphic models. Give 2 and 3 the names X and X+1 in both rings. In F₂[X], every coprime pair P,Q admits U,V with PU + QV = 1 by polynomial division and back substitution. In F₂[X,Y] the coprime pair X,Y cannot do so. Substituting X=Y=0 would give 0=1. Coprimality here means no common divisor except 1, so this property survives any renaming preserving both operations.

Any finite sample of the one-variable addition table can nevertheless be matched in two variables. Keep the names of all primes dividing the nonzero inputs and outputs in that sample. These univariate irreducibles remain irreducible after adding Y. Complete the remaining infinite lists as before. The two-variable model can depend on the sample.

## What was checked

The proof, choice of shifts and label construction are human designs. The host constructs the prime dictionary and turns the selected polynomials into closed terms. The program does not synthesize an arbitrary addition table or factor polynomials in SK. It uses one fixed 47-leaf Add and four-leaf B, counting neither the representations nor the observers.

Run `python3 -B research/prime_addition.py`. The baseline dictionaries name all 16 and 1024 polynomials of total degree at most 3 in one and two variables respectively. Products of smaller positive degrees identify the reducible entries. Fresh prime labels go to the remainder in order of degree, support size and combinations of descending monomials. The baseline assigns 3 to X+1 or Y respectively, giving 2 ⊕ 3 equal to 1 or 5. The two reducers check both operations on every ordered pair from 0,1,2,3,4,6,9 in each model. Product support can reach degree 4.

For the separate target construction the host rejects multiples of 2 or 3 and assigns the distinct prime factors of each target, in increasing order, to successive irreducibles in Y. For all 42 allowed targets from 0 through 125 the reducers check the sum, the product, and both forced equations above, with no intermediate decoding. These checks illustrate the construction. The proof covers unbounded targets.
