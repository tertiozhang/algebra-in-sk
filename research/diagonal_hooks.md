# Transposition by reversing a diagram number

[Move the diagram](https://tertiozhang.github.io/algebra-in-sk/#numbers/diagonal-hooks) · [Beginner lesson with SK definitions](../book/en/natural-numbers.md#how-many-steps-does-it-take-to-transpose-a-diagram) · [Programs and checks](diagonal_hooks.py)

Represent a partition by a list of positive row lengths in nonincreasing order. Left-align the rows. The empty list is allowed. Equality means equality of these ordered lists. Transposition interchanges rows and columns.

For each cell on the main diagonal, collect that cell, the cells to its right in its row and the cells below it in its column. These **diagonal hooks** partition the diagram. Write `h=(h₁,…,h_d)` for their sizes from outside in. We keep the order. For each fixed `h` we construct an invertible numbering of all diagrams of this type. Transposition sends number `n` to `W−1−n`, where `W` is the number of diagrams of that type.

The product for `W` is [Alain Goupil, *A product of integer partitions*, Corollary 1](https://arxiv.org/pdf/0906.3004#page=2). The correspondence between self-conjugate partitions and distinct odd parts is classical. See [DeSalvo and Pak, *Limit shapes via bijections*, Theorem 2.5](https://www.math.ucla.edu/`pak/papers/GeometricLimitShapes.pdf#page=7). Our experiment makes the choices explicit as a mixed-radix number and implements the two directions in SK. We make no claim of priority.

## One layer gives one digit

Peel off the top row and the first column. Their union has length `x`. Let the remaining diagram have width `p` and height `q`, both zero when empty. To put the hook back we must cover the entire width and height and add one corner. This leaves `x−p−q−1` extra cells. Give `r` to the right and `v` to the bottom. Then

```text
r + v = x − p − q − 1
new width  = p + 1 + r
new height = q + 1 + v.
```

Every nonnegative split gives exactly one legal diagram. Its top row has the new width. Increase each existing row by one and append `v` rows of length 1. Conversely removing the outer hook determines the inner diagram and recovers both extras by the same formulas.

When the next hook has length `y`, we have `p+q=y+1`. Thus the number of choices, independent of the inner shape, is

```text
bᵢ = hᵢ − h(i+1) − 1    for i < d
b_d = h_d.
```

Consequently a nonempty list is realizable precisely when the last entry is positive and successive entries drop by at least two. For valid input, each digit `rᵢ` ranges independently from 0 through `bᵢ−1`. A base of 1 forces digit zero and causes no ambiguity. The count is `W=∏bᵢ`. The empty diagram has count 1 and number 0.

## The inverse and the mirror

Give the outer digit the smallest place value. With the empty product equal to 1, set

```text
pᵢ = b₁ ⋯ b(i−1),    n = Σ rᵢ pᵢ.
```

Repeated division by the bases recovers the digits uniquely. At a layer with base `b`, the remainder chooses its rightward extra cells and the quotient selects the inner diagram. This proves that every integer from 0 through `W−1` occurs exactly once. In the other direction, reading the shape gives `n = r + (1+r+v) n_inner`. This is the rule used by `Index`. No catalog of previous diagrams is required.

Transposition swaps the two extras at every layer. It keeps the hook lengths and sends digit `rᵢ` to `bᵢ−1−rᵢ`. Since `(bᵢ−1)pᵢ=p(i+1)−pᵢ`, summation gives

```text
nᵀ = Σ (bᵢ−1−rᵢ) pᵢ = W−1−n.
```

In particular the map is an involution. There is one fixed diagram if `W` is odd and none otherwise. Each factor is odd precisely when all the hook lengths are odd, working from inside out. Thus any decreasing list of distinct odd parts gives a unique self-conjugate partition of the same sum, obtained at number `(W−1)/2`. Taking diagonal hook lengths gives the inverse. A diagram with all hook lengths odd need not itself be symmetric. For example, among the nine diagrams of type `(7,3)`, numbers 2 and 6 are exchanged and only number 4 is fixed.

## How large can one family be?

Take `d` hooks `4d−1,4d−5,…,3`. Their sum is `d(2d+1)` and every base is 3. For `d=20` there are 3,486,784,401 diagrams of area 820. Number 1,234,567,890 transposes to 2,252,216,510. We checked this pair by constructing the cells on both sides in Python. This is a direct access example. We did not reduce a Church numeral of that size in SK.

One subtraction suffices **given the count and the number**. This statement does not bound the cost of encoding or drawing the diagram. In the unary SK implementation `Flip w n = n P (P w)`, the number itself controls repeated predecessor applications. A shorter mathematical calculation need not use fewer SK contractions.

## Verification and limits

Run `python3 -B research/diagonal_hooks.py` and `node research/check_symbols.js`. The independent host check enumerates the 7,338 partitions of sizes 0 through 24 and groups them by directly counting rows and columns. It checks every decoded cell set, every transpose and all 92 fixed points across 373 hook types.

The SK terms were constructed by hand. `Hooks` and `Index` accept valid diagrams. `Ways` returns zero for impossible lists of positive hook lengths. `Draw` tests its index against the count before division and returns the supplied fallback for invalid requests. `Middle` does the same for an absent fixed point. `Flip` has the precondition `0 ≤ n < W`. The two SK reducers observe ordered lists without sorting. They check all types through area 9 and six displayed families, 127 diagrams in total, plus invalid inputs and four direct compositions without intermediate decoding. The limit is 500,000 contractions per observation. A timeout is unknown. Browser tests check all 38 diagrams in the six displayed families. The general statements above follow from the layer construction and the positional identity.
