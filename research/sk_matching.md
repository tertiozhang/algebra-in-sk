# When a proof is another SK program's input

[Try a proof](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-pairs) · [Programs](sk_matching.py) · [Positive and negative evidence](sk_verdict.md) · [Application to primes](prime_elimination.md)

## What does a proof look like?

Consider $(k+1)(k-1)=k^2-1$. Move the right side to the left. The [formal polynomial encoding](sk_polynomial.md) supplies two lists in distribution order.

| Positive | Negative |
|---|---|
| $k^2,k,1$ | $k,1,k^2$ |

Give the checker the list **[2, 0, 0]**. For the first positive piece, take position 2 of the negatives, starting at zero. Check that the exponents agree and remove that piece. Now the negatives are $k,1$. Take position 0 twice. A check succeeds only when both lists and the certificate end together. The ranks refer to the **current** list. Removing a piece rules out spending it twice.

Write a proof as a Church list of Church numerals, with each abbreviation expanded by bracket abstraction.

```text
End         = [a z] z
Prepend     = [h t a z] a h (t a z)
proof       = Prepend 2 (Prepend 0 (Prepend 0 End))
proof f z   →* f 2 (f 0 (f 0 z))
```

The proof is a closed 80-leaf SK term. When the checker supplies its own operation f the proof drives that check. Give the **same proof** a different operation and it displays its instructions. No arithmetic meaning is assumed for an arbitrary untyped input. The certificate grammar and the polynomial input grammar are part of the claim.

## Consuming a proof

Use a Scott list for the pieces that are left. Let T and F select their first and second arguments respectively.

```text
Nil           = K
Cons          = [u t n c] c u t
Pop           = [t j] t F j
NextPop       = [q t j] t F ([u h] q h ([v w] j v (Cons u w)))
Delete i      = i NextPop Pop
Done          = [p n] p (n T ([u t] F)) ([u t] F)
Step i r p n  = p F ([u t] Delete i n ([v w] Same u v (r t w) F))
Check a c     = c Step Done (Positive a) (Negative a)
```

Here a represents the difference of the two input expressions. Its two sign handlers build the lists by keeping one sign at a time. `Same` compares every coordinate of two monomials, and r is the checker built from the remaining proof. By induction on i, `Delete i` fails for an absent position and otherwise passes the selected piece and exactly the other pieces in order to j. By induction on the proof, success pairs every occurrence of both signs bijectively and preserves every exponent. This implies formal equality. The web exercise also uses a prefix version with the terminal check replaced by T. It reports individual moves only. A complete solution must pass `Done`.

## Generating a proof

Scan the negative list for the **first** equal piece, counting from zero. If it exists, record that rank and delete the piece. Repeat on the next positive piece. Choosing the first is sufficient because removing any one equal piece has the same effect on all multiplicities. If a positive piece cannot be matched, or negatives remain at the end, the two multiplicities for some monomial differ. This proves completeness for inputs from the stated grammar. Recursion in the search is expressed by self-application. Each recursive call within a scan has a strictly shorter remaining list. The outer computation folds a finite signed expansion.

`automatic` does this search in SK and returns just a Boolean. `producer` additionally builds a proof as data. Abstractly it returns `[y n] y proof` or `[y n] n`. The following closed composition takes only the polynomial difference. There is no host decoding between generation and checking.

```text
Replay = [a] Producer a (Check a) F
```

`extract` reads the ranks through free labels for inspection. `propose` is an independent Python implementation used in tests. Neither is needed by `Replay`. With the simple option type an absent proof and a rejected proof can both lead to F. For separate, checkable outcomes use [the three-way validator](sk_verdict.md).

## Costs

S/K contractions to a pair of observation labels, using the original distribution order. “Proof” counts leaves of the supplied rank list. The “Check” column excludes its discovery. “Find + check” includes creating and consuming it in the same SK computation, with no display pass. “Decide” omits constructing an explicit proof. The original [recount](sk_polynomial.md) checks every coefficient with multiplicity. It was run unsplit with the Python reducers for the two largest cases.

| Equation | Pairs | Proof | Recount | Check | Decide | Find + check |
|---|---:|---:|---:|---:|---:|---:|
| Difference of squares | 3 | 80 | 12,264 | 2,136 | 2,237 | 4,787 |
| Logarithmic derivative | 14 | 451 | 655,319 | 31,589 | 45,309 | 80,452 |
| Divisibility | 15 | 600 | 813,778 | 39,733 | 78,304 | 123,903 |
| Boundary cubic | 10 | 381 | 290,105 | 17,318 | 31,676 | 52,502 |
| Special half | 10 | 339 | 134,666 | 8,807 | 13,016 | 24,461 |
| Shared quadratic | 6 | 166 | 61,054 | 5,227 | 5,929 | 12,103 |
| Double root | 9 | 222 | 117,341 | 6,460 | 6,629 | 14,143 |
| Degree-five eliminant | 28 | 1,768 | 4,420,484 | 125,109 | 368,038 | 513,042 |
| Degree-four certificate | 28 | 1,683 | 3,695,400 | 101,370 | 289,113 | 409,171 |

The last two [identities](prime_elimination.md) previously exhausted native workspace on an unsplit recount. Both now run unsplit on the native and independent Python paths. Even after paying to find a proof the second uses about one ninth as many contractions. The previous search for the algebraic equation itself, parsing, term sizes, printing and wall time are separate costs. For six coordinates the checker, direct decision operator, producer and composed operator have 1,453, 2,568, 2,843 and 4,303 leaves before the input. A short proof and a short checker are different objectives.

## Tests beyond the motivating example

Run `python3 -B research/sk_matching.py`. The audit tries all permutations for two letters through four pieces per side and all legal rank lists on those equal multisets, including wrong orderings and multiple proofs. It separately checks invalid length, out-of-range, duplicate use, altered right sides and insufficient budget. For the table with independent Python reducers, run `cd research` then `SK_ENGINE=python python3 -B -c "from sk_matching import demonstrations; demonstrations()"`.

The optional `--cubic` repeats the complete [1,449,616-pair comparison](sk_polynomial.md). It checks the readback against an independent proposal and every verdict against the interpolation oracle.

| Input | Pairs | Recount | Decide | Find + check | Pairs where find + check beats recount |
|---|---:|---:|---:|---:|---:|
| Equal | 101,576 | 207,618,076 | 70,282,028 | 160,134,080 | 63,160 |
| Unequal | 1,348,040 | 1,790,579,180 | 1,011,139,009 | 1,144,222,853 | 1,120,065 |

On unequal inputs “Find + check” here stops when no pairing exists. It does not independently certify that negative answer. The stronger [two-sided version](sk_verdict.md) does. Supplying the whole proof for each equal input costs 79,672,130 checking steps across the batch. Proofs can save work but do not uniformly win on small expressions. The method can still have quadratic scanning cost and exponential expansion in the original expression size.
