# How hard is it to recognize a partial pattern of shared prime factors?

[Code](pair_clues.py) · [Lesson](../book/en/primes.md#pair-clues) · [Try the last clue](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-clues)

Choose a positive integer $x$. Positions $i=0,\ldots,N$ carry the consecutive numbers $x+i$. Each clue names two distinct positions $i<j$ and requires either a shared prime or coprimality. Unmentioned pairs are unrestricted. Different pairs may share the same witness. In [the full gcd table](gcd_windows.md) each reading disclosed every shared prime and its common multiplicity. A single yes now hides which prime worked.

**Decision theorem.** Measure input size with the width $N$ in unary and a list of clues. If every positive gap $j-i$ (a gap with a shared-prime requirement) has at most two distinct prime divisors, feasibility is decidable in polynomial time. With at most three it is NP-complete, even with only positive clues, squarefree gaps and no position in two pairs. The same bounds hold for binary offsets supplied with complete prime decompositions of the gaps. We make no lower bound claim for individual examples.

## A row of alternatives

Since $\gcd(x+i,x+j)=\gcd(x+i,j-i)$, a positive clue is precisely

$$
\bigvee_{p\mid j-i,\ p\ \mathrm{prime}} (x\bmod p=(-i)\bmod p).
$$

A negative clue forbids every listed residue separately. Collect the forbidden sets first. Reject if a prime has all residues forbidden. Strike forbidden entries from the positive rows and reject an empty row, including a positive gap of one. Repeated powers add no options.

Choose one surviving entry from each row. The necessary and sufficient compatibility test is that no prime gets two different residues. Necessity follows by reading a genuine witness. For sufficiency, give each still unassigned prime an allowed residue and use the [Chinese remainder theorem](https://www.math.auckland.ac.nz/class714/08-lect03.pdf). Take the product of the primes if the resulting residue is zero. The empty system admits 1.

## Why two options suffice for implication search

Give each row one Boolean switch. Duplicate a singleton so both settings choose its sole entry. For each conflicting pair of settings $a,b$ add $\neg a\lor\neg b$. Selecting $a$ forces the other setting of the row containing $b$, and conversely. In the implication graph, a switch and its opposite in the same strongly connected component certify impossibility. Otherwise choose the later component of each switch in topological order. Indeed every implication $a\to b$ comes with $\neg b\to\neg a$, so choosing $a$ and $\neg b$ would contradict that order.

This is the classical [2-SAT method of Aspvall, Plass and Tarjan](https://mathweb.ucsd.edu/~sbuss/CourseWeb/Math268_2007WS/2SAT.pdf). Our graph uses at most quadratic space and time in the number of rows after preprocessing. The unary convention permits sieving all gaps in polynomial time. With supplied lists, forbidden counts and a first allowed residue can be computed by scanning the lists. The code uses small integer gaps and trial division.

If $h$ rows still have three choices, branch only on those. A chosen residue satisfies every row containing it and removes all other options at the same prime. Stop branching as soon as every remaining row has at most two choices. At most $3^h$ implication problems remain. This upper bound avoids scanning a possibly enormous period.

## How a third option can encode an arbitrary clause

For membership in NP, one can verify a proposed start by ordinary gcds. The least common multiple of the listed gaps is a period. Its bit length is at most the sum of the bit lengths of the gaps plus one. Hence a positive witness, if one exists, has polynomial length.

Reduce from [satisfiability with at most three literals per clause](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf#page=15). Delete tautological clauses and duplicate literals within each clause. Assign one different prime $p$ to each variable. Translate its positive literal to residue 1 and its negation to residue 0.

For a clause take $d$ to be the product of its primes. Use CRT to choose an offset $i$ such that $-i$ has exactly the indicated residue at each prime of that clause. Ask only for a shared factor at $(i,i+d)$. An empty clause gives a gap of one. Choose the least possible $i$ beyond the previous pair, starting at zero. Each step consumes at most $2d$ positions, and even the intervals spanned by different pairs are disjoint.

A satisfying assignment gives a start by CRT. Conversely, declare each variable true exactly when the start has residue 1 at its prime. A witnessed positive literal is true and a witnessed negative literal has residue 0, so is also satisfied. **No extra clauses restricting the start to two residues are needed.** A residue outside 0 and 1 witnesses neither sign. Changing it to 0 cannot break any existing witness. This proves existence equivalence, not a one-to-one count of starts.

The first $v$ primes are polynomially bounded in $v$ (see [Rosser and Schoenfeld, Theorem 3](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6)). With $m$ clauses the width is at most $2m p_v^3$ for $v\ge1$. Thus even the unary width costs polynomial space to write. The use of prime coordinates to encode Boolean variables has precedents in [arithmetic progression covering](https://www.math.ucla.edu/~pak/papers/hard_presburger3.pdf#page=21). Here a single positive pair realizes a disjunction of residue equalities. No priority claim is made.

## A sharp limit on how many positive clues matter

Suppose the union of the prime divisors of the **positive** gaps has size $k\ge1$. One can retain at most $2^k$ original positive clues without changing **any** feasible starting value. If even one start works, $2^k-1$ suffice. Both bounds are attained, with no negative clues, and all gaps equal to the product of the $k$ primes. Any negative clues are carried along unchanged.

For each prime $p$ introduce a coordinate $T_p$ whose value is the ordinary integer remainder of $x$ modulo $p$. Associate to the pair $(i,j)$ the polynomial

$$
P_{ij}(T)=\prod_{\substack{p\mid j-i\\p\ \mathrm{prime}}}
\left(T_p-((-i)\bmod p)\right).
$$

Use rational coefficients. There is one factor per distinct prime. The product is zero exactly when at least one witness works. An empty product is 1, so a positive gap of one makes an impossible demand as required.

Every variable appears at most once in each monomial. There are only $2^k$ ways to choose which variables appear. Keep any basis selected from the coefficient rows. A start that makes the retained polynomials zero makes every linear combination zero, including every discarded row. Conversely a genuine solution passes the retained subset. If there is a solution, evaluating at it kills every row but sends the constant 1 to 1, leaving at most $2^k-1$ independent rows. For narrower gaps one may replace $2^k$ by the number of distinct subsets of prime supports that actually occur, counting the empty subset and every subset of each support.

For sharpness take one positive pair for each of the $2^k$ binary vectors of residues, using the disjoint construction above. Against any start, choose a vector disagreeing with it at every prime. That pair fails. Remove one vector $b$ and choose a start with residues $1-b_p$. This start fails only the removed row. Hence all rows are indispensable. After dropping one row the system is feasible, and every further deletion introduces a new start by the same argument.

This argument uses the polynomial row-space method familiar from [Jansen and Pieterse on constraint sparsification](https://arxiv.org/abs/1606.03233). The residues here need not be Boolean for the upper bound. The binary grid supplies a matching lower bound. `thin` uses sparse integer elimination with common factors cancelled. It is a separate preprocessing option. The decision tests use uncompressed rows, so their comparison with the basis test is independent. Expansion can itself cost exponential space in $k$. A basis need not minimize the number of clues. For example, $(0,2)$ already implies $(0,6)$, yet the two polynomials $T_2$ and $T_2T_3$ are linearly independent.

`audit_basis` compares **all** starts modulo 30 before and after compression in 4,096 subsets of 12 pairs. It checks the sharp families through five primes, including a direct gcd witness for each deleted pair, and reduces the 30 pairs $(i,i+30)$ for $0\le i<30$ to eight rows. In the four-pair example, deleting the first, second, third or fourth row lets the SK program return residues representing 1, 3, 4 or 6 respectively.

### A control with shorter lists

With 1,200 mixed lists of one to fifteen clues, 497 were feasible. Only 112 of 9,446 rows disappeared. This sample includes negative clues that we never discard and even allows gaps of one. It illustrates why a sharp worst-case cap alone does not predict savings on short inputs. Replay from `research/` with Python 3.14.

```python
from pair_clues import accepts, solve, thin
from math import prod
from random import Random

rng = Random(20261220)
support = [2, 3, 5, 7]
feasible = before = after = 0
for _ in range(1200):
    c = []
    for _ in range(rng.randrange(1, 16)):
        d = prod(p for p in support if rng.randrange(3))
        i = rng.randrange(210)
        c.append((i, i+d, rng.random() < 0.75))
    kept = thin(c)
    starts = {x for x in range(1, 211) if accepts(x, c)}
    assert starts == {x for x in range(1, 211) if accepts(x, kept)}
    x = solve(c)
    assert (x in starts if starts else x is None)
    ps = {p for i,j,b in c if b for p in support if (j-i) % p == 0}
    assert sum(b for i,j,b in kept) <= 2**len(ps) - bool(starts)
    feasible += bool(starts)
    before += len(c)
    after += len(kept)
assert (feasible, before, after) == (497, 9446, 9334)
```

## Executing the search

`solve` implements the branching and implication procedure on the host. `program` constructs an independent closed SK search for positive clues whose listed residues all belong to $\{0,1\}$. That subclass already includes the reduction. It refuses other inputs. The host computes rows, orders the primes and puts each test immediately after its last needed choice. It does not supply the solution.

`Pick97 f z` tries the continuation `f` on true with `f false z` as its failure continuation. `Gate97 b t z` continues via `t z` on success and returns `z` on failure. At a leaf the program ignores the unused continuation and offers its selected values to a reader. A failed search selects the reader's other argument. Induction on the remaining primes shows that the first successful path is returned, or the failure argument if all branches fail. A false completed row rules out every later completion. This is a different algorithm from the polynomial two-choice solver. Literal bracket abstraction and backtracking can both be expensive.

Run `python3 -B research/pair_clues.py`. The host compares 82,241 signed systems of up to three pairs drawn from 40 choices against direct gcds over whole periods. The eight possible sign patterns on the three primes 2, 3 and 5 give 256 subsets of clauses. For each subset we check all eight Boolean assignments against its encoded pairs, compare existence against direct gcds, and replay the SK search with two reducers. The maximum was 2,521 contractions for that family. The three interactive programs have 231, 263 and 358 leaves and take 479, 483 and 669 contractions including application to two free observation markers. The host reads the residues and combines them. Exceeding 500,000 steps would leave a case unknown. No replay reached the cap.

The questions, reduction, program forms and search order were chosen by hand. The returned residues come from execution. The general theorems above use external mathematical reasoning.
