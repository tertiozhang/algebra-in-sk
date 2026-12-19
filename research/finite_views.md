# When can an arithmetic learner stop?

[Four cards](../book/en/primes.md#finite-views) · [Reveal a hidden divisor](https://tertiozhang.github.io/algebra-in-sk/#numbers/finite-views) · [Finite experiment](finite_views.py)

We give a program an enumeration of labels 1, 2, … . A hidden bijection h sends the labels to the positive integers. Even the label for the unit is supplied, with h(1) = 1. The program knows no bound relating a label to its value. The available questions are

- D(i,j), meaning h(i) divides h(j),
- L(i), meaning h(i) + 1 is squarefree, subject to the error promise stated below.

A **complete list** query, when allowed, returns all labels dividing one label, in label order. It certifies that none are missing. A product or sum as output means the label carrying the answer. A graph question instead asks if a particular proposed output is correct.

The [preceding theorem](lamp_matching.md) gives first-order definitions even under finitely many wrong lamps. We now ask for terminating computations. A separate, weaker goal is to issue guesses at finite stages, all correct from some stage onward, without a signal for that last change. This is the sense of [E. Mark Gold's limiting recursion](https://doi.org/10.2307/2270580).

| Available observations | Multiplication | Addition |
|---|---|---|
| Pairwise D and exact lamps | Stabilizing guesses, no uniform terminating algorithm | No uniform terminating algorithm |
| Complete lists, no lamps needed | Terminates | Without lamps even uniqueness fails |
| Complete lists and at most E lamp errors, E supplied | Terminates | Stabilizing guesses, including E = 0 |
| Complete lists and an unknown finite number of errors | Terminates | Two nested limits suffice, no uniform terminating algorithm |

These are bounds. In particular we leave open here whether addition always admits a terminating algorithm with complete lists and exact lamps. The last row does not claim that two limits are necessary.

## 1. Four labels and an adversary for every finite run

The first four ordinary values 1, 2, 3, 4 can be replaced by 1, 28, 63, 112. Both have the same divisibility table and lamps on, on, off, on. Yet on the second table neither the sum nor the product of the second value with itself is the fourth. Extending the second assignment by transposing each of 2, 3, 4 with its replacement gives a concrete bijection.

**No program using just D and L decides either graph uniformly, even with perfect lamps.** Run a proposed decider on the identity labeling with input labels (2,2,4). A terminating computation mentions only finitely many labels. Include the inputs, the unit and all queried labels. Keep 1 fixed and send every other value n in this finite diagram to

$$
c n^2.
$$

The divisibility answers are unchanged. For n,m greater than 1, the common c cancels and n² divides m² exactly when n divides m. Apply the [finite pattern lemma](lamp_matching.md) at the distinct addresses n² to choose c > 1 so all the original lamp answers persist. Extend the finite injection to a bijection by pairing the remaining labels and values in increasing order. This can even be done with a finite permutation by completing the partial map on the union of its finite domain and range and leaving everything else fixed.

Each adaptive question therefore receives the same answer, so the program stops with the same verdict. But 4c + 4c differs from 16c, and (4c)² differs from 16c. This refutes the verdict. The same proof excludes a procedure that halts and accepts exactly the positive instances. Returning the correct output label would decide the graph by equality. The argument already works with finite permutations and never corrupts a lamp.

**No uniform bound on changes of the output label.** Suppose a learner always eventually outputs the correct square of label 2. Wait until it is correct in one copy, and preserve the finite history through that stage, including its output label. If the value of label 2 is n, the current answer has value n². Perform the same construction. The old answer now carries cn⁴, but the square has value c²n⁴. The learner must change its answer later in this new copy. Repeat any prescribed finite number of times, preserving longer histories. The final copy forces at least that many changes. This is a statement about output labels, not a lower bound on reversals of a single Boolean test. It constructs a separate copy for each finite bound.

## 2. What complete lists buy

Given complete lists for x,y,z, restrict D to their union. This is a finite downward closed set. Its atoms above 1 are the relevant primes. For each such atom p count the divisors of x whose set of prime divisors is exactly {p}, and do likewise for y,z. These are precisely the positive powers of p dividing the respective values. Denote the counts a,b,c. The equation xy = z holds exactly when a + b = c on every row. With no rows the check succeeds. Enumerate candidate output labels until one passes. Existence and uniqueness guarantee termination.

In a pairwise view through stage s use only labels through s, including the inputs, and perform the same check as a guess. Even an atom may be spurious. For a fixed triple, the three finite lower sets eventually appear in full and the result stays correct. For a product output take the first passing candidate among labels through s, with a default if none passes. Only the actual answer and finitely many earlier labels must stabilize. This proves convergence under any labeling. It supplies no stopping signal.

In the transposition example the visible chain up to label 4 at first has labels 1, 2, 4. Revealing label 7 inserts it between 1 and 2. The row (1,1,2) becomes (2,2,3). At full information the square of label 2 is label 784. The two correct rows there are (1,1,2) and (2,2,4).

## 3. Learning addition with full lists and a known error bound

Use the terminating multiplication procedure above. For each prime label p, write P for its unknown numerical value. A finite multiplier family A **blocks** if there is no t with p not dividing t and every uncorrupted lamp L(a·t) lit for a in A.

From the [width theorem](successor_lamps.md), a family blocks precisely when it represents every unit class modulo P². Each nonblocker admits infinitely many successful t. Each inclusion-minimal blocker has exactly P(P − 1) members. These statements concern the true lamps, even when observations have errors.

**A finite refutation.** Test admissible t in label order. For a success under the observed lamps, record its set of queried product labels {at for a in A}. Retain it if disjoint from the sets already retained. Once E + 1 such successes have been retained, reject A permanently. Indeed, if A truly blocks, each success needs a different wrong lamp. If A does not block, infinitely many true successes survive the finite changes. Each previously retained address rules out at most one t per fixed a by cancellation. Thus greedy retention eventually reaches E + 1. The empty family can be rejected directly. Distinct t alone would not justify counting distinct errors. For P = 2 the family {1,3} truly blocks. Flip only the lamp at 3 from off to on. Both t = 1 and t = 3 now succeed, since their product sets {1,3} and {3,9} share that one wrong lamp.

**Which families to inspect?** At stage s test prefixes of the multiplier enumeration up to s against inputs t through s. Take the shortest prefix not yet rejected. If none is available, give no estimate this round. Starting there, try deleting one multiplier at a time in a fixed order. Keep a deletion if the remaining family has not yet been rejected, then restart the scan. At the end report the remaining size.

A true blocking prefix exists because some finite prefix contains representatives of all unit classes. Let B be the first such prefix. It is never rejected. Each earlier prefix is eventually rejected. On the finitely many subsets of B all rejection tests eventually agree with truth. Hence the process settles at an inclusion-minimal blocker of size P(P − 1). There is no search over all subsets in the algorithm. Restarting after deletion avoids assuming that a finite greedy packing behaves monotonically in A.

This width uniquely determines the positive integer P ≥ 2. Intermediate estimates may be impossible widths. Use any fixed default until a valid one appears. With complete lists, ordinary values of the input labels can now be guessed using their finite prime decompositions. Search for the first output label through s with guessed value equal to the sum of the two guessed inputs. Eventually these guesses, the correct label and all earlier candidates stabilize. This proves convergence for addition including the noiseless case.

With an unknown finite number of errors, repeat for each putative bound E. For too-small bounds individual blocker tests may be wrong but still settle, since successes are scanned in fixed order. Choose one representative of each unit class numerically above all errors. This finite family has no observed successes. Enlarge it to a prefix. Adding the earlier multipliers can only remove successful trials. Therefore some prefix has no observed successes at all. The finite deletion procedure for each p thus settles at every fixed bound. Wrong prime guesses could still make a search for an output label unstable if no label has the desired guessed value. To avoid that problem, first take the inner limit for the numerical guesses of each individual label. At outer stage E use just those limiting values for labels through E and the two inputs. For all E at least the actual error count these are the true values. Eventually the true output label is included too. This gives the stated two-limit upper bound.

## 4. Why an unspecified finite error count matters

Even with complete divisor lists and a multiplication oracle, no uniform terminating algorithm recovers addition if the number of lamp errors is finite but unrestricted. On the identity copy ask whether 1 + 1 has label 2. After termination interchange the numerical primes 2 and 3 throughout every factorization. This permutation preserves the whole labeled multiplication table, hence every divisor list. At the finitely many lamp positions queried, change the new answers back to the originals wherever needed. This is an allowed copy. The transcript is unchanged but the sum has label 3. The proof does not provide the same lower bound for a prescribed small error budget.

## 5. Reproduction and boundaries

Run `python3 -B research/finite_views.py`. The finite search for c sieves arithmetic progressions producing square divisors and intersects the constraints for successive labels. For initial segments of 4, 8 and 14 labels it finds 7, 582 and 56,601 respectively. At 15 labels the range 2 through 60,000 leaves no candidate. Existence beyond the search follows from section 1.

The host builds the visible prime-power counts. A fixed 128-leaf SK term checks all rows by adding Church numerals and comparing the result to the third count. The two reducers check six partial views and all 8,000 triples on labels 1 through 20 using complete lists in the transposed copy. Repeated row lists share a cached verdict. The [interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/finite-views) runs the SK term on the supplied rows.

A separate host experiment isolates section 3 using the identity copy with multiplication supplied. With flipped lamp positions 3 and 8 and bound 2, the estimates for prime 5 at stages 4, 8, 16, 64, 256, 2048 and 4096 are 3, 3, 4, 7, 11, 21 and 20. A finite estimate can overshoot. As an order check, start Python's Random(210), and for P = 2, 3, 5 in order make three fresh shuffles each of values 2 through 32, leaving all other labels fixed. Keep the same two wrong numerical positions and the same bound. For P = 5 the three estimates at stage 4,096 are 21, 23 and 20. At 8,192 and 16,384 all three are 20. The finite stage depends on the enumeration. The convergence argument, adversary and distinction between the two interfaces are external proofs. No claim of priority is made.
