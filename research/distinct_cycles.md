Complementing a maximum order with distinct cycle lengths
=========================================================

For every n ≥ 1, there is a permutation of order g(n), the largest possible
order on n letters, with all cycle lengths distinct. Among permutations of
that order, requiring distinct lengths also leaves the **minimum number of
fixed points** unchanged. It is zero or one. Below is a constructive test.

### Budget

Write M = g(n). Take the set C of maximal prime powers in M, one per
prime. Write ℓ(M) for their sum, with ℓ(1) = 0, and t = n − ℓ(M).
The classical budget formula g(n) = max{m : ℓ(m) ≤ n} is recalled by
[Deléglise, Nicolas and Zimmermann, `1.1](https://members.loria.fr/PZimmermann/papers/dnz4.pdf).
Indeed each cycle of length a repeats after a steps, so the first joint
return is the least common multiple. Assign each maximal prime power to
one cycle containing it as a divisor. Each nonempty group costs at least
its product, hence at least its sum since ab ≥ a+b for a,b ≥ 2.
Conversely take one cycle per power and fill the rest with ones.

Let D be the largest power of two dividing M, including 1. Doubling M costs
D more places if M is even (replace D by 2D), and two otherwise (add 2).
Maximality therefore gives

    0 ≤ t < max(2, D).

Run [Pack](partitions.py) on t ones. Equal lengths carry into their double,
so the sum stays t and the result consists of distinct powers of two. If M
is even they are all strictly smaller than D and divide M. If M is odd the
only possible extra part is 1. There are no collisions with C. This proves
the first claim, even with the longest cycle as short as possible since
every member of C must divide some length (use length 1 for n = 1).
The bound matters. Packing the two ones in (3,1,1) changes order 3 to 6.

### When can we avoid every fixed point?

The maximum order among derangements is a separate optimization problem
([Annales Mathematicae Silesianae 34, Table 2 and preceding discussion](https://sbc.org.pl/Content/433467/PDF/05_amsil-2020-0009.pdf#page=4)).
Here we only test when it reaches g(n). No novelty claim is intended.

Let p be the least odd prime divisor of M, or infinity if absent.
A realization without ones exists exactly when **at least one** holds:

1. t is even.
2. t is odd and t ≥ p.
3. t = 1, D = 2 and 3 belongs to C (so 9 does not divide M).

In case 1 packing already avoids ones. In case 2, D > t ≥ 3.
If p is in C replace it by 2p, otherwise add p alongside its higher power.
Both spend p places without changing the order. Pack the even remainder
as before. No two lengths coincide. In case 3 replace 2 and 3 by 6,
spending one extra place.

For necessity suppose t is odd and t < p. Use the assignment above,
allowing repeated lengths but no ones. The excesses of the individual
cycles over their assigned sums are nonnegative and sum to t. Some excess
must be odd. An unassigned odd cycle costs at least p since it divides M.
For a single assigned odd power any positive excess is at least that power.
A single assigned even power gives even excess. Two odd powers a < b
already cost ab − a − b ≥ a ≥ p in excess since a ≥ 3 and b ≥ 5.
Adding factors only increases this bound. The last possibility is a pair
D and an odd power q. If D ≥ 4 then Dq − D − q ≥ q. If D = 2 the budget
forces t = 1, hence q − 2 ≤ 1 and q = 3. This is precisely case 3.
When none of the cases applies, the distinct construction with one fixed
point is optimal even against unrestricted lengths.

### Evidence and scope

Run `python3 -B research/distinct_cycles.py`. Python selects the largest
product by processing each prime once and considering each power against
the previous budget row. It checks the constructions through n = 1000.
Separately all 215,307 partitions for 1 ≤ n ≤ 40 are scored by LCM with
and without each restriction. For n = 20 the unrestricted maximum is 420
but without ones the best is 280, attained by (5,7,8).

Only the padding is evaluated in SK, once per different remainder (0–5
in this run), with a 500,000-step budget per reading. A timeout would
leave the reading unknown. The choice of core, the case split and the
proof are human supplied. The test does not synthesize a permutation
optimizer in SK. See the [program](distinct_cycles.py) and the
[walkthrough](../book/en/natural-numbers.md#distinct-cycles).
