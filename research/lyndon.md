# When do two word operations become one?

[Run the experiment](lyndon.py) · [Try the two tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/lyndon)

The letters in this experiment are the **actual closed terms K and S**.
A word is an ordered list of these letters, encoded as a fold. The word
`KKS` has three entries. Applying `K K S` instead would immediately lose S.
We distinguish lists by reading their letters **and their block boundaries**.

## From a circle to a factor

Order words lexicographically with K before S and a proper prefix before
its extension. A Lyndon word is a nonempty word strictly smaller than each
of its rotations through 1 to length−1 places. These are the least cuts of
circles with no nontrivial rotational symmetry.

We reconstruct the Chen–Fox–Lyndon factorization. See [Chen, Fox and Lyndon,
Theorem 1.4](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/fox4.pdf#page=5)
for equivalent descriptions of the factors and [*Left Lyndon tree
construction*, p. 14](https://arxiv.org/pdf/2011.12742#page=14) for the
ordered factorization. The operator tests below are derived directly for
the specified insertion operation. No priority claim is intended.

A useful equivalent definition requires w to be smaller than each proper
nonempty suffix b. For w = ab, this implies w < ba by a first differing
letter. Conversely suppose w is strictly least among its rotations. If
b < w without being a prefix, then ba < w. If b is a prefix, write
w = bc = ab. The rotation ba exceeds bc, so c < a. Since c and a have
equal length, cb < ab, another contradiction.

**Lemma.** If x < y and y is Lyndon, then xy < y. A first differing letter
settles it unless y = xz. In that case y < z by the suffix test, so xy < xz.

If both x and y are Lyndon and x < y, then xy is Lyndon. A suffix beginning
in y is at least y, hence greater than xy. A suffix beginning strictly
inside x starts with a proper suffix of x, greater than x at a differing
letter, so it too exceeds xy.

Start with individual letters. Merge any adjacent pair that rises strictly.
Every block stays Lyndon and every merge removes a boundary. At termination
the factors are nonincreasing. The last factor must be the least nonempty
suffix of the whole word. A suffix starting on a factor boundary begins
with a factor at least as large as the last, and a suffix starting inside
one begins with a strictly larger fragment. Removing the forced last
factor and repeating proves uniqueness, independently of merge order.
Equality must leave the boundary intact. For example `KS | KS` represents a
circle with a half-turn symmetry if joined.

## Two different universal tests

For **any** nonempty word u define P(u) on a finite list of nonempty blocks.
Start with u on the left. While the next block is strictly larger than the
current word, absorb it on the right. Stop at the first failed comparison.
For arbitrary u this operation need not produce Lyndon blocks.

We ask whether `P(u)(P(v)(r)) = P(uv)(r)` for every allowed input r.
Here uv is concatenation. Outputs are compared literally, even when they
lie outside the input class.

| Allowed inputs | Necessary and sufficient | A single decisive input |
|---|---|---|
| Nonincreasing lists of Lyndon words | u < v | the empty list |
| All lists of nonempty words | uv < v | one block containing uv |

**First row.** The empty list requires u < v, otherwise the left side
retains two blocks. Suppose u < v. Follow P(v) while its growing word b
absorbs a block t. We have u < b < t since b begins with v. The lemma
gives ut < t because t is Lyndon. Thus ub < ut < t, and P(uv) can make
the same absorption. When P(v) stops, P(u) first absorbs b, reaching
exactly the state of P(uv) with the same unread tail. This proof only
needs Lyndon blocks, even without sorting.

**Second row.** If uv < v, the comparison is decided at a differing letter
since uv is longer. Consequently ub < b for every extension b of v,
including v itself. Also u < v. The two runs synchronize as above because
ub < b < t now holds with no restriction on t.

Conversely if uv > v, try the one-block list [uv]. The single push leaves
[uv, uv] because equal blocks never merge. On the other side P(v) eats
the existing block. P(u) then either makes one block or leaves first
block u, strictly shorter than uv. Both outcomes disagree. Equality uv = v
is impossible. Thus a single *computed input* detects every failure in
this domain. No search over list lengths is necessary.

For u = K and v = KK, the empty test succeeds. On [K, K, K] both outputs
are [KKK, K, K, K]. On [KKK] they are [KKKKKK] and [KKK, KKK]. Erasing
boundaries would hide the difference. This is a test of extending the
**input** domain. The block KK itself is not Lyndon. If v is Lyndon the
lemma makes the two criteria equivalent.

## How a word becomes an SK operation

Brackets use [bracket abstraction](clock_bit.py). The following names
denote closed terms after substitution. Lower-case letters denote bound
arguments. The comparison reads one letter using the two SK rules.

```text
I      = S K K
T      = K
F      = K I
Tag    = [a] a K I K I
Tag K  →* K
Tag S  →* K I

Empty  = F
One    = [a c] c a
Cat    = [u v c z] u c (v c z)
Nil    = K
Cons   = [h t n c] c h t

Cmp    = [a b p] Tag a (Tag b p T) (Tag b F p)
More   = [r] r F ([b t] T)
Next   = [a g r] r F ([b t] Cmp a b (g t))
LT     = [u v] u Next More (v Cons Nil)
Safe   = [d u v] LT (d u (Cat u v)) v

Loop   = [g u r] r (Cons u Nil)
           ([v t] LT u v (g g (Cat u v) t) (Cons u (Cons v t)))
Push   = Loop Loop
Step   = [a] Push (One a)
Act    = [w] w Step
```

`Safe` has 240 S/K leaves. Pass K to certify a rewrite on factored
inputs or K I for unrestricted inputs. It returns the selector T or F,
so the decision can itself choose a continuation. The theorem above
justifies the test. The term does not enumerate possible input lists.

A word takes a combining function and a base. A stack instead chooses
between an empty case and a head/tail handler. LT folds the left word
into a consumer of the right stack. Tied letters continue with the rest.
The recursive call in Loop runs only when it consumes a block, so it
terminates on finite inputs under leftmost outermost reduction.

`Act (Cat u v) r = Act u (Act v r)` is the fold law, understood by
expanding both sides to the same expression. Thus a word acts on lists
by pushing letters from right to left. On Nil it yields the unique
factorization. More strongly,

> Act w agrees with Push w on **every** finite list of nonempty blocks
> exactly when the nonempty word w is Lyndon.

Necessity follows already on Nil. For sufficiency take any sequence of
legal merges constructing w. At each merge the right block is Lyndon,
so the second universal test permits replacing two actions by one on
arbitrary input. If w has several factors, the same argument gives a
composition of one push per factor. Distinct words remain distinguishable
on Nil by joining the output letters. This is extensional equality under
the stated observations, without claiming equality of raw SK normal forms.

## Verification and cost

The host chooses the representation and compiles the formulas. It supplies
the letters and observes the returned structure on fresh symbols. All
letter tests, comparisons, merges and stack operations in the replay
are SK reductions. The proofs above are external.

- Enumerate all 2,047 binary words through length ten including empty.
  Independently cut only at rotation minima satisfying the order condition.
  Compare all admissible decompositions with the right-to-left algorithm.
- For the 30 nonempty words of length at most four, 435 of 900 ordered
  pairs pass the first rule and 390 pass the second. The host checks
  45 canonical and 931 arbitrary stacks of at most two such blocks, plus
  [uv] even when longer. Failed universal tests stop on a counterexample.
- Safe computes both decisions on each of the 900 pairs. Its 1,800
  observations take at most 683 contractions each. Compare against the
  two inequalities and check the single decisive inputs independently.
- Replay all 225 ordered comparisons through length three, both letter
  probes and 475 stack results. These include all words through length
  seven and both operations on three inputs for all 36 pairs of blocks
  through length two. Each observation has a 500,000-step limit.
  Exhaustion would be unknown. No observation exhausted it.
- For w = KKSKS on the unevaluated tail Act(KSKS) Nil, replacing Act w
  by Push w lowers the measured cost from 4,866 to 2,343 contractions.
  For w = K on the same tail it increases from 2,166 to 2,180.
  These counts include reading both list levels and exclude finding or
  certifying w. One fewer operation in a formula need not save SK steps.
