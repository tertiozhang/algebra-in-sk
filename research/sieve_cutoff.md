# When can we stop scanning primes?

[Lesson 57](../book/en/primes.md#sieve-cutoff) · [Two local rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-cutoff) · [Finite checks](sieve_cutoff.py)

Two computable families can leave **exactly the same number of holes at every prime**. For one family every concrete extension test is decidable. For the other, deciding whether a finite extension blocks some prime is as hard as the halting problem. Neither admits a computable bound on all relevant primes in terms of the number of marks added.

This is a construction using classical undecidability, with no priority claim. We use the impossibility of deciding whether a machine ever prints a specified symbol in [Turing, `8](https://theory.stanford.edu/~trevisan/cs172-07/turing36.pdf#page=7). Stopping the machine on that event reduces this to a halting question. For the expressiveness of SK see [Combinatory Logic, `3](https://plato.stanford.edu/entries/logic-combinatory/).

## Three questions

Use the [completion under extension tests](sieve_limit.md). At every prime $p$ a program returns a nonempty proper set $S_p$ of occupied residues. Its complement $H_p$ consists of the holes. Assume $|H_p|\to\infty$. A finite set $X$ of nonnegative integers **blocks** row $p$ when $H_p\subseteq X\bmod p$. It fails the extension test when it blocks at least one row.

1. **Row.** Can we compute $S_p$ given $p$?
2. **Test.** Given a particular finite $X$, can we decide whether it fails?
3. **Depth.** Can we compute $B(r)$ such that every row with at most $r$ holes has $p\le B(r)$?

Throughout we assume the first. The third implies the second by taking $r=|X|$. The examples below separate all three levels. Any finite collection of rows can be inspected. Finishing a search with no obstruction requires more information.

## A useful positive criterion

If a row generator reports at most $k$ occupied residues, $B(r)=r+k$ works. Here is a certificate even when the row lengths grow without bound. Suppose each odd-prime row is the range of a total function $f_p$ on residues satisfying $f_p(u)=f_p(-u)$. Pair the nonzero inputs and leave zero alone. There are at most $(p+1)/2$ possible outputs, so $B(r)=\max(2,2r+1)$ works. For example take squares on odd primes and $\{0\}$ at 2. A syntactic form $g_p(u^2)$ guarantees the symmetry directly. A proof of this kind lets the search stop without knowing individual large rows.

### What exactly is a depth bound worth?

For a computable family the following data are equivalent by effective conversions.

* A depth bound $B(r)$.
* An ordinary finite pattern realizing all tests through depth $r$, computed from $r$.
* A computable upper bound on the minimum size of such a pattern.

Given $B$, compute the visible rows through it. The [slot construction](sieve_limit.py) uses as many marks as the largest occupied set among them, with a minimum of one. Conversely if $k$ marks suffice, every visible row must have at most $k$ occupied residues by the signature theorem. Hence $p\le r+k$. Even a very loose computable size estimate would be enough.

There is **always** a computable sequence of ordinary approximations without a promised rate. At stage $n$, copy all rows through $n$, take $k$ equal to their maximum occupied size or 1, and impose singleton zero rows at the remaining primes through $n+k$. Realize them with $k$ slots by the Chinese remainder theorem. For a fixed $r$, once $n>r$ exceeds the true last visible prime, every newly imposed singleton is invisible at that depth, and beyond $n+k$ even $k$ marks leave more than $r$ holes. Thus the entire depth-$r$ signature eventually stabilizes. A computable convergence rate would give the second item above.

## A common timetable for both examples

Number programs starting at zero. Use four demonstration programs first, then a standard effective list of machines on blank input. For the four, one step means one leftmost outermost SK contraction. Finish when no contraction remains. For the tail, use the machine's own steps. The finite prefix preserves undecidability. A bounded simulation decides whether program $e$ **first** finishes at step $t$, including $t=0$. No answer about future steps is required.

Enumerate pairs $(e,t)$ by increasing $e+t$, breaking ties by increasing $e$. A stage $s$ owns one pair $(e_s,t_s)$ and $e_s\le s$. At this stage construct a probe $X_s$ and a prime $p_s$, **independently of all halting outcomes**.

1. Take the next $s+1$ positive even squares (squares of even integers) in increasing order after all previous choices, skipping any $x$ for which $x\bmod p_j=\min X_{e_j}$ at some earlier stage $j$.
2. Choose the first prime $p_s$ strictly larger than both $\max X_s$ and all earlier assigned primes. Reserve the marker $\min X_{e_s}$ at $p_s$ for future exclusions.

This construction terminates. Earlier markers are positive and smaller than their primes. Squares of even multiples of the product of all earlier primes avoid every marker. There are arbitrarily large primes. In particular $p_s$ is strictly increasing and $p_s>e_s+2$.

| Stage | Program | Step | Newly constructed probe | Prime | First finish here? |
|---:|---:|---:|---|---:|---|
| 0 | 0 | 0 | 4 | 5 | No |
| 1 | 0 | 1 | 16, 36 | 37 | Yes |
| 2 | 1 | 0 | 100, 196, 256 | 257 | Yes |

At stage 1 the new probe is $X_1$, while the scheduled program is 0. Its assigned gaps therefore use $X_0=\{4\}$.

**Isolation.** At $p_s$, the only probe covering every residue of $X_{e_s}$ is $X_{e_s}$ itself. Through stage $s$ the probes are disjoint and all their entries are below $p_s$. Later probes avoid the reserved marker at this prime. At a default row $S_p=\{0\}$ no probe can block the row. At 2 every mark is even. At an odd prime every mark is a square, so including 0 still leaves at least $(p-1)/2$ holes.

## Change only the locations of the holes

Use the default row everywhere except when program $e=e_s$ first finishes at $t_s$. At that prime leave exactly $e+1$ holes, chosen as follows.

| Rule | Holes at a first finish | Can we decide every finite test? |
|---|---|---|
| A, assigned | $X_e$ | No |
| B, last | $p-e-1,\ldots,p-1$ | Yes |

Both programs can compute the whole row for any prime $p$. Generate the timetable up to the first assigned prime at least $p$. If it equals $p$, do the bounded simulation for that pair. Every row is nonempty and proper. Both have the same hole count at every prime. At depth $r$ only default primes through $r+1$ and at most one exceptional prime for each $e<r$ can be visible. This proves the required growth of the number of holes.

**Rule A.** By isolation, $X_i$ fails exactly when program $i$ eventually finishes. A decision algorithm for all finite tests would decide halting. Conversely a search over primes halts on finding a blocked row, so failure is computably enumerable and complete for that class. This is one fixed family with a varying finite input $X$. The construction uses no information about which programs never halt.

**Rule B.** Every row, including each default row, leaves $p-1$ open. If $p>1+\max(X\cup\{0\})$, none of the marks can reach that residue. This gives a finite scan for each input, even with large gaps between its marks.

**Neither rule has a computable depth bound.** Suppose we could compute one for either rule. To decide whether program $e$ ever finishes, compute $B(e+1)$ and inspect every assigned prime through that bound for its first finish. Any such finish has exactly $e+1$ holes and would have to occur in the scan. This contradicts undecidability. In particular, rule B has a cutoff depending on the actual marks even though no computable cutoff of the specified kind depends only on their count. For any single fixed depth a finite bound exists. The obstruction is computing bounds uniformly in the depth.

The reduction can use any computably enumerable set in place of halting. Arrange one first event per element when it appears. An oracle for membership in that set can compute a depth bound by asking about the finitely many indices below $r$ and waiting for those known to appear. Conversely the bound finds all those indices. Thus the construction specifies the information needed to compute a depth bound exactly.

## What runs in SK?

The general argument is external. Effective bounded algorithms are representable in SK, so a closed program can return each row. The source does not implement the universal machine tail. It implements the four-program prefix and a reusable closed SK operator on two stopping flags, a rule selector and two lists of matches. See the [definitions and reductions](../book/en/primes.md#sieve-cutoff). The host forms the probes and primes, observes the finite prefix for a bounded number of steps and compares residues. A program still running at time $t$ has an unknown eventual outcome. Whether it has finished by $t$ is already determined.

On an event row, `TestRow` selects the appropriate list and checks every requested hole. With no event it returns false for an **event obstruction**. This is a complete local blocking test on the displayed inputs because the default rows there have more holes than the number of marks offered. For general inputs one must also check default rows, especially small primes. The table in the browser shows one selected prime, never a verdict for infinitely many rows.

Run `python3 -B research/sieve_cutoff.py`. The program verifies isolation for the first 55 probes against the first 55 assigned primes, and replays 168 local SK checks using two reducers. The first three programs `K K K`, `I`, `I K` finish at steps 1, 0, 2 respectively. The first three events occur at 37, 257 and 102407. The fourth program `(S I I) (S I I)` is tested only through step 2 here. No finite run establishes undecidability.

### Independent finite example including default rows

For this check alone keep the three observed first finishes and use default rows everywhere else. It checks the 4 versus 36 example, the first ten assigned probes and the cutoff under rule B for 112,792 sets of at most four marks drawn from 0 through 40. It does not assume that unobserved computations will never finish in the infinite construction. Run from `research/`.

```python
from itertools import combinations
from sieve_cutoff import cases, stages
from prime_cover import small_primes

probes, _ = stages(10)
events = [r for r in cases() if r["now"] and not r["before"]]
special = {r["p"] for r in events}

def blocks(xs, mode):
    bad = set()
    for p in small_primes(len(xs)+1):
        if p not in special and len({0} | {x%p for x in xs}) == p:
            bad.add(p)
    for row in events:
        p = row["p"]
        if set(row[mode]) <= {x%p for x in xs}:
            bad.add(p)
    return bad

for i,xs in enumerate(probes):
    assert blocks(xs,"fixed") == ({[37,257,102407][i]} if i<3 else set())
count = 0
for k in range(5):
    for xs in combinations(range(41),k):
        assert all(p<=max(xs,default=0)+1 for p in blocks(xs,"moving"))
        count += 1
assert blocks((4,),"fixed") == blocks((36,),"moving") == {37}
assert not blocks((4,),"moving") and not blocks((36,),"fixed")
print(count)
```
