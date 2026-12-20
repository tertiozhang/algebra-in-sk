# One SK stream operation for building and undoing a coprime split

[Code](split_switch.py) · [First example](../book/en/primes.md#split-switch) · [Try both orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts)

Return to the **exact** [split counts](split_residues.md). A block of
size d is a whole prime power with exponent d. Distinct prime names are
forgotten. Let $m_d$ be the number of size-d blocks. The observable stream is

$$F(x)=\prod_{d\ge1}(1+x^d)^{m_d}.$$

Positions start at zero. Two streams agree if all finite coefficient
observations agree. The positive block sizes and finite multiplicities
can even have infinite support: only finitely many indices affect a given
coefficient. Actual integers give finite support. There is no promise
about arbitrary input streams, and residue rows are insufficient here.

## What forces the choice of steps?

At one fixed d let an instruction be a total function of the nonnegative
multiplicity n. It changes n by exactly c in either direction, for a
fixed positive c, and leaves every other multiplicity unchanged.
There is no hidden state. Require two executions to restore the input.

**Uniqueness.** Each residue class modulo c is a one-way infinite path.
Its endpoint has only one possible partner. Pair those two, then the
next two, and continue. Thus the instruction is forced to be

$$T_c(n)=n+c(-1)^{\lfloor n/c\rfloor}.$$

**Commutation.** For $a<b$, the two instructions commute on all inputs
if and only if $2a$ divides b. To see necessity, compare the two signed
increments in each order. A change in the sign of the a-step would
produce a discrepancy of magnitude 2a. The b-step can compensate only
by 0 or 2b, so neither sign may change. In particular the a-pairs cannot
cross the first boundary at b, where the b-sign changes. The a-pairs
join corresponding positions in adjacent runs of length a. Every internal
cut in a group of 2a consecutive positions beginning at a multiple of 2a
crosses at least one such pair. Hence b is a multiple of 2a. Conversely,
in that case the a-step stays within each b-run and the b-step preserves
the a-sign. The two edits therefore commute.

**Reachability.** Suppose the family commutes and every multiplicity
can be reached from zero. Sort the distinct steps. Every later step is
a multiple of twice every earlier one. In a word, cancel repeated pairs
and execute the remaining steps in decreasing order. Each then moves
upwards, since the accumulated value is divisible by twice the next
step. Reachable numbers are precisely the finite subset sums.
The first step must be 1. If the list starts with 1, 2, … through
$2^{j-1}$, these can reach at most $2^j-1$. The next step is a multiple
of $2^j$, so to reach $2^j$ it must equal $2^j$. Conversely powers of
two suffice. For a target shape of finite support the minimum number
of these instructions from empty is the sum of the numbers of ones
in the binary expansions of its multiplicities. This is a word-length
statement, not a cost bound for SK reduction.

This derivation starts with unrestricted positive step lengths. It does
not prescribe a binary representation for natural numbers. The counts
and steps in the implementation are Church iterators. For background
on unique additive representations see [Nathanson's account of de Bruijn's
theorem](https://arxiv.org/abs/1301.6208). The argument above is direct
and no priority claim is made.

## Implementing the forced edit from coefficients alone

`Block d` multiplies a stream by $1+x^d$. A tempting decision rule reads
the coefficient at d as $m_d$. For two size-1 blocks the stream starts
1,2,1, yet $m_2=0$. The local step-1 test tries to remove a nonexistent
size-2 block. Its truncated subtraction gives 0 at position 2 where
insertion should give 2. This control is rejected.

Instead, `Undo d t` computes a stream u by the guarded recursion

$$u_j=t_j-u_{j-d},\qquad u_i=0\text{ for }i<0.$$

If a block is present, u is its exact quotient and every subtraction is
nonnegative. The implementation uses truncated subtraction only under
this promise. Each recursive demand moves back by d. Undo on a stream
without the required block has no specified meaning.

On a working copy remove smaller sizes in increasing order. At stage i
all remaining factors have size at least i, so the coefficient at i is
exactly $m_i$. Iterate `Undo i` that many times. The SK expression
`Count d t` performs d−1 such stages and reads position d. It never
requires the total length or an end marker.

Finally divide that count by c and use its quotient to iterate Boolean
negation starting at true. The result chooses c insertions or c removals
on the **original** stream. Odd quotient implies at least c copies, so
removal is safe. Applying the very same closed term a second time reverses
the edit. Different sizes commute because Count isolates the requested
multiplicity regardless of changes to other sizes.

In simplified SK notation with brackets expanded by abstraction,

```text
Undo d t     = Diff t (d Pad (Undo d t))
Peel d t     = (At d t) (Undo d) t
Advance h d t = h (Next d) (Peel d t)
Count d t    = (Pred d) Advance At 1 t
Edit d c v t = c ((Quot v c) Not True (Block d) (Undo d)) t
Flip d c t   = Edit d c (Count d t) t
```

Here Diff is pointwise truncated subtraction. The code uses self-application
for the guarded equation. Equality refers to stream observations, not
syntactic equality of unreduced expressions. Output j depends on no input
beyond max(j,d). The decision itself needs position d in the worst case:
the empty shape and c size-d blocks agree below d but require opposite
directions. For j below d the output is just the original coefficient,
although this implementation can still evaluate the decision first.

## Evidence

Run `python3 -B research/split_switch.py`. The host checks commutation
for $1\le a\le16$ and $a<b\le32$ over a full joint sign period or until
a counterexample. Two reducers replay 129 entries of once-edited,
twice-edited and reordered streams against separately generated rows,
including trailing zeros. The largest case used 1,085,619 contractions
within the three-million budget. An initial 500,000 limit left a nested
case unknown. The larger replay finished without intermediate decoding.
The browser runs smaller examples. The proof of the infinite laws is
external, and the SK implementation was constructed by hand.
