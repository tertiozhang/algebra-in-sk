# How many primes fit in a moving interval?

[Lesson 52](../book/en/primes.md#prime-links) · [Try a threshold](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-links) · [Reproduce the search](prime_links.py)

For a real number $y$, count primes strictly between $7y/8$ and $y$. Let $R_k$ be the last $y$ for which the count is below $k$. Here are the first sixteen thresholds.

| $k$ | $R_k$ | $k$ | $R_k$ | $k$ | $R_k$ | $k$ | $R_k$ |
|---|---|---|---|---|---|---|---|
| 1 | 37 | 5 | 233 | 9 | 563 | 13 | 757 |
| 2 | 131 | 6 | 337 | 10 | 599 | 14 | 811 |
| 3 | 137 | 7 | 367 | 11 | 601 | 15 | 853 |
| 4 | 229 | 8 | 379 | 12 | 607 | 16 | 881 |

At $y=131$, only 127 is inside. Every real $y>131$ works for two primes. At $y=137$, the primes are 127 and 131. Every $y>137$ works for three. Equivalently, $(x,8x/7)$ contains at least $k$ primes whenever $x>7R_k/8$, with equality in this last condition giving a counterexample.

These are the $c=7/8$ generalized Ramanujan primes in the convention of [Amersi, Beckwith, Miller, Ronan and Sondow](https://arxiv.org/abs/1108.0475). They count $(cy,y]$ and require the bound from the threshold **inclusive**. At each displayed cutoff the open window has exactly $k-1$ primes and the right endpoint is prime. Including it repairs the count. Just below the cutoff the count is still $k-1$ on a nonempty interval, so no smaller threshold works. We claim no priority for these values or for the automaton construction.

## Checking a continuum with a list

Let $w_1<\cdots<w_m$ be distinct prime witnesses. They may omit primes. Whenever $w_{i-1}<y\le w_i$, the preceding $k$ witnesses all lie strictly inside the window provided

$$
7w_i<8w_{i-k}.
$$

Indeed the smallest one is then above $7y/8$ and the largest is below $y$. This joins successive intervals without a hole at the common endpoint. Equality would leave the oldest witness on the excluded left edge. If the list contains **every** prime up to $w_i$, failure of the test certifies a shortfall at $w_i$. In a sparse list failure only shows that these witnesses do not suffice.

The proof has three parts.

1. **Find the last shortfall.** Start with all 309 primes up to 2048. For each $k$, the SK program scans pairs $(w_{i-k},w_i)$ from largest $i$ downward. The first failed test returns its position. Exact counts at that endpoint and every later prime of the prefix are independently checked by direct enumeration. The inequality above fills in every intervening real value.
2. **Join the prefix to a large endpoint.** Take the oldest $p$ among the latest 16 witnesses. Append the largest 16 primes strictly below $8p/7$ in increasing order, requiring each to exceed the previous block. This search could stall on a different input. Here it succeeds for 130 blocks, adding 2,080 primes. The SK program checks the distance-16 condition at every new endpoint, including the first join. The same tail serves all smaller ranks. The last witness is 34,897,618,831, past $2^{35}$. A separate trial division check verifies the witnesses and a strict order check excludes repetitions.
3. **Supply the infinite tail.** For real $y=8n\ge2^{35}$, the [layer estimate](prime_layers.md#quantitative-conclusion) gives more than $n/(64\log_2(8n))$ primes. This expression increases here, and $2^{32}/(64\cdot35)>16$. This final step is an external proof.

The computation uses no assumption that a long finite run of successes will continue forever.

## Comparing arbitrarily large endpoints in SK

For a pair $(p,q)$, read their binary digits in parallel, most significant first. Pad on the left with zeros. Start at $d=0$ and for a digit pair $(u,v)$ update

$$
d\longmapsto\max(-8,\min(7,2d+8u-7v)).
$$

Accept exactly when the final state is positive. Before clipping, the difference of prefix values is $8p_{\rm prefix}-7q_{\rm prefix}$. A difference at least 7 stays at least 7 even with the worst next digit. A difference at most $-8$ stays at most $-8$. Thus clipping preserves the answer for every possible continuation.

`K` chooses the left branch and `K I` chooses the right branch of a binary tree. A digit pair selects one of four transition trees. A state selects one of sixteen leaves in that tree, with leaf index $d+8$ starting at zero. `STEP` passes the resulting state to a continuation. The program checks all 64 equations

$$
\mathrm{STEP}\;\mathrm{digit}\;r\;\mathrm{state}\ \longrightarrow^*\ r\;\mathrm{nextState}
$$

against exact SK trees with $r$ free. It also checks all 16 final outputs. Induction on the word length then justifies the fold for every well-formed input. A second fold, `FIND`, uses the Boolean answer to continue or return a position label. Python supplies digit pairs and labels. SK computes each comparison and chooses the label without a host branch inside the fold. The [lesson](../book/en/primes.md#prime-links) shows a smaller version using Church numerals.

## Why sixteen states are necessary

More generally, take coprime positive integers $a,b$. A deterministic finite automaton reading arbitrary pairs of nonnegative binary integers with leading zeros allowed, most significant bits first, needs exactly **$a+b+1$ states** to recognize $ap>bq$.

**Upper bound.** Clip the difference to $[-a,b]$ after each update $d\mapsto2d+au-bv$. Both extremes are absorbing by the same calculation as above.

**Reachability.** Every integer $d$ in that interval equals $ap-bq$ for some integers $p,q$ by coprimality. Adding enough copies of $(b,a)$ makes both nonnegative. Their padded digits reach the required clipped state.

**Distinguishing prefixes.** For adjacent values $d,d+1$, choose a power of two $B=2^r>\max(a,b)$. Appending $r$ digit pairs encoding $u,v$ adds $s=au-bv$ to the original difference multiplied by $B$. Choose

* $u=\min(B-1,\lfloor-dB/a\rfloor)$ and $v=0$ for $d<0$,
* $u=0$ and $v=\lceil dB/b\rceil$ for $d\ge0$.

Both suffix values are in $[0,B-1]$. For negative $d$, rounding down loses less than $a$ except at $d=-a$, where clipping loses exactly $a$. For nonnegative $d$, rounding up costs less than $b$. Hence

$$
-(d+1)B<s\le-dB.
$$

The lower prefix rejects and the higher accepts. The same suffix separates the lower prefix from every larger one. No two reachable states can be merged. The bound concerns the stated input and reading model. It says nothing about the minimum number of S and K symbols in a program.

For 8 and 7, four suffix digits per input suffice to separate every pair. Three do not suffice for $-8$ and $-7$. Even the largest three-digit correction is $8\cdot7=56$, which only brings the latter to zero. Here is an SK replay of all adjacent separations, run from `research/`.

```python
from prime_links import LINK, check, word

def prefix(d):
    if d == -8:
        return 0, 2
    return (d+7, d+8) if d < 0 else (d, d)

for d in range(-8, 7):
    u, v = (-2*d-1, 0) if d < 0 else (0, (16*d+6)//7)
    for x in (d, d+1):
        p, q = prefix(x)
        assert check((LINK, word(16*p+u, 16*q+v)))[0] == (x > d)
```

## Reproduction and scope

Run `python3 -B research/prime_links.py`. The sixteen prefix searches use 4,191,025 S/K contractions in total. The sparse tail uses 5,103,786 in blocks of at most 64 comparisons. Each search has a two-million-step limit. Exhaustion leaves that block unknown. These counts omit host construction, primality checks and validation. The choice of ratio, representation, transition rule and proof strategy was manual. The program found the cutoffs and checked the finite links. The browser executes the local SK comparison for a selected endpoint using the exported rows.
