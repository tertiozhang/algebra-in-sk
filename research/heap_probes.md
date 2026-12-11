# Measuring a game with a heap or an opening choice

A position is a finite list of possible next positions. Assume alternating turns, the same moves for either player, perfect play, a finite acyclic game, and a loss for whoever has no move. Write G+H for play in exactly one component per turn. Two positions are equivalent when replacing one by the other in G+X preserves who can win for **every** finite impartial game X. Write *n for one heap of n counters. Every smaller heap is a legal option of *n.

## Deriving the missing number from a yes-or-no observation

Let L(G,n) mean that G+*n loses for the player to move. A position loses exactly when none of its options loses for the next player. Consequently L(G,n) holds precisely when both conditions hold:

1. L(U,n) is false for every option U of G.
2. L(G,k) is false for every k<n.

Induct on the height of G. Each child U has one matching size g(U), so the first condition rules out exactly the child labels. Let m be the least nonnegative integer outside that set (its mex). For n<m a child already matches n. At n=m both conditions hold. For n>m changing the heap to m violates the second condition. This proves a unique match g(G)=m, including g(empty)=0. The mex is bounded by the number of distinct child labels, so the executable scan stops on every promised input.

## Why matching one heap permits substitution beside any game

First g(*n)=n by induction. Write a=g(G), b=g(H). Induct on the sum of the two game heights to prove g(G+H)=a XOR b. Let c=a XOR b. Changing one component changes its label, so no option has label c. For each t<c, take the highest bit where c and t differ. At this bit c has 1, t has 0, and one of a,b has 1. If that component is a, the value a′=t XOR b has the same higher bits as a and has 0 at this bit. Hence a′<a. Some child of G has label a′ by the mex rule and yields total t. The other case is symmetric. All smaller labels occur, proving the induction step.

A position loses exactly at label zero, by taking n=0 in the probe result. Thus G and H with equal labels agree in every side game. If the labels differ, adding the heap *g(G) distinguishes them. In this quotient, heap combination is associative and commutative, with identity 0 and every element its own inverse. The game rules and the SK operators only use move lists and repeated actions. The binary calculation identifies the resulting operation in the proof. [Bouton on Nim](https://www.jstor.org/stable/1967631) · [Sprague on impartial games](https://www.jstage.jst.go.jp/article/tmj1911/41/0/41_0_438/_article) · [Modern statement and mex proof](https://sites.math.washington.edu/`riliu/480/notesse6.html)

For instance a forced two-move path has value 0, as does the empty position. A separate SK reader counting immediate moves returns 1 and 0. This gives an explicit boundary for the equality relation.

## What a choice of observers can measure

Consider a hidden position with one of N known distinct possible labels, N≥1. The only feedback per query is a single perfect-play outcome, and each query uses a fresh instance of the original position. Adding any fixed game X singles out at most one label on its losing branch. Along a path of misses each query removes at most one candidate, giving an exact worst-case cost of N−1. Test candidate heaps one at a time and infer the last.

Now construct a new root whose **only** moves are to G+*k for k in an offered finite set S. The first player can win this new game precisely if some option is losing, or equivalently g(G) belongs to S. With arbitrary finite menus, splitting the remaining labels in half identifies the answer in ⌈log₂ N⌉ observations. A binary decision tree needs at least that many. For N=4, the two fixed offers {2,3} and {1,3} identify the label by their pair of answers. An empty offer always loses.

**A cap on the number of opening choices.** Allow at most s≥1 labels per query. Let C(q) be the largest number of candidate labels distinguishable using at most q adaptive queries. C(0)=1. On a yes branch at most min(s,C(q−1)) labels fit. On a no branch at most C(q−1) fit. These bounds can be attained together by offering exactly the first group, then using an optimal tree on each branch. Therefore

```text
C(q) = C(q−1) + min(s, C(q−1)).
C(q) = 2^j + (q−j)s,   j = min(q, ⌈log₂ s⌉).
```

The second line follows by doubling as long as C(q−1)≤s, then adding s per round. With 16 candidates, singleton offers need 15 questions, offers of size at most two need 8, and unrestricted offers need 4. These are exact counts for an outcome oracle. Building a menu, reducing it, or inspecting an exposed SK move list has a different cost model. The menu bounds here follow from the stated query operations and elementary decision-tree counting.

## Executable evidence

The program builds heaps by iterating a move-list constructor with a Church numeral. Join builds the legal moves, Lose tests for a losing child, Rank searches for a matching heap, and Hit builds and plays the opening choice. Each operator expands to applications of S and K. The input moves, construction and general proof were specified by hand. The site reads the two questions using SK reductions. It displays the winning first choice using the independent Rank calculation.

Run `python3 -B research/heap_probes.py`. The host derives 1,024 entries by mex, checks 4,096 three-heap outcomes by direct play and examines all 32,768 possible edge sets on six topologically ordered vertices. Against heaps 0 through 5 it compares 1,179,648 outcomes to the recursively computed labels. An independent optimal decision-tree search tests all 64 combinations of 1–8 candidate labels and menu limits 1–8. Two SK reducers agree on 88 term observations within 500,000 steps per observation. The largest uses 65,544 steps. Such finite checks supplement the inductions above.

[Read the worked examples](../book/en/natural-numbers.md#which-heap-plays-like-this-game) · [Try the opening choices](https://tertiozhang.github.io/algebra-in-sk/#numbers/heap-probes) · [Source](heap_probes.py)
