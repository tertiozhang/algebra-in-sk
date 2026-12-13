# The least multiplier for distinct prime labels

[Change the four cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-multiplier) · [SK program and checks](prime_multiplier.py) · [Chinese notebook](../研究日志.md#prime-multiplier)

Give each position in a list of positive integers $a_1,\ldots,a_k$ its own prime divisor. Equal numbers occupy separate positions. If this cannot be done, what is the least positive integer $D$ such that the numbers $Da_i$ admit distinct prime labels?

For 2, 4, 8, 15 the answer is 21. Three powers of two force two different odd primes into $D$. Across all four cards there are only three original primes, 2, 3 and 5. At least one prime in $D$ must therefore be at least 7. These requirements overlap. They force $D\ge3\cdot7$, attained by labels 2, 3, 7, 5. Insisting on entirely new primes would have cost $7\cdot11$.

## One scan gives a lower bound at every threshold

Make a row for each prime dividing any input, plus every prime among the first $k$, with duplicates removed. Its slots are the positions it divides. Call such a label *free* for that position. A prime dividing $D$ can be used at any position, still only once. Higher powers do not add labels.

1. Process the prime rows from largest to smallest. Try to assign the new prime while keeping all previously accepted primes assigned. Move them between eligible positions if needed, using the [augmenting search](distinct_representatives.md). Stack failed primes, including those with empty rows.
2. If $r$ primes were accepted, give the $d=k-r$ unfilled positions the $d$ smallest rejected primes. Their product is $D_*$. An empty product is 1. There are enough rejections among the first $k$ primes alone.

For an integer threshold $t\ge2$, let $b(t)$ count the primes strictly below $t$ and let $r(t)$ be the largest number of positions that can simultaneously receive distinct free primes at least $t$. For **every** successful multiplier $D$,

$$
\#\{p\text{ prime}: p\mid D,\ p\ge t\}\ \ge\ \max(0,k-b(t)-r(t)).
$$

There are at most $b(t)$ smaller labels. At most $r(t)$ of the larger labels can come from the original cards. All other large labels must divide $D$.

**The same $D_*$ attains every bound.** After each row the retained matching is maximum on the processed rows. Adding one row can increase the size by at most one. If a larger matching exists, superimpose it on the old one. Some alternating path has one extra edge of the larger matching. It must start at the new row, since an augmenting path in the old graph contradicts maximal size. The search finds a path whenever one exists. Future successful steps keep all the old prime labels. Consequently the final free assignment still contains exactly $r(t)$ primes at least $t$.

For $t$ no greater than the $k$-th prime, exactly $b(t)-(r-r(t))$ rejected primes lie below $t$. Taking the cheapest $d$ rejections therefore leaves exactly $\max(0,k-b(t)-r(t))$ purchased primes at least $t$. Above the $k$-th prime both sides vanish for $D_*$. This argument proves more than minimality. Sort the distinct factors of any successful multiplier in decreasing order. The list has at least $d$ entries and its first $d$ entries dominate those of $D_*$ term by term. Multiplying proves optimality.

## A certificate that does not repeat the search

For a purchased prime $q$, keep only free assignments with labels at least $q$. Start at all now-unassigned positions. From each reached position visit every original prime divisor at least $q$, and from each such prime visit its current position. An unassigned prime would give an augmenting path. Write $U_q$ for the positions reached and $H_q$ for the reached primes.

Every reached prime belongs to exactly one reached position outside the starting group, and every nonstarting position was reached that way. Thus

$$
|U_q|-|H_q|=k-r(q).
$$

As $q$ rises these position sets are nested. If a path uses an edge that disappears, the position just after the last such edge is a new starting position. The remaining suffix still works.

To verify a certificate, check the proposed labels directly. For each $q$ use just the supplied positions and an upper cover of their large primes. Form $W=\prod_{i\in U_q}a_i$ and multiply the primes smaller than $q$ together with those in $H_q$ to get $C$. Repeatedly divide $W$ by $\gcd(W,C)$ until it reaches 1 or stops decreasing. Reaching 1 proves coverage, including arbitrarily high powers. Check primality of the listed factors and verify that

$$
|U_q|-b(q)-|H_q|\ \ge\ \#\{p\mid D_*: p\text{ prime},\ p\ge q\}.
$$

One such inequality per distinct purchased prime suffices for the termwise bounds. The verifier in [`certify`](prime_multiplier.py) takes no matching history.

## When large factors can stay hidden

Strip the first $k$ primes from every card by the same gcd procedure. If the residuals are pairwise coprime, reserve each residual greater than 1 for its own card. Solve just the remaining cards. Restricting any full assignment to those cards gives a lower bound. Conversely their own primes and every prime in their optimal multiplier are among the first $k$. They cannot conflict with primes from the reserved residuals. Therefore the reduced problem gives the exact original minimum.

For distinct cards of span less than the $(k+1)$-st prime this coprimality is automatic. A shared residual prime would divide a smaller positive difference. This covers consecutive cards. No conclusion about all runs of consecutive composites having multiplier 1 is needed.

The optional `private` routine returns pairwise coprime divisors greater than 1. These witness existence since one may choose any prime from each, but naming a prime inside a large residual may still require factorization. Shared residuals invalidate this shortcut. The cards 11 and 121 still need multiplier 2.

## The SK operation

Use the [existing Seek term](distinct_representatives.md#the-closed-sk-term) with primes as the people and card positions as the slots. The host supplies slots $a$ and the descending list $r$ of pairs (prime, allowed slots). Start with an empty map and an empty stack. The list operations below use [Scott lists and FoldList](partitions.py).

```text
Offer  := [c t m w] Seek Seek m c Nil
            ([v] t v w)
            ([v] t m (Cons (c K) w))
Fill   := [z f m j g w] m j
            ([c] f (z (c K) I) (g w))
            (w ([p t] f p (g t)) Nil)
Finish := [z f e a m w] FoldList (Fill z f m) (K e) a w
Run    := [z f e a r] FoldList Offer (Finish z f e a) r (K 0) Nil
Assign := Run K Cons Nil
Price  := Run 0 B I
```

Offer takes a new row c, the remaining computation t, an owner map m and the stack w. Successful search supplies a new map. A failure keeps the old map and saves the prime. At the end, an occupied position passes its prime and 1 to z. A vacant position consumes the cheapest spare. This stack cannot run out on the specified inputs. The same fold can emit labels, emit costs or multiply the costs directly. The bracket abstraction in [the program](prime_multiplier.py) yields 2,638 S and K leaves for Run, excluding the readers and input lists. No shortest-term claim is intended.

For the [introductory example](../book/en/natural-numbers.md#how-small-can-the-shared-multiplier-be) the three readings are

```text
Assign Slots Rows    ⇓ [2,3,7,5]
Run 0 Cons Nil Slots Rows  ⇓ [1,3,7,1]
Price Slots Rows     ⇓ 21
```

Lists are observed in order and numerals by counting applications to fresh symbols. The SK search, reassignments and final product run without intermediate decoding. Factorization, construction of the incidence lists, the general proof and the lower-bound verifier are external. The idea of matching partial transversals is classical. See [Edmonds and Fulkerson, *Transversals and Matroid Partition*, §1](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf#page=1). This application and its certificates are derived here without a claim of priority.

## Reproduction

Run `python3 -B research/prime_multiplier.py`. Add `--full` for every four-by-four SK case. The checks use three independent comparisons.

- Try multipliers in numerical order on 4,844 nondecreasing lists of length 1 to 4 from 1 through 16, factoring the products. The private reduction applies to 4,484 of them.
- Test all 512, 32,768 and 65,536 incidence tables of sizes 3 by 3, 3 by 5 and 4 by 4. Compare the cost with every injection into the given prime pool, charging for the primes missing at their assigned positions. It suffices to enumerate this pool because it includes the first $k$ primes and all original factors. Check the certificates by arithmetic.
- With `--full`, two SK reducers compute both assignment and price on all 3 by 3 and 4 by 4 tables. The largest observed reduction used 58,073 steps, below the 500,000-step budget. No unknowns in this run. The 3 by 5 sweep is host-only. The [browser regression](check_symbols.js) checks 329 examples including the separate lower bounds.

The matching argument assumes finite complete rows. Trial division in the example code can be expensive, and the number of SK contractions need not track the usual cost of a mutable matching algorithm.
