# Recovering part sizes from partition counts

Two ways to make 3 from unlimited ones and threes are 1+1+1 and 3. Under a one-copy limit, the new sizes 1, 2 and 3 make it as 1+2 or 3. This agreement extends to every total by adding the sizes 4, 6, 8, 12, … along the doubling chains from 1 and 3. Under a two-copy limit, however, the counts at 1 and 2 force size 1 in and size 2 out. The smaller parts then give no way to make 3. Adding size 3 gives just one way. The target requires two.

All sizes here are positive integers, each size has one kind, and order within a sum is ignored. The empty sum contributes one at zero. A bounded model uses each allowed size at most r−1 times for a fixed integer r ≥ 2. The unrestricted model permits any multiplicity. Functions are equal here when they return equal natural counts at every nonnegative total.

## Inverting a finite prefix

Fix either multiplicity convention and suppose the counts through total d−1 have forced the smaller allowed sizes. Let L count their partitions of d. Larger sizes cannot contribute at d. Allowing d adds exactly its one-part partition because all parts are positive. Thus the only possible counts at d are L and L+1. The first forces d out, the second forces it in, and any other count rules out every extension. Start with the required count 1 at zero. Induction proves uniqueness of every decision and minimality of the first rejected index. A successful prefix through N admits every choice of larger sizes. Even the membership of N cannot in general be predicted from earlier counts: adding N changes none of them.

In the program the current coefficient stream starts at 1,0,0,…. For each newly forced size d, an unrestricted update multiplies the series by 1/(1−x^d). A bounded update adds its first r shifts, including the unshifted copy. Both operations use only addition and natural-number iteration. The decoder returns [1, …sizes] on a finite success, or [0, d, low, high, observed] at the first contradiction. This detects both too few and too many partitions. At index zero the two bounds coincide. The empty input specifies no counts and forces no sizes.

## Equality at all totals

Let A be the unrestricted sizes. For an individual size a, write the multiplicity in base r. Its digits give a weight-preserving bijection from any number of copies of a to at most r−1 copies at each tagged position a, ra, r²a, …. It is equivalent to the formal identity

```text
1/(1−x^a) = product over j ≥ 0 of (1 + x^b + ... + x^((r−1)b)),   b = a r^j.
```

Each coefficient of the product uses only finitely many factors. If the chains from distinct members of A are disjoint, forgetting their tags preserves the bijection. Their union is the unique bounded set B giving every count. This is the unrestricted-to-bounded direction of Subbarao's characterization of Euler pairs of order r. In the reverse direction, a bounded set B has an unrestricted partner exactly when rB is contained in B. Then A consists of the members of B outside rB. Necessity follows by the same uniqueness of initial coefficients, or by cancelling the factors in the finite-degree expansion of the product. Equivalently, the exponent of (1−x^n)⁻¹ in the bounded model is the indicator of n in B minus the indicator of n in rB; these integer exponents are unique by inspecting their first difference. [Subbarao, *Partition Theorems for Euler Pairs*, Theorem 2.6](https://www.math.ualberta.ca/~subbarao/documents/1971Euler.pdf#page=4) · [Earlier SK conversion for odd and distinct partitions](partitions.md)

If chains meet, their first repeated position b must itself belong to A. Otherwise both chains would already meet at b/r. Exactly two chains reach this first position, since at most one can have appeared at b/r. In the tagged model the two new, differently tagged one-part partitions at b give L+2 ways, while a single bounded size can give at most L+1. Equivalently, the first impossible total is the smallest b in A with an earlier a in A satisfying b/a = r^j for some j ≥ 1. Thus the short pair (a,b) certifies a failure even if a reader has seen only shorter prefixes. For finite A, dividing b repeatedly by r and asking whether an exact quotient belongs to A locates the pair without generating any partitions. Our SK term takes a strictly increasing list of positive sizes and returns the nearest such ancestor of the first failing b.

## Which repetition limits can fail?

Use the radix r as the label for a cap of r−1 copies. For a **finite** unrestricted A, each integer ratio t=b/a>1 of two distinct sizes forbids exactly the radices r with t=r^j for a positive integer j. Take the union over all pairs. For A={1,64}, the complete forbidden set is {2,4,8,64}. For example 16 divides 64, yet no positive power of 16 equals 64, so a cap of 15 copies works.

Precisely the finite sets of radices closed under taking integer roots of exact powers can occur as the full forbidden set. Necessity follows from the ratio test: if t=r^j and r=s^i, then t=s^(ij). For sufficiency take each maximal member t under the relation “is a positive power of”. Choose a different prime q greater than every requested radix for each such t, and include q and qt in A. Across two different pairs no integer division is possible because each pair has its own prime marker and all ratios are smaller than every marker. Inside a pair the only ratio greater than one is t. The resulting forbidden radices are precisely the prescribed ones. The empty set of restrictions is realized by the empty alphabet or any singleton.

For example, to forbid precisely 2 and 6, the tempting alphabet {1,2,6} also forbids 3. The four sizes {7,14,11,66} work, and four are necessary. Any realizing alphabet has actual integer ratios 2 and 6, since these radices cannot be positive powers of each other and every integer ratio is itself forbidden. With at most three sizes the two ratios must share an endpoint. If their edges form a chain they also give ratio 12. If they meet at their common larger or smaller endpoint, the other two sizes give ratio 3. Either extra ratio contradicts the requested set. This classifies finite spectra and gives a sharp example. A minimum-size construction for every spectrum is left open here. We claim no historical priority.

## Closed SK terms

Brackets eliminate variables by the project's abstraction rules. A stream passes its head and tail to a reader. Zip Zip adds streams, Pad prepends zero, Unit has only one empty sum, and At reads a coefficient at a given index. Lists use Cons and Nil. TakeStep from the previous experiment applies a handler to the current head and the folded tail. The SK term Allow adds an unrestricted size.

```text
Cap := [rdt] r ([u] Zip Zip t (d Pad u)) (Zeros Zeros)
Counts := [hv] Fold h Unit v
Take := [nt] n (TakeStep Cons) (K Nil) t
Bad := [dlua] Cons 0 (Cons d (Cons l (Cons u (Cons a Nil))))
Walk := [ghdtvc] v ([aw] ([l] Equal a l (g g h (N d) t w c) (Equal a (N l) (g g h (N d) (h d t) w (B c (Cons d))) (Bad d l (N l) a))) (At d t)) (Cons 1 (c Nil))
Decode := [hv] v ([av] Equal a 1 (Walk Walk h 1 Unit v I) (Bad 0 1 1 a)) (Cons 1 Nil)
Sample := [nv] Take (N n) (Counts Allow v)
Compare := [rnv] Decode (Cap r) (Sample n v)
Up := [grmnyz] Div n r ([qu] IsZero u (m q (y q) (g g r m q y z)) z)
Probe := [rmbt] Up Up r m b ([a] Cons a (Cons b Nil)) t
Clash := [rv] Fold (Probe r ([a] Member a v)) Nil v
Reach := [rvn] IsZero n 0 (Member n v K (Up Up r ([a] Member a v) n (K K) 0))
```

Walk carries the next total d, the stream t of counts from the smaller accepted sizes, the unread observations v, and a function c adding the recovered sizes in order. The rule h is either Allow or Cap r. No subtraction is needed when comparing an observation to its two allowed values. Compare generates the unrestricted counts and passes them to the bounded decoder within SK. On the input [1,1,1,2 | unread] with r=3 it suffices to run Decode to reject before examining the open tail. The measured 6,254-step reduction to the report uses only the S and K rules and holds under every substitution for that tail. A success for an entire infinite stream requires a separate mathematical argument; arbitrary complete finite prefixes are available via Take.

## Checks

Run `python3 -B research/partition_alphabets.py`. Enumeration of unordered partitions through total 9 independently checks 2,048 coefficient profiles for four multiplicity conventions. Exhaustive lookup of possible alphabets also checks the first failure in 16,384 short count inputs. For the 512 subsets of sizes 1 through 9, radices 2 through 10 yield 1,576 collisions, each checked against the first rejected coefficient. For every remaining pair the recovered prefix through 18 agrees with the disjoint chains. Of all 2,048 subsets of radices 2 through 12, exactly 960 are root-closed; for each the constructed alphabet has exactly that forbidden set.

Two SK reducers agree on 40 raw decodings, 21 chain searches and 15 fully composed readings, with respective peak step counts 13,242, 4,032 and 28,506 under a 500,000-step limit per observation. A further 72 queries of the SK chain-union predicate Reach had a maximum of 4,472 steps. Given a nonempty finite source with disjoint chains, the alternative alphabet is necessarily infinite: finitely many bounded sizes have a finite maximum sum. Reach tests membership by repeated exact division and needs no bound on the queried size. If chains meet it still computes their union, but that union fails the partition identity. The algorithms, proofs and encodings were specified by hand. SK reduction recovers the actual sizes, computes coefficients and returns conflicts. The finite realization algorithm and spectrum checks run in Python. The general characterization comes from the arguments above. [Source](partition_alphabets.py) · [Explore the counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/partition-alphabets)
