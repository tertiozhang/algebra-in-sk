# Two disjoint sets of primes with logarithmically many cards

Select two disjoint sets of primes, A and B. Unused primes are allowed.
Each set independently represents **every integer from 37 onward** as
a sum of distinct members. Label the side containing 2 as A. We will
see that one side has to contain 2.

Write $C_D(x)$ for the number of cards in side $D$ at most $x$.
This counts the whole available deck up to a cutoff, regardless of
which cards a particular sum uses. The logarithms in the counts are
base 2. For integers $x\ge37$ every solution must satisfy

$$
C_D(x)\ge\lceil\log_2(x-35)\rceil.
$$

Indeed, cards larger than $x$ cannot help. Distinct targets from 37
through $x$ require $x-36$ distinct subsets, and the empty subset is
still available. This construction achieves, simultaneously,

$$
C_A(x)\le\lfloor\log_2(1024x/67)\rfloor,\qquad
C_B(x)\le\lfloor\log_2(128x/29)\rfloor.
$$

For $x\ge782$ the two upper bounds exceed the counting lower bound
by at most **three and two cards** respectively. Divide the quantities
inside the logarithms by $x-35$. The ratios are strictly below 16
and 8, so the integer differences are below 4 and 3. At 1000 the
counting bound is 10 and the construction uses 12 and 11.

**What is sharp?** In the family of bounds
$C_D(x)\le\lfloor\log_2(K_D x)\rfloor$ valid at every integer $x\ge2$,
the constants $K_A=1024/67$ and $K_B=128/29$ are individually best
possible and attained together. If the bound is requested only for
$x\ge37$, the argument forcing the B constant at 29 no longer applies.
We do not claim pointwise minimal counts at each cutoff, optimal
asymptotic additive constants, or a minimum number of summands.

## A finite obstruction that applies to sparse sets

Assign all omitted primes arbitrarily to turn any disjoint solution
into a full partition. These extra cards cannot destroy a representation.
The [finite classification for 37 through 70](two_palettes.md#why-starting-at-36-fails)
holds for every such completion. In all of them 2 and 7 are on the
same side. If 2 were omitted we could assign it opposite 7, so it is
present. With 2 on A, any other forced card must also be present on
its forced side, or we could assign it to the other side. Hence

- A must have at least ten cards through 67.
- B must have at least seven cards through 29.

These facts force $K_A\ge 2^{10}/67$ and $K_B\ge 2^7/29$.
The program regenerates the four surviving prefixes to check the
forced sets. The remaining work is to meet these two bounds forever.

## The rule for adding a card

Use these starters. Both 59 and 61 can be left out.

| Side | Starter cards | Consecutive targets | Width |
|---|---|---|---:|
| A | 2, 7, 11, 31, 37, 41, 43, 47, 53, 67 | 37 through 302 | 266 |
| B | 3, 5, 13, 17, 19, 23, 29, 71 | 37 through 164 | 128 |

The host builds the starter table from the empty subset. For each
card $p$ it takes a snapshot of the current table and adds a row for
each missing sum $n+p$ obtainable from an old sum $n$. This prevents
the same card from entering a row twice.

On each side start with its own width $w_0$. For $j=0,1,\ldots$ set

$$
p_j=\text{largest prime at most }w_j,\qquad w_{j+1}=w_j+p_j.
$$

The first four extensions are 263, 523, 1051, 2099 on A and
127, 251, 503, 1009 on B. If the new card is fresh, the old interval
and its translate by $p_j$ cover every offset from 0 to $w_{j+1}-1$,
since $p_j\le w_j$. Here width means a guaranteed width. We never
need to search for a larger true width after the starter table.

The risk is that the two independent choices may pick the same prime,
or that growth may fall too far short of doubling. A fixed relative
loss in each round would accumulate exponentially.

## Permanent separation

For all $j\ge0$ we prove the following bounds on the two primes.

$$
257\cdot2^j\le p_j^A\le266\cdot2^j,\qquad
118\cdot2^j\le p_j^B\le128\cdot2^j.
$$

The upper bounds follow from $w_{j+1}\le2w_j$. Trial division verifies
the first 13 rounds, $0\le j<13$. At the end the widths are 2,148,687
and 1,030,971 respectively, so $w_{13}/2^{13}$ is at least 262 and
125. For the infinite part use
[Dusart, Proposition 6.8, page 8](https://arxiv.org/pdf/1002.0442#page=8).
For $y>396738$ there is a prime between $y$ and
$y(1+1/(25\ln^2 y))$.

Let $j\ge13$ and suppose $w_j/2^j\ge120$. Set
$y=(1-1/(8j^2))w_j$. Then $y>396738$ and $\ln y>2j/3$.
Consequently $1/(25\ln^2 y)<1/(8j^2)$, so the prime guaranteed by
Dusart is at most $w_j$. Thus

$$
p_j\ge (1-1/(8j^2))w_j,\qquad
\frac{w_{j+1}}{2^{j+1}}\ge
\left(1-\frac1{16j^2}\right)\frac{w_j}{2^j}.
$$

For any finite number of steps, the product of the factors on the
right is at least one minus the sum of their losses. That sum is at
most $\frac1{16}\int_{12}^{\infty}t^{-2}dt=1/192$.
In particular $125(191/192)>120$, closing the induction. Multiplying
the two starting bounds by $191/192$ and then by $1-1/(8\cdot13^2)$
gives more than 257 and 118 respectively, as required.

Each side increases strictly, and the first extensions exceed all
starter cards. Across sides the only close comparison is B one
round later. Its upper coefficient is $2\cdot128=256<257$.
Two rounds later B has coefficient at least $4\cdot118>266$.
This proves disjointness for all time.

For the $i$-th card $q_i$ in increasing order, indexed from 1, the
count bound is equivalent to $2^i\le K_D q_i$. Check the starter
cards directly. For extensions the indices are $11+j$ and $9+j$,
so it suffices that $257\ge134$ and $118\ge116$. This proves the
claimed sharp bounds.

## Decoding by SK reductions

Given target $n$, hold back 37 and use $d=n-37$ as the offset.
At a new layer with prime $p$ and old width $w$, do the following.

- If $d<p$, take the old row $d$. It exists since $p\le w$.
- If $d\ge p$, prepend $p$ to the old row $d-p$. It exists since
  $d<w+p$ and the old rows cannot contain $p$.

The chosen card itself acts as an iterator. In the notation of
[Lesson 64](../book/en/primes.md#thin-palettes),

```text
TickCard g n z = n z ([m] g m z)
TakeCard p r n z = Cons p (r n)
Extend p r n = p TickCard (TakeCard p r) n (r n)
```

Here $p$ is a Church numeral and $n$ in the three lines is a Scott
offset. Zero selects the fallback $z$. A successor passes its
predecessor to the continuation. Induction on the number of ticks
gives exactly the two cases above, including equality at $d=p$.
The fallback still holds the original offset. A failed subtraction
never consumes part of the input. In the overlap either row works,
and this program consistently takes the new card.

At 1000 the same term with two different tables returns

```text
A   523 + 263 + 2 + 7 + 31 + 37 + 41 + 43 + 53
B   503 + 251 + 127 + 3 + 5 + 17 + 23 + 71
```

The 2099 card in the four-layer demonstration sits above this cutoff
and is skipped. [Choose another target](https://tertiozhang.github.io/algebra-in-sk/#numbers/thin-palettes).

## Scope and checks

Run `python3 -B research/thin_palettes.py`. The host determines the
forced prefix, checks finite prime bounds, prepares the starter tables
and folds fresh cards into a closed SK program. Two reducers read
all 394 starter rows and check both sides of each decision boundary
for the first four extensions, plus sample targets through 2000.
Inputs are restricted to the guaranteed interval of the supplied
program. The unrestricted mathematical construction uses successively
larger finite programs, with no infinite table supplied to SK.
The count refers to prime cards, excluding the table storage and
reduction cost. The estimates and induction are external proofs.
No priority claim is made.
