# Widest gaps between divisor sums and optimal supplements

Take every positive divisor of $n$ once, including 1 and $n$. Choose any
subset, possibly empty. Let $D$ be the largest **distance** between
consecutive attainable sums. The longest run of missing integers has
length $D-1$. Thus $D=1$ means full coverage.

For 5530 the first missing sum is 4, alone between 3 and 5. Much later

$$
1+2+5+7+10+14+35+70+79+158=381.
$$

The next divisor is 395. All thirteen integers from 382 to 394 are
missing. This is a widest gap. Adding just 4 and 9 fills **every** gap,
including the part above the original total. No plan can use fewer
cards or add a smaller total. Supplements may be any positive integers
with repeats. Requiring more copies of divisors would change the problem.

## One pass and two endpoints

The argument works for any nonempty sorted list of positive integers
$d_1\le\cdots\le d_r$. Write $S_i=\sum_{j<i}d_j$. Then

$$
D=\max_i(d_i-S_i).
$$

At a maximizing index all earlier cards together give $S_i$. One card
gives $d_i$, and no sum can lie strictly between them. For the reverse
bound, process cards one by one. Suppose the current sums span 0 to $u$
with adjacent distances at most $L\ge1$. A new card $d\le u+L$
adds a translated copy of the old sums. If the two ranges are disjoint,
the distance across them is at most $L$. If they overlap, inserting the
other copy can only subdivide gaps within either range. Thus the bound
survives. Start at the single point 0 and take $L=D$. Prior to the first
maximizer all distances are strictly smaller, so taking the first tie
also locates the leftmost widest gap.

This gives a useful ordering rule. A bound $L$ holds exactly when the
sorted scan can accept each next card at $d\le u+L$. **Any** order
meeting this test proves sufficiency. Sorting is needed to deduce failure
from a rejected card. The case $L=1$ is the finite interval form of
[Brown's completeness criterion](https://www.fq.math.ca/Scanned/16-1/brown1.pdf).
Compare the [earlier practical-number experiment](practical_numbers.md),
which stops at the first missing sum.

## When a whole prime power costs only one comparison

Suppose the divisors of $n$ have total $S$ and widest distance $D$,
first attained at $(a,b)$. Adjoin $p^e$ with $p$ prime, $p>n$ and
$e\ge1$. The new sorted list consists of complete layers, the old
divisors multiplied by $1,p,\ldots,p^e$. Within layer $j$ the best
difference in the scan is

$$
D_j=p^jD-S\frac{p^j-1}{p-1},\qquad
D_{j+1}-D_j=p^j((p-1)D-S).
$$

Only the first and last layers can matter. If $(p-1)D\le S$, keep the
old endpoints, including on a tie. Otherwise return

$$
\left(p^e a + S\frac{p^e-1}{p-1},\ p^e b\right).
$$

For $n=6$ the cards 1, 2, 3 and 6 give $D=1$ and $S=12$. For $6\cdot 17^e$ the first blank always runs from 13 to 16. The longest blank has
$(17^e-1)/4$ missing integers. At $e=2$ the endpoints are 216 and 289,
skipping 72 integers.

The ordering hypothesis cannot simply be dropped. For $45$ the total
is 78 and the widest distance is 12, from 33 to 45. Although 7 exceeds
both prime factors, the layers of $45\cdot7$ interleave. The formula
would keep 12. The sorted deck of 315 gives only 6, from 309 to 315.
The general scan still works.

## Simultaneously minimizing count and total

Choose any allowed distance $L\ge1$. Put $B=\max(0,D-L)$.
**The least possible total value added is $B$, and some minimum-count
repair has exactly this value.** Coverage is measured up to the new
total. The fixed-target [Patching Array problem](https://leetcode.com/problems/patching-array/)
is a related greedy construction.

* Lower bound on added value. For original widest endpoints $(a,b)$
  and added total $W$, every augmented sum either uses only original
  cards below $b$ plus supplements, hence is at most $a+W$, or is at
  least $b$. Therefore $W\ge b-a-L$.
* Minimum count. Maintain a total $u$ of processed cards. Accept all
  available original cards up to $u+L$. If blocked, insert a card
  worth $u+L$, then resume. To compare with any successful plan, read
  its augmented cards in sorted order. Before the first supplement,
  greedy has consumed at least as many originals. At each supplement
  greedy can add at least the value that the other plan takes since
  its total is at least as large. It then accepts at least as long a
  prefix of originals. Induction proves it finishes with no more
  supplements than the other plan.
* Cap the last addition. Follow that algorithm, but never add more
  than the unused part of $B$. Once $B$ is reached every remaining
  original card satisfies $d_i\le S_i+B+L$. So the scan succeeds even
  when the last addition is smaller than earlier ones. Capping cannot
  increase the number used. The lower bound forces the total to equal
  $B$.

Thus for budgets of $k$ cards and total $W$, feasibility at $L$ is
equivalent to having at least as many cards as the greedy count and
$W\ge B$. For 5530 the first obstruction permits a card worth at most 4
when $L=1$. Adding 4 leaves 9 of the required 13. At 395 we can add
that 9 and finish. If $L=2$, the first obstruction vanishes and a single
12 suffices at 395.

## Where the SK calculation ends

The host enumerates the sorted divisors. The 416-leaf `Widest` term
uses the existing three-way comparison and Church addition. Its state
is the prefix total $u$ and two endpoints $a,b$. For a card $d$ it
replaces $(a,b)$ by $(u,d)$ only if $d+a>u+b$. The comparison thus
never needs a negative integer. It returns the pair to a continuation.
The [lesson](../book/en/primes.md#divisor-gaps) gives the definitions.
The direct SK scan takes 362,435 contractions on the 16 cards of 5530
with the displayed pair reader. Linear comparison count does not imply
linear SK cost on unary numerals. Python and the page independently
plan the supplements. The general arguments and layer shortcut above
are external deductions. No priority claim is made.

Run `python3 -B research/divisor_gaps.py`. Two reducers replay the SK
endpoints for 1 through 300, 1734 and 5530 against explicit reachable
sums. On 714 sorted multisets of one to four cards from 1 through 9,
the host checks 2,681 tolerances and rules out 13,536 smaller plans.
The enumeration need only try supplements up to the largest original
card. Any larger one could be removed from the sorted successful scan
along with the rest of its all-supplement tail.

For a separate check of 2,547 ordered layer examples run this from
`research/` with Python.

```python
from divisor_gaps import deck, widest

checked = 0
for n in range(1, 81):
    a, b = widest(deck(n))
    total = sum(deck(n))
    for p in range(n + 1, 84):
        if any(p % j == 0 for j in range(2, p)):
            continue
        for exponent in (1, 2, 3):
            scale = p**exponent
            offset = total * (scale - 1) // (p - 1)
            late = (scale * a + offset, scale * b)
            expected = late if (b-a)*(p-1) > total else (a, b)
            assert widest(deck(n * scale)) == expected
            checked += 1
assert checked == 2547
assert widest(deck(315)) == (309, 315)
```

[Try all eight decks](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-gaps)
