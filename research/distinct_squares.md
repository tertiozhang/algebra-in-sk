# Three executable labels for sums of distinct squares

Choose a subset of $1^2,\ldots,k^2$. Let $x$ be the desired sum and $d$ the sum to leave behind. Both must be nonnegative integers with

$$
x+d=T_k=\sum_{j=1}^k j^2=k(k+1)(2k+1)/6.
$$

**Question.** Can we label each number independently, then decide from the two labels alone, without seeing $k$? Yes. Three labels suffice for every $k\ge0$, and each side needs at least three. The labels themselves can be SK programs that act on one another.

[Try the split](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-squares) · [Executable checks](distinct_squares.py) · [First lesson](../book/en/natural-numbers.md#why-does-97-need-another-square)

## The rule

| First label / second label | Plain | Twin | Gap |
| --- | --- | --- | --- |
| Plain | yes | yes | no |
| Twin | yes | no | no |
| Gap | no | no | no |

Give 97 and 107 the label `Twin`. Give the following 31 numbers `Gap`. Everything else, including 0, gets `Plain`.

```text
2, 3, 6, 7, 8, 11, 12, 15, 18, 19, 22, 23, 24, 27, 28, 31, 32, 33,
43, 44, 47, 48, 60, 67, 72, 76, 92, 96, 108, 112, 128
```

The promise on $x+d$ matters. For example, the two labels alone cannot check that a given total is a sum of the first $k$ squares.

## From the known counting theorem to a uniform test

Let $R_k$ be the set of possible totals, including 0. The two choices for the last square give $R_0=\{0\}$ and

$$
R_k=R_{k-1}\ \cup\ (k^2+R_{k-1}).
$$

Taking the unused squares shows that $x\in R_k$ exactly when $T_k-x\in R_k$. The count $|R_k|$ is [OEIS A208531](https://oeis.org/A208531). We reproduce the argument of [Toshitaka Suzuki (2019)](https://oeis.org/A208531/a208531_1.txt) for the count from $k=9$ onward. The permanent gaps are [A001422](https://oeis.org/A001422). See also [Wiener, Section 1](https://cs.uwaterloo.ca/journals/JIS/VOL26/Wiener/wiener3.pdf#page=1) on the threshold 128. We make no priority claim for the classification or implementation.

1. Compute the first eleven rows after $R_0$. Up to 128 the missing values in $R_{11}$ are exactly the list above, denoted $E$. Larger squares cannot fill them since $12^2>128$. All other values through 128 occur already in $R_{10}$.
2. $R_{10}$ contains the entire interval $[129,256]$. Its length, counting both ends, is 128. This is enough to meet the copy translated by $11^2=121$. In general, if $R_k$ contains $[129,T_k-129]$ and $T_k-257\ge(k+1)^2$, the original and the translated interval cover $[129,T_{k+1}-129]$. The slack grows by $2(k+1)^2-(k+2)^2>0$ for $k\ge10$. This proves coverage indefinitely.
3. The low end stays fixed and the high end is its reflection. Thus for $k\ge10$ the only missing values are $E$ and $T_k-E=\{T_k-e:e\in E\}$. Direct calculation gives the same result for $k=9$. These two sets are disjoint when $k\ge9$ since $T_9=285>256$. Hence $|R_k|=T_k+1-62=T_k-61$. **Adding $k^2$ increases the count by exactly $k^2$ for every $k\ge10$.**
4. To handle all shorter prefixes, remove both sets of gaps from the missing values in each row. The remaining failures are exactly $k=8$ with $x=97$ or $107$. This is a single unordered split of 204. Both values become possible with $9^2$ available. The possible totals for two Twin labels are 194, 204 and 214. Only 204 is a $T_k$, so one shared Twin label suffices.

This short computation reproduces all finite premises, including the exceptional pair. Run it from the repository root with Python 3.

```python
rows = [{0}]
for k in range(1, 12):
    old = rows[-1]
    rows.append(old | {x + k*k for x in old})
E = set(range(129)) - rows[11]
assert len(E) == 31 and max(E) == 128
assert set(range(257)) - E <= rows[10]
extra = []
for k, row in enumerate(rows):
    t = max(row)
    for x in range(t//2 + 1):
        if x not in row and x not in E and t-x not in E:
            extra.append((k, x, t-x))
assert extra == [(8, 97, 107)]
print(sorted(E))
```

**Recovering the squares.** On a feasible input, try omitting $j^2$ starting with $j=k$. If $T_{j-1}-x$ is nonnegative and the test still passes with this new remainder, skip the square. Otherwise the recurrence forces us to take it and replace $x$ by $x-j^2$. Either move preserves feasibility for the shorter prefix. This uses at most $k$ further label comparisons and needs no backtracking. Skipping whenever possible also minimizes the largest root in a nonempty answer. This counts comparisons only. Reading a unary number and constructing the label table cost work.

## Why two labels fail

The rule must be fixed across all prefix lengths. Suppose the two inputs are separately encoded by functions $L(x),R(d)$ and a fixed decision function sees only the two outputs. The functions may differ. A pair of columns must have different right labels if some fixed $x$ gives opposite answers in the two columns. The search for such pairs found this triangle.

| Same target $x$ | $d=7$ | $d=107$ | $d=188$ |
| --- | --- | --- | --- |
| 278 | no, $k=9$ | yes, $k=10$ | — |
| 197 | no, $k=8$ | — | yes, $k=10$ |
| 97 | — | no, $k=8$ | yes, $k=9$ |

Dashes lie outside the promised domain. The first row separates 7 from 107, the second separates 7 from 188, and the third separates 107 from 188. All three right labels must differ. Complement symmetry gives the same lower bound on the left. This argument concerns what crosses the interface between the two encoders and the final decision. It gives no lower bound on the size of an arbitrary SK program with access to the raw inputs or to $k$.

## Applying one label to the other

Use the project's bracket abstraction and Church numerals. In the following definitions `U` selects its second argument.

```text
U      := S K
Plain  := S S (K (K K))
Twin   := S S U
Gap    := K (K U)
Meet   := [p q] p q U
```

For any `q`, `Plain q U` reduces to `q U K`, `Twin q U` to `q U U` and `Gap q U` to `U`. Now `Plain U r` reduces to `K`, `Twin U r` to `r`, and `Gap U r` to `U`. Together these give the nine entries above. For example,

```text
Twin Twin U yes no   →* Twin U U yes no   →* U yes no   →* no
Twin Plain U yes no  →* Plain U U yes no  →* K yes no   →* yes
```

To build `Marks`, start with `Loop Loop`. For each index $i$ from 128 down to 0, replace the current term `t` by `Pair m t` using the label `m` of $i$. This is a finite construction. The tail supplies Plain forever because `Loop Loop h` reduces to `h Plain (Loop Loop)`.

```text
Pair   := [a b h] h a b
Tail   := [t] t U
Loop   := [g h] h Plain (g g)
Tag    := [n] n Tail Marks K
Fits   := [x d] Meet (Tag x) (Tag d)

Fits 97 107 yes no   →* no
Fits 97 188 yes no   →* yes
```

`Tag` occupies 3,126 S/K leaves, including its table. The final `Meet` takes six leaves. Expanding both copies of `Tag` inside `Fits` gives 6,268 leaves including the surrounding application logic. The three output values of `Tag` measure a different resource from either program length or running time.

## Search and verification

Run `python3 -B research/distinct_squares.py`. The host computes the reachable sets, looks for a long enough central interval, extracts the extra pair and searches for a triangle of necessary distinctions. We chose the separate-label interface, merged the exceptional endpoints after checking their possible totals, and specified the three-by-three target relation.

We first tried raw application `p q yes no`. In the recorded search each label is a closed SK normal form with at most five leaves. There are 202 choices. No raw triple was verified. We then tried `p q t yes no` with each of the six normal forms of at most two leaves for `t`. A diagonal check separates possible Plain labels from candidates for the other roles. Only compatible pairs in both directions are joined into triples. The search verified three solutions, all with `t = S K`. The displayed one has the smallest total leaf count among these verified solutions. The 3,710 distinct head observations include 57 unresolved within 80 contractions, allowing two extra for an identity wrapper in the raw trial. They prove no impossibility or global minimality of terms.

The host independently enumerates all subsets through $k=11$, then checks the decision and every returned witness against the recurrence on 16,191 splits through $k=20$. Two SK reducers check all nine cells with free output variables, all labels from 0 to 130 and the six full inputs of the lower bound, with a 500,000-step limit per run. The browser computes labels and the decision by SK reduction, with JavaScript controlling the witness loop. `node research/check_symbols.js` checks every split through $k=12$. The infinite argument above is an external mathematical proof.

## What transfers to other sequences

For strictly increasing positive integer weights replace $k^2$ by $w_k$ and $T_k$ by their prefix sum. Suppose the representable numbers through $H$ have stabilized at some row $m$, the entire middle $[H+1,T_m-H-1]$ is covered, and $T_k-2H-1\ge w_{k+1}$ for every $k\ge m$. Then the same translation and reflection argument gives a fixed set of low gaps and their reflections forever. Only finitely many exceptional pairs remain in the earlier rows. A finite label scheme follows by giving each endpoint of an exceptional pair its own label, plus a shared gap label and an ordinary label. Merging labels requires checking that no allowed pair and forbidden pair become indistinguishable. The triangle test supplies a lower bound even when an optimal merge is unknown.
