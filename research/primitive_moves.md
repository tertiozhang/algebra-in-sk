# Maximum primitive sets from guarded halvings

[Try the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-moves) · [First lesson](../book/en/natural-numbers.md#how-many-cards-can-we-keep-without-one-dividing-another) · [Executable checks](primitive_moves.py)

A *primitive set* of positive integers has no two distinct members with one dividing the other. Fix $n\ge1$ and the interval $[1,2n]$. Start with the upper half $\{n+1,\ldots,2n\}$. How can we reach every maximum-size primitive set, and how many rounds do we need?

A move normally replaces a card $2x$ by $x$. In a parallel round each card can be replaced at most once. **Every subset of the chosen moves must be legal from the old selection**, including each move alone. A legal selection has $n$ distinct cards and is primitive. This specifies what independence means. If only the final selection of a simultaneous rewrite had to be legal, one could change every coordinate to its final value at once when arbitrary replacements are allowed.

For a quick example, $n=13$ takes three rounds. Increasing $n$ to 14 reduces the count to two. We give the full formula and show that even arbitrary one-card replacements cannot improve this worst case under the same independence requirement.

## One card per odd number

The standard starting point is the doubling-chain argument in [Liu, Pach and Palincza, *The number of maximum primitive sets of integers*, pp. 1–3](https://arxiv.org/pdf/1805.06341#page=1). Their question concerns counting maximum sets. We study transitions between them. We make no claim of priority for the results below.

Each odd $m\le2n$ heads a chain $m,2m,4m,\ldots$ ending at or below $2n$. Every positive integer has exactly one odd part. Along one chain the smaller member divides the larger. At most one card can be chosen from each of the $n$ chains. The upper half attains this bound since even twice its smallest member exceeds $2n$.

A maximum selection has exactly one representative $m2^{h_m}$ per chain. Put

$$
L_m=\lfloor\log_3(2n/m)\rfloor,\qquad H_m=\lfloor\log_2(2n/m)\rfloor.
$$

The exact conditions are

$$
L_m\le h_m\le H_m,\qquad h_m>h_{mp}
\quad\text{for each odd prime }p\text{ with }mp\le2n.
$$

Indeed, a proper odd multiple must have strictly smaller exponent to avoid divisibility. Testing prime steps suffices by factoring the odd quotient. Following $m,3m,9m,\ldots$ forces the lower bound $L_m$. Both extreme vectors $H$ and $L$ satisfy all strict inequalities because multiplying the odd part by at least three decreases either floor by at least one. Thus every coordinate bound is attained simultaneously. Minimizing each coordinate here refers to its exponent on a specified chain.

## Which moves have to wait?

Name a move by the **new** card $x=m2^a$, with $L_m\le a<H_m$. Its flag means $h_m\le a$. The moves required before $x$ are

* $2x$ if $2x\le n$,
* $px/2$ for each odd prime $p$ if $x$ is even and $px/2\le n$.

The first requirement puts the old card $2x$ in reach. For the second, lowering to $a$ requires $h_{mp}\le a-1$. If $mp2^{a-1}>n$ the upper bound on that chain already implies it. Otherwise $mp2^{a-1}$ is an actual move, since $L_{mp}\le L_m-1\le a-1$. If $a=0$, then $L_m=0$ and there are no odd multiples to check. Lowering this coordinate can only help the inequalities with its proper odd divisors.

All prerequisites have larger names. A legal selection gives a set of moves containing every prerequisite of every member. Conversely take any such set. Process its moves in decreasing order. Each chain performs an initial segment of its halvings, and the prime checks above guarantee legality at every step. The resulting exponents recover the chosen moves, giving a bijection. In particular the family is closed under union and intersection of completed moves. This statement concerns the move records, since unions of actual card sets can contain comparable cards.

The listed dependencies have no redundant edges. Following one dependency multiplies the name by 2 or by an odd prime divided by 2. A product equal to 2 can use no odd prime, and a product equal to $p/2$ must use exactly that one odd prime and no factors of 2 beyond its denominator. Neither can be an indirect path of length at least two.

The generator `solutions` processes each move only after its prerequisites. It branches on skipping or taking an enabled move and skips a blocked move without branching. It produces each maximum set once. At $n=20$ this gives 264 answers. Directly choosing 20 out of 40 would start with 137,846,528,820 candidates. Listing answers can still be expensive. Already at $n=40$ there are 112,320 answers.

## From a request to a selection

Let $Q$ be the requested moves. Starting with no moves done, take every unfinished requested move whose prerequisites were done at the beginning of the round. Any subcollection of these moves preserves prerequisite closure. Two ready moves cannot target the same chain.

For a request closed under prerequisites, a move with none is first possible in round 1. Every other move is first possible one round after its latest prerequisite. Induction proves the greedy schedule attains all these earliest times simultaneously. For any other request, the same procedure completes exactly the largest prerequisite-closed subset contained in it. It can never leave that subset, and it eventually performs every move in every closed subset of $Q$.

For example, on cards 1 through 8, let the slots request $8\to4$, $6\to3$, $4\to2$ in that order. The last depends on the other two. The five closed records correspond to doing nothing, either of the first two, both of them, or all three. The eight arbitrary requests may have repeated outputs.

## The exact round count

Let $R(n)$ be the greatest over all targets of the fewest independent rounds from the upper half. Set $s=\lfloor\log_3 n\rfloor$. Then

$$
R(n)=
\begin{cases}
s & 3^{s+1}\le2n<4\cdot3^s,\\
s+1 & \text{otherwise}.
\end{cases}
$$

The hardest target can be taken to be $L$, the selection that completes every move.

### Upper bound by following prerequisites

For a path starting at $x=m2^a$, write $z=n/m$, $j=\lfloor\log_3 z\rfloor$ and $r=z/3^j$, so $1\le r<3$. A move exists only for $m\le n$. Put $\delta=L_m-j$, which is 0 for $r<3/2$ and 1 otherwise. Then $a\ge j+\delta$.

Follow a path through $k$ dependency edges toward larger names, $b$ of them odd prime steps. The last card is at most $n$ and its odd part is at least $m3^b$, so $b\le j$. The factors of two and the fact that all odd primes are at least three give

$$
n\ge m\,2^{a+k-2b}3^b,
\qquad
r\ge 2^{\delta+k-j}(4/3)^{j-b}.
$$

If $k\ge j+1$ this requires $r\ge2$ when $\delta=0$ or $r\ge4$ when $\delta=1$. Both are impossible. With $k=j$ it requires $r\ge 2^\delta$, excluding $3/2\le r<2$. Count vertices by adding one to the number of edges. For $m=1$ this is the claimed upper bound. Every other odd $m$ is at least 3 and has $j+1\le s$. The earliest-time recurrence therefore gives a schedule within the bound.

### Lower bound even for arbitrary replacements

Write $a=L_1$. Use the following consecutive move names, starting at $i=0$.

$$
x_i=3^i\,2^{a-i},\qquad 0\le i\le R(n)-1
$$

Here the right side uses the proposed formula for $R(n)$. Each next name is $3/2$ times the preceding one. Each exponent equals $L_{3^i}$. To check that these are genuine moves, it suffices to check that the last name is at most $n$.

| Range of $n/3^s$ | $a$ | Last name |
| --- | ---: | --- |
| $[1,3/2)$ | $s$ | $3^s$ |
| $[3/2,2)$ | $s+1$ | $4\cdot3^{s-1}$ |
| $[2,3)$ | $s+1$ | $2\cdot3^s$ |

The middle range contains no integer $n$ for $s=0$. In each row the last name fits. This gives a path of the required length in vertices.

Now allow a single move to replace one card by **any** other card as long as the resulting set is maximum and primitive. Such a move must stay on the same odd chain, since all other chains are occupied. For the target $L$, consider the first time each selected exponent on chain $3^i$ reaches its minimum $a-i$. All these chains start strictly above that value. The next chain must already have reached its own minimum $a-i-1$ before this change, by strict inequality and the rule that each move must work alone. Thus these first times must occupy distinct rounds in reverse order, even with jumps or temporary reversals. The halving schedule is optimal in this stronger model too.

## Counting the individual halvings

How many separate halvings are performed if we go all the way to $L$? Define $D(n)=\sum_m(H_m-L_m)$. Every even card accounts for one step above the odd head of its chain, so $\sum_m H_m=n$. The sum of the lower bounds counts, for each $i\ge1$, the odd $m$ with $3^i m\le2n$. Hence

$$
D(n)=n-\sum_{i\ge1}\left\lfloor\frac{n}{3^i}+\frac12\right\rfloor.
$$

There are no ties in this rounding. Write $n=3q+e$, $e\in\{-1,0,1\}$, and recursively do the same for $q$ until it vanishes. This is balanced ternary. After $i$ steps the removed digits have absolute value at most $(3^i-1)/2$ in total, with place values included. Thus the successive quotients are precisely the rounded values above. With $D(0)=0$ we get $D(n)=q+e+D(q)$. If $\sigma(n)$ is the sum of the signed digits, induction gives

$$
2D(n)=n+\sigma(n).
$$

The two measures can drop together. For $s\ge1$, take $n=(3^{s+1}-1)/2$. Its $s+1$ balanced digits are all ones. Adding one makes a leading one followed by $s+1$ negative ones. The halving count drops by $s$, and the round formula drops by one. In particular replacing 26 cards by 28 changes the individual count from 8 to 6 and the round count from 3 to 2. These are worst cases for their respective models. The individual count is for halvings only.

## Digits that act on a program

Use **ordinary** base three without leading zeros for the round count. Among words of length $s+1$, the short case starts halfway through the range with leading digit 1 and ends immediately before leading digit 2. In base three $3/2=1.111\ldots$. Thus the short case is exactly a nonempty run of leading ones followed by a two. An all-ones word stays below that infinite expansion.

A suffix stores a triple $(l,t,r)$ of length, a flag saying whether the first digit other than 1 is 2, and a round count. The last entry need only be correct for complete positive words with no leading zeros. Write K for true and $0=K\,(S\,K\,K)$ for false. `N` is the Church successor.

```text
N    := S (S (K S) K)
End  := [h] h 0 0 0
D₀   := [p h] p ([l t r] h (N l) 0 (N l))
D₁   := [p h] p ([l t r] h (N l) t (t l (N l)))
D₂   := [p h] p ([l t r] h (N l) K (N l))
Span := [p] p ([l t r] r)
```

Prepending 0 or 2 resets the flag. Prepending 1 propagates it and uses the old length when the flag is true. Otherwise it uses the new length. This proves the digit calculation by induction. The word is supplied as a composition of closed digit terms. The output is a Church numeral that can immediately iterate a transition.

For eight cards, take `a,b,c` as the three completion flags and `x,y,z` as their requests. The third flag is allowed to change only when the first two were already set.

```text
Start := [h] h 0 0 0
All   := [h] h K K K
Step  := [q p h] p ([a b c] q ([x y z]
          h (a K x) (b K y) (c K (b (a z 0) 0))))
Run   := [r q] r (Step q) Start
Read  := [p h] p ([a b c] h (c 2 (a 4 8)) (b 3 6) 5 7)
```

For $n=4$, `Span (D₁ (D₁ End))` gives two iterations. Supply that term to `Run` together with `All` and use `Read` to get 2, 3, 5, 7 in odd-chain order. The compiler generalizes the third flag by nesting one guard per prerequisite. Equality of completed states means matching flag readings. The card tuple is compared by its numerical readings in odd-chain order, with a sorted copy for comparison as a set.

## Evidence and limits

The chain model, bounds, proof and compilation scheme were designed by hand. Python builds the dependency list for a fixed deck, enumerates closed requests and compiles operations using [bracket abstraction](clock_bit.py). It does not enumerate SK syntax. The SK terms update flags, iterate a request, read cards and compute the round bound. The latter uses the same digit operators at every size. Python and JavaScript supply the base-three representation. The page uses JavaScript for controls, displaying individual move counts and rendering the list of prerequisites. The full deck is only compiled for the small examples.

Run `python3 -B research/primitive_moves.py` and `node research/check_symbols.js` from the repository root.

* For $1\le n\le10$ test all 250,952 candidate subsets of size $n$ by direct divisibility. All 84 successful selections match the generator without duplicates. For each deck, breadth-first search on these literal selections checks every sub-batch of a proposed transition. It verifies every target distance for halvings and the worst distance with arbitrary replacements.
* For $1\le n\le1000$ compare the two formulas with the size and longest path of the dependency graph. For the six demonstration sizes, 20 and 40, check each generated selection by direct divisibility.
* Check 1,305 base-three words, including both sides of the transitions for powers up to $3^{39}$ and the examples $10^{12}$ and $10^{25}$. For $n=10^{12}$ the bound is 26 rounds and the individual count is 500,000,000,002. No deck of that size was generated.
* Test 165 requests using the actual iterated SK state and the `Span` result without re-encoding it. Across the digit, state and card tests the two reducers agree on 3,480 readings. The maximum is 7,938 contractions, within the 500,000 budget per reading. The counter alone costs at most 1,836 contractions **on the tested words**.
* The browser script compares all 876 requests on six decks, checking 307 distinct maximum selections across the decks. It verifies available moves against direct single replacements. It also checks the calculator against the arithmetic formulas for $n=1,\ldots,1000$ and $10^{12}$.

A round is one simultaneous layer of independent mathematical moves. A single SK evaluation may perform many contractions to compute a layer. The counts do not predict memory use or elapsed time.
