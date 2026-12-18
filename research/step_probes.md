# Finding the original move with the fewest questions

[General algorithm](step_probes.py) · [SK policy for a family](step_questions.py) · [An unbounded gap with just two questions](step_numerals.md)

We are given a feasible pair $A=F^2,B=F^3$ on a finite labeled set.
The unknown move is one particular F. One question returns **the full
label** $F(x)$ at a point we choose. All costs below count questions,
not bits or SK contractions. Compare a fixed list with a deterministic
policy minimizing worst-case length. Neither receives extra observations.

The first saving occurs on five points. For `A=00001, B=00000` the four
moves are `00013, 00102, 00112, 00113`. Ask $F(4)$. A reply 2 forces
$F(2)=1$, leaving only $F(3)$ to ask. A reply 3 reverses those roles.
Each of positions 2, 3 and 4 can be the sole difference between a pair
of moves. So every fixed list needs all three.

## A family where the answers select whole groups

Use a fixed point 0, a junction 1 going to 0, k targets going to 1,
$k+d$ slots going to those targets, and a nonempty group of $n_i$
sources for each target i. Sources in group i must go to slots going
to i. These constraints are exactly the solutions of the two observed
rows in `layout`. In particular each target needs at least one slot.
Take $k\ge2$ and $d>0$. Sort sizes in decreasing order.

$$
Q_{\rm fixed}=k+d+\sum_i n_i,\qquad
Q_{\rm adaptive}=k+d+\sum_{i=1}^{\min(k,d)}(n_i-1).
$$

Ask one source per group. This identifies k different slots and
their targets. Ask the d unused slots. Only a group named by one of
those answers can still contain a choice. Ask its remaining sources.
When $d=0$ the slots are a permutation and both costs are $k-1$.

[step_questions.py](step_questions.py) compiles the positive-d strategy
into a closed SK term for each layout in the tests. The term accepts a
query operation and a final continuation. In `q x next` the continuation
receives the answer to the single question at x. A predicate tracks the
remaining slots. Remove the slot named by each first answer, then pick
the least remaining slot each time and mark the group it names. Marked
groups select their own follow-up calls. The test oracle logs each
request and reply and passes the reply on. A pure SK evaluator can
recompute an expression for an answer, so the logical transcript length
does not measure physical accesses to the input syntax tree.

For three groups of three and one extra slot there are 288 moves. All
288 SK transcripts match the host policy, with six questions against
thirteen fixed. The largest replay uses 9,752 contractions. With group
sizes 4, 1, 2 and two extra slots, the 4,980 moves take 5 through 9
questions depending on the move, with lengths 5, 6, 8 and 9 observed.
The following theorem supplies lower bounds, including for uneven sizes.

## Exact costs for every feasible pair

Use the [reconstruction notation](missing_step.md). The known part
is $h:Y\to Y$. For $z\in Y$, its children are $C_z=h^{-1}(z)$.
A **leaf** has no children, a **unary vertex** has one, and a
**branching vertex** has at least two. An outsider in $U_z$ is a
slot that must reach z after two steps. Write

$$
m_z=|U_z|,\qquad r_z=|L_z|,\qquad s_z=m_z-r_z.
$$

Here $L_z$ consists of the leaf children. They require distinct direct
slots. A slot can point to a child of z or to an outside point t
that goes to z. The latter t is a spare slot in $U_{h(z)}$ whenever
z is not a leaf.

**Rule.** Sum the following charges over nonleaves z. Ignore a unary
self-loop with just one slot. Its slot cannot point to itself and is
forced to z.

1. If $s_z=0$, charge $\max(0,r_z-1)$ to each policy and stop at z.
2. Otherwise a branching z costs $m_z$ for each policy. A unary z
   costs zero fixed and $r_z$ adaptive **at this stage**. Its remaining
   costs are charged at its parent.
3. For positive slack add all the fixed entries in the table below.
   For the adaptive policy add only the largest $s_z$ weights, or
   all weights if there are fewer.

| Child y of z | Extra fixed | Adaptive weight |
|---|---:|---:|
| Leaf | $m_y$ | $m_y-1$ |
| Unary with $s_y>0$ | $m_y$ | $s_y$ |
| Other | 0 | 0 |

Weights measure how much more can be left to ask when an extra
slot at z points to y. A unary z with positive slack and one leaf
child costs one reverse question at stage 2 and all but one of that
child's sources at stage 3. The fixed policy simply asks those sources.

### Achievability

With zero slack there is a bijection from slots to required leaves.
Ask all but one slot and infer the last. Each leaf's incoming sources
are then forced. With positive slack, an adaptive policy asks one
source for every required leaf. Its answer identifies a slot and fixes
that slot's arrow. With a branching z, query the remaining slots and
mark the children they name. At most $s_z$ distinct children are
marked. For a unary z allow its only child as a possible mark without
any test. All bounds still hold.

A leaf without a mark has only its identified destination. For a marked
leaf query the remaining sources. A unary child y without a mark has
only its unique inside child as a destination for its slots. With a
mark, query its slots except the $r_y$ already identified. Tight
matchings remain forced even when marked. This reasoning uses the
possibility of a mark from a unary parent, so it also handles cycles
without a choice of starting vertex. A unary self-loop with two or
more slots can send one to another. Its own weight covers all of them.

The fixed policy asks every slot at a branching vertex with slack,
every leaf source with a parent having slack, and all slots at each
unary vertex with positive slack whose parent has slack, subject to
the self-loop exception. It uses the same tight matching rule. All
these positions are known before receiving a reply.

### Why fewer questions cannot suffice

It helps to begin with completions in which every slot at a nonleaf
goes directly to an inside child. All leaf sources use one distinguished
slot per leaf. These choices can be made simultaneously around cycles.

**Fixed lists.** At a branching vertex with slack, any specified slot
can be left unused by the leaf sources, then pointed at either of
two children. With a spare slot at the parent of a leaf, duplicate
its direct slot and change just one source. For a unary vertex with
its own slack and a spare at its parent, keep a parent slot going to
the vertex. Any one specified free slot can now point there instead
of to the single inside child. Choose the distinguished slot of any
leaf child elsewhere. For a unary self-loop use another slot as the
parent slot. Each construction differs at exactly one position, so
that position must be asked in advance.

**Adaptive lists.** The following adversary can be played independently
at each branching vertex with slack. Consider queries to its slots
and to the sources of its leaf children together.

* Match a previously unmatched leaf to a fresh slot when one of its
  sources is first queried. When a fresh slot is queried and there
  are unmatched leaves, assign it one of them. Further source queries
  for a matched leaf always return its first slot. The first $r_z$
  matches each require a query. While a leaf is unmatched, at least
  two slots remain to which it can be matched.
* Assign the other $s_z$ slots directly to children realizing the
  largest weights, with arbitrary repetitions if necessary. Every
  such slot must be queried. Otherwise its arrow alone can change
  to a different inside child. This does not disturb any reply since
  leaf sources only use first slots and all nonleaf slots point inside.
* For each selected leaf, all its sources must be queried since a
  second destination exists. Beyond the possible first match these
  cost at least $m_y-1$ more. For each selected unary child y, its
  slots can switch individually to the parent slot pointing at y,
  except for the one reserved for a leaf child if present. This gives
  at least $s_y$ more questions. These alternatives are needed only
  one at a time.

At unary vertices take every slot directly to the sole child, so the
child always gets the indicated opportunity if there is slack. When
the child is a leaf and there is slack, all its sources have at least
two choices, accounting for the reverse question and the weight.
When the vertex itself can use an outside destination, all except
its reserved slots can switch individually, as above. These charges
refer to disjoint positions or to distinct first matches and remaining
questions. Earlier speculative questions count toward the same bounds.

Finally a tight matching of size r gives forward and inverse questions
about one permutation. Each answer can fix at most one new match
against an adversary leaving the remaining bijection arbitrary. Until
$r-1$ matches are fixed, two unused assignments may be swapped.
The all-direct construction keeps other replies independent of this
permutation. This completes the lower bounds.

## Reproduction

`python3 -B research/step_questions.py` checks selected layouts and
SK traces. `python3 -B research/step_probes.py --seven` groups all
labeled actions through seven states by their two observed rows.
It recovers every action by both policies. It also compares both
formulas with independent minimum hitting sets of pairwise differences
and worst-case decision trees over the full answer sets. At five, six
and seven states the adaptive strategy saves questions on 60 of 1,785,
1,020 of 22,866 and 20,370 of 345,541 feasible pairs respectively.
The policy for arbitrary input graphs is a host algorithm. The
[unbounded family](step_numerals.md) has a single SK reader for all sizes.
