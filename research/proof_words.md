# When the size of a proof is the answer

[Try three systems](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-words) · [Source and checker](proof_words.py) · [First chain experiment](hidden_proof.md)

The earlier search assumed a chain and tried coefficients in a chosen recurrence. Here we supply a finite collection of local rules. Several may compete to bound the same variable. There may be a loop. SK chooses the rules to combine, how often to use them and which of two kinds of evidence to return.

A particularly useful coincidence is exact for this family. **The smallest possible multiplicity of a missing prime in a variable equals the greatest number of premises one can add to prove a lower bound on it**, counting repetitions and using the certificate convention below. A proof word, read as an iterator, computes that number. A cycle gives another kind of answer entirely.

## Three systems, one change at a time

Take $G=x^2y^2z^2$. We seek a positive integer $d$ dividing the selected premises but missing $G$. If it exists, some prime occurs more often in $d$ than in $G$. Denote its counts in $x,y,z$ by $X,Y,Z$.

| Letter | Premise | Required inequality |
|---|---|---|
| A | $Gx$ | $X\ge1$ |
| B | $y^3z^2$ | $Y-2X\ge1$ |
| C | $xyz^3$ | $Z-X-Y\ge1$ |
| D | $x^2z^3$ | $Z-2Y\ge1$ |
| E | $x^3y^2z$ | $X-Z\ge1$ |

| Supplied | SK evidence for z or a walk | Least counts | Least possible largest input |
|---|---|---|---|
| A B C | `C A B A A` | (1,3,5) | 32 |
| A B C D | `D B A A B A A` | (1,3,7) | 128 |
| A B C D E | $x\to z\to x\to z$ | impossible | no counterexample |

Adding D makes the solver drop C from the lower bound on z. The seven letters give $4A+2B+D$, where the letters now denote inequalities. The left sides sum to $4X+2(Y-2X)+(Z-2Y)=Z$ and the right sides sum to seven. The counts $(1,3,7)$ meet **all four** constraints, including C. Use $(x,y,z)=(2,8,128)$ and $d=2G$ at that input.

With E, the first return to x uses E and C. Their inequalities add up to $-Y\ge2$, impossible. The same proof without multiplicities reads $E C y=G^2$. If $d$ divides E and C then $d^2$ divides $G^2$, so $d$ divides G. This also covers zero inputs.

## Family and decision theorem

Let $G=\prod_{i=1}^n x_i^{g_i}$ with $g_i\ge1$. A rule $r=(v,P)$ adds one copy of $x_v$ and removes a finite multiset $P$ of factors from G. Write $\delta_r=e_v-\sum_{u\in P}e_u$ and require $g+\delta_r\ge0$ componentwise. The premise is the monomial with those resulting exponents. This definition uses no division at zero. Repetitions, an empty multiset, self-dependence and several rules at one head are allowed. Draw an arrow $v\to u$ for each dependency.

If any input is zero then $G=0$ and every positive integer divides it. For positive inputs, a counterexample gives a vector $w$ of nonnegative integer prime multiplicities with

$$
\delta_r\cdot w\ge1\qquad\text{for every }r.
$$

Conversely take $x_i=2^{w_i}$ and $d=2G(x)$. Each original input was at least $2^{w_i}$. Thus finding a coordinatewise least feasible vector suffices to minimize every input simultaneously.

**A directed cycle implies universal divisibility.** Each arrow gives a strict decrease of multiplicity, which cannot return to its start. Equivalently, select one rule for each edge of a simple cycle. Their differences sum to a nonpositive vector. Multiplying their premises and supplying any missing factors gives the corresponding power of G. This argument works even for a self-loop.

**Without a cycle, the least vector exists.** Compute from dependencies towards heads, taking

$$
W_v=\max\left(\{0\}\cup\left\{1+\sum_{u\in P}W_u:(v,P)\text{ is a rule}\right\}\right).
$$

These values satisfy every rule. Induction in the same order shows $w_v\ge W_v$ for any feasible vector. The minimum largest input is $2^{\max_v W_v}$. In particular the old double exponential follows by taking A at the first vertex and two copies of the preceding vertex thereafter. No assumption of a common recurrence is needed.

## An exact certificate identity

For a nonnegative integral demand vector $b$, consider nonnegative real copy counts $c_r$ satisfying $\sum_r c_r\delta_r\le b$. In the acyclic case,

$$
\max_c \sum_r c_r=b\cdot W=\min_{w\ge0,\ \delta_r\cdot w\ge1} b\cdot w .
$$

Here is a direct proof. For any feasible $w$, multiply the inequalities by the copy counts, add them and use $w\ge0$. This gives $\sum_r c_r\le b\cdot w$. For each vertex v choose a maximizing rule, prepend its letter, then concatenate the words of its dependencies, with repetitions. A vertex without a rule has the empty word. By induction the length is $W_v$ and the summed difference is at most $e_v$, since every dependency cancels against its own word or leaves an unused negative contribution. Concatenate $b_v$ copies of each such word. This attains the bound with **integral** counts even though fractional counts were allowed.

In fact every feasible **integer** multiset of letters can be arranged as a forest with optional empty leaves. Start with $b_v$ slots of each type v. Visit heads before their dependencies. A rule consumes a slot at its head and creates slots for its dependencies. At v the condition on column v says exactly that all copies headed there fit into the available slots. This gives a constructive reason why searching for trees loses no integral certificate in this family.

The restriction to a single added factor matters. With $G=x^2$ and premise $x^4$ one gets $2X\ge1$. The least integral X is one, but the largest fractional certificate for a single X has mass $1/2$, and the largest integral one has mass zero. This requires rounding or a different proof language.

## How many inputs attain the minimum?

A proof also tells us when the multiplicities are forced even though the inputs can vary. Suppose $M=\max_i W_i>0$. In a counterexample of height $2^M$, the missing prime has to be two. Any larger prime would force an input above that height. Every vertex with $W_v=M$ must have $w_v=M$.

Write $s_r=\delta_r\cdot w-1$ and $a=e_v-\sum_r c_r\delta_r$ for an optimal word proving the bound at v. Both the margins and the unused slots are nonnegative. Then

$$
w_v-W_v=\sum_r c_r s_r + a\cdot w .
$$

At a maximum vertex the left side vanishes. Thus all used rules must hold tightly. In a maximizing tree each tight rule forces all its children to be minimal as well, since their gaps are nonnegative. If the trees from maximum vertices cover every variable, **all** counts are forced. This is a sufficient condition.

For each i we can still multiply $2^{W_i}$ by any positive odd number up to $2^{M-W_i}$. These choices are independent, since the power of two $2^{1+\sum_i g_i W_i}$ still works as the common divisor. The exact number of ordered input tuples attaining the optimum in this case is

$$
2^{\sum_i\max(0,M-W_i-1)}.
$$

Both displayed trees for z cover x, y and z. There are 16 minimizing triples at height 32 and 256 at height 128. The least tuple is unique in coordinatewise order, while the smallest possible maximum can be shared by many tuples. The following separate control checks all $128^3$ positive triples using ordinary greatest common divisors.

```python
from math import gcd
from collections import Counter
from itertools import product
hits=[Counter() for _ in range(3)]
for x,y,z in product(range(1,129),repeat=3):
 g=(x*y*z)**2
 d=gcd(g*x, y**3*z**2,x*y*z**3)
 if g%d:
  h=max(x,y,z)
  hits[0][h]+=1
  d=gcd(d,x*x*z**3)
  if g%d:
   hits[1][h]+=1
   if g%gcd(d,x**3*y*y*z):hits[2][h]+=1
print([(min(q),q[min(q)],sum(q.values())) if q else None for q in hits])
```

The output gives the first height, its frequency and the total number of failures within the box. It is `[(32, 16, 1344), (128, 256, 256), None]`. Absence in this box alone would not prove universal divisibility.

## How SK searches and checks

A letter is a Church numeral indexing the supplied rows. A word is compared by its action on a letter handler and a seed. `Zero = K (S K K)` is also the empty word. Brackets denote [abstraction](clock_bit.py).

```text
Cons = [r p a z] a r (p a z)
Cat  = [p q a z] p a (q a z)
Size = [p f] p (K f)
Best = [p q] Choose (Size p) (Size q) q p p
```

[Choose](number_choice.py) selects the less, equal or greater branch. The same round circuit receives a combining operation. For each row, combine its dependency words, prepend the row letter and keep the longest candidate at the head. Ties go to the first row. A headless vertex stays empty.

1. **Walk mode.** Start each of the $h$ distinct heads with its own one-letter marker. Use `Best` between dependencies. After $h$ rounds a word longer than $h$ exists exactly when a cycle exists. Such a word follows $h$ arrows among $h$ heads, so a vertex repeats. Conversely a cycle supplies a walk of every length by continuing around it. A missing dependency or a rule with no dependencies can end a word early but cannot create a false positive.
2. **Tree mode.** If the walk test fails, start with empty words and use `Cat` between dependencies. With no cycle, a dependency chain has at most $h$ heads, so $h$ rounds suffice. The SK branch discards this computation on the cycle side.

The same word for z in the second example returns seven with unit weights, the row-use counts $(4,2,0,1)$ with four indicator actions, and eight with increments $(1,2,5,0)$. These increments are the margins beyond one at $(X,Y,Z)=(2,7,15)$. The difference $15-7=8$ agrees because the summed row is exactly $e_z$ here. In general one must also add the contribution of unused slots.

Python compiles the supplied incidence lists and Church projections. The branch, comparisons and proof construction run by S and K reduction. A separate SK consumer takes the answer **without decoding it in Python**. For a forest it checks letter ranges, every column sum against the corresponding unit vector, and every premise on the vector of lengths. For a walk it checks the length and folds right to left through a finite set of states, validating the final marker and every edge. A second host replay extracts a simple cycle and verifies its signed sum, or checks the forest directly. The browser runs the producing term and formats its labels. The independent SK verifier runs in the Python experiment.

The translation from primes, the two interpretations of the network and the soundness arguments above were supplied externally. The SK programs specialize to each finite system. They do not formalize the entire theorem about all graphs. Using one computation with different operations has a broader precedent in [Goodman's *Semiring Parsing* (1999)](https://aclanthology.org/J99-4004/). No priority claim is made.

## Reproduce and boundaries

```sh
python3 -B research/proof_words.py --full
node research/check_symbols.js
```

Choose zero through three distinct rules, with zero through two dependencies drawn with repetition. This gives 12 possible rules on two vertices and 30 on three. The full run compares each answer against direct enumeration of counts from zero through $2^n-1$ in every coordinate. This box suffices here because a finite tree has at most n levels and at most two children per node. The direct SK checker also receives the generated result for each system.

| Vertices | Systems | Least vectors | Cycles |
|---|---:|---:|---:|
| 2 | 299 | 26 | 273 |
| 3 | 4,526 | 593 | 3,933 |

The three displayed cases take 12,049, 26,111 and 162,856 contractions for production followed immediately by the SK checker. The separate browser runs include a label reader and take 4,177, 9,037 and 81,213. The tests also reject malformed walks, a valid but insufficient lower bound, an invalid sum and out-of-range labels.

The first implementation marked every vertex and iterated n times. On the three rules $(x,\varnothing),(x,[x,x]),(x,[x,y])$ with three available variables it exhausted two million contractions. Keeping markers and rounds only for actual heads finds the self-loop in 10,676 contractions including readout. The smaller round bound follows from the walk proof. Exhaustion is always unknown. Words can be exponentially long and the tree reducer can recompute comparisons. These finite results do not give a general runtime bound.
