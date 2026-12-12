# Which divisors first appear at a given Fibonacci index?

Write F₀ = 0, F₁ = 1 and Fₙ₊₂ = Fₙ₊₁ + Fₙ. For m ≥ 1 let z(m) be the first **positive** n with m dividing Fₙ. In particular z(1) = 1. This is the classical rank of apparition. We reconstruct two directions of the calculation and use the inverse direction to realize finite covering problems. [Renault on the rank and period](https://webspace.ship.edu/msrenault/fibonacci/RenaultPeriodRankOrderMathMag.pdf) · [Experiment](fibonacci_entry.py) · [Try the operators](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci-entry)

## A short certificate for the first position

The update (a,b) ↦ (b,a+b) is invertible modulo m. Thus (0,1) returns on the finite set of pairs, so a positive hit exists. At the first hit the state is (0,u), where u is invertible modulo m since consecutive Fibonacci numbers are coprime. Linearity gives F(kz+i) ≡ uᵏ F(i) modulo m, with z = z(m). The interval from 0 through z−1 contains just one zero. Consequently

```text
m divides Fₙ   ⇔   z(m) divides n.
z(lcm(a,b))  =   lcm(z(a),z(b)).
```

The second line follows by intersecting the two sets of hit positions. The case m=1 is immediate. This reuses the [earlier zero-return argument](zero_returns.md#the-first-zero-and-the-missing-multiplier).

To prove z(m) = n it suffices to verify the hit at n and a miss at n/p for each **distinct** prime p dividing n. If z(m) were a proper divisor of n, any prime dividing n/z(m) would give a hit at one of these positions. For 12 the earlier probes are 6 and 4. The cost is counted in divisibility questions. Computing an answer to one question can itself take many additions.

Given a hit at b, one can also **find** the first hit. Process the prime factors of b with multiplicity. Replace the current x by x/p whenever it still hits. Before each attempt x is divisible by p because earlier attempts used up at most one copy each. The invariant z(m) | x persists. Any failed removal fixes that prime's exponent at the required value. At the end x = z(m). The public SK term `Rank m b` returns 0 for a failed starting hit.

### Where the starting hit comes from

For the host search we use 3 for p=2, 5 for p=5 and p−ε for every other prime, where ε is 1 if 5 is a square modulo p and −1 otherwise. In a splitting field modulo p the two distinct, nonzero roots of X²−X−1 are either fixed by raising to p or exchanged. Their ratio raised to p−ε is 1. The root formula for Fₙ follows by checking the initial conditions and recurrence, so p divides F at that index.

For the matrix Q with rows (1,1) and (1,0), the identity Qᵇ = Fᵦ Q + Fᵦ₋₁ I follows by induction. If pᵃ divides Fᵦ with a ≥ 1, raising the matrix identity to p gives a scalar matrix modulo pᵃ⁺¹. The linear term gains a factor p, and each higher term contains at least p²ᵃ. Thus pᵃ⁺¹ divides F at position pb. Multiply the prime bound by pᵉ⁻¹ for pᵉ, then take the lcm over the prime powers in m. This gives a sufficient starting hit even when lifting leaves room to shrink. For m=1 take the empty lcm 1. Python uses fast doubling to probe this bound. The SK search accepts a starting index explicitly and checks it.

## Recover all divisors at once

For fixed n all possible answers divide T = Fₙ. Each earlier probe at index n/p excludes all divisors of b = F(n/p). For each prime r in T, write e for its exponent in T and a for its exponent in b. If a < e, put r raised to a+1 in the row for b. Among divisors of T a candidate passes this row precisely when it is a multiple of at least one entry. An empty row makes the whole system impossible.

Select one entry per row and form their lcm. Every valid m is a multiple of such an lcm, and each of these lcms divides T and satisfies all the rows. Keep only the divisibility-minimal lcms. This gives the unique minimal generating list. Multiples are always taken **among divisors of T**. The empty family of rows gives [1]. The single empty row at n=2 gives no solution.

Prune after every row. If x divides y, every future extension lcm(x,c) divides lcm(y,c). Deleting y therefore preserves all possibilities for the final minimal list. This avoids enumerating all divisors in the search once the threshold rows are supplied. Computing the factorizations needed to build those rows can be expensive.

At n=12, T=144. The two forbidden values 8 and 3 give the rows [16,3] and [2,9]. The four pairwise lcms are 16, 144, 6 and 9. Drop 144 because it is already a multiple of a smaller answer. The remaining three generate exactly

```text
6, 9, 12, 16, 18, 24, 36, 48, 72, 144.
```

For example, rejecting every prime already seen earlier would lose **all ten** solutions. The primes 2 and 3 both occur earlier, but their combination 6 first appears at 12.

## A covering problem inside a Fibonacci number

At n=105, the prime factorization of F₁₀₅ = 3,928,413,764,606,871,165,730 has one copy of each of the following primes. Their first positions give every nonempty subset of the three requirements exactly once.

| Prime | First position | Factors covered |
| ---: | ---: | --- |
| 2 | 3 | 3 |
| 5 | 5 | 5 |
| 13 | 7 | 7 |
| 61 | 15 | 3, 5 |
| 421 | 21 | 3, 7 |
| 141961 | 35 | 5, 7 |
| 8288823481 | 105 | 3, 5, 7 |

A selected product first appears at 105 precisely when the selected positions cover 3, 5 and 7. In particular 61 × 421 = 25,681 works even though 15 and 21 overlap at 3. A search restricted to partitions would miss this pair. Multiplying the two first positions would predict 315. Their lcm is 105.

Of the 128 subsets, 8 miss a specified factor, 2 miss two specified factors and 1 misses all three. Inclusion and exclusion give 128−3·8+3·2−1 = **109**. Exactly eight choices are inclusion-minimal. There is one full set, three pairs of complementary sets, three pairs of overlapping two-element sets and one triple of singletons. The eight minimal divisors are

```text
130, 793, 2105, 25681, 283922, 8659621, 59765581, 8288823481.
```

### Realizing a finite set system

Give each point of a finite nonempty universe a different odd prime. Write N for their product and d(A) for the product of the labels of any nonempty subset A. There are two useful realizations.

1. Give A the integer F at index d(A). Its first position is d(A) because Fibonacci numbers strictly increase from index 2 onward and d(A) ≥ 3. Combine selected integers by lcm. The first position of the result is the product of the labels in the union. This uses only the recurrence and the hit law.
2. Give each distinct nonempty A one prime that first appears at d(A). Such a prime exists by Carmichael's primitive divisor theorem, since d(A) is odd and at least 3. Different subsets have different ranks, hence different primes. Now multiplication of selected primes implements union on the positions, and unique factorization preserves the actual selection. For a prescribed family take the carrier to be the divisors of the product of its assigned primes. The hitting divisors at index N correspond exactly to the covers, and divisibility-minimal ones correspond exactly to inclusion-minimal covers. [Yabuta's proof of Carmichael's theorem](https://doi.org/10.1080/00150517.2001.12428701) · [Fibonacci specialization, Theorem 2](https://irma.math.unistra.fr/~bugeaud/travaux/OmegaDef.pdf)

The full factorization of F at index N can contain additional primes and powers. Every minimal product constructed above remains minimal among **all** its divisors, because any proper divisor can only drop selected primes. This is an existence result. It gives no polynomial bound on the work of finding those primes.

An output-size obstruction follows. On r points choose k private points with 1 ≤ k < r. Make k sets, each containing its own private point and no other private point. Assign each remaining point independently to any nonempty selection of the k sets. All these covers are minimal, and the private points distinguish their members. Using one fixed prime per subset, the number of minimal divisors at index N is therefore at least **(2ᵏ−1)^(r−k)**. With ten points and five private points this already forces 31⁵ = 28,629,151 entries in an explicit list. The short first-position test uses just ten earlier probes after the hit. A short decision rule can coexist with a very large complete enumeration.

## Closed SK terms

Names expand by bracket abstraction. Natural numbers are Church iterators, finite lists are Scott lists, and booleans choose the first or second continuation. `0` also selects the second argument. `Test x y` asks whether y divides x. `Div` passes quotient and remainder to its continuation. Observed equality means agreement of the observed numbers, lists or Boolean branches. Basis order is immaterial. These are hand-written algorithms compiled to SK. [Source](fibonacci_entry.py) · [Division](number_division.py) · [Divisibility](number_divisibility.py)

```text
Step     := [h x y] h y (Plus x y)
Fib      := [n] n Step K 0 1
Advance  := [m h x y] Div (Plus x y) m ([q r] h y r)
Hit      := [m n] IsZero (n (Advance m) K 0 (Equal m 1 0 1))
Exact    := [h n v] h n (Fold ([i t] h i 0 t) K v) 0
Peel     := [h p f x] Div x p ([q r] f (h q q x))
Shrink   := [h n v] h n (Fold (Peel h) I v n) 0
Trial    := [g x d] Equal x 1 Nil (Div x d
              ([q r] r (K (g g x (N d))) (Cons d (g g q d))))
Factors  := [n] Trial Trial n 2
Probes   := [n] Fold ([p f t] Equal p t (f p) (Cons (Div n p K) (f p))) (K Nil) (Factors n) 1
First    := [m n] Exact (Hit m) n (Probes n)
Rank     := [m n] Shrink (Hit m) n (Factors n)
Sync     := Fold ([d t] Both (Back d) t) (K K)
Together := [n v l] Exact (Sync l) n v
```

`Hit` reduces each addition modulo m. The pair after i additions contains the two consecutive residues starting at i. `Trial` retries a successful divisor before advancing, so every emitted divisor is prime. `Probes` suppresses adjacent duplicates. `Exact` and `Together` require the full probe list. `First` generates it internally. `Shrink` expects prime factors with multiplicity, as generated by `Rank`. The index, bound and modulus are positive. `Back d` asks whether an index is a multiple of d. `Both` intersects two such predicates. [Earlier predicate definitions](carmichael.py)

```text
Place    := [g x v] v ([y t] Test x y v
              (Test y x (g g x t) (Cons y (g g x t)))) (Cons x Nil)
Insert   := Place Place
PowerJoin := [x y] Test x y x (Test y x y (B x y))
Layer    := [j r v] Fold ([x t a] Fold ([y b] Insert (j x y) b) (t a) v) I r Nil
Start    := [r t] t ([a u] Fold (Layer Join) (Layer PowerJoin r a) u) r
Basis    := [w] w Start (Cons 1 Nil)
```

The input rows to `Basis` are the threshold lists from the given factorizations, each containing at most one positive power per prime. Two prime powers are comparable or coprime, so `PowerJoin` handles the first pair of rows. After that the accumulated numbers can be composite in several primes and require the general [lcm operator Join](repetends.py). `Insert` rejects a candidate divisible by a retained entry, dropping any entries that the new candidate divides. If a smaller entry was already retained, no multiple of the new candidate could have been retained alongside it. Thus the early return is safe.

## Reproduction and limits

Run `python3 -B research/fibonacci_entry.py` and `node research/check_symbols.js`. The host compares the prime bound and fast doubling against successive addition for m=1 through 2,000. It checks the generated lists against direct first hits of 1,249 divisors counted over indices 1 through 50 and 105. For the seven labels at 105 it checks every one of the 128 products by addition, then every family and subchoice, 3⁷ = 2,187 pairs. The proof for arbitrary universes is external mathematics.

Two independent reducers check 18 pairs of first-hit and shrinking computations, ten probe lists, nine Fibonacci bases and a three-row example. They also check seven synchronized selections at 105, an early rejection with an unread list tail and a modular hit at 240. The limit is 500,000 steps per observation. An initial version using an unrestricted lcm even on the first two rows exhausted that budget at index 10. It was recorded as unknown. The specialized version completes the same example in 6,267 steps. Computing a full Fibonacci value before the divisibility test also encountered a recursion-depth limit at position 15. Passing the reduced pair to the next addition resolves this case.

The browser checks small positions directly in SK and uses host-supplied threshold rows for inverse generation. At 105 the host supplies the prime labels and their independently checked first positions. SK generates the probe indices and tests synchronized hits. JavaScript displays the product with exact integers and tests removals by calling the same SK predicate. The complete list of eight minimal divisors at 105 was computed by the Python inverse search.
