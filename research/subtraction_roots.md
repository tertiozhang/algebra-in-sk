# When can one move implement a subtraction in equal steps?

[Beginner lesson](../book/en/natural-numbers.md#when-one-more-input-rules-out-every-move) · [Run the SK terms](https://tertiozhang.github.io/algebra-in-sk/#numbers/subtract-steps) · [Source and checks](subtraction_roots.py)

Let d and m be positive integers. On the integers from 0 through N, define T(x) = max(0, x − d). We ask for one function R on that same set with Rᵐ = T. Each step has access only to its current input. All functions are allowed, even ones that rearrange the order.

Write d = mq + r with 0 ≤ r < m. A solution exists **exactly when**

```text
r = 0    or    N ≤ 2d − r.
```

Whenever a solution exists, a nondecreasing one suffices. On all natural numbers including zero the criterion is simply m dividing d. A root of the action therefore detects ordinary divisibility, even though the question makes no assumption that the root acts by subtraction.

## Counting what disappears

For a function R on a finite set X, put Xᵢ = Rⁱ(X). These sets are nested. Let bᵢ count points in Xᵢ₋₁ that are absent from Xᵢ. Each point newly lost at step i+1 has a preimage in Xᵢ₋₁, but no preimage in Xᵢ. Distinct lost points need distinct preimages. Thus bᵢ ≥ bᵢ₊₁.

If T = Rᵐ, its losses a₁, a₂, … are consecutive sums of m losses of R. The final entry of a block is at most its average rounded down. Every entry of the next block is at most that final entry. Hence

```text
aⱼ₊₁ ≤ m floor(aⱼ / m).                                      (1)
```

For d = 3, m = 2, N = 6 the image sizes under T are 7 → 4 → 1. The first two smaller steps lose three points in total. The second loses at most one. The following two can lose at most two together, contradicting the required loss of three. No enumeration or assumption on the order of the states enters this argument.

For general d and N ≥ d the first two losses are d and min(d, N − d). If r > 0, (1) forces N ≤ d + mq. For N < d the target is constant zero. A root on all natural numbers would commute with T, hence preserve the unique fixed point 0 and the set of points sent to 0 by T². This set is exactly 0 through 2d, so the finite obstruction applies even to a root allowed to use arbitrarily large natural numbers.

## Constructing the move inside SK

Put a = mq. Compress the r positions just above a, subtract q with saturation, then expand again. We use the book's Church numerals, predecessor P, addition A, multiplication B and quotient–remainder operator Div. Square brackets abbreviate bracket abstraction.

```text
x ∸ y       := y P x
Zero        := [x] x (K (K I)) K
Le          := [xy] Zero (x ∸ y)
Test        := [dmn] Div d m ([qr] Zero r K (Le (n ∸ d) (B m q)))
Pack        := [adx] Le x a x (A a (x ∸ d))
Lift        := [ary] Le y a y (A y r)
Step        := [adqrx] Lift a r ((Pack a d x) ∸ q)
Root        := [dm] Div d m ([qr] Step (B m q) d q r)
```

`Test d m N` selects its first argument if the criterion holds, its second otherwise. Use `Root d m` only after acceptance. Neither term enumerates candidates. The same root works on every allowed prefix for fixed d and m.

Write C = Pack a d and E = Lift a r. In ordinary arithmetic, C(x) = min(x,a) + max(0,x−d), and E(y) is y up to a and y+r above a. We have CE = identity, while EC(x) ≤ x. The move R = E ∘ (∸ q) ∘ C is nondecreasing and never increases its input. In its m-fold composition each internal CE cancels, giving

```text
Rᵐ(x) = E(C(x) ∸ a) = E(x ∸ d).
```

When r = 0, E is the identity. Otherwise N ≤ d+a guarantees x ∸ d ≤ a, so E again leaves the result unchanged. For d = 3 and m = 2 the table on 0 through 5 is (0,0,1,1,2,4). For example 5 → 4 → 2. The failed case N = 6 was excluded by (1) for **every** candidate.

## How far does the loss test go?

It is sufficient for any collection of disjoint finite chains ending at the same fixed point 0, with no other merging. Here aⱼ counts chains of length at least j, counting each nonzero point once. Sort lengths in decreasing order, pad with zeros, and group by m. At level j the first aⱼ places are occupied. Condition (1) says that every group reaching level j+1 was full at level j.

Within each group list the points nearest 0 first, going across the chains, then across the next level, and so on. Send each point to the preceding point of the list, with its first point sent to 0. A point above level one has its parent exactly m places earlier because the preceding level was full. The bottom level reaches 0 within m steps. This proves sufficiency.

With branching, consider two functions listed in input order 0,1,2,3.

```text
G = (0,0,0,1)      losses (2,1)      square root (0,0,1,2)
H = (0,0,1,1)      losses (2,1)      no square root on the four points
```

For H a root must fix 0. Since H(1) = 0 and the only preimages of 0 are 0 and 1, commutation gives R(1) in {0,1}. The choice 1 contradicts R²(1) = 0. Now H(R(2)) = R(H(2)) = 0, so R(2) is also in {0,1}. Neither choice reaches 1 after another step.

There is a precise link with linear algebra. Send each basis vector eᵢ to e_{T(i)}. Ranks of the powers are the image sizes, so successive kernel dimension increments are the losses. For complex matrices [Psarrakos, Theorem 3.2](https://emis.de/ft/15487#page=7) asks for at most one term, counting repetitions, strictly between consecutive multiples of m. For a nonincreasing sequence this is equivalent to (1). The theorem allows arbitrary linear maps as roots. H shows why the distinction matters when each basis vector must go to a basis vector. For background on iterative roots of set maps see [Beránek](https://mitav.unob.cz/data/MITAV%202015%20Proceedings.pdf#page=21). We make no claim of priority.

## From copying to computing

Read H as a rule for picking four inputs. Its target on tuples is (a,b,c,d) ↦ (a,a,b,b). If a step only picks slots, composing it twice requires a square root of H. Over an alphabet with at least two values, distinct slot selections are distinguishable. Allow the move to combine values, and a different construction becomes possible.

```text
W(a,b,c,d) = (a,a,M(a,c,d),M(b,c,d))
W² gives the target exactly when M(a,M(a,c,d),M(b,c,d)) = b.
```

Fix c,d. The map x ↦ M(x,c,d) must be injective. Otherwise two choices of b give the same left side but demand different right sides. On two values each of the four maps must preserve or swap the two values. That leaves 16 tables instead of 256. Exactly one survives, ternary exclusive or. Uniqueness is within the displayed template on this alphabet.

```text
False := K I
True  := K
Xor   := [xy] x (y False True) y
M     := [xyz] Xor x (Xor y z)
W     := [habcd] h a a (M a c d) (M b c d)
```

More generally, in any abelian group put M(x,y,z) = x − y + z. Then a − (a − c + d) + (b − c + d) = b. Over real or complex numbers this gives a linear square root of the tuple transformation, the transpose of the basis-vector convention above. The Boolean instance uses addition modulo two. The target on tuples is unchanged. The class of allowed operations has expanded.

## Evidence and limits

Run `python3 -B research/subtraction_roots.py` and `node research/check_symbols.js`. The loss test, arithmetic construction and four-slot template were hand derived. Python finds the Boolean table and checks against all 256 tables. Two reducers run the compiled SK mixer once and twice on all 16 inputs. The arithmetic terms are checked on 33 decisions, 30 accepted step values with their powered tables, and 10 direct numeral iterations. We observe a numeral by its applications of f to x, and a Boolean by its selection. A 500,000-step limit per observation means unknown on exhaustion. No case exhausted it.

For orders 2 through 6 the independent oracle powers all 126,126 functions fixing 0 on labeled sets of sizes 1 through 7. Any root of a target with this unique fixed point must fix it. Out of 23,215 chain target/order pairs, 2,237 admit a root. Separate arithmetic checks cover 6,039 triples with 1 ≤ d ≤ 18, 1 ≤ m ≤ 11 and 0 ≤ N ≤ 3d+1. The browser checks all 165 displayed parameter choices in its test suite. These checks test the implementations. The unbounded results follow from the arguments above.
