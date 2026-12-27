# Solving several SK equations with holes

Can we recover both inputs of a single expression? Ask for a constructor `G`
and two projections `F` and `H` without specifying how to encode a pair.

```sh
python3 -B research/synthesize.py F,G,H 'F(G(x,y))=x' 'H(G(x,y))=y' --all --trace
python3 -B research/synthesize.py k 'k=K' --body 1 --all
python3 -B research/check_equation_holes.py
```

## What a name means

When each unknown already has a specified open action, [classify its possible implementations](action_laws.md) with `synthesize.py --actions`. This separate mode requires pure variable-tree observations. The bounded search below accepts more general equations.

The [parser](equation_terms.py) reads exact source spellings, including Unicode.
It reserves `S` and `K` for combinators. For `F(x)=x` with `F` declared,
we seek one `F` that works for every `x`.

| Role | Example | Meaning |
|---|---|---|
| Unknown operator (`Unknown`) | `F` | A closed SK term to find. One binding serves every equation. |
| Free variable (`Free`) | `x` | An arbitrary input. The law must hold for every substitution. |
| Hole (`Hole`) | `□` | An unfinished part of a candidate. The full system determines how much of it must be specified. Copies at the same operator and tree path share a filling. |

For `F = S K □`, the path `F x → K x (□ x) → x` proves `F(x)=x` for
every filling. Specifying only part of the tree suffices here.

**Leaving a hole open** does not establish that **every filling works**.
For `F = K □`, both sides of `F(x)=F(y)` reduce to the same hole.
Add `F(x)=K` and the filling must be convertible to `K`. Filling it with
`K` works and `S` fails. A budget cutoff leaves the question open.
The [regression test](check_equation_holes.py) checks both laws.

Only an `Unknown` looks up a binding. Literal combinators become kernel atoms
when the equation is instantiated. A second substitution cannot capture them.

In the second command, replacing `k` with `S` gives `S = K`. The previous parser
could replace both sides and accept `S = S`. Of the five candidates at this
bound, only `K` works. A separate query `F(k)=k` with only `F` declared keeps
`k` free. In the Python API, use `parse` or construct typed nodes directly.
Raw kernel strings are no longer variable names for `subst`.

## Parentheses and the candidate domain

`F(x,y)` and `F(x)(y)` both mean `((F x) y)`. For each unknown the
[parser](equation_terms.py) counts consecutive arguments on the application
tree and takes the largest count across both sides of all equations. A nested
argument starts a new count. For example `F(G(a)(b))(c,d)` contributes three
arguments for F and two for G. A bare use contributes zero.

This count plus `--extra` bounds the number of parameters of the bodies
to try. It does not impose an arity restriction on SK reduction. Both commands
below now visit the same domain of eight candidates and find `F = K I`.

```sh
python3 -B research/synthesize.py F 'F(x,y)=y' --body 1 --extra 0 --all
python3 -B research/synthesize.py F 'F(x)(y)=y' --body 1 --extra 0 --all
```

At revision `7c17858` the second spelling led to five candidates and no
solution. Recheck negative results that depended on consecutive argument
groups. The larger corrected domain can take longer to exhaust.

## A contradiction before any operator is complete

Suppose `F = S K □₁` and `H = S K □₂`. The two holes can differ.
For every filling, `S K □ t → K t (□ t) → t`. Four contractions leave

```text
G x y = x
G x y = y
```

The left sides share the same unfinished `G`. By confluence, one term cannot
reduce to the distinct normal forms `x` and `y`. With `--strategy holes`,
the trace shows this conflict for 5 × 430 × 5 assignments at once.
A different search order can encounter smaller pieces of the same family.

[The search](equation_holes.py) also compares terms whose heads can no longer
change, including free heads and underapplied combinators. Their heads and
argument counts must agree, and corresponding arguments must be convertible.
A free head must occur somewhere on the opposite side because closed fillings
cannot introduce a missing free atom. An unknown head can discard arguments,
so equating its applications does **not** imply argument equality.
Every partial contraction survives substitution, even if the resulting
reduction path would no longer be leftmost.

## What adapts

The [solver](synthesize.py) still generates individual domains first. By default
it abstracts bodies of up to three leaves with a parameter count from zero
through the largest explicit argument count plus one. It keeps distinct compiled trees. Each search
state represents a product of subsets. A mask indexes whole trees for one
operator, preserving correlations between sibling subtrees. Splitting an exposed
hole by `S`, `K` or application partitions that subset exactly. Duplicating a
hole with `S` keeps the same path in both copies.

- `enumerate` binds one complete operator at a time and checks ready equations.
- `holes` reduces unfinished equations in input order. It favors the most
  requested head hole, breaking ties by the smaller remaining domain.
- `adaptive` also ranks unfinished equations by previous rejections per unit of
  work. It occasionally tries the two leading holes one split ahead, comparing
  the number of assignments ruled out divided by the sum of child count and
  newly charged reduction steps. After an
  unhelpful comparison the interval doubles up to 16 opportunities. A switch
  resets it. The trace shows the first switch. Trials can populate caches.
  Actual pruning always requires a fresh constraint check on the chosen branch.

A queue uses the smallest remaining candidate ranks to retain the original
solution order. The default stops after two solutions. `--all` exhausts the
bounded search. The policy can change work and the number of unresolved
branches. It never certifies an answer. Every required equation must have a
common reduct once its operators are fixed. The default is 64 steps per side.
Use `--max-steps` for a second attempt on inconclusive concrete checks.
A cutoff alone cannot refute a law.

## Reproducing the comparison

Run each row with `--all`, changing `--strategy` as above.

| Query | Strategy | Partial SK steps | Concrete law checks | Solutions | Unresolved assignments |
|---|---|---:|---:|---:|---:|
| Pair | enumerate | 0 | 88,335 | 2 | 48,773 |
| Pair | holes | 6,557 | 50 | 2 | 0 |
| Pair | adaptive | 6,748 | 50 | 2 | 0 |
| Swap | holes | 18,640 | 180 | 85 | 0 |
| Swap | adaptive | 9,191 | 181 | 85 | 0 |

```sh
python3 -B research/synthesize.py F,G 'F(G(x,y),G(y,x))=x' 'G(x,x)=x' --all
```

Partial steps sum path lengths on partial equation cache misses, including
lookahead. Concrete checks count distinct combinations of one equation and
its bound dependencies. Neither count measures wall time. For each run,
`product = excluded + unresolved + solutions + unvisited`. An unresolved
assignment stopped at an inconclusive check and may violate another law.

The [independent control](check_equation_holes.py) uses the same domains and
a separate [uppercase reducer](transfer/terms.py). It normalizes all 430
expressions `G x y`. Only 115 retain both free symbols. All 115 × 195
applications of a possible projection to those results normalize. Joining
the successful first and second projections for each `G` recovers exactly
the same two triples. The test also replays each witness step by step.
This completeness check applies to this finite domain. See the
[research log](../研究日志.md#adaptive-equation-holes) for timings and limits.

## After an inconclusive check

```sh
python3 -B research/synthesize.py J,E,D 'J(E,f)=E' 'J(D(x),f)=f(x)' --body 2 --extra 2 --all --refine-unknown
```

`--extra` allows that many parameters beyond the observed arity before bracket abstraction. The optional `--refine-unknown` (`refine_unknown=True` in Python) preserves the certificate requirement. It keeps checking other equations after an inconclusive comparison. A single genuine contradiction rejects the joint assignment. An unresolved comparison can never qualify it. Without this flag, historical traversal and stopping conventions are retained.

Three sufficient disproofs are available after the ordinary comparison of instantiated equations runs out of steps.

* Different rigid heads or different argument counts under matching rigid heads cannot meet. Here a free variable is rigid, as are K with fewer than two arguments and S with fewer than three. The test can descend through these heads.
* A free input visible through such heads must survive. If the opposite expression has **some** reduct without that input, the sides cannot meet by confluence. For each input separately, we can witness absence either in the last observed reduct or by reducing the two children independently until both lack the input. This also handles a parent that keeps duplicating a child. The approximated support need not itself be a single observed tree.
* Write `I = S K K` and `Δ = S I I`. Consider wrappers `C ::= Δ | I C | K C u`, with arbitrary u. This class is closed under reduction, including `I C → K C (K C)`. With C₁ and C₂ in the class, `C₁ C₂` with any further arguments always retains a prefix of this kind. The only new contraction across the boundary is `Δ C₂ → I C₂ (I C₂)`. Thus it cannot meet an opposing rigid head. Look only along the function spine. For instance `K x (Δ Δ)` safely returns x.

In the ordered pair example above, complete-candidate enumeration with refinement leaves zero unresolved assignments out of 16,350,750 and certifies the same two answers. Seven individual checks remained inconclusive, but other constraints eliminated their assignments. See [the two-slot experiment](alternating_zeros.md) for another example. These tests do not decide arbitrary SK convertibility.

## Identity actions

```sh
python3 -B research/synthesize.py A,B,C,D 'A(B(C(x)))=x' 'B(C(D(x)))=x' --infer-units
python3 -B research/check_equation_units.py --bench
```

`--infer-units` (`infer_units=True`) is optional. For implications among return laws without any length bound, see the [exact procedure](identity_words.md). The bounded solver can also contain other equations. It still checks every original condition.

**Propagate in both directions.** On chains of unary unknowns ending at the same free input, a word whose letters all have right inverses has a right inverse. If another word equals it, that word's first letter has a right inverse too. Dually infer a left inverse for the last letter. Any letter with both acts as identity by the [head argument](action_monoids.md). Strip it from words and repeat. Overlaps of return laws can eliminate entire blocks before this step. Only names proved to act as identity receive the extra domain filter. For every distinct candidate, refute or retain its action on a fresh input. Keep unknowns and all different trees acting as identity. Never replace a bare operator with I.

**Proving a loop.** An inconclusive return law may have a required word left after stripping identity actions. To exclude it we seek a repeated fully supplied head redex. We may first simplify its arguments with a small bounded probe. Count every attempted step. Keep a previous redex only while no head contraction has consumed any following arguments present at that checkpoint. Encountering the same redex now witnesses a reduction from that redex to itself with possibly more trailing arguments, including at least one head contraction.

Why is this conclusive? For any term exposing a weak head in finitely many head steps, arbitrary reductions cannot increase this number. Induct on the number. At a rigid head the claim is immediate. Otherwise any step other than the head contraction reduces an argument. Performing the head contraction next gives a reduct of the original head contractum, possibly copying or dropping the argument step. Apply induction. The head contraction itself strictly decreases the number. Appending arguments cannot reduce the number required to expose the original head. The witnessed repetition would therefore both strictly decrease and not decrease that number, impossible. Merely seeing the same prefix twice would be unsound, as `I I I` illustrates. A timeout without a proof remains unknown.

**Finite control.** For ABC and BCD returning their input the shared BC forces A and D individually, and BC as a block, to be identity actions. At the default size three there are 195 choices per name. Five act as identity. A separate head evaluator checks all 38,025 middle pairs, giving 123 successes, 37,854 head clashes, 41 losses of the free input and seven certified loops. Thus exactly `5 × 123 × 5 = 3,075` solutions. Both traversals recover precisely that set from 1,445,900,625 ordered quadruples. The default traversal leaves 35,490 assignments unresolved. With inference there are zero unresolved, 195 additional unary checks, seven loop probes and 1,265 original law checks. A separate stress test compares 60,402 heads, of which 217 remain unknown.

**Local timings.** Nine interleaved warm runs with trace caches cleared before each solve, full adaptive traversal unless specified, including inference and excluding output formatting. These compare two versions of shared-hole search.

| Return words | Before, ms | After, ms | Ratio |
|---|---:|---:|---:|
| ABC, BCD | 684.29 | 192.10 | 3.56× |
| ABC, BCA, CAB | 49.06 | 6.41 | 7.66× |
| AB, BC | 7.49 | 2.68 | 2.79× |
| ABC, BCA, CAB, size four, first result | 126.60 | 24.77 | 5.11× |

See [the implementation](equation_units.py) and [the controls](check_equation_units.py). Other inputs may gain nothing or pay for unnecessary tests.
