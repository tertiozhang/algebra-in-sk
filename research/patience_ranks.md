# What the patience pile numbers remember

Deal a finite word of natural numbers from left to right. Put a card on the first pile whose top is greater than or equal to it, or start a new pile on the right. Let $r_i$ be the one-based pile number of card $i$, and let $k$ be the number of piles. We count strictly increasing subsequences by their **positions**. Equal cards may occupy different positions. For the empty word, $k=0$ and there is one longest selection, the empty one.

## A certificate in two parts

The pile tops are strictly increasing from left to right. Replacing the first top at least as large as the new card preserves this invariant. The cards dealt into any single pile are nonincreasing, so an increasing subsequence uses at most one card from each pile.

If a card lands in pile $r>1$, the previous top of pile $r-1$ is smaller and appeared earlier. Call that position its parent. Following parents from any card in pile $r$ gives a chain of $r$ strictly increasing cards in arrival order. In fact $r$ is the greatest length ending at that position: a card in a higher or equal pile that arrived earlier had value at least the top of pile $r$ just before insertion (if pile $r$ already existed), hence at least the new value. Thus positions with strictly increasing values have strictly increasing pile numbers. Together the pile partition and one parent chain prove optimality. The pointer argument is classical; equality goes on the same pile for our strict version. [Aldous and Diaconis, Lemma 1](https://www.stat.berkeley.edu/users/aldous/Papers/me86.pdf#page=3)

Keeping just the final tops loses the order of the certificate. For $[2,3,1]$ the final tops are $[1,3]$, in positions 3 and 2. Keeping the full **sequence of pile numbers** suffices. Working backwards from a last-pile position, the most recent occurrence of the preceding number is its parent. Repeating this rule reconstructs the chain without any stored card values. Each position of rank $k$ gives one such chain.

## All decks with the same sequence of pile numbers

A nonempty rank sequence starts at 1, and each new entry lies between 1 and one plus the preceding maximum. Conversely any word with this property is attainable. Use the pile numbers themselves as card values: after each prefix the tops are exactly $1,2,\ldots,m$ where $m$ is the current maximum. In SK notation this proves the observational identity `Trace (Trace w) = Trace w` on all finite input words.

Fix an attainable trace. Define $P$ as the set of the parent chains ending in pile $k$, and $U$ as all index selections that spell $1,2,\ldots,k$ in order in the trace. For the empty trace take both sets to consist of the empty selection. Write $L(w)$ for the set of all longest increasing index selections of a deck $w$. The certificate above proves

$$
P\subseteq L(w)\subseteq U.
$$

**One deck attains the whole upper set.** The trace itself, used as card values, admits every selection in $U$. If distinct values are required, sort the positions by pile number, breaking ties by *later positions first*. Give them values $1,2,\ldots,n$ in that order. Values decrease within each pile and increase between pile numbers. The resulting permutation has the same trace and realizes exactly $U$.

**One permutation attains the whole lower set.** Maintain the positions dealt so far in order of increasing assigned value. For a new rank 1, insert its position at the front. For a new rank $r>1$, find the most recent position of rank $r-1$ and insert the new position immediately after it in this value order. When all positions are inserted, assign the values $1,2,\ldots,n$ in that order.

To see that this works, regard earlier values at each insertion as being relabelled without changing their order. For $r=1$ the new value is the smallest. For $r>1$ the parent's value is the current top of pile $r-1$. If pile $r$ already exists, its top is larger than the parent. Inserting directly after the parent puts the new value below that top. If pile $r$ is new, its parent is on the rightmost pile. In both cases the new card lands on the requested pile. Every older card in pile $r-1$ is larger than its current top (all values are distinct). The insertion puts the new value below every one of those older cards, so **only the parent can immediately precede this card in a longest chain**. Later insertions preserve every previous comparison. This proves $L(w)=P$ for the constructed permutation.

Thus the intersection of the longest-selection sets over all decks with this trace is exactly $P$, and their union is exactly $U$. The minimum count is the number of entries equal to $k$ on a nonempty trace. The maximum is the number of index selections spelling $1,2,\ldots,k$. To count the latter, scan the word: skip any entry, or take it if it matches the next required number. Accept at the end exactly when all $k$ numbers were taken. Both extrema also hold over permutations of $1$ through $n$. Intermediate counts can be missing.

For $[1,1,2,2,3]$, the chains spelling 1, 2, 3 make two independent binary choices. The maximum is four. The only forced chain has positions $[2,4,5]$. The minimum construction orders positions by value as $[2,4,5,3,1]$, giving the deck $[5,1,4,2,3]$. The permutation $[2,1,4,3,5]$ attains four. Both have the given pile numbers.

## A single middle card forces gaps

Suppose the trace consists of $a$ ones, a single 2, and $b$ threes, with $a,b\ge1$. Every longest selection goes through the same middle card. Every one of the $b$ endpoints can follow it. Within the first pile, the eligible starts form a nonempty suffix of size $s$, so the total is $sb$. Every $s$ from 1 to $a$ occurs: start with $2a,2a-2,\ldots,2$, use middle value $2s+1$, then use $b$ distinct decreasing cards all larger than $2a+1$. Relabelling by relative size gives the same example as a permutation. The full set of counts is therefore $b,2b,\ldots,ab$. For trace $[1,1,2,3,3]$ exactly two or four selections can occur. Three cannot.

## SK implementation and evidence

`Place` accepts a card, the list of current tops and a continuation. It compares the card to the tops until it finds the first eligible pile. It gives the continuation a number and an updated list. `Trace` repeats this action. The project uses Scott lists and Church numerals. `Witness` consumes the trace backwards to select positions. `Order` implements insertion in value order and returns the positions from least to greatest card value. `Fewest` and `Most` read the two extreme counts. The atlas reads the trace once before applying the independent operators. The display inverts the position order into an ordinary deck and lists the actual winning selections on its examples of at most five cards directly from their positions. The list implementation of `Place` searches sequentially. The rules do not rely on a binary-search primitive or assume sharing during SK reduction.

The choice of piles, trace and encodings and the extremal arguments were supplied by hand. Bracket abstraction gives closed SK terms. Equality of numeric readings means the same number of iterations on two fresh symbols; positions and ranks must agree entry by entry. Independent enumeration of index selections tests *sets of solutions*, including both constructive equalities and the two inclusions above, for all 5,914 permutations through length seven, grouped into 1,156 length-specific traces. Another 3,280 words of those lengths over three values cover ties. The audit checks the exact five-card spectrum and constructs 126 bottleneck decks for $1\le a,b\le6$. Two reducers agree on 219 readings with a peak of 69,645 steps under a limit of 500,000 per reading. The finite checks support the implementations. The general extremal statements follow from the constructions. No literature priority is claimed.

Run `python3 -B research/patience_ranks.py`. [Executable SK definitions](patience_ranks.py) · [Beginner's lesson](../book/en/natural-numbers.md#which-cards-can-you-keep-in-increasing-order) · [Deal the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/patience-ranks)
