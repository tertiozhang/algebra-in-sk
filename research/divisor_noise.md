# Learning a divisor operation with unreliable answers

[First example](../book/en/primes.md#divisor-noise) · [Replay](divisor_noise.py) · [Noiseless schedules and pairing proof](divisor_batches.md)

Keep the [one-edge model](divisor_median.md). The operation uses gcd and
lcm without constants and survives erasure of edge directions. Its
Boolean behavior is monotone and self-dual. Every exponent threshold
asks that same function a subset question. Complementing a subset
complements the answer. One call assigns a divisor of N to each slot
and reads one output divisor. An error replaces that **whole** answer
by another divisor. An erasure is explicitly marked. Repeats are allowed.
We identify the operation, without distinguishing equivalent formulas.

## Five slots, one prime

There are 81 behaviors. With at most one wrong reply and no erasures
the exact worst-case numbers of calls are as follows.

| Divisors available | Fixed, clean | Adaptive, clean | Fixed, one error | Adaptive, one error |
|---|---:|---:|---:|---:|
| p | 15 | 10 | 45 | 21 |
| p² | 8 | 5 | 23 | 11 |
| p³ or higher | 5 | 5 | 15 | 11 |

More generally allow t errors and s erasures, and set L = 2t+s+1.
The three fixed costs are 15L, ceil(15L/2), 5L. The adaptive cost is
(t+1)D+t+s, with D the corresponding clean adaptive cost above.

**Fixed lists.** Two correct answer strings must differ in at least L
calls. Otherwise erase up to s differences and divide the remainder
between two rival explanations, each needing at most t changes.
Conversely at distance L the surviving differences cannot be explained
away. Each of the ten pairs is essential on its own: changing the
majority answer just there and on its complement gives another allowed
function. Each singleton is also essential: take its projection and
reverse only that singleton and its complement. This remains monotone
and self-dual. Each essential question must occur in L distinct calls.
One axis can ask at most two pair questions, regardless of height.

On p² use the five disjoint-pair calls from the clean schedule L times.
List the five singleton questions cyclically L times, add the first once
more if needed and group consecutive entries in twos. Any two distinct
singletons fit by complementing one. This attains the rounded bound.
On p and p³ repeat the corresponding clean fixed schedules L times.

**Adaptive upper bound.** Ignore erased replies, paying one call each.
Start with an error budget b=t. Repeat the current clean question until
one value has occurred b+1 times. It must be correct. Every other reply
in this round is a proved error, so decrease b by their number before
choosing the next question. There are at most D rounds, each with at most
t+1 copies of the winner, and at most t extra replies altogether.

**Adaptive lower bound.** Erase the first s calls. Give truthful majority
answers for the next (t+1)D−1 calls. Some pair has been asked at most t
times, because one call covers at most one pair on p or two on higher
powers. Its single-pair rival is still possible. For the next t calls,
answer truthfully as that rival. The rival can explain the prefix, and
majority can explain the suffix, each within the budget. Even if the
questions change adaptively both explanations see the same transcript.
Thus one more call is necessary. A strategy stopping early can always
be padded with dummy calls for this argument.

## Odd arity and one error

Let n=2k+1 ≥ 3, C the number of k-subsets, and r the number of distinct
prime axes. Suppose every exponent in N is at least 2k. With one wrong
answer and no erasure the exact costs are

    adaptive    max(2, ceil(C/r)) + 1
    fixed       max(3, ceil(3C/(2r))).

For the adaptive lower bound run the preceding majority argument for
ceil(C/r)−1 calls, leaving some k-set covered at most once, then answer
once as its rival. Two calls can never suffice even with unlimited axes:
answer the first as one function and the second as another. For fixed
calls each k-set needs three appearances. Both arguments count whole
calls, not the number of affected prime axes.

**Packing the questions.** Use the chain partition proved in the
[clean case](divisor_batches.md). Each k-set heads one chain of questions
of sizes 1 through k. Every relevant question belongs to one chain, and
two chains with disjoint heads fit on a single axis after complementing
one of them. The same proof supplies a matching of disjoint heads leaving
at most one unmatched. A permutation of slots can move the unmatched
head to any prescribed k-set.

For the adaptive schedule cover each head twice, in different calls.
For the fixed schedule cover each three times. If C is even, use two
or three copies of a perfect matching. If C is odd, use two matchings
leaving disjoint heads U and V respectively, then pair U with V.
This covers every head twice with C axis assignments. For triple coverage
add another matching and send its leftover head alone, using ceil(3C/2)
assignments in total.

Here is why the assignments fit into the stated numbers of calls.
Regard each assignment as an edge on heads, with a private dummy endpoint
for a singleton. Color edges by call so no color repeats at a head.
For C even start with a distinct color per matching. For C odd the
double cover needs at most three starting colors, the triple cover at
most four. If only two or three calls respectively are budgeted in
the odd case, then r ≥ ceil(C/2), so just repeat the clean single-call
schedule. Otherwise add empty colors up to the desired call count.
Whenever the largest and smallest color classes differ by at least two,
their union consists of alternating paths and even cycles, allowing
parallel edges. Some path has one more edge of the larger color. Swap
the colors there. The sum of squares of class sizes decreases and proper
coloring is preserved. At balance no class exceeds r by the total edge
count. This proves the packing claim.

**Why a single extra call suffices.** For double coverage compare the
two copies of each question after undoing any complementation. Equal
copies are correct. If there are disagreements, the corrupted call must
contain *every* disputed question. Pick any scheduled call containing
them all and repeat it. That answer is reliable because the error has
already occurred. No need to locate the corrupted call itself. For fixed
triple coverage take the majority separately for each question.

For seven inputs on one sufficiently tall axis, C=35. Repeating each
of the 18 clean calls twice and allowing one tie-break costs up to 37.
Pairing the leftover heads across the two schedules reduces this to 36.
A fixed schedule needs 53. The general bounds here are mathematical
arguments, without a claim of historical priority.

## What the SK replay covers

Run `python3 -B research/divisor_noise.py`. The host builds the 81
truth tables by closing projections under ternary median, and uses the
previous five-call adaptive plan on p². For each clean call the two
threshold computations feed a three-way SK selector. The closed PAIR
term receives two such unreduced selectors (or one replaced selector)
and returns either agreement with the accepted value or a retry request.
The host dispatches the retry and subsequent calls and uses the corrected
path to identify the function. This is not an SK synthesis of the policy.

The test replaces each possible first erroneous reply on the clean
doubled run by either alternative. The prefix before the error has
no branching uncertainty. After a disagreement all remaining replies
must be truthful. Including clean runs there are 1,573 traces and
13,406 calls. Both reducers checked the decisions, peak 523 contractions
per reduction within 500,000. Independently, allowing one mismatch in
the actual questions leaves just the correct candidate for every trace.
All fixed answer distances on p² were checked for t from zero to three
without erasures. The general odd-arity packing is not part of this replay.

### Seven-slot packing check

A host search paired disjoint triples, always branching on a remaining
triple with fewest available partners. The following certificate checks
the result without rerunning the search. Each six-digit word pairs its
first three slots with its last three. It suffices to check the heads,
since their attached chains travel with them.

```python
from itertools import combinations
from collections import Counter
heads = {''.join(x) for x in combinations('1234567',3)}
m = """456127 137245 136247 356124 367125 346157 246135 467235 147236
457126 357146 257134 256347 567234 156237 145267 167345""".split()
assert all(len(set(s))==6 for s in m)
def parts(s):
    return [''.join(sorted(s[i:i+3])) for i in range(0,len(s),3)]
assert Counter(h for s in m for h in parts(s))==Counter(heads-{'123'})
second = [s.translate(str.maketrans('123456','456123')) for s in m]
double = m+second+['123456']
for copies,rows in [(2,double),(3,double+m+['123'])]:
    assert len(rows)==(35*copies+1)//2
    assert Counter(h for s in rows for h in parts(s))==Counter({h:copies for h in heads})
```
