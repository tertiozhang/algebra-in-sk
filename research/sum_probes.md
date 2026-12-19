# How much can addition reveal about a number?

[Try three schedules](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-probes) · [Program](sum_probes.py) · [First examples](../book/en/primes.md#sum-probes)

One small observation about addition has two consequences. It tells us how much of a positive number we must keep to predict the multiplicity of a prime in future sums. It also gives an exact tradeoff between the number of questions and how often we get to change our questions.

## The information that multiplication leaves out

Fix a prime p. Write $v_p(x)$ for the number of copies of p in a positive integer x. In a product these counts add. In a sum the smaller count wins when they differ. Indeed, factor out the smaller power of p. Only one remaining term is divisible by p. With equal counts a we get

$$
v_p(p^a u+p^a v)=a+v_p(u+v),\qquad p\nmid uv.
$$

For example, 2 and 14 each contain one copy of 2, but their sum contains four. See [Poonen's notes, `3](https://math.mit.edu/~poonen/782/782notes.pdf#page=4) for the valuation background.

**One use.** Suppose a is already known and we want up to k extra copies, with $k\ge1$. The unit part u modulo $p^k$ suffices. Exactly $(p-1)p^{k-1}$ different labels are necessary in any deterministic summary that must work against all partners. For different unit residues, choose a positive partner congruent to the negative of one. Only that sum reaches the cap.

**Reuse.** This summary cannot in general supply the next sum's unit part at the same precision. At $p=2,k=2$, the pairs $(1,1)$ and $(1,5)$ get identical input summaries. Their sums have the same count one, but unit parts 1 and 3 differ modulo four. A further addition of 2 gives 4 and 8. In general, cancellation of r extra copies consumes r digits of precision. To deliver k unit digits after this cancellation it suffices to know the two units modulo $p^{k+r}$. For $r\ge1$ the pairs $(1,p^r-1)$ and $(1,p^r-1+p^{k+r-1})$ witness the need for the last input digit when $k\ge2$. The same witness at $k=1$ works for odd p. For $p=2,k=1$ every unit is already known modulo two.

No summary with finitely many labels per exact count can be closed under arbitrary additions and still output the exact count. In fact any two different positive x and y can be separated. Pick $p^j>\max(x,y)$ and add $p^j-x$ to each. Only the first result is divisible by $p^j$.

## A finite question with an exact answer

Fix $M=p^k$. Every question chooses $z\ge0$ and receives only

$$
Q_x(z)=\min(k,v_p(x+z)).
$$

Our goal is to identify x modulo M, or equivalently the unique $0\le w<M$ with $x+w\equiv0\pmod M$. Here x can be **any** positive integer. Exactly M labels suffice and are necessary, by the same separating partner argument. The browser chooses representatives $1,\ldots,M$.

We count questions, not the cost of performing division. In one batch all probes are chosen before any reply from that batch. Later batches may depend on all earlier answers. For at most r batches, set $r=\min(r,k)$ and write $k=hr+s$, $0\le s<r$. The minimum worst-case total for deterministic, error-free recovery is

$$
\boxed{p^{h-1}\left[(p-1)\bigl(r+(p-1)s\bigr)-(p-2)\min(s,r-s)\right].}
$$

| Target | All at once | Two batches | One question at a time |
|---|---:|---:|---:|
| 16 | 8 | 4 | 4 |
| 27 | 18 | 7 | 6 |
| 32 | 16 | 6 | 5 |
| 25 | 20 | 8 | 8 |

The improvement term has a concrete meaning. For 27, learning one complete ternary digit in the first batch and two in the second costs $2+6=8$. Instead ask 0, 1, 2 together. This identifies the first digit of w from the low end and tests zero at the next position. In the worst case only **two** choices remain at that next position. For each of them test two final digits, costing four more questions. At $x=10$ the first replies are 0, 0, 1. The second batch is 5, 8, 14, 17. Its last reply reaches the cap, so $w=17$. This strategy uses seven questions even when the last answer has to be inferred.

### Why the probes act like a tree

The answer is at least i precisely when $z\equiv w\bmod p^i$. It is the common prefix length of the two base-p strings read **least significant digit first**. This description follows from divisibility. No particular machine representation of the numbers is assumed. For a related prefix observation with an additional hidden permutation, see [Afshani et al.](https://arxiv.org/abs/1812.08480). The order here is fixed and known.

With no limit on the number of batches, an adversary can reject the proposed next digit until only one choice remains. Each rejection fixes the reply at the length of the known prefix and leaves every deeper digit free. Thus at least $k(p-1)$ questions are needed in the worst case. With all probes fixed in advance, each group of p strings agreeing in the first $k-1$ digits needs probes in at least $p-1$ of its leaves. Two untouched siblings would give identical replies. Testing that many in every group suffices.

### Removing arbitrary query sets from the search

Use a tree with b choices at its first unknown digit and p at every later digit. A batch which covers all leaves can be replaced by a final distinguishing batch. Otherwise let j be the **first** digit at which some child receives no probe. Every prefix of length $j-1$ has been touched. Let t be the largest number of omitted children at any such prefix. At least one child there was tested. A batch with no useful probes may be dropped.

If $b_i$ is the branching count at digit i, this batch costs at least

$$
(b_1\cdots b_{j-1})(b_j-t),\qquad 1\le t<b_j.
$$

The adversary chooses the prefix with t omissions and leaves the target in any of its untouched children. All of these targets give exactly the same full batch of replies. The remaining shape is $(t,b_{j+1},\ldots,b_k)$. A leading 1 can be dropped.

For the matching construction test exactly $b_j-t$ children of **each** prefix, once each, filling out the suffix arbitrarily. The largest reply identifies the prefix. Either the target lies in the t omissions, or one tested child matched and the remaining task is no harder. We can discard any further digits learned by chance. This proves the recurrence implemented by `plan` and `play`. It also handles the unit restriction by starting with $b_1=p-1$.

### Solving the recurrence without search

Record a batch boundary as $(i,a)$ with the first i positions reached and a children still possible at position i. Start at $(0,1)$ and end at $(k,1)$. A complete position has one possibility. The preceding recurrence reduces the optimum to paths of at most r edges. An edge advancing d positions from a to b costs

$$
E_d(a,b)=
\begin{cases}
a-b & d=0,\ b\le a,\\
a p^{d-1}(p-b)& d\ge1,
\end{cases}
\qquad 1\le a,b\le p-1.
$$

We may pad a shorter path with idle edges. For $r\le k$, write $k=hr+s$ as above. Put $u=d-h$. Two bounds on **every** edge are

$$
\frac{E_d(a,b)}{p^{h-1}}\ge
(p-1)+u(p^2-3p+3)+(p-1)(a-b),
$$

$$
\frac{E_d(a,b)}{p^{h-1}}\ge
p(p-1)+(u-1)(p^2-p-1)+p(a-b).
$$

Here is a direct check. Subtract $C(a-b)$ from the scaled cost, taking $C=p-1,p$ respectively.

* At $u=0$ the result is $(p-1)+(b-1)(p-1-a)$ or $b(p-a)$, at least $p-1$ or 1.
* At $u\ge1$ the minimum is at $a=1,b=p-1$, since the expression increases weakly with a and decreases weakly with b there. Its value $p^u+C(p-2)$ gives equality at $u=1$ and grows by at least $p(p-1)$ per further step.
* For $u\le-1$ the second bound follows already from nonnegative cost and $a-b\le p-2$. This also proves the first for $u\le-2$. For the first at $u=-1,d>0$ the minimum is at $a=p-1,b=1$, giving $-(p-2)^2+1/p$. At $u=-1,d=0$ we have $h=1$ and the minimum is $-(p-2)^2$.

Sum along the path. The $a-b$ terms cancel and the u terms sum to s. The first line is stronger when $s\le r/2$, the second when $s\ge r/2$. Their maximum gives the boxed formula.

To attain it, take $r-s$ blocks of h digits and s blocks of $h+1$ digits. A complete block of length d costs $(p-1)p^{d-1}$. Pair as many short and long blocks as possible. Replace each pair by an advance of $h+1$ ending at $p-1$ possibilities and an advance of h ending at one. The two fees are $p^h$ and $(p-1)^2p^{h-1}$. Each replacement saves $(p-2)p^{h-1}$. This also explains why the saving vanishes for two. For more than k batches, the sequential lower bound applies.

## One closed SK program for all precisions

```text
Lift   = [p g n] Div n p ([q d] d (K I) (B p (g q)))
Stride = [p h] h (Lift p) (K Zero)
Ask    = [p h x z] Stride p h (Add x z)
Jump   = [f z] Add z (f z)
Find   = [p h f] (B h (Pred p)) (Jump f) Zero
```

Here h in the program is the precision k. `Div` supplies quotient q and remainder d. A nonzero remainder returns Church one. A zero remainder multiplies the recursively obtained stride by p. At the cap the stride is zero. Thus `Ask` encodes the reply i as $p^i$ for $i<k$, and k as zero.

Start at $z=0$. Until a hit, the step $p^i$ increases the first different digit of z by one. Lower digits already agree with w and all higher digits are still zero. There is no carry because the current digit is smaller than the corresponding digit of w. At most $k(p-1)$ steps are needed and zero then leaves the answer fixed. Replacing the start by one and reducing the step budget by one handles unit inputs. At two the change to $x+z$ before a hit is the familiar [Fenwick update](https://doi.org/10.1002/spe.4380240306).

`Find p h (Ask p h x)` runs as a single SK term without host decoding between probes. The code also compiles the boxed optimum to `COST` using Church division, multiplication, subtraction and comparison. Counting the logical probes of the algorithm is distinct from counting individual SK contractions or repeated evaluation in a reducer without sharing.

For the arithmetic term, let `Sub x y = y Pred x` denote subtraction floored at zero and use `Pick` from the [comparison chapter](../book/en/primes.md#split-search). The following expands the cost for $1\le r\le h$, with h again the precision.

```text
Min   = [x y] Pick x y x x y
Whole = [d r j] B d (Add r (B d j))
Save  = [d r j] B (Pred d) (Min j (Sub r j))
Bill  = [p r i j] B ((Pred i) p) (Sub (Whole (Pred p) r j) (Save (Pred p) r j))
Cost  = [p h r] Div h r (Bill p r)
```

The quotient i and remainder j are the two block parameters. `Cost 3 3 2` returns Church seven.

The proof and the transition model were developed externally. Python optimizes the schedule, constructs batches and checks answers. The browser uses SK for the replies, the sequential calculation and the cost formula. The finite checks make no claim of historical priority.

```sh
python3 -B research/sum_probes.py
python3 -B research/sum_probes.py --full
```

Independent subset search checks small trees with at most nine leaves in the tested cases. The full run compares the formula with the recurrence for branching factors 2 through 12 and depths through 20, including nonprime branching as a tree problem. It also checks the SK responses and complete sequential programs for the browser examples. A budget overrun remains unknown.

For a direct check of the 27 case we also examined first batches of sizes one through six. Translating all complements and probes together preserves every response, so one probe may be fixed at zero. The 83,682 sets tested include some equivalent translates. The best worst-case second batch sizes were 12, 6, 4, 4, 4, 2 respectively. The following standalone check uses the partition by actual replies. Within each class it needs all but one remaining candidate of each triple modulo nine. Two untested siblings have identical replies, and the code checks that the proposed final probes distinguish every member.

```python
from itertools import combinations
from collections import defaultdict

def reply(w, z):
    return sum((w-z) % d == 0 for d in (3, 9, 27))

for n in range(1, 7):
    best = 27
    for tail in combinations(range(1, 27), n-1):
        groups = defaultdict(list)
        for w in range(27):
            groups[tuple(reply(w, z) for z in (0, *tail))].append(w)
        worst = 0
        for group in groups.values():
            final = [w for w in group if w+9 in group or w+18 in group]
            assert len({tuple(reply(w, z) for z in final) for w in group}) == len(group)
            worst = max(worst, len(final))
        best = min(best, worst)
    print(n, best, n+best)
```
