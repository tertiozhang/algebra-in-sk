# How many programs must remember the first cards?

[Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/late-labels) · [First SK example](../book/en/natural-numbers.md#can-waiting-save-two-programs) · [Experiment](late_labels.py) · [Notebook](../研究日志.md#late-labels)

An optimal **value** can have many optimal **witnesses**. Choosing a preferred witness separately for each input can waste memory. For three cards in $1,\ldots,8$, the minimum number of states after two cards depends on the output contract.

| Required output after the third card | States |
|---|---:|
| Least multiplier alone | 14 |
| Least multiplier and any optimal labeling | **27** |
| Least multiplier and the lexicographically first optimal labeling | 29 |
| Entire set of optimal answers | 36 |

For example, on $(3,3,2)$ and $(1,3,2)$ the common optimum is 5. Both allow labels $(5,3,2)$. Only the former allows the earlier choice $(3,5,2)$. All eight endings admit common answers, so the flexible machine can actually leave behind the same SK term.

## What information survives?

Fix $k$ and $M$. Each card is in $1,\ldots,M$. The price $D$ is the least positive integer for which there are distinct primes $p_i$ with $p_i\mid D a_i$ for every card $a_i$. Output the price and an ordered vector of such primes at the end. After $L$ cards, $t=k-L\ge1$ cards are still hidden. Only a state may pass from the past to the future. The stage is known, with no rereading or early output. We count distinct states at each stage of a deterministic machine. This leaves open the cost of encoding its transitions.

Replace every card by its radical, the product of its distinct prime divisors. Only these divisors matter. Order prefixes by coordinatewise divisibility. For a prefix $u$ its **profile** is the list of prices $D(u,x)$ over all suffixes $x$ of length $t$. Prices can only decrease when a card acquires factors.

## Why the minimum is exact

**Common answer test.** Let $g$ be the coordinatewise gcd of any nonempty set of prefixes. They can share one continuation exactly when each has the same profile as $g$.

For necessity fix a suffix. A common answer has one price $d$. Its label at each past position divides every corresponding product, hence also $d g_i$. It works at the same price on $g$. By monotonicity $g$ cannot be cheaper. Conversely every optimal answer on $g$ transfers to every member at the same price. Apply this independently to every suffix.

**State count.** Within each profile keep all minimal radical prefixes under divisibility. Two different minimal prefixes cannot share a state. Different profiles already require different prices, and for equal profiles their gcd would contradict minimality. Conversely every prefix lies above some minimum of its profile. The minimum itself is an allowed input. Thus counting all minimal prefixes gives the exact width. A chain of single prime deletions suffices to find one. If a strictly smaller prefix has the same profile, every intermediate deletion towards it also keeps that profile. Different orders can lead to different minima.

**All stages at once.** Start empty. Append the next radical to the stored minimum and trim again. The old profile agreement includes all futures starting with this card. Restricting to those futures preserves agreement, and the new minimum still divides the true history. At the last card, answer optimally on the stored prefix and that card. This one machine reaches every stage's lower bound. A minimal input cannot be sent to any strictly smaller prefix with its profile. Ordering the deletions just makes this construction deterministic.

Pairwise compatibility alone is unsafe. Take $(1,2,2),(2,1,2),(2,2,1)$. Any pair retains a common position with a 2. One such position gives the full price profile, because a label can use the original 2 at most once. But the triple gcd is all ones. With last card 1 the price rises from $105$ to $210$.

## Fewer probes than suffixes

Only probe unordered subsets of at most $t$ distinct primes up to $M$, padded with ones. Given a full suffix and one optimal labeling, replace each suffix card by its assigned prime if it already divides that card, otherwise by 1. The same labeling works, and deleting factors cannot make the problem cheaper. The price of the original suffix therefore equals the minimum price of any probe that can divide it after permutation. Permuting the suffix preserves the price. This recovers every price without assuming that ordered witnesses are symmetric. For $M=8$, one and two cards need only 5 and 11 probes instead of 8 and 64 ordered suffixes.

## One card left gives a forest

Take all primes up to $M$ as vertices. Allow an edge $\{p,q\}$ when $p\ne q$ and $pq\le M$. **With one card left, the minimal prefixes are exactly the following configurations.**

- Place the edges of any simple forest in distinct past positions, one product $pq$ per edge.
- Place distinct singleton primes in some other positions. No singleton may touch a chosen edge.
- Leave every other position blank, represented by 1.

### Pruning down to a forest

Use the [descending matching algorithm](prime_multiplier.md#one-scan-gives-a-lower-bound-at-every-threshold) on the prefix. Match each position to at most one of its original primes, using a prime at most once. For every threshold $h$, the retained matches of primes at least $h$ have maximum possible size. On the full deck, if this maximum is $R_h$ and $b_h$ primes are below $h$, the number of prime factors of the least multiplier at least $h$ equals

$$
\max(0,k-b_h-R_h).
$$

Thus preserving all these ranks after the last card preserves the price. At $h=2$ any rank loss changes the price, because the least multiplier is squarefree.

Blank every unmatched prefix position. From each matched prime $p$ draw arrows to the other primes available in its position. Call an unmatched prime a spare. For each matched prime that can reach a spare, retain only its first step on a shortest path to the **largest** spare it can reach. Preserve the matched prime itself in each position. The code floods the reversed arrows from spares in descending order, assigning each new vertex once.

On a retained arrow, the target has the same best reachable spare, one step closer. The outdegree is at most one and there is no directed cycle. An undirected cycle would require every vertex on it to spend its outgoing edge on that cycle, producing a directed cycle. Opposite parallel arrows would also be a directed cycle. A matched vertex with no route to a spare cannot be targeted by a retained arrow, so its singleton is isolated.

To see why this suffices, fix $h$ and add the final card. The rank can increase by at most one. If it does, the symmetric difference with a larger matching contains an augmenting path starting at the new card. Any other start would already improve the prefix matching. The path takes an eligible prime $q\ge h$ and either stops at a spare or follows arrows through matched primes to a spare $s\ge h$.

No simple path to a spare $s$ can pass through a matched prime below $s$. Otherwise start at the last such prime and move each match along the rest of the path. This gains a prime at threshold $s$ without losing one at that threshold. That contradicts prefix optimality. Hence the retained route from $q$ to its best spare, at least $s$, also works at threshold $h$. Every possible increase survives, and deleting choices cannot create an increase. This proves the pruning claim.

### Why nothing in a forest can be dropped

Root each tree anywhere and assign every edge to its child vertex. This labels every nonblank position for free and leaves the root available. Removing a singleton loses one free match against an all-ones suffix. Removing $p$ from a pair $\{p,q\}$ forces that position to use $q$ if it is to stay free. Take one suffix card $q$ and fill any other suffix positions with ones. Originally root that tree at $q$ and give the root to the suffix. After deletion the two positions compete for $q$, losing a match. These witnesses prove minimality for **any** positive number of remaining cards.

### Count

Put $m=\pi(M)$ and write $(L)_j$ for the number of ways to inject $j$ different items into $L$ ordered positions, zero when $j>L$. For a forest edge set $E$ let $V(E)$ be its incident vertices. The width for one card left is

$$
W_M(L)=\sum_{E\ \mathrm{forest}}\ \sum_{j=0}^{m-|V(E)|}
\binom{m-|V(E)|}{j}(L)_{|E|+j}.
$$

Choose the edges, then the $j$ isolated primes, then the occupied positions in order. This is a monic polynomial of degree $m$, since only taking all singletons reaches that degree. The enumeration depends on $M$ alone, although the edge search can still be expensive for large $M$.

For $M=8$ there is just one edge, $2\cdot3=6$. The coefficients of $\binom{L}{j}$ starting at $j=0$ are $1,5,16,30,24$. After two cards the possibilities are two blanks (1), one singleton (8), two different singletons (12), one 6 alone (2), or a 6 beside a 5 or 7 (4). This gives 27, then 94 after three and 261 after four. For $M=30$ the same count at $L=100$ gives $127574540483863296501$ without listing the histories.

## When more cards are hidden

For $M<30$ every radical has at most two factors. Here the forest count works for **every** $t\ge1$.

First take a maximum matching on the prefix. We can blank the positions it misses while preserving every set of primes matchable for free. To see this, take another matching realizing a desired set. If it uses a position missed by the fixed matching, follow its edge, then the fixed matching backwards, and alternate. No prime missed by the fixed matching can be reached, since that would augment it. The path ends at a fixed position unused by the other matching. Shift the desired labels along the path onto the fixed positions. Repeat until all desired labels use fixed positions. In a full answer we can rearrange the remaining paid prefix labels freely because each divides the multiplier. This proves preservation for every suffix.

A minimal prefix therefore matches all its nonblank positions. Draw its pair positions as edges, allowing repetitions, and singletons as loops. In any connected component with edges, the edge count is at most the vertex count. If they are equal, the matching uses every vertex. Keeping only the matched singleton in each position still realizes every subset, so minimality forces an isolated singleton. Otherwise connectedness forces a tree without loops or repetitions. The forest witnesses above give the converse.

The cutoff is sharp. With one card left, 30 can shrink to 15. A last card with any prime divisor leaves at least one of 3 and 5 available for the first card, and a last card of 1 costs 2 in either case. With two cards left, $(30,3,5)$ costs 1 and $(15,3,5)$ costs 2. Using the other complementary pairs likewise forces every factor of 30. At $M=30,L=1$ the width rises from 18 to 19. A triple of primes can now be indispensable.

## The extra cost of a preferred answer can grow

Even on cards $1,2,3$, the flexible width is $L^2+L+1$ and the lexicographic width is $L^2+2L$ for every $L,t\ge1$. The first formula counts a forest with no edges. For the second, present primes among 2 and 3 must be used on their own cards. The other labels are the cheapest missing primes, assigned in increasing order to the remaining positions. This follows from the threshold formula, or by sorting the needed purchases.

The all-ones suffix distinguishes the four subsets of present primes by price. A prefix with neither prime gives one state. Both give $L(L-1)$ states, one per ordered pair of first occurrences. Only 2 gives $L$ states, one per first occurrence. For only 3, a first occurrence after position one gives $L-1$ states. If instead the prefix starts with 3, remember the second 3 or its absence, giving $L$ more. Indeed, with no 2 in the deck, 2 is bought and goes first whenever a later 3 is available. The first later 3 then gets label 3. With a 2 in the suffix, the first 3 always gets 3. These two suffix tests distinguish all the listed cases. Summing gives the second formula. The difference $L-1$ is unbounded, even though both widths have the same leading term.

## Choosing a witness without listing them

Once the price is known, each position has a set of allowable labels, the prime factors of its product. Go left to right. Try the unused primes in increasing order. For each tentative choice remove all used primes from every remaining set. Keep the choice precisely when a matching still covers all remaining positions. The first choice that passes is the least extendible one, so induction gives the lexicographically first complete answer. The matching check reuses the allocator with the remaining sets as free offers. It must make zero additional purchases.

For example, take 3, then eight ones, then 3. The only original prime must appear, and nine more must be bought. The least multiplier buys the first ten primes except 3. The first card can take 2 because 3 can still go last. This gives $(2,5,7,11,13,17,19,23,29,3)$. A raw Cartesian product has $10^2\cdot9^8$ candidates before applying distinctness. The new check never needs to build a full tuple that repeats a label.

## What ran in SK

Python computes the profiles, trims histories, and compiles two finite selector libraries. One chooses the lexicographic answer on each input. The other chooses that answer on the **trimmed** prefix and the last card. For a list of branches, put a dummy I at index 0 followed by the branches in nested pairs. The selector is the closed term `At pairs` with `At = [t j] j Tail t K`. The first and second Church numerals select a continuation, the third selects the output list. The [textbook](../book/en/natural-numbers.md#can-waiting-save-two-programs) expands one shared continuation. The full selector includes both initial choices. No host lookup intervenes in the reduction. The browser displays the corresponding program number separately.

For each library the unshared input program has 105,791 S and K leaves. Hashing identical subtrees and counting each atom and application once gives 644 nodes for the fixed library and 623 for the flexible one. State savings need not shorten a tree or reduce execution time. These counts concern this compiler. No shortest SK expression was sought.

```sh
python3 -B research/late_labels.py
node research/check_symbols.js
```

The small oracle enumerates distinct ordered labels from the input primes and the first $k$ primes. A paid prime outside that pool could be replaced by an unused smaller one. Each tested labeling costs the product of labels missing from their own cards. All 351 pairs among the 27 minimal histories have a last card with disjoint optimal answer sets. Both complete SK machines pass all 512 inputs each, with at most 1,470 contractions per observation including the list reader under a 500,000-step budget. No unknowns occurred. JavaScript also checks all 1,024 observations against direct enumeration.

The remaining checks compare full radical suffixes with the probe test and all reachable trimmed states with the minimal histories. For example, at $M=8$ with two cards seen and two hidden the widths are 27 and 30. With three seen and one hidden they are 94 and 121. These finite checks support the constructions. The general arguments above are mathematical proofs outside SK.

For context, [Paull and Unger](https://doi.org/10.1109/TEC.1959.5222697) study state reduction for incompletely specified machines, and [Brualdi and Dinolt](https://www.sciencedirect.com/science/article/pii/009589567290041X) study presentations of transversal matroids. Here every input requires an answer, multiple outputs can be valid, and the position of every returned prime matters. The gcd test, counting argument and scope checks above are given directly for this problem. No claim of priority is made.
