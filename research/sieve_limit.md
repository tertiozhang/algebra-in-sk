# Which answers survive every finite prime test?

[Lesson 56](../book/en/primes.md#sieve-limit) · [Interactive queries](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-limit) · [Program](sieve_limit.py)

A finite SK term can answer a remainder question for any given prime. Every finite list of its answers can come from a natural number, even when no integer answers all the questions. We derive the space of possible answers from the [common extension test](tuple_extensions.md). The ring operations and the use of the [Chinese remainder theorem](https://stacks.math.columbia.edu/tag/00DT) are standard. We make no priority claim.

## The observation rule

Start with a nonempty finite set $A$ of nonnegative marks. Write $A_p$ for its residues modulo the prime $p$. It is admissible if $|A_p|<p$ for every prime. A test asks if $A\cup X$ is admissible for a specified finite set of nonnegative marks $X$. This set union convention permits overlaps so that each test has a fixed domain. It gives the same distinguishing costs as fresh additions to the right. The lower bound works even with overlaps and shortest witnesses can be placed arbitrarily far away.

Two patterns agree at depth $r$ if **every** test with $|X|\le r$ has the same answer. Equivalently their signatures agree. A signature records exactly the pairs $(p,A_p)$ with $p-|A_p|\le r$. The [previous proof](tuple_extensions.md) works unchanged for different initial sizes. A blank cannot be filled in time. At a differing visible entry we can complete one side and keep the other admissible.

Give distinct patterns distance $2^{-d}$ where $d$ is the first depth of disagreement in either direction. A sufficiently large prime preserves all marks in both sets as distinct residues, so $d$ exists. Set self-distance to zero. Agreement to any depth is transitive, giving the strong triangle inequality. A sequence is Cauchy precisely when for each depth its entire signature eventually stops changing.

## One mark becomes a ring of answers

With one mark, exactly the primes $p\le r+1$ are visible. Agreement is congruence modulo their product $M_r$ (empty product 1). Addition and multiplication of marks respect every such equivalence. A Cauchy sequence eventually picks one residue at each prime, and conversely these separate stabilizations imply stabilization at every finite depth. Every list of residues occurs as a limit. Use the Chinese remainder theorem at each depth to choose a nonnegative witness modulo $M_r$. Two lists coincide precisely when all finite signatures agree. Thus the completion has coordinatewise arithmetic in

$$
\prod_{p\ \mathrm{prime}}\mathbb Z/p\mathbb Z .
$$

Only first powers occur. For example, these tests give no continuous way to recover the residue modulo 4. Let $D_r=M_r/2$ for $r\ge1$. Then $2D_r$ tends to zero in this distance but is always 2 modulo 4. Even **exact halving on even natural numbers** cannot extend continuously at zero. The halves $D_r$ are all odd. In particular multiplication by 2 loses information after completion.

### Two finite programs

Let $E$ answer 1 at 2 and 0 elsewhere. Let $F$ answer 0 at 2 and 1 elsewhere. Finite witnesses are $D_r$ and $D_r+1$, respectively. No nonzero integer can be divisible by every odd prime, and 0 fails at 2. Thus $E$ lies outside the integers, as does $F=1-E$. Both are nonzero, yet

$$
E^2=E,\qquad F^2=F,\qquad EF=0,\qquad E+F=1 .
$$

The first program is also the limit of the halves above. In fact each idempotent selects an arbitrary subset of primes: in a field the only solutions to $x^2=x$ are 0 and 1. There are uncountably many such subsets and only countably many finite SK terms. No claim of universal finite representation follows.

The [two definitions](../book/en/primes.md#sieve-limit) use the same parity selector. With $I=S\,K\,K$ and $Z=K\,I$, the term $[b]\,b\,Z\,K$ maps $K$ to $Z$ and $Z$ to $K$. Induction on the input Church numeral proves that starting at $K$ selects the first branch at even inputs. The domain promise that the input is prime makes 2 the only even case. We designate the outputs $I,Z$ as Church 1 and 0, and compare numerals by their action on fresh $f,x$. The pointwise operators take whole SK terms as inputs. They add or multiply the returned natural representatives. General results are read modulo the query prime. For the four identities the raw results are already 0 or 1.

The choice of profiles and the general proofs are human supplied. Bracket abstraction gives closed SK terms. The two reducers check the flip transitions and 156 queries through prime 101. The host checks witnesses and the halving obstruction through depth 100. The browser supplies primes, runs the terms, and computes a matching integer separately. No claim about prime tuples occurring simultaneously is implied.

## What information would make integer division work?

Consider one mark again. Allow the observer to apply $Q_p(n)=\lfloor n/p\rfloor$ for any prime before asking another question, repeatedly if desired. Then the coarsest refinement supporting these queries is exactly agreement modulo arbitrary finite powers of primes, with only finitely many conditions in each test.

Indeed, observing $Q_p^j(n)$ modulo $p$ for $0\le j<a$ reads the first $a$ base-$p$ digits, hence the residue modulo $p^a$. Conversely, to know $Q_p(n)$ modulo $m$ it suffices to know $n$ modulo $pm$. By factoring this fixed modulus, the Chinese remainder theorem makes a finite list of prime-power questions sufficient. Induct on the length of any finite sequence of divisions. Ordinary addition and multiplication still respect these congruences.

Thus at the level of finite observations, allowing one more kind of operation forces a different completion. Its elements specify compatible residues modulo $p,p^2,\ldots$ independently for each prime. Each finite request is realized by solving for the largest power requested at each prime. This is $\prod_p\mathbb Z_p$ in the usual [inverse-limit description of adic completion](https://math.mit.edu/classes/18.785/2018fa/LectureNotes8.pdf#page=7). In particular, doubling now determines its input uniquely: the residue of $2n$ modulo $2m$ determines $n$ modulo $m$. The old sequence $2D_r$ no longer approaches zero. This refinement is a mathematical deduction. The interactive display uses only first powers.

The following finite check uses the [existing SK division term](number_division.py). The Church numeral `j` iterates quotient-taking inside SK before the final division selects the remainder. No intermediate quotient is decoded. Run from `research/` for 384 comparisons.

```python
from clock_bit import abstract
from natural_numbers import K, app, numeral, layers
from number_division import DIV, RIGHT
from sk_engine import reduce_both

quot = abstract("pn", app(DIV, "n", "p", K))
digit = abstract("pnj", app(DIV, app("j", (quot, "p"), "n"), "p", RIGHT))
count = 0
for p in (2,3,5):
    for n in range(32):
        for j in range(4):
            term = app(digit, numeral(p), numeral(n), numeral(j), "f", "x")
            tree, steps = reduce_both(term)
            assert tree == layers(n // (p**j) % p)
            count += 1
print(count)
```

## Arbitrary finite patterns

The full completion consists exactly of families of nonempty proper subsets $S_p$ of residues such that

$$
p-|S_p| \longrightarrow \infty\qquad (p\longrightarrow\infty).
$$

This says that at each fixed depth only finitely many entries are visible. The ring assertion above concerns the single-mark part only.

**Necessity.** Every prime becomes visible by depth $p-1$. Stabilization at each depth therefore specifies its set. Any particular depth has a finite stabilized signature, and it agrees with those sets by taking a later stage at which both observations have stabilized. This gives the stated growth condition.

**Sufficiency and the minimum number of marks.** At depth $r$ take $k$ equal to the largest size of a visible set, or 1 if none is visible. Any realization needs at least $k$ marks. Every visible prime satisfies $p\le k+r$. At each prime through this bound fill $k$ slots with its visible residues, cycling through them if necessary. At a blank use zero in every slot, allowed since $p-1>r$. Solve the finite congruences separately for each slot. If $k>1$, one visible entry has size $k$, forcing all slots to yield distinct marks. At larger primes even $k$ marks leave more than $r$ holes. This realizes the signature with exactly $k$ marks. Increasing the depth gives a Cauchy sequence. With the same distance the displayed space is complete by the stabilization argument, and the finite patterns are dense.

One may test such a family directly by adjoining $X$ at every prime. If signatures differ, choose a visible set with a private residue at a differing prime. Fill its holes. At each other prime visible on the side to be preserved, require all new marks to repeat one of that side's occupied residues. Only finitely many constraints arise, so the same construction works. This verifies that distinct signatures still correspond to observable differences. The existence proof assumes the complete finite list of visible entries at each depth. A program answering individual primes alone need not supply a stopping bound for finding that list.

### Why a fixed collection of examples can mislead

For odd prime $p$, take a positive step $t$ equal to 1 modulo $p$ and 0 modulo every **other** prime through $2p$. Use $A^{(p)}=\{0,t,\ldots,(p-2)t\}$. At $p$ exactly $p-1$ is missing. The other primes through $2p$ see only zero, and larger primes cannot be filled by this many marks.

For **each fixed finite** $X$, take $p>1+\max(X\cup\{0\})$. Then $X$ misses $p-1$ at $p$. At any prime above $2p$, even the combined set has fewer marks than the prime. All other tests are identical to those for $\{0\}\cup X$. So every fixed question eventually gives the same answer as for the singleton zero.

Yet adding just $\{p-1\}$ blocks $A^{(p)}$ while $\{0,p-1\}$ remains admissible since both marks are even. Even depth 1 never stabilizes: its signature contains the changing prime $p$ as well as 2. This is why agreement on every fixed test in the limit is weaker than stabilization of all tests of bounded size. The construction controls primes on **both** sides of $p$ to rule out nearby larger primes for tests with several additions.

## Reproduction

Run `python3 -B research/sieve_limit.py`. The host also reconstructs all 11,473 signatures with at most four initial marks and depths 0 through 3, counting different depths separately. Run this independent check from `research/` to replay the moving witness through prime 31 and 946 finite comparisons.

```python
from math import prod
from itertools import combinations
from nested_tuples import admissible
from prime_cover import small_primes
from tuple_extensions import signature

tested = 0
for p in small_primes(31)[1:]:
    m = prod(small_primes(2*p)) // p
    t = m * pow(m, -1, p)
    a = tuple(i*t for i in range(p-1))
    assert signature(a,1) == ((2,(0,)),(p,tuple(range(p-1))))
    assert not admissible(a+(p-1,)) and admissible((0,p-1))
    for k in range(4):
        for x in combinations(range(1,min(p-1,10)),k):
            assert admissible(a+x) == admissible((0,)+x)
            tested += 1
print(tested)
```
