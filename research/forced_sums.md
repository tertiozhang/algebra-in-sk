# What two addition clues force when multiplication is fixed

[Experiment](forced_sums.py) · [First lesson](../book/en/primes.md#forced-sums) · [Try six examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-addition)

Keep ordinary multiplication on the **positive** integers. In a prime bag it
merges the factors, and 1 is the empty bag. Let ⊕ be total, commutative
and associative, with $d(a\oplus b)=da\oplus db$. Neither order nor
additive cancellation is assumed. Unlike the [group experiment](prime_addition.md),
we do not require additive inverses. Give just two facts:

$$1\oplus1=2,\qquad 1\oplus2=3.$$

**Exact result.** Up to multiplying both inputs by the same positive integer
and exchanging them, the only forced sums are

$$1\oplus1=2,\quad 1\oplus2=3,\quad 1\oplus3=4,\quad 1\oplus8=9.$$

Every other pair admits infinitely many different answers across models.
Within any one model the operation is single-valued.

## Why a large sum can be easier

Multiplying the clues gives $x\oplus x=2x$ and $x\oplus 2x=3x$.
Read either way, these split or merge entries in an unordered sum.
Breadth-first search found

```text
1 ⊕ 8 = 1 ⊕ 4 ⊕ 4
      = 1 ⊕ 2 ⊕ 2 ⊕ 4
      = 1 ⊕ 2 ⊕ 6
      = 3 ⊕ 6
      = 9.
```

Each step is licensed even though the ordinary totals used to organize
the search do not define ⊕. The total is an invariant of the rewrite rules.
A row is an integer partition, so the search at fixed total is finite.
We start from each singleton total 2 through 18 and merge equivalent
histories by their sorted row. There are four coprime two-entry rows
connected to their total. Their shortest distances are 1, 1, 3, 5 in this
move system. The cap of 18 is not used to exclude larger solutions.

## A complete test for prime clues

Let $h(n)$ mean n copies of 1 added by ⊕. Grouping gives
$h(a+b)=h(a)\oplus h(b)$. Distribution gives $h(ab)=h(a)h(b)$ by expanding
the product into ab ones. Prescribe $h(p)=p$ for primes p in a finite
set S. The two displayed clues are equivalent to this prescription for
S = {2,3}. Thus h fixes every product of primes in S, including 1.

For a proposed pair write the inputs as da and db with d their gcd,
and put c = a+b in ordinary arithmetic. If a,b,c use only primes in S,
the h equations force $a\oplus b=c$, hence $da\oplus db=dc$.
The common factor d may use completely unrelated primes.

Conversely suppose a prime r outside S divides abc. These three numbers
are pairwise coprime. Swap r with any fresh prime t larger than abc
and r and outside S, extending the swap multiplicatively to a permutation
$\pi$. The law

$$x\oplus_\pi y=\pi^{-1}(\pi(x)+\pi(y))$$

obeys all axioms and has $h(n)=\pi^{-1}(n)$. If r divides c the new
answer on a,b is c with each factor r replaced by t. If r divides a,
the inner sum grows without bound as t grows and is not divisible by t
because t does not divide b. Applying the inverse swap cannot decrease
it. The case of b is symmetric. Scaling by d preserves unboundedness
even when r divides d. This supplies countermodels without assuming
that every allowed law comes from a permutation.

For example, exchanging 5 and 7 gives $2\oplus_\pi3=7$ but
$5\oplus_\pi40=45$. Ordinary addition itself satisfies the clues,
so no different numerical answer can ever be universally forced.

## Why exactly four

With only 2 and 3 available, at least one of a,b,c equals 1 by pairwise
coprimality. Take a = 1. Besides b = 1, the other two must be powers of
different primes. If $3^j+1=2^i$ with j positive, the left side is 4 or 2
modulo 8, so only 3+1=4 works. If $2^i+1=3^j$ and j is odd, reduction
modulo 4 forces i = 1. If j is even then
$(3^{j/2}-1)(3^{j/2}+1)=2^i$. Two positive powers of two differing
by two must be 2 and 4, giving 8+1=9.

## Even arbitrary finite samples have a limitation

Take any finite list of true ordinary ground sums, with no variables.
Let S include all prime factors in their inputs and outputs. The swap
argument still works outside S since it fixes every sample. Thus every
forced primitive triple must be supported in S. The converse need not
hold for arbitrary samples. For instance 5 ⊕ 5 = 10 alone permits swapping
5 and 7, so 1 ⊕ 4 = 5 need not follow.

Now a/c and b/c are positive rational S-units adding to 1. The classical
[S-unit equation theorem, discussed by Evertse, Győry, Stewart and Tijdeman](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/bf01393743.pdf#page=1)
gives finitely many such pairs. Reduced triples are recovered uniquely by
clearing denominators. Consequently *any finite sample forces only finitely
many primitive shapes*. This deduction uses an external theorem. The
four-shape proof above is elementary. No novelty claim is made.
## Division of work

Run `python3 -B research/forced_sums.py`. Python searches proofs and compiles
the four shapes into a shared prefix tree. Input preparation extracts the
common multiset and tags the residual factors 2, 3 or other. A residual
block of other factors may collapse to a single other tag. Its presence
alone excludes a match. The pure SK term checks for an empty side, reads
the other side and prepends output tags to an opaque common tail. Its
failure branch means the clues leave the answer open. This meaning relies
on the completeness proof. The code does not choose an arbitrary addition
to fill the gaps.

Two reducers replay 363 cases including both argument orders, nonempty
inputs on both sides and a free common tail, with at most 237 contractions
each. The 5,000-step budget has no unresolved cases. The web page uses
the same term and displays separately generated proof paths. The general
classification and correctness of the compilation are external arguments.
