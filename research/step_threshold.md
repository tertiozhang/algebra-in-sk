# The smallest decks that first disagree at order m

[Previous construction](step_relations.md) · [Independent checks](step_threshold.py) · [Try six cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-relations)

A deck is the undirected prime-step graph of a finite nonempty divisor-closed set of distinct positive integers. Each vertex has a fixed letter. All numberings satisfying these conditions are allowed. An order-k question compares two lists of k letters, repetitions allowed, and asks whether their products agree in **every** allowed numbering. The products themselves need not be cards.

Let N(m) be the fewest letters on which two decks can agree on every question of order below m and disagree at order m.

| First disagreement m | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|
| Minimum letters per deck | 6 | 768 | 3,584 | 16,384 | 73,728 |

**Theorem.** N(3) = 6. For m ≥ 4,

```text
N(m) = 2^(2m) + 2m · 2^(2m−2).
```

For example, on at most **767** letters agreement on all triples implies agreement at every order. A shorter question can always be padded with identical letters on both sides. The minimum concerns two graphs on the same letters. It is also a lower bound when the second graph must arise by permuting the first one, but that extra restriction may cost more.

The upper bounds are the [six-card example and the two circular decks](step_relations.md). We prove the lower bounds by finding a basis of the guaranteed equations. No search over pairs of 767-card graphs is needed.

## 1. Which prime directions must change together?

Choose one valid numbering as a reference. Write a card as its vector x of exponents and write hᵢ for the greatest value of xᵢ. The reference unit is 0. By the [rooted decoder](step_origins.md), changing the unit r determines the new exponent vectors up to prime renaming. Only **valid** roots are used.

For each old axis i and level 1 ≤ s ≤ hᵢ, let H(i,s) contain the cards with xᵢ ≥ s. Graph distances are sums of absolute coordinate differences, so H(i,s) is the set of vertices closer to the higher endpoint of any edge crossing this level. Every cut occurs, since the pure powers on each axis are present. The unoriented cuts therefore survive any renumbering.

Orient each cut away from r, keeping the side that excludes r. In any valid numbering two such sides are nested exactly when they are levels of the same prime. Distinct primes have incomparable sides, witnessed by pure powers. The new value on an axis counts the sides of its chain containing the card.

Each old i contributes at most two chains, omitting empty ones.

* The lower chain consists of the complements of H(i,s) for s ≤ rᵢ.
* The upper chain consists of H(i,s) for s > rᵢ.

Two lower chains on different old axes are incomparable, and so are two upper chains. The lower and upper parts of the same old axis cannot join either. A new axis is thus a single chain or the union of one lower chain and one upper chain from different axes.

Draw an arrow i → j if i ≠ j and **no** card simultaneously has xᵢ > 0 and xⱼ = hⱼ. Write

```text
c(i,j) = max { xⱼ : xᵢ > 0 } < hⱼ.
```

If rᵢ > 0, then rⱼ ≤ c(i,j). The upper side H(j,hⱼ) lies in the complement of H(i,1), so the lower i and upper j chains must be on the same new axis. This has two consequences.

1. If i is positive at any valid root it has **at most one** outgoing arrow. Otherwise two different upper chains would have to be comparable.
2. Whenever rᵢ > 0 we have **rⱼ = c(i,j)**. Indeed H(j,rⱼ+1) must also lie inside the complement of H(i,1). The opposite inclusion is impossible because the complement contains the reference zero. Conversely, if lower i and upper j join, the same inclusion at level hⱼ proves i → j.

Thus a pairing is forced by the old deck. It cannot be chosen anew to suit a particular equation.

## 2. The obstruction is an alternating cycle

Write Δ for a sum over one list minus the sum over the other. The lists have equal length and we first require Δxᵢ = 0 for every i. For each possible split height t consider the excess

```text
Uᵢ(t) = Δ max(xᵢ−t, 0).
```

It vanishes at 0 and hᵢ. In the reading at r the upper chain contributes Uᵢ(rᵢ) to its axis difference. The lower one contributes **the very same value**, since

```text
Δ (rᵢ − min(xᵢ,rᵢ)) = −Δ min(xᵢ,rᵢ) = Uᵢ(rᵢ).
```

So a chain on its own forces zero. A joined pair requires Uᵢ(rᵢ) + Uⱼ(rⱼ) = 0.

If Uᵢ(rᵢ) is nonzero, both its lower and upper chains exist. Both must be paired with other nonzero chains. At this root the nonzero indices therefore have one successor and one predecessor each. They form directed cycles and signs alternate, so only **even cycles** can carry a nonzero value.

The same cycles work for all roots. Retain only arrows from indices positive at some valid root and with c(i,j) > 0. In this directed graph the outgoing arrow, if present, is unique. On a cycle, positivity at one index forces every successive height to be the label of its incoming arrow. Thus every root either activates the whole cycle at these fixed interior heights tᵢ or has zeros throughout it. Different cycles share no index. This also proves that an alternating assignment on one even cycle meets the constraints from every other root if the other tested excesses are zero.

## 3. What a cycle costs in cards

Let d be the number of indices in such a cycle. Use a root that activates it. In the reference coordinates the deck contains the box from 0 to t on those axes, with every other coordinate zero, by divisor closure.

For each cycle index j with predecessor i there is also a card with xⱼ = tⱼ+1, xᵢ = 0 and all the other cycle coordinates at their active heights. To see it, start in the **new** numbering. Follow the pure powers of the joined axis through all the lower i cuts and the first upper j cut. This order is forced by containment. The pure power exists because some card crosses that upper cut and all its divisors are present. No other cuts have been crossed, so the remaining coordinates still agree with r. Drop any off-cycle coordinates in the reference numbering.

All the downward choices for the remaining d−2 coordinates are available. These d families are disjoint from the box and from one another because exactly one coordinate exceeds its active height. The deck size is therefore at least

```text
∏ᵢ (tᵢ+1) + Σⱼ ∏_{v outside {j, predecessor(j)}} (tᵥ+1)
    ≥ 2^d + d · 2^(d−2).
```

## 4. Short equations generate everything else

Regard an equation as its vector of differences in letter counts. All guaranteed differences form an integer kernel, so we may add or subtract them. This is linear implication with cancellation, not a claim that local pair swaps alone connect two lists of a fixed length.

**One witness per even cycle.** Number its d = 2s axes cyclically. Use k = max(3,s) slots per side.

* For each even j put a high value tⱼ+1 on the left, one high per distinct slot. Put the odd highs on the right in the same way.
* On the opposite side from its high, put tⱼ and 1 in coordinate j in two distinct slots. Avoid the slot containing the high of j’s successor. At least two slots remain.
* Fill all unused entries with zero. Each card is in the box or a family guaranteed in Section 3.

The two totals coincide in each coordinate. The excess at its tested height is +1 on even indices and −1 on odd indices. Every reading accepts this equation by Section 2. Subtracting integer multiples of these witnesses cancels all tested excesses of an arbitrary guaranteed difference.

**The remainder is generated by pairs.** Each exponent in any reading is a sum of functions of individual old coordinates, by the cut description. If x has a nonzero coordinate j and others besides, separating it into the pure part p and the remaining part q gives a universal relation between the lists (x,0) and (p,q). Repeated use reduces the difference to pure powers and the reference unit.

For any interior t that is **never** the j-coordinate of a valid root, take the two pure powers at heights t−1 and t+1 against two copies at height t. This preserves total exponent and changes exactly Uⱼ(t), by one. Thus it is a guaranteed pair relation. Subtract its multiples to clear every untested excess too.

Once all excesses vanish the remaining pure-power coefficients are zero. At positive interior t their value is Uⱼ(t−1) − 2Uⱼ(t) + Uⱼ(t+1), and at the top it is Uⱼ(hⱼ−1). Equal lengths clear the unit coefficient. This proves generation over the integers. Taking just one splitting equation per mixed card in decreasing support order gives independent eliminations, and each subsequent generator controls a separate excess or cycle.

**Why pairs cannot already do this on an even cycle.** Suppose a pair law had positive excess at i and negative excess at its successor j. On the right one card must exceed tⱼ, so its i-coordinate is zero. All the right i-weight is concentrated on the other card. With the total fixed, concentration maximizes the excess above tᵢ. This contradicts positive left excess. Reversing sides handles the other sign. In particular the rational dimension missed by all pair laws is exactly the number of active even cycles.

## 5. The sharp threshold

If two decks first disagree at m, consider the deck accepting that equation. Its guaranteed differences cannot all be generated by equations of order below m, since those generators work in the other deck as well. For m = 3 an even cycle is necessary, hence at least six cards. For m ≥ 4 the witness bound in Section 4 requires a cycle of length d ≥ 2m. Section 3 gives the asserted minimum. The previous circular example uses precisely the box and single extensions counted there, all tᵢ = 1. Its restriction to at most one high per card is essential for attaining the long delay. A cycle in a larger deck need not postpone the first difference that far.

## Checks and scope

Run `python3 -B research/step_threshold.py`. The program compares the generated basis to the full matrix of rooted exponent readings on all 2,137 named-axis ideals through nine cards. It checks independence and compares the predicted number of missing dimensions to direct enumeration of all pair laws. Tests also include odd cycles, unequal heights, two independent cycles and the 768-card construction. The existing closed SK Merge and Same operators replay generated witnesses and perturbed controls at sizes 14, 61, 224 and 768. The proof is mathematical, the graph construction and selection of probes run on the host, and SK compares the encoded products.

For context, the comparison language is a specialization of [Freiman homomorphisms](https://people.maths.ox.ac.uk/greenbj/papers/additive-combinatorics.pdf#page=41) to the concatenation of all rooted exponent readings. [Taranenko’s daisy cube recognition problem](https://arxiv.org/abs/1905.07243) concerns downsets with binary coordinates. Here an old prime may have many levels. The argument above is self-contained and makes no priority claim.
