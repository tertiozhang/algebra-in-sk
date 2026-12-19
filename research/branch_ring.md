# Closing a ring of prime pairs with two SK calls

[Lesson 81](../book/en/primes.md#branch-ring) · [Change the ring](https://tertiozhang.github.io/algebra-in-sk/#numbers/branch-ring) · [Reproduction](branch_ring.py)

Take distinct products of two different primes as divisibility rules.
Join the corresponding primes by an edge. Suppose this graph is connected
with exactly one cycle. We want the inclusion-exclusion coefficient
$c_M$ of the multiples of the full LCM in the union of the lists.

**Example.** Start with 6, 15, 35 and 14 around the square 2, 3, 5, 7.
Add 22, 65 and 221. Moving the path $5,13,17$ to $3,13,17$ replaces
65 by 39. Both LCMs are 510510. The numbers of subsets with that LCM
at sizes 4, 5, 6, 7 change from $(3,8,5,1)$ to $(4,8,5,1)$, with
none at smaller sizes. Thus $-3+8-5+1=1$ becomes $-4+8-5+1=0$.
The number itself still satisfies all seven rules.

## A chain as an operator

Delete the cycle edges. At each cycle vertex retain its rooted tree,
possibly just a point. In cyclic order let their [states](tree_states.md)
be $s_1,\ldots,s_k$, with $k\ge3$. For state $s=(a,b)$ let

$$
H_s(z)=\operatorname{Graft}(s,z),\qquad
H_s=\begin{pmatrix}-a&a\\-b&0\end{pmatrix},\qquad
H=H_{s_1}\cdots H_{s_k}.
$$

The order means the last operator acts first. The two columns of $H$
are its values on F and E respectively. **The closed coefficient is**

$$
c_M=-\operatorname{tr}H=-[H(F)]_1-[H(E)]_2.
$$

For BACA those two outputs are G and B, giving $-0-(-1)=1$.
For BCAA they are B and G, giving zero. An open rooted chain can
lose vital information. AAA and ABC both give C as trees rooted at the
first point, yet closing them gives $-2$ and $-1$. Remembering how
a chain acts on an input solves precisely this problem.

### Why the trace has a minus sign

Let $J(G)$ sum $(-1)^{|I|}$ over independent vertex sets. The
[coverage argument](edge_bound.md) gives $c_M=(-1)^{N+1}J(G)$
for $N$ vertices. For a component $T$ with $n$ vertices and root $r$,
write $u=J(T-r)$ and $v=J(T-N[r])$. The signed state is
$(a,b)=(-1)^{n+1}(u,v)$. Use the matrix

$$L_T=\begin{pmatrix}u&u\\-v&0\end{pmatrix}.$$

Rows indicate whether this root is skipped or taken. Columns give
the next root's choice. Taking both is forbidden. The trace of the
product sums exactly the compatible cyclic choices with their weights,
so it equals $J(G)$. With $Q=\operatorname{diag}(1,-1)$, we have
$H_s=(-1)^n QL_T Q$. The inner copies of $Q$ cancel. The trace is
therefore $(-1)^N J(G)$, proving the formula.

The general cyclomatic bound already gives magnitude at most two
here. See Levit and Mandrescu, [The independence polynomial of a
graph at −1, Section 3](https://arxiv.org/pdf/0904.4819#page=10).
The rooted bookkeeping follows Cutler and Kahl, [A note on the values
of independence polynomials at −1, pp. 2–3](https://arxiv.org/pdf/1410.7726#page=2).
We derive the remaining statements for this particular observation
and encoding without claiming priority.

## Exactly what must survive a cut?

Write $R=H_A$ and $P=\operatorname{diag}(1,0)$. The [25 context
maps](tree_states.md) are $0$, $\pm R^i$ and $\pm R^i P R^j$ for
$0\le i,j<3$. All occur even in chains of this form. Indeed
$H_D=-R$, $H_F=PR$ and $R^3=I$, so all generators occur. We may
pad any chain by AAA without changing its action.

For any two segments, equality of maps implies equal coefficients
under every completion. Conversely, finish the segment by one of
the words empty, A, B or AB, padding each by AAA to ensure a simple
cycle. These four tests distinguish the maps. For a matrix with rows
$(p,q)$ and $(r,s)$ the **negatives** of the observed coefficients
are respectively

$$p+s,\quad -p-q+r,\quad q,\quad p.$$

Thus all four entries are recoverable. Any summary that works for
arbitrary segment lengths and arbitrary completions needs at least
25 values. This counts what the summary must distinguish, independent
of how it is stored.

Two calls to an unknown segment operator suffice even to reconstruct
it. One call on a seven-state input cannot always determine its
closed coefficient. For any input choose a projection $R^i P R^{-i}$
killing that direction. Such a projection exists because the three
rotated kernels exhaust the directions. For G any projection works.
Its output agrees with the zero operator at that input, yet the traces
are one and zero. This lower bound assumes access only through tree
inputs. It does not restrict reading the program or using other SK
representations.

## When is the magnitude two?

A or D gives $R$ or $-R$. With only these states the coefficient is
$(-1)^{\#D}$ times $-2$ when $3\mid k$, and times $+1$ otherwise.
Any G forces zero. Any B, C, E or F makes the product have rank at
most one. The nonzero rank-one maps have trace
$\pm\operatorname{tr}(P R^{i+j})$ in $\{0,1,-1\}$, proving
necessity too. In particular attaching a single leaf to a bare
triangle prevents doubling, but a whole attached tree of type D
reverses the sign without reducing the magnitude.

## Counting all nonzero coefficients without listing the words

Count **ordered state strings**, with a chosen starting point and
orientation. This weights neither prime assignments nor unlabelled
graph shapes. Put $t_0=3,t_1=1,t_2=5$ and
$t_k=t_{k-1}+2t_{k-2}+4t_{k-3}$. The number of nonzero coefficients is

$$2^k\big(t_k+1-3[3\mid k]\big).$$

Of these, $2^k[3\mid k]$ have magnitude two. Each nonzero magnitude
splits evenly between signs by negating the first state.

**Derivation.** Drop G and identify opposite signs, leaving A, B, C.
Each word now has $2^k$ lifts. Trace one input direction through the
chain, discarding transitions to G. Counting the three possible
letters gives the following matrix, with input columns and output rows.

$$W=\begin{pmatrix}0&0&1\\2&0&1\\0&2&1\end{pmatrix}.$$

The trace of $W^k$ counts words with a marked direction that returns
to itself. The characteristic polynomial is $x^3-x^2-2x-4$, giving
the stated recurrence. For a nonzero rank-one product the only
possible returning direction is its image line. It returns exactly
when that line is outside the kernel, equivalently when the trace is
nonzero. The zero product contributes nothing. The single unsigned
word consisting entirely of A always has nonzero coefficient but
contributes three returning directions when $3\mid k$ and zero
otherwise. Correcting that one word proves the count.

For example, at length six the 117649 words give 102865 zeros,
14720 values of magnitude one and 64 of magnitude two.

## What the program checks

`python3 -B research/branch_ring.py` closes the finite set of
transformations under appending one letter. It checks the 25
signatures and compares the recurrence with propagation of exact
word counts up to length 30. It also checks the two arithmetic
examples by merging actual LCMs.

The host builds the chain by composing partial applications of the
existing SK graft. The closed SK term `RingClose` applies the chain
twice, projects the entries and computes the signed result. A
nine-position dial reads it without ambiguity by the magnitude bound.
For all 19551 strings of lengths three through five the SK result
agrees with the trace and with the graph recurrence on explicit tree
representatives. The maximum was 1573 contractions at a budget of
50000, with no unknowns. The proofs for arbitrary lengths are external
mathematical arguments. The construction and counting rule were
chosen by hand. The finite closure search finds representatives.
