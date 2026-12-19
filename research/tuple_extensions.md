# How many common additions distinguish two admissible tuples?

[Lesson 55](../book/en/primes.md#tuple-extensions) · [Reverse the goal](https://tertiozhang.github.io/algebra-in-sk/#numbers/tuple-extensions) · [Source](tuple_extensions.py)

Consider nonempty finite sets of distinct nonnegative integer positions. Write $A_p$ for the residues occupied by $A$ modulo the prime $p$. Call $A$ admissible when $|A_p|<p$ for every prime. For background on these residue tests see [Polymath, Section 10](https://arxiv.org/pdf/1407.4897#page=75) and the [nested tuple experiment](nested_tuples.md). This is a question about local obstructions. Passing these tests does not prove simultaneous primality. We make no priority claim.

Fix two admissible patterns $A,B$ in the same coordinate system. Add the **same** set $X$ of distinct positions strictly to the right of both. Let $d(A,B)$ be the smallest $|X|$ making $A\cup X$ inadmissible while $B\cup X$ remains admissible. There is no upper bound on the positions. The count can depend on which pattern must fail.

| $A$ | $B$ | $d(A,B)$ | One shortest $X$ |
|---|---|---|---|
| 0, 2, 12 | 0, 6, 12 | 1 | 16 |
| 0, 6, 12 | 0, 2, 12 | 2 | 18, 24 |
| 0, 6, 24 | 0, 12, 24 | 2 | 42, 48 |
| 0, 30, 120 | 0, 60, 120 | 4 | 150, 180, 270, 300 |

## An exact directed minimum

$$
\boxed{d(A,B)=\min_{p:\ A_p\setminus B_p\ne\varnothing}(p-|A_p|)}
$$

The minimum of an empty set is infinity.

**Lower bound.** At some prime $p$, all missing residues of $A_p$ must be filled. This costs at least $p-|A_p|$ positions. If $A_p\subseteq B_p$, the same additions would also fill $B_p$. Thus $A_p$ must have a residue of its own.

**Construction.** Choose a qualifying prime, put $c=p-|A_p|$ and pick $b\in B$. Form the product $Q$ of all primes up to $|B|+c$ except $p$, using 1 for an empty product. Start at any integer larger than both patterns and congruent to $b$ modulo $Q$. Take $p$ successive terms at spacing $Q$. They visit every residue modulo $p$ once because $p$ is coprime to $Q$. Keep exactly the $c$ terms filling holes of $A_p$.

The private residue of $A_p$ stays absent from $B_p$. At any other prime dividing $Q$, the additions duplicate a residue already occupied by $B$. Larger primes cannot be covered by $|B|+c$ positions. This proves the upper bound and permits arbitrarily distant witnesses. Any proper prefix of a shortest witness leaves both patterns admissible by minimality and inheritance under deletion.

**Finite search.** If $A\subseteq B$, no directed witness exists. Otherwise take $a\in A\setminus B$. Some prime $q$ does not divide $\prod_{b\in B}|a-b|$, so $a$ has a private residue modulo $q$. This gives an upper bound $q-1$. For $p>q+|A|-1$, the cost is at least $p-|A|>q-1$. Only the primes up to that finite limit need inspection. The first integer failing to divide a product can be composite, so the program checks primality too.

## What can be forgotten for the next r additions?

Fix the number $k$ of current marks. Define the signature at horizon $r$ by storing $A_p$ only if $p-|A_p|\le r$, replacing all other entries by a common blank. Only primes through $k+r$ matter. Two patterns agree on the admissibility of every common addition of at most $r$ fresh points **exactly when their signatures agree**.

A blank entry cannot be filled in time. Identical stored entries fail on exactly the same sets of new residues. Conversely, if two stored entries differ, at least one has a residue absent from the other. Against a blank, the stored entry has strictly more occupied residues. In either case the directed construction separates the two within the horizon.

Consequently the exact number of future behaviors of admissible $k$-point sets is

$$
N(k,r)=\prod_{p\le k+r,\ p\ \mathrm{prime}}
\left([p-r>1]+\sum_{i=\max(1,p-r)}^{\min(k,p-1)}\binom pi\right).
$$

An empty sum is zero. The bracket counts the blank choice, possible exactly when a singleton can stay hidden. To realize any collection of local choices, choose a singleton for each blank. At each prime list all chosen residues in $k$ slots, repeating entries to fill spare slots. Apply the Chinese remainder theorem independently to each slot. Adding appropriate multiples of the common modulus makes the positions distinct and increasing. No larger prime can obstruct the initial set. Positions are unrestricted and translation is **not** factored out, since the same absolute additions are applied to both patterns.

| Current points | No additions | At most 1 | At most 2 | At most 3 | At most 4 |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 6 | 6 | 30 |
| 2 | 1 | 8 | 12 | 132 | 180 |
| 3 | 1 | 8 | 132 | 252 | 10,800 |
| 4 | 1 | 48 | 192 | 11,232 | 25,560 |

For example, $N(3,2)=2\cdot6\cdot11$. Modulo 2 choose one parity. Modulo 3 keep any nonempty proper subset. Modulo 5 keep one of ten triples or leave a blank. A first enumeration forbidding repeated residues modulo 30 found only 126 classes. The six missing classes allow all three positions to be identical modulo 6 and at most two distinct residues modulo 5. Such positions can be distinct integers, for example 0, 30, 60. The corrected test uses multisets of residues lifted to different positions.

## Two extremes

**An arbitrarily long delay with only three points.** Choose any prime $p\ge5$ and put $D=\prod_{q<p,\ q\ \mathrm{prime}}q$. The two triples

$$
A=\{0,D,4D\},\qquad B=\{0,2D,4D\}
$$

have the same endpoints. At every smaller prime both occupy just zero. At $p$ each occupies three residues and has a private one. No larger prime can cost less. Thus both directed distances are $p-3$. Taking $p=11$ gives the span-840 example in the browser. Every test using at most seven new positions agrees, and eight can separate them. Distinct finite sets can agree to any prescribed finite depth, but agreement at every depth forces equality by the finite search argument.

**One addition suffices at minimum diameter.** Let $A,B$ be distinct normalized $k$-point sets attaining $H(k)$ from the previous experiment. Their union is inadmissible. Otherwise it would contain at least $k+1$ admissible points in that span, and deleting an extreme would give $k$ points of smaller span. For any $a\in A\setminus B$, adding $a$ to $B$ already makes an inadmissible set by the same argument. Replace $a$ by a distant copy congruent to it at every prime up to $k+1$. This preserves the obstruction for $B$ and repeats a residue for $A$. Interchanging the two proves $d(A,B)=d(B,A)=1$. The proof also works for distinct inclusion-maximal admissible subsets of the same fixed window, using primes through one more than the larger size.

Together these facts explain why merging all currently admissible sets is unsafe, and give an exact merging rule when the number of remaining additions is known.

## What the SK program does

Python supplies the finite prime list and, for each residue, its index and two occupancy flags. The closed `SEARCH` term folds these tables. In each row `SCAN` remembers whether a private residue has appeared, counts the first pattern's holes and collects their indices. A private residue makes the row eligible. The [comparison operator](number_choice.py) selects the smaller cost and keeps the earlier prime on ties. A sentinel above all candidate costs with prime tag zero represents no eligible row in the supplied table. The observer exposes the cost, prime and list. Exhaustion at three million reductions is unknown.

Python constructs actual positions from the returned list and checks both extended sets against the definition. The proof of the finite limit, the general results and the conversion from residues to integers are external. The browser repeats the SK calculation on the four displayed pairs in both directions.

Run `python3 -B research/tuple_extensions.py`. The direct period check compares all 1,110 admissible triples of residues with repetition modulo 30 against additions of one or two points. On the 22 minimum-diameter sets at size 50 the program tests all 462 ordered pairs. The proven one-step bound permits a cutoff of 51. Every result has cost one, and the SK searches together use 37,609,321 contractions including observation. The shortcut is valid for these maximal sets only. The general search uses the product bound above.
