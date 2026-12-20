# Let SK decide which selections survive

[Try all 90 rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/sk-choices) · [Source](sk_choices.py) · [First calculation](../book/en/natural-numbers.md#sk-choices) · [中文](../book/zh/natural-numbers.md#sk-choices)

Start with two different closed SK normal forms. Choose two one-hole expressions called Skip and Take. At each position insert each current term into the same chosen expression and normalize both results. Stop at the first identical pair. A finite selection survives if the two terms stay different. We compare normal forms as syntax, with no extensional quotient. Equal terms cannot be separated by subsequently applying the same context to each. Stopping at the merge avoids assuming anything about termination afterwards.

The observer, two actions, search limits and rule for assigning weights were human choices. The initial terms, action bodies, reachable pairs and permitted selections were searched. Neither a list of forbidden distances nor a target sequence entered the search. A 1 means Take, a 0 means Skip, earliest position first. These are instructions, not prescribed binary place values.

## A short example from the search

Rule B starts with `S K` and `K`. Put `D = K (S K)`. Its actions on a term `x` are

```text
Skip x = x K (S K)
Take x = x D
```

Skip fixes both starting terms, since `S K K (S K)` reduces to `S K` and `K K (S K)` to `K`. Two immediate takes give

```text
S K  →(Take)  S K D  →(Take)  S K D D  →  K D (D D)  →  D
K    →(Take)  K D    →(Take)  K D D    →  D
```

The arrows labeled Take insert the term into a context. Only plain arrows are individual SK contractions. If a skip intervenes, every continuation survives. The closed transition graph proves this last assertion. Put `I = S K K`. The closed operators used in the browser are `Skip = S (S I (K K)) (K (S K))` and `Take = S I (K D)`. Bracket abstraction compiles all the other one-hole expressions in the same way.

## Bounded search and checks

The initial candidates are the 15 unordered pairs of the six closed normal forms with one or two leaves. Enumerate irreducible contexts with exactly one inert `X` and one to three S/K leaves. They are built by attaching a closed normal form to either side of a smaller context and rejecting redexes. This gives 124 contexts and 228,780 specifications with ordered, different actions. The bound measures the body before abstraction.

We require that skipping always preserves a live pair and every singleton survives, no matter how many initial skips. These ensure that old sums remain available and that every new weight can be used alone. Explore reachable unordered pairs breadth first, caching each individual term/context normalization. An observed merge on a required path rejects immediately. Only 21,030 distinct edge evaluations were needed in a fresh run. We limit live terms to six leaves and the orbit to eight live pairs. The reduction budget checks through 32 contractions and up to 128 leaves per intermediate tree. The first stopping reasons were:

| Result | Specifications |
|---|---:|
| Closed and admissible | 1,605 |
| A skip merges | 24,799 |
| A singleton merges | 6,648 |
| Normal form exceeds size bound | 171,203 |
| Orbit exceeds pair bound | 23,668 |
| Reduction budget unresolved | 857 |

Limits leave cases unclassified. We do not infer that an unclosed orbit is infinite or that a timeout is a merge. For each closed graph, refine the partition of live states by their two successors until stable, with merge a separate terminal. Breadth-first order with Skip first canonically numbers the quotient. Two states separated by refinement have a distinguishing continuation. States in the same final class agree on all finite continuations by induction. This yields **90 different languages**. Keep a representative minimizing total leaf count of seeds and context bodies within the observed class, with ties by generation order. The two SK reducers replay all 2,304 individual applications on representatives, including merges, after compilation into closed terms. Maximum cost was 14 contractions (budget 128 per application).

Two narrower grammars illustrate the dependence on the search space. With `X t` for both actions and closed normal `t` of at most five leaves we found only one language. With `t X` we found six. These have different size limits from the main experiment.

## Which rules can be described by distances?

* **5 distance rules.** The possible sets of allowed positive distances are all, none, all except 1, the even distances, and just 1. For instance the even-distance rule starts from `S K` and `K` with `Skip x = x (S K) K` and `Take x = x (K K) K`. After the first pick, either instruction changes the parity of the next position, but a pick at the wrong parity merges.
* **19 more deletion-closed rules.** Deleting any picks preserves legality, yet no fixed allowed set of pair distances suffices. One rule allows up to two picks. Every pair is legal and every triple fails.
* **66 rules can lose legality on deletion.** In particular `1011` can survive when `0011` fails. Removing a third card can change whether two cards fit together.

These are tests on all finite words. For deletion, explore two copies together with instruction pairs `00`, `11` and `10`. Look for an edge where only the deleted version dies while the original survives. For a distance rule, the outcome of two picks starting at position one determines the only possible distance set, even if it is infinite. Track a set of states reached by a single pick followed by skips, one history for each earlier pick. The next pick is permitted precisely when all these histories allow it. Age all histories by one skip, insert a fresh single-pick history if needed, and check agreement with the actual machine on every reachable pair of states.

The distance-based special case uses the [S-LID convention of Dantas e Moura et al.](https://arxiv.org/pdf/2210.10577#page=4). We extend the least-missing construction to these selection languages. No literature priority claim is made.

## Five languages, exactly the same weights forever

Give each new position the least positive sum missing among legal selections of earlier positions. Start with zero from the empty word. Update attainable sums **per live state** by copying them to the skip successor and adding the new weight on a live take edge. The first twelve weights give 80 different lists among the 90 rules. This finite count need not persist at longer lengths.

Here are all five languages giving $1,2,3,5,8,13,\ldots$. Number live states from zero. Each two-character cell gives the destinations for Skip and Take respectively, with a dash for merge. The last column reports survival for `10111`, `101011` and `1011011` in that order.

| Rule | Seeds | Skip on X | Take on X | Rows in state order | Answers |
|---|---|---|---|---|---|
| A | `K K`, `S` | `X K (S K)` | `S (X K S)` | `01 0-` | 000 |
| B | `S K`, `K` | `X K (S K)` | `X (K (S K))` | `01 2- 22` | 111 |
| C | `K S`, `S K` | `K (X (K S))` | `X K K` | `01 2- 23 41 40` | 011 |
| D | `K K`, `S K` | `K (X (S K))` | `X (K K) K` | `01 2- 20` | 001 |
| E | `K K`, `S K` | `K (X (K S))` | `X (K K) K` | `01 2- 23 30` | 110 |

The tests were selected by grouping words of length at most seven by the five answers they give and retaining a shortest witness per answer vector. Three fixed yes/no tests suffice. Two can distinguish at most four outcomes.

**Why the weights agree.** Let $A$ allow all selections with no adjacent picks. Let $B$ prohibit adjacency only between the first two picks, if present. For **any** language $L$ with $A\subseteq L\subseteq B$ the least-missing weights are Fibonacci.

Write $f_1=1,f_2=2,f_{n+1}=f_n+f_{n-1}$. With these weights on the first $n$ positions, A covers exactly $[0,f_{n+1})$ once. Indeed omitting $n$ gives $[0,f_n)$ and taking it adds $f_n$ to $[0,f_{n-1})$, starting with the empty and one-position cases.

Even B cannot make $f_{n+1}$ on those positions. Prove this by induction. For $n=1$ there is no such sum. For $n\ge2$, omitting $n$ gives at most $\sum_{i<n} f_i=f_{n+1}-2$. Taking $n$ leaves $f_{n-1}$. Taking $n-1$ as well would end the sum with exactly the two adjacent picks. Omitting $n-1$ would require making $f_{n-1}$ on the first $n-2$ positions, impossible by induction (for $n=2$ the remaining set is empty). Hence each next weight is forced.

The five tables satisfy both inclusions. The program checks the first by a product with the previous-pick flag, and the second by testing two consecutive takes after every possible initial run of skips. All other discovered languages differ within twelve positions. This does not classify unexplored SK expressions.

**Two consequences.**

1. Among deletion-closed languages in our model, Fibonacci weights force A itself. Any adjacent pair occurring anywhere could be isolated by deletion, then truncated immediately after that pair by prefix closure. This contradicts the next missing weight. Thus only A-selections remain. Each is necessary by the unique coverage of the interval above.
2. A and B differ exponentially in how many selections they allow. A has $f_{n+1}$ legal words of length $n$. B has $2^{n-1}+1$ for $n\ge1$, since forbidden words start with some skips and two consecutive picks. The counts of the forbidden words sum to $2^{n-1}-1$. At five positions, both `10110` and `10001` give 9 under B, while only the second survives A.

The search and proof are separate. SK computes transformations, and the host compares the normal forms, minimizes the machines, computes least missing sums and verifies finite inclusions. The general claims above are mathematical deductions. Reproduce with `python3 -B research/sk_choices.py`. The browser test in `research/check_symbols.js` independently replays every nonempty selection ending in a pick through position 12 for every representative.
