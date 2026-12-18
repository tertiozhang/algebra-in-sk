# Natural numbers as the solutions of two equations

[Try two actions](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-numerals) · [SK terms and replay](step_numerals.py) · [Beginner version](../book/en/natural-numbers.md#step-numerals)

Can every natural number be an action that leaves exactly the same record
from the second step on? Yes. We give two fixed maps A and B on a
countable set. **All** solutions of $F^2=A,\ F^3=B$ can be numbered
$F_0,F_1,\ldots$. A single closed SK reader identifies any solution
with at most two first-step queries. No finite list of fixed queries works.

There is a choice in this statement. We number the branches. Forget that
numbering and the equations leave the branches interchangeable.

## Build the two maps

Use two shared states Z, T and six states per branch j, for every
$j=0,1,\ldots$. The last column describes one candidate move.

| Start | A | B | Base move |
|---|---|---|---|
| Z | Z | Z | Z |
| T | Z | Z | Z |
| $Y_j$ | Z | Z | Z |
| $X_j$ | $Y_j$ | Z | $V_j$ |
| $V_j$ | Z | Z | $Y_j$ |
| $W_j$ | $Y_j$ | Z | $V_j$ |
| $P_j$ | $V_j$ | $Y_j$ | $W_j$ |
| $Q_j$ | $W_j$ | $V_j$ | $P_j$ |

* $F_0$ is the base move.
* $F_{2j+1}$ changes just $T\to Y_j$.
* $F_{2j+2}$ also changes $X_j\to T$.

For example $F_3$ and $F_4$ both send T to $Y_1$. Only $F_4$ uses the
route $X_1\to T\to Y_1$. Starting anywhere, iterating either twice
gives A, and iterating either three times gives B.

**Exhaustion proof.** The columns force the arrows on the image of A
by $F(Ax)=Bx$. These are the arrows of Z and all Y, V and W in the
last column. Only $Q_j$ can reach $W_j$ in two steps. The middle
point must point to $W_j$. No point in the image of A does so, and
among the outsiders only $P_j$ has two-step image $V_j$. Thus
$Q_j\to P_j\to W_j$ is forced. For T the only remaining possibilities
are Z and one of the Y. Indeed T must go to a point going to Z.
An outside such point would itself have to reach Z in two steps,
so would have to be T, and $T\to T$ violates $A(T)=Z$.
For $X_j$ the inside choice is $V_j$. The only possible outside
choice is T, and only when T goes to $Y_j$. This proves the list
without an assumption about computability or finiteness of F.

The argument also holds on the first k branches with $k\ge1$. There are
$6k+2$ states and $2k+1$ solutions. Every fixed interrogation must
include T to separate the base move from each odd move, and every
$X_j$ to distinguish its two choices. It suffices to ask T and
then, only for an answer $Y_j$, ask $X_j$. No one question always
suffices. On infinitely many branches a finite preselected list
misses an $X_j$.

## Give a returned state a job

We represent states by their behavior under the following two handlers.
Different implementations of a tag and Church index with the same
elimination behavior count as the same state. Equality of actions means
agreement on **all these states**. It asserts nothing about arbitrary
arguments outside the representation.

```text
Other d a b = b d
Z = Other ([z t x v w p q] z)
T = Other ([z t x v w p q] t)
X i = Other ([z t x v w p q] x i)
V i = Other ([z t x v w p q] v i)
W i = Other ([z t x v w p q] w i)
P i = Other ([z t x v w p q] p i)
Q i = Other ([z t x v w p q] q i)
Y i a b = a (X i)

Build y r u = u (K Z) ([d] d Z y r Y V W P)
Base = Build Z V
Active j b = Build (Y j) ([i] Choose i j (V i) (b (V i) T) (V i))
```

`Choose` uses [three-way comparison](number_choice.py) on Church indices.
The terms K and K I are true and false. Parenthesized applications
associate left by default. All brackets compile to S and K.
`Build` picks the image y of T and a function r for the X row. For any j
the tag $Y_j$ directly supplies the **point to query next**.

```text
Second f = f T f (K Z)
Second F₀       →* Z
Second F₂ⱼ₊₁    →* F₂ⱼ₊₁ (X j) →* V j
Second F₂ⱼ₊₂    →* F₂ⱼ₊₂ (X j) →* T
```

`Second` alone loses j on an even answer. `Index` uses the same first
reply but retains the branch index while it asks the next question.
On the permitted inputs it has this compressed description.

```text
Index f = f T ([x] let i = index carried by x
                   in (IsT (f x)) Next I (Next (2 × i))) (K 0)
```

Only X tags reach the first continuation, and `IsT` receives only T
or a V tag. The [implementation](step_numerals.py) spells out both
case analyses in SK. A query is a request for the image of one state.
It can take many contractions to deliver or use that answer.

## Move from numbers to actions and back

```text
Start g     = g Base K 0
Shift u g   = u ([c b j] g (Active j b) (b (K I) K) (b j (Next j)))
Make n      = n Shift Start ([c b j] c)
Add f g     = Make (Plus (Index f) (Index g))
```

Starting with Base, the machine emits the ordinary and then the switched
case of each branch, advancing j after the latter. By induction `Make n`
implements $F_n$. The cases prove `Index (Make n)` represents n and
`Make (Index f)` agrees with f on the state set for every solution
respecting the interface. `Add` therefore transports ordinary addition
to these solutions. For example, applying `Index` to the **action**
`Add (Make 3) (Make 4)` and reading it with two free markers produces
seven ticks in 6,420 primitive contractions. On a finite truncation
addition may leave the displayed range.

## What composition itself can recover

Write products with the right factor acting first. For any m, n,

$$
F_m F_n=A\quad\Longleftrightarrow\quad
n=0\ \text{or n is odd}\ \text{or}\ m\in\{n-1,n\}.
$$

Only a switched right factor on branch j can send $X_j$ to T.
Then the product sends $X_j$ to $F_m(T)$, instead of the usual $Y_j$.
All other entries agree with A. This proves the criterion.
Every triple product is B, since the next action sends all possible
disagreements, Z or a Y, to Z. Four factors leave only $Q_j\to Y_j$
different from the constant Z map, and five factors give that constant.

For k finite branches the generated semigroup has $k^2+2k+5$ elements.
There are $2k+1$ generators, A and $k^2$ exceptional pairs (choose
j and one of k other destinations), and three subsequent maps.
The images of $Q_j$ distinguish the five lengths. No identity is
adjoined. The generators are exactly the elements that cannot be
written as a product of two elements.

Composition identifies the switched generators as the right factors
for which some left generator breaks the common square. For each of
these, the two generators restoring the square are itself and its
ordinary partner. Base is the unique remaining generator. Every
permutation of branches acts by state relabeling and realizes the
corresponding permutation of these pairs. Conversely the generators
determine an automorphism. This describes the entire automorphism
group, also for the countably infinite family.

Thus the distinction between ordinary and switched is visible to
composition, while the ordering of branches is extra structure.
For instance interchanging branches 0 and 1 sends the equation
$F_1+F_1=F_2$ to $F_3+F_3=F_4$, false under our addition. We used
indexed states and arithmetic on their indices explicitly.

## Evidence

`python3 -B research/step_numerals.py` tests finite truncations with
1, 2, 3, 5 and 8 branches. It applies each SK action one, two and
three times to each state without decoding between applications.
The host conditional counter and query formulas check the counts.
Products and semigroup sizes are tested through 12 branches. Index
round trips run through 32 and additions through both inputs 0 to 8.
The expanded `Make`, `Index`, `Add`, `Second` use 1,118, 249, 1,643
and 62 leaves respectively, with no sharing. The proof covers all
indices. The SK terms were designed by hand and bracket-compiled.
