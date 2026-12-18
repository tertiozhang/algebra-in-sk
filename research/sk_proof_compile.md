# A proof can be a program that generates the instructions

[Compiler](sk_proof_compile.py) · [Literal cost theorem](sk_proof_cost.md) · [Shared proofs](sk_proof_rotation.md)

The same [SK checker](sk_matching.md) accepts both a list of rank instructions and a shorter SK program implementing that list's action. Only the proof changes. There is no unpacking step in Python.

## A tiny reversal

Take $x+x+y+x=x+y+x+x$. We can choose the first equal negative at every step, or use position 2 on the first step to make the rest all zero. The first strategy is strictly better for **both** scores in the literal encoding. Then we let the program express repetitions.

| Ranks | Original leaves | Original steps | Shortest compiled leaves | Steps for that spelling |
|---|---:|---:|---:|---:|
| 0,1,0,0 | 99 | 2,196 | 46 | 2,153 |
| 2,0,0,0 | 104 | 2,283 | 42 | 2,238 |

The compiler examined all six possible pairings. Its shortest proof uses the second list. Its fastest uses 50 leaves and 2,151 steps for the first list. Pruning a pairing because another dominates it **before compilation** could remove the shortest result.

## Programs accepted by the same interface

Let a program p for a word of ranks satisfy $p\,f\,z\to^* f\,r_1(f\,r_2(\ldots(f\,r_n\,z)))$. The equations here are about application and may use unreduced arguments. The following constructors use only application and $S,K$, with $I=S K K$ and $B=S(K S)K$.

```text
One r        = S I (K r)
Join p q     = S (S (K B) p) q
Repeat m p   = S (K m) p
```

`One r f z` applies f to the rank and the seed. `Join p q f z` reaches `p f (q f z)`. `Repeat m p f z` reaches `m (p f) z`, so a Church numeral m repeats the action of the entire word p exactly m times.

We generate a finite dictionary for the needed numerals. Start with `S K` and I for zero and one. Try successor, products `B a b` and positive powers `b a` for $a^b$. Apply each candidate to two fresh symbols and require exactly the intended chain of applications. Keep nondominated leaf and open step counts at each number. This is a heuristic for generating the dictionary, particularly for powers. No global optimality of the dictionary is asserted.

For a fixed dictionary, compile every contiguous subword by all splits and by every exact repetition of a shorter block. For a singleton try each retained numeral spelling. Retain one representative per nondominated pair of length and work, shortest first. This last pruning is safe within these constructors because all enclosing scores below are increasing in child scores.

## Computing the scores

Define W to include the work of the rank program and the numerals it passes, excluding the consumer. Let $w(r)$ be the steps for the numeral representing r applied to a fresh action and seed. In a repeat, m denotes the repetition count and M its numeral term.

| Constructor | Leaves | W |
|---|---:|---:|
| One r | $5+\lvert r\rvert$ | $4+w(r)$ |
| Join p q | $7+\lvert p\rvert+\lvert q\rvert$ | $7+W(p)+W(q)$ |
| Repeat M p | $2+\lvert M\rvert+\lvert p\rvert$ | $2+w(M)+m W(p)$ |

A single instruction delays r under K once, so its charge includes that step. Join takes 7 contractions to reach the composition and Repeat takes 2 to expose M. Every numeral in the dictionary builds an iteration by successor, composition or iteration of an iterator. Thus each iteration demanded in a complete replay consumes one copy of the nested action. A successful checker consumes all positions, and within each position every skip and the final deletion. Substituting the consumer therefore preserves the work above, charging its own operations separately. Equivalently, replace the numeral's fresh action by the deletion step and its seed by the initial pop in the open reduction. Each occurrence is demanded once along the successful path. On a failing proof some calls can be discarded, so this accounting applies only to successful proofs.

The observer `[i t] cell (i tick zero) t` introduces seven steps per instruction and one extra delayed tick per unit of rank. Removing those charges gives W. We check this independently by reading every compiled instruction, then running the whole proof against the polynomial checker. The original literal word has work $19n+3+\sum_i w(r_i)$ by the open transitions of [the cost theorem](sk_proof_cost.md). For a fixed equation, the rest of the checking cost is a constant plus $(80+d)\sum_i r_i$, where d is the dimension. Hence one literal replay calibrates the constant for all valid proofs on that equation.

Example: 64 copies of x on each side admit a proof of 64 zeros. The original list needs 1,540 leaves and 27,099 steps. The shortest spelling found here takes 38 leaves and 26,743 steps. The checker is unchanged and the step reduction is much smaller than the code reduction.

## Back to the argument about primes

Run `python3 -B research/sk_proof_compile.py` for the short examples. Use `--all-proofs` for the extended replay of both [elimination identities](prime_elimination.md). For each pairing the dynamic program retains one representative of each nondominated score. The extended run reads back and checks every final representative in the “Replayed” column. It then merges the frontiers across all pairings. Entries in the last two columns give leaves followed by contractions.

| Identity | Pairings | Replayed | Overall nondominated scores | Shortest compiled first-match list | Shortest across pairings | Fastest across pairings |
|---|---:|---:|---:|---:|---:|---:|
| Degree five | 192 | 18,297 | 78 | 569 leaves | 563 / 125,522 | 936 / 124,866 |
| Degree four | 576 | 68,020 | 197 | 827 leaves | 704 / 102,326 | 1,438 / 101,131 |

For the degree-four certificate the original first-match list was 1,683 leaves. Choosing a different pairing **after** allowing compression saves another 123 leaves over compiling that same first-match list. It makes the block of positions 4,2,0 occur twice in succession and creates other repeated pieces. The 704-leaf result is attained with the following rank list.

```text
10 10 13 19 22 21 17 19 16 0 2 4 10 10 10 11 11 9 9 4 2 0 4 2 0 0 1 0
```

Only the stated grammar, dictionary and input order are covered by the reported optima. For an asymptotic result independent of this compression grammar see [one proof for many rotations](sk_proof_rotation.md).
