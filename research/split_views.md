# When does one marginal determine a whole coprime split table?

[First example](../book/en/primes.md#split-views) · [Two-way rows](split_residues.md) · [SK building blocks](split_residues.py)

Split an integer into k labelled, pairwise coprime factors, allowing 1,
with $k\ge 2$. Each distinct prime with exponent d gives one indivisible
block of size d. Write $a_d$ for the multiplicities and $n=\sum d a_d$.
Count assignments by the loads (numbers of prime factors with repetition)
of the k parties. The joint polynomial and the row obtained by observing
only how much **missed** party one are

$$J=\prod_d(x_1^d+\cdots+x_k^d)^{a_d},\qquad
R=J(1,t,\ldots,t)=\prod_d(1+q t^d)^{a_d},\quad q=k-1.$$

Keep n, including any trailing zeros of the row modulo a number. Knowing
the first party's load instead just reverses the row. Only valid split
tables are considered. The question is about recovering counts, never
the identities of primes or the assignment that occurred.

## Three different ways of observing

* Exact R recovers the shape. After removing smaller factors the
  coefficient at d is $q a_d$. Divide by q and peel that many factors.
* For input modulus M and desired output modulus m, both at least 2,
  R modulo M determines J modulo m for **all** finite shapes exactly when
  $m\mid M$ and $\gcd(m,k-1)=1$. Even giving the exact number of blocks
  for free leaves this criterion unchanged.
* For any m the edge where only parties one and two receive blocks
  determines J modulo m. It is the two-way row. In particular the joint
  observation of two loads suffices, by keeping cells whose sum is n.
  Separate single-party rows are all identical by symmetry.

### Why the edge works

For a prime power $p^e$ dividing m, replace $p^e$ copies of d by
$p^{e-1}$ copies of pd until no count reaches $p^e$. The multinomial
identity in characteristic p gives
$(\sum_i x_i^d)^p\equiv\sum_i x_i^{pd}\pmod p$.
Each further p-th power raises guaranteed agreement by one power of p,
by binomial expansion. Thus each carry preserves J modulo $p^e$.
It also preserves any specialization, including R and the two-way edge.

For the edge, or for R when p does not divide q, read coefficients in
increasing order. After peeling smaller factors the coefficient at d
is the reduced count times 1 or q respectively. This multiplier is a
unit. Recover the count in $[0,p^e)$ and divide out its factors using
their constant term 1. This reconstructs a shape giving the desired J
modulo this prime power. Different prime powers may use different shapes.
Combine the resulting coefficients by the Chinese remainder theorem.
This proves sufficiency and explains why equality on the edge is
equivalent to equality of the full tables.

### Why other precisions fail

Write $[j]$ for the prime monomial of j as in the
[collision criterion](split_residues.md). A signed polynomial D represents
two shapes by its positive and negative parts. A factor

$$G_M=\prod_{p^e\parallel M}p^{e-1}(p-X_p)$$

guarantees equality of J modulo M by the edge criterion, and hence
equality of R. Put $U=1+[3]-2[2]$. Its coefficients sum to zero and
their size-weighted sum is zero. Multiplication by U therefore ensures
both equal block counts and equal n.

If m does not divide M take $D=U G_M$ and choose a prime p with
$f=v_p(m)>v_p(M)=e$. For e positive the content at p (minimum valuation
of coefficients) is e−1, less than f−1. Indeed U and every primitive
linear factor remain nonzero polynomials modulo p and their product
does too. For e zero the factor $p-X_p$ is missing, since substituting
$X_p=p$ leaves U and all factors of $G_M$ nonzero. In either case the
two-way criterion separates the edges modulo $p^f$.

Now suppose m divides M but p divides both m and q. Write $M=p^E B$
with p not dividing B. Take $D=p^E U G_B$, with $G_1=1$. The two rows
agree modulo B by the same edge argument. Modulo $p^E$ each factor
$(1+q t^d)^{p^E}$ is 1 by repeated powering from agreement modulo p.
Yet $p-X_p$ does not divide D, by the same substitution. Even the
edge modulo p differs. This gives finite counterexamples for **every**
fixed extra precision, with no bound on n.

## Sharp size limit for three parties

For k=3 let the input modulus be $2^E$, $E\ge1$, and ask for joint
parity. Put $P=2^{E-1}$. The first ambiguous n is **3P**, or **4P**
if the block count is also known.

The row fixes precisely the counts modulo P at each size, given n.
Indeed each factor raised to P is 1 modulo $2^E$. Reduce counts below
P and compare the first differing position. Its coefficient difference
is twice the count difference and cannot vanish. For E=1 all rows at
a fixed n agree.

Remove common blocks from a colliding pair. Each remaining multiplicity
is a multiple of P. Divide by P to get two partitions of the same smaller
total. Below 3 the only different pair is (1,1) and (2), and these
give identical J modulo 2 by a carry, also after replication and
reattaching common blocks. At 3 use (1,1,1) and (3). With equal block
counts there is no different pair below 4. At 4 use (1,3) and (2,2).
Both witnesses differ on the two-way edge at position 1 modulo 2.
Replicating each block P times moves this difference to position P
by repeated squaring. This proves both bounds.

| First-party modulus | First ambiguity | With block count |
|---|---:|---:|
| 2 | 3 | 4 |
| 4 | 6 | 8 |
| 8 | 12 | 16 |
| 16 | 24 | 32 |

## Replaying the observations

The two displays below use the same existing SK instructions. The
host chooses a stride b. A block sent to the first, second or third
party shifts a series by 0, d or bd. With b=1 the last two choices
share a position. With b=n+1 position $i+bj$ encodes loads i and j
without overlap, and the first load is $n-i-j$.

Run from research/ with Python. The host assembles terms and independently
enumerates assignments. Both SK reducers see the complete nested term.
The general inference and proofs above are external.

```python
from itertools import product
from split_switch import read
from split_residues import BLOCK, UNIT, ZIP, PAD, app, numeral

peak = count = 0
for s in [(1,1), (2,), (1,1,1), (3,), (1,3), (2,2)]:
    n = sum(s)
    for b in [1, n+1]:
        t = UNIT
        for d in s:
            t = app(ZIP, ZIP, app(BLOCK, numeral(d), t),
                    app(numeral(b*d), PAD, t))
        a = [0]*(n*b+2)
        for u in product((0,1,b), repeat=len(s)):
            a[sum(i*j for i,j in zip(s,u))] += 1
        for j,want in enumerate(a):
            got,c = read(t,j)
            assert got == want
            count += 1
            peak = max(peak,c)
print(count, peak)
```

All 118 entries including trailing zeros agreed. Peak 26,249 contractions,
budget 500,000. In a separate host check, enumerate the 915 partitions
from n=0 through 16 using shapes(n) in split_residues.py. Accumulate
R by adding q shifted copies to the previous row. Group by n and R
modulo M, optionally including the block count. Compare two-way edge
parities inside each group. Both thresholds were reached for M=2,4,8.
Neither was reached for 16, so the final table row rests on proof.
For k=3 through 7 and M=m from 2 through 12, every observed discrepancy
on the edge modulo m had a nontrivial common divisor of m and k−1.
