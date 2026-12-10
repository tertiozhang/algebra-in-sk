# Equal demands, opposite costs

[Switch between two ones](https://tertiozhang.github.io/algebra-in-sk/#numbers/ties) · [Lesson](../book/en/natural-numbers.md#can-two-ways-to-write-one-change-the-winner) · [Source](square_ties.py) · [中文推导](../研究日志.md#L4146)

Can a local measurement safely tell us which implementation to keep? We can minimize comparisons without changing which searches are asked. Even after doing that, the cheapest SK grouping can depend on **where** an expression does its work.

## When two trees ask for the same inputs

Use the [previous merge rule](square_brackets.md). Leaves have nondecreasing lower bounds. A hit is a key at least its bound. A miss has value infinity. Each internal node is labelled with the bound of its first right leaf. A hit on the left triggers one bound test. If the left key is at most the bound, the right side cannot improve it and is skipped. Whenever two hits meet, compare their keys and keep the leftmost minimum.

The previous pair criterion says that demand agrees on every legal assignment exactly when every pair of leaves sees the same label at its lowest common ancestor. Contract each edge between internal nodes carrying equal labels. The resulting ordered tree is a complete invariant.

To prove uniqueness, the root label is the value for the first and last leaves. Join two leaves when their value differs from that label. No such edge crosses root children. Within a nonsingleton child, any two leaves belonging to different grandchildren are joined, since the child label differs from the root label. This connects the whole child. The components therefore recover the children, ordered by their first leaf. Recurse. Conversely contraction preserves every pair value. This is the discriminating tree idea from [Böcker and Dress, 1998](https://doi.org/10.1006/aima.1998.1743), applied here to the demand criterion.

Every node with k children now admits every ordered binary refinement with that node's label. Indeed every split between consecutive children has that bound, as seen from the adjacent leaves. The choices are independent, so the class size is the product of Catalan numbers C_(k−1) over the contracted nodes. With 32 equal bounds a single class contains 14,544,636,039,226,909 trees.

## A comparison minimum without enumerating the class

Refine each contracted node to the right, a ⋄ (b ⋄ (c ⋄ …)). The algorithm labels splits in inorder, collects equal-labelled components and folds their children from the right. Each edge is processed a bounded number of times. This is linear tree work, ignoring the cost of arithmetic on potentially large class sizes.

At one contracted node, treat each of its children as a single search. A rotation at a common bound keeps the same prefix of children, ending at the first hit at or below that bound or after the last child. Every visited child that hits and is not the last child forces a distinct bound test. At the split immediately after that child, the left side has a hit and that split is visited. The right refinement meets this lower bound exactly. A visited last child need not pay a bound test of its own. In every refinement the number of comparisons of two hits is the number of visited hits minus one when positive, since each such comparison eliminates one hit. The argument applies recursively, so the right refinement minimizes both counts together on **every** assignment. It preserves the previous demand and hence the same termination domain for searches that diverge before answering.

With 32 zero bounds and a zero hit at the first leaf, both extreme trees ask only the first leaf. The left comb tests the bound 31 times. The right comb tests it once. No full comparison of two hits is needed.

## A tie that reverses the cheaper grouping

For the smallest x use the following variant of the previously defined Cut. C selects its less, equal or greater argument. Define one by applying an action f to a seed z exactly once. Here P and Q stand for closed SK identities.

```text
BestX := [xyuv] C x u (Hit x y) (Hit x y) (Hit u v)
KeepX := [bqxy] C x b (Hit x y) (Hit x y) (q (BestX x y) (Hit x y))
CutX  := [bpq] p (KeepX b q) q

One(P,Q) := [fz] P (f (Q z))
I := S K K
D := S I I
J := D (D (D (I I)))
E := One(J,I)
L := One(I,J)
```

The reference answers for x²+y²=325 with 0≤x≤y, in the chosen order, are (1,18), (6,17) and (10,15). The web example starts with these three Hit terms. Replace only the first x by E or L. All lower bounds are zero. In both trees all three hits are visited, with two bound tests and two comparisons of hits. Both return (1,18).

| One | SK leaves | Steps to f z | (a ⋄ b) ⋄ c | a ⋄ (b ⋄ c) |
|---|---:|---:|---:|---:|
| E | 40 | 79 | 1,094 | **1,062** |
| L | 40 | 79 | **964** | 997 |

A zero test needs to see the first action but can ignore its argument. Comparing 1 with 6 or 10 reads through the first action to the end, as does the final readout. In the left tree the first number is tested against zero twice, compared with other hits twice and read out once. The right tree needs each of those operations once. The first slot P of One is therefore entered five times versus three, the second slot Q three times versus two. There is no sharing of repeated reductions.

If P and Q return an arbitrary argument in p and q head steps without inspecting it, the costs are

```text
read One alone   = 10 + p + q
left grouping    = 769 + 5(p−2) + 3(q−2)
right grouping   = 867 + 3(p−2) + 2(q−2).
```

The constants come from replaying the fixed skeleton with P=Q=I. Each reached identity can then be replaced by any other in the following grammar, adding exactly its difference in head steps. The formulas use the repository's bracket abstraction, plain tree reduction and specified observer.

## Fixed terms can each win by arbitrarily many steps

In the merge table above L is cheaper than E in both columns, even though the preferred grouping changes. Does that justify deleting E? The following independent test holds **both representations fixed** and reverses their ranking by changing only the surrounding computation.

```text
F₀ := K I
Fₖ₊₁ := S I Fₖ
Aₖ(X) := Fₖ (X F₀ I) z
Bₖ(X) := X Fₖ I z
```

Both tests read out z. For any identity u, Fₖ₊₁ u takes three steps to reach u (Fₖ u). Thus Fₖ uses u exactly k times and ends at I. In A, each copy of X F₀ I discards its argument. In B, X produces one call whose argument is used k times.

Here is an exact SK cost proof. With the specified bracket abstraction,

```text
One(P,Q) = S (K (S (K P))) (S (S (K S) K) (K Q))
One(P,Q) f x →* f ((K Q f) x)        in 9+p contractions
```

Four contractions expose P, p remove it and five expose f. Each use of the suspended argument spends one more contraction to expose Q, then q to return x. Consequently A costs 3+k(15+p) and B costs 12+p+k(6+q). For A each round costs three to unfold F plus 12+p for the repeated call, ending with F₀ and readout in three steps. For B each round costs three to unfold F, one plus q to expose I and two for I. The constant includes the initial call and final readout.

| SK steps | E | L | E minus L |
|---|---:|---:|---:|
| Repeat the whole call A | 3+82k | 3+17k | 65k |
| Repeat the argument B | 79+8k | 14+73k | 65(1−k) |

At k=8, L wins the first test by 520 steps and E wins the second by 455. Neither term dominates in all contexts. Only the surrounding expression grows. This proof concerns normal-order tree contraction, without caching a reduced argument for its other copies.

Replay from `research/`. The page also evaluates the terms with a separate JavaScript reducer.

```python
from square_ties import I, S, LONG, one, app
from natural_numbers import K
from number_division import replay

f0 = K, I
f = f0
for k in range(9):
    row = []
    for x in (one(LONG, I), one(I, LONG)):
        a = app(f, app(x, f0, I), "z")
        b = app(x, f, I, "z")
        row.append((replay(a, "z"), replay(b, "z")))
    print(k, row)
    assert row[0][0]-row[1][0] == 65*k
    assert row[0][1]-row[1][1] == 65*(1-k)
    f = app(S, I, f)
```

## What was synthesized

We chose the equation, grouping, template and grammar. The program searched P and Q with combined size at most 30 leaves. Each production gives an exact cost to return an arbitrary untouched argument.

| Production | Head steps |
|---|---:|
| I | 2 |
| P Q | p+q |
| S P Q R | 1+p+q+2r |

For the last line, S P Q R x becomes P R (Q R) x, then R (Q R) x, then Q R x, then R x, then x. For each size and cost keep one representative. The operations preserve these two statistics, and One uses the terms only in the certified way. This pruning is sound for this test. The program replays both placements of 186 representative pairs, taking the smaller size first and allowing both orders at equal size. The first strict reversal occurs at combined size 30. At this size the program maximizes the smaller winning margin, obtaining 32 steps at costs 2 and 67. In particular D acting on an identity of cost r gives cost 5+2r. Starting at I I yields 4, 13, 31, 67. This is a minimum within the grammar and template only.

## Complete SK searches without supplying the solutions

Use all five possible remainders of the gap y−x modulo five. Grid r decodes (u,v) as (u,u+5v+r). Let a,b,c,d,e run the same complete Search on remainders 2,1,0,3,4 respectively. The last two miss. Their inclusion is required for full coverage. Set the third group to c ⋄ (d ⋄ e). Every grid has x lower bound zero. Compare the two groupings of the three groups after transforming only the output of a.

```text
Change(P,Q) := [xfz] P (x f (Q z))
Repack(P,Q) := [r] r ([xy] Hit (Change(P,Q) x) y) Miss
```

This preserves every Church number, including zero, since Q z reduces to z and P returns its input. No knowledge of the winning x is required. The two Repack terms have the same size and the entire first search has the same standalone cost.

| P,Q | Wrapper leaves | First search alone | Left, all five | Right, all five |
|---|---:|---:|---:|---:|
| J,I | 89 | 69,719 | 1,323,157 | **1,323,127** |
| I,J | 89 | 69,719 | **1,323,027** | 1,323,062 |

Both trees ask all five grids. The small absolute reversal concerns the cost of using the results. It gives no general speedup over the mod-four or mod-eight solver.

## No fixed additive bound

Keep the five searches and the equation. Define J₀=I and Jₖ₊₁=I Jₖ. Each extra layer costs exactly two steps when forced. First use Repack(Jᵣ,I), then swap its two identities. In **both** versions, also map the first field x of the second search to Jₛ x. This last adjustment is shared by the two versions and changes the relative cost of the two groupings.

The first field of a is still inspected 5 versus 3 times at its beginning and 3 versus 2 times at its end. The first field of b is inspected once on the left, when competing with 1. On the right it is tested against zero, compared with 10 and then compared with 1. Since the new layers erase themselves before inspecting the argument, replacing a demanded occurrence adds exactly two steps per layer and leaves every subsequent decision intact.

| Placement in a | Extra left steps | Extra right steps |
|---|---:|---:|
| Beginning | 10r+2s | 6r+6s |
| End | 6r+2s | 4r+6s |

At r=s=0 the full runs cost 1,322,864 and 1,322,970 steps, including the second wrapper. Set r=4t and s=3t. The left cost minus the right cost becomes **4t−106** versus **−4t−106**. For any t≥27 the winners are opposite. Within each pair of implementations, corresponding searches have equal term size and equal standalone readout cost. The two gaps in steps can exceed any fixed constant. The programs grow with t. This is a constructed additive separation under normal order, with no claim about unbounded ratios, shortest representations or elapsed time.

Run this supplementary replay from `research/` for t=0 and t=100.

```python
from square_ties import HIT, MISS, SEARCH, I, SOLUTIONS, abstract, app, both, decode, join, numeral, repack
def delay(n):
    t = I
    for _ in range(n):
        t = I, t
    return t

def slow(s):
    emit = abstract("xy", app(HIT, (delay(s), "x"), "y"))
    return abstract("r", app("r", emit, MISS))

def paired(r, s, rev, real):
    if real:
        a,b,c,d,e = [app(SEARCH,decode((1,0,5,i),False),numeral(325)) for i in (2,1,0,3,4)]
        c = join(c,join(d,e))
    else:
        a,b,c = [app(HIT, numeral(x), numeral(y)) for x,y in SOLUTIONS]
    p,q = (I,delay(r)) if rev else (delay(r),I)
    return both((repack(p,q),a), (slow(s),b), c)

for r, s, rev in [(0,0,False), (400,300,False), (400,300,True)]:
    print(r, s, rev, paired(r, s, rev, True))
```

It prints (1322864, 1322970), (1327464, 1327170) and (1325864, 1326370).

## Verification

Run `python3 -B research/square_ties.py` and `node research/check_symbols.js`. The tree audit checks 32,489 tree and bound-pattern combinations through eight leaves. A separate comparison audit covers 120,080 cases through five leaves. Two normal-order SK reducers check the searches including readout, with 2,000,000 contractions per call and exhaustion treated as unknown. The small identity and standalone checks use a 500-step budget. The browser replays the three supplied answers, including the two separate readings of one. It does not run the five large searches.
