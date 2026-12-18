# A longer prime operator can save an exponential number of steps

[Program](prime_flip_cost.py) · [Where the switches are used](prime_memory.md) · [Seven-leaf lower bound](prime_branches.md)

The 32-state prime reader needs a switch on $L=K$ and $R=S\,K$. Require both $F\,L\to^*R$ and $F\,R\to^*L$ as **literal normal forms**. The fastest switch for twelve repetitions and the shortest switch differ by a single subtree.

```text
A = S S (K (K K))
T = S A S                7 leaves
U = S A (K (S K))        9 leaves
```

We count single S/K contractions in the full leftmost outermost reduction of $F^e L\,x\,y$, with x and y distinct free atoms. Here $F^e L$ means nesting e copies of F around L. There is no intermediate decoding, graph sharing or memoization. The output must be x for even e and y for odd e.

| Repetitions | T | U | T with each inner flip normalized first |
|---:|---:|---:|---:|
| 1 | 6 | 7 | 6 |
| 2 | 12 | 13 | 12 |
| 3 | 28 | 19 | 17 |
| 12 | 694 | 73 | 67 |
| 20 | 11,254 | 121 | 111 |
| 36 | 2,883,574 | 217 | 199 |
| 40 | 11,534,326 | 241 | 221 |

All entries follow from the recurrences below. The default experiment also executes the three orders through e = 20. In a longer native run T was verified through selected even inputs up to 36. At 38 and 40 the native workspace ran out. For those large T cases the counts are **predictions by proof**, with execution status unknown for the attempted runs. U was directly checked at 40.

## Why the change works

For $F=S\,A\,B$ the first three steps of $F\,z\,x\,y$ give

$$
z\,(B\,z)\,\big((K\,(K\,K)\,z)(B\,z)\big)\,x\,y.
$$

The second branch reduces to K in two steps without using B. If z selects the first branch it behaves as L, so using $S\,z$ there gives the same normal form as the constant R. This replacement is valid **on the two states**. At the identity I, T returns $S\,I\,K$ and U returns I. A global substitution of T by U would be unsound.

Let $d_e$ be the cost of T. The cost of reaching a selected argument is independent of that argument, since the variable it replaces is reached at the head with no other pending arguments. This also follows inductively from the displayed reduction.

* $d_0=1$.
* At even positive e, z selects the second branch. Add three initial contractions, two to expose K and one to select x. Thus $d_e=d_{e-1}+6$.
* At odd e, z selects $S\,z$. Now $S\,z\,x\,y\to z\,y\,(x\,y)$, so the entire computation of z occurs a second time. Thus $d_e=2d_{e-1}+4$.

Hence $d_{2m}=11\cdot2^m-10$ and $d_{2m+1}=22\cdot2^m-16$. In U the first branch is $(K\,R)\,z$, which takes one step to R and two more to select y. Both branches now add exactly six, giving $6e+1$. Under the alternative inside-first schedule each T flip costs four steps on L and seven on R, then reading costs one or two respectively. The same T tree consequently admits a linear schedule.

## A bounded optimality certificate

For e = 12, U is the **unique** cost minimizer among the 862,118 raw ordered SK terms of sizes one through nine satisfying both exact switch laws. The result is for this cost, order, carrier and size bound only.

1. [The grammar certificate](prime_branches.md) rules out a family unable to return bare K. The earlier search through seven leaves has only T.
2. Check the remaining eight- and nine-leaf terms with up to 64 steps per law. On verified switches test the twelve-fold reading with a separate limit. Five size-eight and 49 size-nine candidates finish both checks, with best observed costs 757 and 73. U alone attains 73 among the completed comparisons.
3. Retain every unresolved case. Of 1,476 candidates, 1,475 exceed 73 steps **on the actual cost objective**. One reaches an incorrect output within that budget. The former could still be valid switches, but cannot tie or beat U. The latter cannot meet both laws by confluence. Thus the optimization question is settled even though the list of all valid switches is not.

## The complete prime reader

The interactive [prime memory](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory) uses T to expose the original construction. Pass `actions=FAST` to `consume` to use U. The experiment checks equality on 192 transitions. It also feeds the word 2 followed by e copies of 3 to the full reader, without normalizing the intermediate states. At e = 34 it takes 2,097,839 contractions with T and 975 with U. Both select the prime 3. The ratio of contraction counts is about 2,152. Run the wall-clock comparison separately, since allocation and interpreter overhead need not scale with the step count.

```sh
python3 -B research/prime_flip_cost.py
python3 -B research/prime_flip_cost.py --search
python3 -B research/prime_flip_cost.py --benchmark
```

The benchmark takes the median of nine warmed dual reductions per variant and excludes constructing both input trees. The larger runs are optional. A workspace or step limit is not a mathematical counterexample.

### A local timing observation

With Python 3.14.3 and the native CPU dual reducer, three repetitions of the benchmark after the enumeration jobs finished gave the following medians in microseconds.

| Variant | Run 1 | Run 2 | Run 3 |
|---|---:|---:|---:|
| T | 25,568.750 | 24,606.625 | 24,764.208 |
| U | 25.167 | 25.083 | 24.833 |

The ratio of the two median-of-medians is about 987 on this **one repeated word**. This is a change to the SK program. It is not an estimate of acceleration for the whole prime search. The smaller input in the browser is deliberately capped at twelve factors.
