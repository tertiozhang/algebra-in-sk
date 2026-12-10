# When can we change the search order?

[Interactive grid](https://tertiozhang.github.io/algebra-in-sk/#numbers/orders) · [Lesson](../book/en/natural-numbers.md#when-do-both-searches-give-the-same-answer) · [Certificate generator](square_orders.py) · [中文推导](../研究日志.md#L3571)

Consider natural solutions of x² + y² = n with 0 ≤ x ≤ y. The [XY and Gap decoders](diophantine_squares.md) return the smallest x and the smallest y−x, respectively. A question is any subset of the 144 **ordered** residue pairs modulo 12. A selected cell answers Yes. Both searches answer No on a miss.

**Result.** There are 2¹⁸ = 262,144 questions on which the two searches agree at every n. They agree on every solution of each fixed equation, including solutions neither program returns. A set of 126 comparisons decides membership and gives the first disagreement whenever one exists. The least sufficient consecutive cutoff is 2,533. The counts refer to Boolean questions, not to the number of SK expressions that can implement them.

## All cells can occur, for either order and any modulus

Fix m ≥ 1 and 0 ≤ a,b < m. For smallest x, take x = a and choose y congruent to b large enough that y ≥ a and 2y+1 > a². Any smaller x would require a larger y, but even (y+1)² exceeds n.

For smallest gap, fix d = (b−a) mod m, choose x congruent to a very large, and take y = x+d. With s = x+y we have 2n = s²+d². Make 2s+1 > d². A smaller gap would require a larger integer sum, and already (s+1)² exceeds 2n. Both constructions allow arbitrarily many lifts. The order condition on the integers does not impose an order on their remainders.

## Two bounds that meet

For a cell represented by (x,y), put n = x²+y² and define

```text
key(x,y) = (n mod 3, h(n))
h(n)     = n mod 16   if 4 divides n
           n mod 8    otherwise.
```

The key is well defined on cells. Adding 12 to a coordinate preserves its square modulo 3 and 8. When 4 divides the sum both coordinates must be even, and adding 12 to an even coordinate also preserves its square modulo 16. The possible h values are 0, 4, 8 for two even coordinates, 2 for two odd ones, and 1 or 5 for opposite parities. All 18 keys occur, as checked on the grid. This also follows by choosing the residues modulo 3 and 4 independently. Equal norms always give equal keys. In particular no comparison can force equality between different keys.

For each n with multiple solutions, draw one edge between the residues of its two extremal pairs. Process n in increasing order. Keep an edge only when it joins different connected components, the rule used in [Kruskal’s spanning tree algorithm](https://www.cs.yale.edu/homes/lans/readings/routing/kruskal-1956.pdf). It is enough to consider x from zero through ⌊√(n/2)⌋ and test whether n−x² is a square. Increasing x decreases y and hence y−x, so the first and last hits give the desired endpoints.

Through 2,533 there are 772 solvable targets including zero, 231 with multiple solutions. The program keeps 126 edges. This leaves 144−126 = 18 connected components. As each lies inside one key class and all 18 keys occur, the two partitions coincide. **This is the stopping proof.** No later n can add a new constraint. A Boolean question therefore works for both orders exactly when it is constant on each key class. The same argument covers every other solution with that norm.

Three independent sharpness statements follow.

* Each discarded edge already has a path of earlier retained edges between its endpoints. A first disagreement cannot occur on it. The first retained edge with different labels gives the true first disagreement.
* Each test comparing the two answers at one n can merge at most two components. Fewer than 126 such equalities leave too many components, so some passing assignment must be invalid. This minimum concerns tests of that specific form. Direct inspection of the key classes is another decision procedure.
* Before n = 2,533 the cell (9,2) is alone in its component. Accepting only that cell gives the first disagreement at 18²+47² = 33²+38² = 2,533. The smallest-x answer has residues (6,11), the closest pair (9,2). Completing the 16-cell class is the least enlargement by inclusion that restores agreement. In general take the union of all classes meeting a selection.

## Two consequences for computation

**A known hit needs no pair.** On solvable n, a successful question factors through the key, which can be obtained from n modulo 48. This is the smallest common positive modulus for all such questions, and every possible common modulus M is a multiple of 48. If 3 does not divide M, compare n = 0 and M². If 16 does not divide M, let u be its odd part and compare 0 with 8u² = (2u)² + (2u)². The second number is a multiple of M with h = 8, whereas h(0) = 0. In both cases two solvable targets have the same residue modulo M but a key class separates them. With no promise of solvability the lookup alone is insufficient. Zero has a solution and 48 has none, by dividing both coordinates by two twice and reaching 3.

**Order independence forces stabilization.** Replacing n by 4n doubles the selected pair. The first key coordinate stays fixed. On the second coordinate, multiplication by four acts as

```text
1, 5 → 4       2 → 8       0, 4, 8 → 0.
```

After two steps every path has reached 0. For each fixed residue modulo 3, immediate stability forces all six labels to agree. Stability from the first step forces just the labels at 0, 4, 8 to agree. Thus 2³ questions ignore the exponent, 2¹²−2³ first stabilize globally after one step, and 2¹⁸−2¹² first stabilize after two. There are no persistent alternations among these questions. There is also a short test for the [previous 4,096 questions](square_questions.md) about y alone. The cells (i,j) and (j,i) have equal keys and both can occur as sorted pairs after lifting. Thus P(i) must equal P(j) for every i and j. Only the empty and full selections survive a change of order. The full selection still answers No on a miss. The same reasoning applies to x alone.

## The pure SK observation and the arithmetic certificate

Let Wᵣ wrap its argument in r copies of K. Use the [remainder selector](number_remainder.py) twice.

```text
W₀(t) = t                     Wᵣ₊₁(t) = K (Wᵣ(t))
Send t = S I (K t)            slot = W₁₁(I)
Index = [z] z (Send slot) slot
List(t₀,…,t₁₁) = [h] h W₁₁(t₁₁) … W₀(t₀)
Probe = [txy] t (Index x) (Index y)
```

Build each row as a List of K or K I and the table as a List of those rows. Index z skips 11−r arguments for r = z mod 12. The selected option discards the last r arguments. Probe thus returns the bit in the required cell. The browser checks the ordered certificate and applies a closed SK observer to both displayed pairs. For the singleton (9,2) the observations take 743 and 803 contractions. They exclude computing the pairs and compiling the table. The Python audit also runs `Search d n (Probe table) (K I) yes no` end to end for both decoders at n = 3, 25, 50, 65, 85. No large search timeout is interpreted as a miss.

Run `python3 -B research/square_orders.py` and `node research/check_symbols.js`. Python checks the two lift constructions through m = 12, verifies all retained endpoints by an independent enumeration of points, checks the necessity of each edge by cutting it, and replays 252 observations using two SK reducers. JavaScript compares all singleton cutoffs against an independent scan and replays 324 observations. The table, cutoff, classes and counterexamples are generated. We chose the equation, the orders, the modulus and the key argument by hand. This result is specific to the stated family and makes no priority claim.

For an additional check of the counts and the common modulus, run this from `research/`.

```python
from square_orders import POINTS, signature, residue, norm, solutions
from collections import Counter

def double(z):
    return residue(tuple(2*t for t in z))

keys = sorted(set(map(signature, POINTS)))
images = {s: {signature(double(z)) for z in POINTS if signature(z) == s} for s in keys}
assert all(len(v) == 1 for v in images.values())
step = [keys.index(next(iter(images[s]))) for s in keys]
def settles(mask):
    for k in range(3):
        nxt = sum(((mask >> j) & 1) << i for i, j in enumerate(step))
        if nxt == mask:
            return k
        mask = nxt
    raise AssertionError(mask)

assert Counter(map(settles, range(1 << len(keys)))) == {0: 8, 1: 4088, 2: 258048}
assert list(solutions(0)) == [(0, 0)] and not list(solutions(48))
for m in range(1, 97):
    if m % 48 == 0:
        continue
    h = m
    while h % 2 == 0:
        h //= 2
    z = (0, m) if m % 3 else (2*h, 2*h)
    assert norm(z) % m == 0 and signature(z) != signature((0, 0))
print("8, 4,088, 258,048, and modulus checks through 96")
```
