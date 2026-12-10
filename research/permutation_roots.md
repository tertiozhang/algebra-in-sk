# Square roots of an action and the cost of respecting names

[Beginner lesson](../book/en/natural-numbers.md#can-two-identical-steps-make-one-move) · [Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/half-steps) · [Construction and checks](permutation_roots.py)

Let T permute a finite set X. We seek a deterministic R with R²(x) = T(x) for all original x. We distinguish three questions. Does a root exist on X? How many new states suffice if the first step may leave X? What changes if the construction must respect every renaming of X?

Write m(d) for the number of d-cycles of T, including one-cycles. The minimum number of **additional** states is

| Requirement | Minimum |
| --- | --- |
| A root may be chosen using the labels | Sum of d over even d with m(d) odd |
| The choice must respect every renaming | Sum of d·m(d) over all even d |

Only the second step is prescribed on X. Extra states carry no prescribed action. If the first step must also stay in X, extra states cannot help. The two minima answer different questions even when both original and enlarged actions are permutations.

## Finding all roots on the original set

If R² is a permutation on X then R is injective, hence bijective on this finite set. Squaring an odd cycle of R visits every other letter until all letters are visited, giving one cycle of the same length. Squaring a cycle of length 2d splits it into two d-cycles. In particular **each even length in T must occur an even number of times**.

These are all the constraints. Group the cycles of T by length d.

* A single odd d-cycle can stand alone. Advance (d+1)/2 places on it. Twice this distance is d+1, equivalent to one place. This is the only root preserving that cycle, since R commutes with T and its image of one point fixes all the rest.
* Pair two cycles of length d, whether odd or even. Alternate their letters in their given cyclic orders. With the starting letter on the first cycle fixed there are d offsets for the second. These are exactly the 2d-cycles squaring to the prescribed pair.

This construction specializes [Leaños, Moreno and Rivera-Martínez, *On the number of mth roots of permutations*, Theorems 1 and 3](https://arxiv.org/pdf/1005.1531#page=7). Our implementation chooses the first remaining cycle, then a legal singleton or a partner and an offset. Every root fixes those choices uniquely, so the recursion has no duplicates. An unmatched even length rules out the whole branch before any SK program is compiled.

For m cycles of one length d let C_d(m) count the choices. Taking the first cycle out alone or with a partner gives

```text
C_d(0) = 1
C_d(1) = d mod 2
C_d(m) = (d mod 2) C_d(m−1) + (m−1)d C_d(m−2).
```

Multiply the counts for distinct lengths. For ten disjoint swaps the count is 10! / 5! = 30,240. Computing the count needs no list of the 20! possible permutations. Listing all roots can still be expensive.

## Why the first minimum is exact

Suppose R acts on a larger set Y and R² restricted to X is T. We allow R to be an arbitrary function on the new states. Each old x of period d satisfies R²ᵈ(x) = x, so it still belongs to a cycle of R. A cycle of R² meeting X lies entirely in X, since iterating T never leaves X.

An old even d-cycle must therefore be paired under R with another entire d-cycle of R². If there are an odd number of old d-cycles, at least one partner lies wholly outside X. Different lengths cannot share a partner. This proves the lower bound. Add exactly one new d-cycle for each such length and interleave as above. This realizes the bound.

## Choosing a root without a preferred labeling

On X itself the requirement is

```text
R(a T a⁻¹) = a R(T) a⁻¹
```

for every bijection a renaming the letters. On an enlarged set, a must extend to a bijection between the two enlarged sets intertwining the chosen roots. In particular, every symmetry of T must extend to a symmetry of its chosen R. The construction below extends renamings consistently with composition.

Consider T = (A B)(C D). Its only roots are (A C B D) and (A D B C). Exchanging the names A and B preserves T and exchanges the two roots. Neither can be selected from T alone while respecting this symmetry. Returning the **set** of both roots respects it perfectly.

More generally, rotate a single even cycle C of T by one place, leaving every other old point fixed. This is a symmetry of T. If R paired C with another old cycle, R would send x and its successor on C to distinct points fixed by that symmetry. Commutation would force those two images to coincide. This remains a contradiction even when the renaming is allowed to permute new states. Thus **every** even cycle needs its own new partner.

For the matching upper bound, give each point x on an even cycle its own new copy x′. Send x to x′ and x′ to T(x). Extend a by sending x′ to a(x)′. On odd cycles use the indicated power of T. Every choice commutes with renaming. Consequently a label-independent root exists on the original set exactly when every cycle is odd. This states existence of a consistent choice, without asserting uniqueness.

## A single SK term that takes an action as input

The numeral `2 = S B I` satisfies `2 R x →* R (R x)`. On two copies of any state space we have a uniform construction, even for noninvertible actions.

```text
L    := K
Rgt  := K I
Pair := [abh] h a b
Half := [fp] p ([bx] b (Pair Rgt x) (Pair L (f x)))

Half F (Pair L x)   ⇒ Pair Rgt x
Half F (Pair Rgt x) ⇒ Pair L (F x)
```

Here ⇒ denotes the observed pair. Twice restores each tag and applies F once. This is a square root of the action that applies F separately on each copy. It makes no claim about a root on the original state space. Copying just the even cycles yields the second minimum for permutations. The uniform two-copy construction needs no knowledge of cycles.

## What the experiments check

The cycle criterion and examples are chosen by hand. Python generates the abstract roots, then compiles a permutation p into a closed SK term routing fresh arguments to a collector h in order p(1), …, p(n). Equality means the same labeled output slots. No claim is made about syntactic equality of different terms. The 69-leaf `Half` works directly on tagged inputs. Neither the cycle search nor the optimization of added states is performed inside that term.

Run `python3 -B research/permutation_roots.py`. An independent exhaustive oracle groups permutations by their squares for sizes 1 through 7. Among 5,913 targets, 2,237 have a root and 1,859 admit a choice respecting all renamings without extra states. The construction on copies is checked under 34,406 adjacent label swaps. Two SK reducers check all 873 roots through size 6, their squares, the displayed extensions and both open tag equations. For functions on at most five states the program also checks 2,324 restrictions of squares to an initial segment on which they act as permutations. These finite checks complement the proofs. We make no claim of priority for the deductions about extra states or the symmetry requirement.

Run `node research/check_symbols.js` for the 17 original-set roots in the six examples, two minimal extensions, the exchange of the two roots by conjugation and both tag equations. The demonstration compiler has 23 single-character labels and uses at most 12. The arithmetic count is independent of that alphabet. The observation budget is 500,000 contractions per term. Exhaustion is unknown.
