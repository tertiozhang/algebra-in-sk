# Reconstructing one move from two and three

[Pure SK construction and tests](missing_step.py) · [Edit the two rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/missing-step) · [Count and index all answers](step_counts.md)

A machine applies one unknown function $F:X\to X$ at each tick. We know
$A=F^2$ and $B=F^3$ on the **same named states**. Can we recover a move?
Composition is iteration throughout. Assume $X$ is finite and nonempty.

Take $X=\{0,1,2,3,4\}$. Read a word from position zero, so `00012` sends
3 to 1 and 4 to 2.

| Two | Three | One possible move | Number of moves |
|---|---|---|---:|
| `00012` | `00000` | impossible | 0 |
| `00012` | `00001` | `00123` | 1 |
| `00001` | `00000` | `00102` | 4 |
| `00000` | `00000` | `00000` | 41 |
| `23401` | `34012` | `12340` | 1 |

The first two rows differ in one place. In the first row, A really is
the square of `00123` and B really is the cube of `00000`. They commute
and $A^3=B^2$. But the next move from 0, 1 and 2 must be 0. To reach
1 or 2 in two steps we need some intermediate state going there.
Neither 3 nor 4 can do it, since it would then reach 0 after two steps.
Changing $B(4)$ to 1 allows 2 to go to 1, then 3 to go to 2.

## A linear construction on tables

1. Let $Y=A(X)$. Every $y=Ax$ has a forced next step $h(y)=Bx$.
   Check agreement on repeated A values, $h(Y)\subseteq Y$ and
   $h(h(y))=A(y)$ on Y. Reject on any disagreement.
2. For each $z\in Y$ form the three lists below in increasing label order.
3. **There is a solution exactly when** $|U_z|\ge |L_z|$ for every z,
   provided step 1 succeeded.

$$
C_z=\{y\in Y:h(y)=z\},\qquad
U_z=\{t\notin Y:A(t)=z\},\qquad
L_z=\{y\in C_z:C_y=\varnothing\}.
$$

**Necessity.** Images of successive iterates are nested. On Y,
$F=h$ follows from $F A=B$ and $h^2=A|_Y$. Take $y\in L_z$. Since
$y\in Y$, some path $x\to t\to y$ exists. Its middle point t must
lie outside Y, since $C_y$ is empty. Thus $A(t)=F(y)=z$. Different y
require different t. All their requests go to the same list $U_z$.

**Sufficiency.** Pair each y in $L_z$ with a distinct t in $U_z$ by
position and set $F(t)=y$. Send remaining members of $U_z$ to any
member of $C_z$ if it is nonempty. In both cases they reach z in
two steps. If $C_z$ is empty, z itself was paired in the list at
$h(z)$. Send every member of $U_z$ to that partner, then it reaches z.
No arrow is assigned twice. Use h on Y. This gives $F^2=A$ and
$F A=h A=B$. The checks and lists take linear time and space on
indexed tables, using a fixed number of passes. This cost does not
describe the reduction time of the SK implementation.

**Why further observations cannot help.** Every power after the second
is $F^{2+j}=h^j A$ for $j\ge0$. A probe at any later time is already
determined. A bijective A gives $Y=X$ and the familiar $F=B A^{-1}$.
Uniqueness can also occur after information has been lost, as in row two.

## Which arrows can the answer have?

Write $s_z=|U_z|-|L_z|$ for slack. For feasible data, $x\in Y$ has only
$h(x)$. For $x\in U_y$ let $z=h(y)$.

* If $C_y$ is empty, precisely the points of $U_z$ are possible.
  Choose any one as the partner of y.
* If $C_y$ is nonempty and $s_y=0$, exactly $L_y$ is possible.
  All slots are required. Permute their assignment as desired.
* Otherwise all of $C_y$ is possible. In addition, all of
  $U_z\setminus\{x\}$ is possible if $s_z\ge 1+[z=y]$, and none
  of it is possible otherwise.

For the last case, using an outside t requires $F(t)=y$. This
uses a spare slot because y already has an inside predecessor.
The arrow from x uses another spare slot, in the very same list when
$z=y$. Conversely reserve those two slots and apply the construction
to the rest. A self-loop outside Y cannot occur since $A(x)\in Y$.

All sets are singletons exactly when the move is unique. Individual
choices need not combine. For `00001` and `00000` both $F(2)=0$
and $F(4)=2$ are separately possible. Together they would give
$F^2(4)=0$ instead of 1. [Conditioning on clues](step_counts.md)
keeps this dependency.

## How a closed SK term constructs an answer

Humans chose the question, the proof and the following algorithm.
Python brackets the expressions once per size n. No table entries of
A, B or F are compiled into `Solve`. The Atlas exports one closed
five-state solver with 11,099 S/K leaves, five selectors, and two
input/output adapters. With $P_i=[x_0\ldots x_{n-1}]x_i$, a row
is $[x]\,x\,P_{a_0}\ldots P_{a_{n-1}}$. Equality is a selector
table with K on the diagonal and K I elsewhere, where I = S K K.

```text
Rank P x g v   = apply g once per earlier point satisfying P, starting at v
Stream Q d     = list all points satisfying Q, followed by d, d, d, ...
Mate P Q x d   = Head (Rank P x Tail (Stream Q d))
H x            = B (first u with A u = x)
U z y          = y outside image A and A y = z
L z y          = y outside image B and some u has A u = y and B u = z
Make A B x     = H x                                                if x in image A
               = Mate (U (A x)) (L (A x)) x (A (first u with B u = A x))
                                                                    if A x in image B
               = Mate (L (B x)) (U (B x)) (A x) P₀                 otherwise
Check A B F    = for every x, F (F x) = A x and F (A x) = B x
Solve A B ok no = Check A B (Make A B) (ok (Make A B)) no
```

Here `first` returns the first state as a default on an empty list.
On feasible inputs, $B(X)=h(Y)$, so these are precisely the tests above.
On infeasible inputs any provisional defaults are harmless because
`Check` must reject. `Solve` gives its success continuation a callable
move. The test reader applies that move to each point. It never requests
the normal form of the unobserved infinite tail.
`Loop = [g f] Pair f (g g f)` supplies it by `Loop Loop d`.
Only a bounded number of tails is read. Exhausting an implementation
budget is unknown, separate from the explicit negative branch.

## Checks and scope

Run `python3 -B research/missing_step.py`. Independent enumeration groups
all labeled F through six states and verifies every predicted set of
possible arrows. The host tests every pair through four states and
every separately realizable pair through five for the obstruction
in step 3. After step 1 there are zero such false positives through four
states and 300 at five. This minimality is for those stated filters.

| States | Feasible pairs | Pairs with a unique answer | Largest class |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 4 | 4 | 1 |
| 3 | 21 | 18 | 3 |
| 4 | 172 | 144 | 10 |
| 5 | 1,785 | 1,340 | 41 |
| 6 | 22,866 | 15,630 | 196 |

The default SK replay covers every pair through three states and the
examples above. `--four` adds all 65,536 pairs of four-state tables.
`--five i` tests one fifth of the five-state pairs, with $A(0)=i$.
For every input it checks accept/reject against the image of direct
iteration, compares any result with the host construction and replays
both powers. The pure SK result is one witness, not an enumeration.

All five runs `--five 0` through `--five 4` together tested 9,765,625
pairs. They accepted 665, 280, 280, 280 and 280 respectively, exactly
1,785 in total. The largest reduction used 198,238 contractions
under a two-million-step budget. No input was classified by timeout.

For background, [Kozyra (2021)](https://doi.org/10.20429/tag.2021.080108)
studies functional square roots on finite sets. The extra cube here
forces h and simplifies the remaining choices. This note makes no
priority claim. The [permutation](permutation_roots.md) and
[subtraction](subtraction_roots.md) experiments give other root problems.
