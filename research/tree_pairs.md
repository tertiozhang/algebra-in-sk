# Which pairs of branches survive a graft?

[Lesson 79](../book/en/primes.md#tree-pairs) · [Edit the pattern](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-pairs) · [Synthesis and replays](tree_pairs.py) · [One shared input](tree_copies.md)

Take expressions built from one vertex `.`, two independently chosen
rooted trees `x` and `y` and the operation `(uv)` of joining the
roots and keeping the left root. Each input must occur at least once.
Repeated occurrences have the same shape and fresh prime labels.
We ask for the pairs where the output **state** differs from G.
This tests whether some further attachment can produce a nonzero
score. A single zero score is inconclusive.

## A test for any proposed table

Use the [seven states](tree_states.md). Identify opposite states
A/D, B/E and C/F as directions 0, 1 and 2. G is written $\bot$.
Both inputs are required, so any input G forces output G. On the
other inputs the following nine cells suffice, regardless of signs.
Rows are directions of $x$, columns directions of $y$. A lit cell
means a surviving output.

1. An entirely dark row or column always makes the pattern possible.
2. Otherwise at least two dark cells must lie on one wrapping diagonal
   $i+j=\mathrm{constant}\pmod3$. Without this pair the pattern is
   impossible.
3. If the diagonal test passes and a full lit row and a full lit
   column coexist, exactly seven cells must be lit. Every pattern
   passing these tests is possible.

| Lit cells | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Possible patterns | 1 | 9 | 36 | 84 | 126 | 117 | 45 | 9 | 0 | 0 |

Of 512 patterns, 427 are possible. The diagonal obstruction excludes
58 and the cross obstruction excludes a further 27. The equality
pattern survives exactly when $i=j$. Its complement fails the
diagonal test. An unrestricted SK observer can simply reverse the
final Boolean answers, but that cannot revive a G for later grafts.
These bounds apply to the specified graft grammar.

## Why a first meeting costs two cells

From the signed pair calculation in [the previous experiment](tree_copies.md),
grafting is $u\wedge Rv$ on directions, where $R$ adds one modulo
three and fixes $\bot$. The operation $\wedge$ has unit 0, absorbing
element $\bot$, and satisfies $1\wedge2=\bot$. It is associative,
commutative and idempotent. For reference:

| $\wedge$ | 0 | 1 | 2 | $\bot$ |
|---|---:|---:|---:|---:|
| 0 | 0 | 1 | 2 | $\bot$ |
| 1 | 1 | 1 | $\bot$ | $\bot$ |
| 2 | 2 | $\bot$ | 2 | $\bot$ |
| $\bot$ | $\bot$ | $\bot$ | $\bot$ | $\bot$ |

Both $R$ and $\wedge$ are available separately since $Rv=(.v)$
and $u\wedge v=(u\,R^2v)$. This follows by taking the directions
of the coordinate product. Signs cannot alter survival.

Suppose every row and column has a lit cell. An expression involving
only one of the two variables that occurs inside a solution must
then survive at every direction of that variable. Otherwise an entire
row or column would be lost forever. By the [unary restriction](tree_copies.md#why-these-constraints-are-necessary)
it is a cyclic rotation. Pick a lowest node whose subtree uses both
variables. Its children each use just one, and different ones. After
absorbing the right rotation we have $(i+a)\wedge(j+b)$, possibly
with the inputs exchanged. At the two cells giving directions
$(1,2)$ and $(2,1)$ the value is $\bot$. Their input index sums
agree modulo three. Neither can be restored.

## A complete cross determines the rest, in any arity

A stronger statement explains the second obstruction. Use any number
$d\ge1$ of variables, all present. Fix a tuple of directions $a$.
Assume the expression survives at $a$ and after changing any **one**
coordinate arbitrarily. Then on the entire cube, up to a single
output rotation, its direction is

$$
\bigwedge_{i=1}^d (x_i-a_i\bmod 3).
$$

In particular exactly $2^{d+1}-1$ tuples survive. Their differences
from $a$ either all lie in $\{0,1\}$ or all in $\{0,2\}$. The base
tuple belongs to both groups.

**Proof.** Every subexpression survives on the same axis tests because
$\bot$ is absorbing. For a subexpression using coordinates $S$,
inductively write its value as a rotation of the displayed meet
restricted to $S$. A constant is a rotation of the empty meet 0.
The claim holds for a variable and is preserved by output rotation.

At a meet of two children with used sets $S,T$, compare their output
rotations. For an index in both sets, varying just that index runs
both directions through a full cycle. Unequal shifts would pair
1 with 2 in some order and kill that test. Hence an overlap forces
equal shifts. For an index in $S$ but outside $T$, the second child
is fixed at its base value as the first visits all three directions.
The second shift must be zero. The reversed statement holds for
$T$ outside $S$. Thus distinct nonempty sets force both shifts to
zero. The same union formula holds if one child is constant, since
that constant must be 0 when the other varies. For identical sets the
two shifted expressions agree everywhere, so idempotence retains the
common value. This proves the induction, including repeated inputs.

For two variables, a full row and column through $(a,b)$ test exactly
these axes. Two off-cross cells must be lost, and the other two must
survive. A cross alone, despite being smaller, is impossible. The
result is also sharp for every $d$ by forming the indicated meet.

## Constructive sufficiency in two variables

Here are 28 representatives. In the grid column, `1` means lit, `.`
means dark, and slashes separate rows. In the program column `.`
is a fixed vertex. Every expression contains both inputs.

```text
.../.../... ((x.)(y.))
1../.../... (x(.(x((y.)y))))
11./.../... (x(.(x(y.))))
.1./1../... (x(.(x((yx)(.y)))))
..1/1../... (x(.(.((yy)(.x)))))
111/.../... (y(x(x.)))
11./1../... (x(.(x(y(.y)))))
1.1/1../... (x(.(.(y(y(x.))))))
.11/1../... ((xy)(.(x(.(.y)))))
..1/.1./1.. ((x((.x)y))((.x)(.y)))
.1./..1/1.. ((.(yx))(.(x(.y))))
111/1../... (x(.(.(y(.(xy))))))
11./11./... (x(.(.(y.))))
1.1/11./... (x(.(.(y(.x)))))
.11/11./... (x(.(x((.x)(.y)))))
.11/1../1.. (x(.(y(x((.x)(.y))))))
1.1/.1./1.. (x(.(.(y((.x)y)))))
11./..1/1.. ((.(.x))((yx)(x(.y))))
111/11./... (x(.(x(.(.y)))))
111/.1./1.. (x((.y)(x(.(.y)))))
.11/11./1.. (x(.(y(.((.x)(.y))))))
111/..1/1.. (y(x((.y)(.(x(.y))))))
.11/1.1/1.. ((.(.y))((.y)((.x)(.((.y)(.x))))))
.11/.11/1.. ((x(.y))((.y)(.x)))
111/111/... (y(.(x.)))
1.1/.11/11. (x((.x)y))
111/.11/1.. ((.y)(.(x(.y))))
111/.11/11. (x(.y))
```

Use independent cyclic shifts of the inputs, exchange them, and
optionally reflect both directions simultaneously. For the reflection
let $J(i)=-i\bmod3$ and fix $\bot$. It preserves the meet and
$JRJ=R^2$. In the meet-and-rotation language replace each rotation
by its inverse and reflect the constants. The new expression evaluated
at $x,y$ gives $J$ of the old one evaluated at $Jx,Jy$. This implements
the reflected pattern without requiring reflection as a unary graft.
These transformations preserve feasibility, not necessarily leaf cost.

The following standalone Python check evaluates the witnesses and
their images. It reads the table above from this file when run in
`research/`. The matching count completes the finite sufficiency proof
because necessity was proved independently.

```python
from itertools import product
from pathlib import Path

table = Path("tree_pairs.md").read_text().split(chr(96)*3+"text\n")[1].split(chr(96)*3)[0]
found = set()
for row in table.splitlines():
    grid, term = row.split()
    assert "x" in term and "y" in term
    cells = set()
    for i, j in product(range(3), repeat=2):
        stack = []
        for ch in term:
            if ch == "(":
                continue
            if ch == ")":
                b, a = stack.pop(), stack.pop()
                b = (b+1)%3 if b != 3 else 3
                stack.append(((0,1,2,3),(1,1,3,3),(2,3,2,3),(3,3,3,3))[a][b])
            else:
                stack.append({"x":i, "y":j, ".":0}[ch])
        assert len(stack) == 1
        if stack[0] != 3:
            cells.add((i,j))
    assert cells == {(i,j) for i,j in product(range(3),repeat=2)
                     if grid.split("/")[i][j] == "1"}
    for a,b,s,swap in product(range(3),range(3),(1,-1),range(2)):
        found.add(frozenset(((a+s*(j if swap else i))%3,
                             (b+s*(i if swap else j))%3) for i,j in cells))
assert len(found) == 427
square = set(product(range(3), repeat=2))
def possible(on):
    off = square - on
    if any(len({cell[j] for cell in on}) < 3 for j in (0,1)):
        return True
    if len({(i+j)%3 for i,j in off}) == len(off):
        return False
    cross = all(len({cell[j] for cell in off}) < 3 for j in (0,1))
    return not cross or len(on) == 7

for mask in range(512):
    on = frozenset((i,j) for i,j in square if mask >> (3*i+j) & 1)
    assert possible(on) == (on in found)
```

## Search and SK execution

The representation, grammar and objective are supplied by hand.
The solver synthesizes a witness for each feasible target. Its cost
counts one for each occurrence of a point or input. It ignores the
size of the substituted trees and the eventual SK reduction cost.

For each proposed grid, build expressions by increasing leaf count.
Store three disjoint masks for directions 0, 1, 2, together with two
flags recording which variables occur. The masks implicitly determine
the cells with value G. Drop a candidate immediately if it has lost
any required cell. No graft can restore such a cell. Keep one shortest
representative of each remaining signature. Since the direction table
is a congruence for grafting, replacing any subexpression by its
representative preserves all future tests and occurrence flags.
Keeping only a survival mask would be unsafe because two surviving
directions may interact differently with the next branch.

This gives a finite search with no imposed depth limit. At most
$4\cdot4^9$ signatures exist. If $L$ is the largest size represented,
processing every size through $2L$ without increasing $L$ proves
closure, since every pair of retained terms has been combined. The
first exact match with both flags present has minimum leaf count.
The two mathematical obstructions are checked separately from the
search. No target is rejected for timing out.

| Minimum leaves | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Patterns | 2 | 12 | 52 | 87 | 97 | 47 | 15 | 14 | 14 | 6 | 8 |

For the SK replay, compile $x$ as $K$, $y$ as $K I$ and a point
as $K(K\,\mathrm{TreeA})$. Combine subprograms with the closed fork

```text
PairFork = [u v x y] Graft (u x y) (v x y)
```

This passes the same two arguments to both branches. The final reader
selects the first answer for any of the six surviving states and the
second for G. The [lesson](../book/en/primes.md#tree-pairs) expands
a minimum nine-leaf equality witness.

Run `python3 -B research/tree_pairs.py`. The experiment checks the
direction quotient against all 49 state products, compares the two
criteria with synthesis on all 512 grids, then replays every witness
on all 49 actual state pairs. The 20,923 SK calls take at most 948
contractions each with a budget of 50,000. None exhausted its budget.
The browser searches the chosen target and checks against the generated
catalog, then replays its program in SK. The general axis argument and
the necessity proof are mathematical arguments outside SK. No claim
of priority or classification of all signed binary maps is made.
