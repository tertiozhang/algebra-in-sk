# Algebra in SK

**Reconstructing and exploring mathematics with SK combinators.**

[中文版](README.zh-CN.md) · [Research notebook / 研究日志](研究日志.md) · [Daily reviews in Chinese](reviews/README.md) · [Methods and data / 实验方法](EXPERIMENTS.zh-CN.md)

[Computational shortcuts](research/shortcuts.md) · [Experiment finder](research/methods.md) (both in Chinese, with source links) · [Automatic shortcuts and benchmarks](research/shortcut_rules.md)

## Long-term research agenda

Starting from the two basic combinators S and K, we aim to reconstruct mathematics through experiments, investigate how mathematical objects, operations and laws arise, find simpler and more unified ways to organize mathematical knowledge, and systematically explore structures that mathematics has yet to study in depth.

<a id="original-idea"></a>

### Original motivation and open questions

The project founder's starting idea, [translated from Chinese](README.zh-CN.md#original-idea)

> Since SK is Turing complete, its world should contain all of mathematics, including what we have already discovered and what we have yet to discover.
>
> So let's construct all of mathematics in it.

Imagine rediscovering mathematics in a world with only two reduction rules. As we build objects, operations and proofs, which concepts keep reappearing? Which depend on [how we represent and observe objects](book/en/reading-one.md)? Would the resulting body of knowledge look like mathematics today? Might a structure we have yet to name connect several familiar branches?

“All of mathematics” is a long-term ambition. [Turing completeness](https://arxiv.org/pdf/1507.06944#page=3) means that SK can implement any computable process. For example, given an effectively encoded formal system with mechanically checkable proofs, we could enumerate finite strings, check which are proofs and read off their conclusions. These may include theorems no one has discovered yet. This gives no guarantee of enumerating every mathematical truth or representing every abstract object individually by a finite SK term.

Even if we can list many theorems, [which laws are worth finding, proving and reusing](研究日志.md#proof-reuse)? Does a law shorten other proofs, speed up computation or help us construct new operations? Each question needs its own test.

<a id="substitution"></a>

### A conjecture about extending mathematics by substitution

> I have noticed that this kind of mathematical extension comes about by replacing SK expressions. — [Project founder, translated from Chinese](README.zh-CN.md#substitution)

Keep the way expressions are combined and replace the terms for the objects and operations. Which relations survive? Which new laws emerge? With `I = S K K` and `D[A] = S A I`, we have `D[A] x →* A x x`. Replace natural-number addition with [integer addition](book/en/natural-numbers.md#what-changes-when-we-allow-subtraction) and embed n as the pair representing n − 0. Doubling extends to the integers. Replacing addition by multiplication instead gives squaring, an analogy using the same template.

To verify an extension we must specify the embedding and check preservation of the old operations under the chosen equality, for example `ι(A x y) = A′ (ι x) (ι y)`. Substitution constructs a new term. Reduction still follows the two SK rules. Can we [leave holes](research/equation_holes.md) and search for replacements that preserve the old relations and generate new structure?

## Start from scratch

1. Take [Lesson 1](book/en/01-reading.md) to read an expression using two rules. [Book One with exercises](book/en/README.md)
2. Open [Natural numbers](book/en/natural-numbers.md) and expand zero, one and addition in the [calculator](https://tertiozhang.github.io/algebra-in-sk/#numbers). How can `I` and `N 0` both count as one if neither reduces to the other?
3. In the [Prime lab](book/en/primes.md), hide some information and see what you can still determine.

## From reduction to mathematics

The [project review](reviews/2026-12-27-audit.en.md) explains what we checked and what remains open. Four questions connect the experiments.

| Question | Examples |
|---|---|
| Can we search for the objects along with their operations? | [Group search](research/joint_groups.py) · [Solving simultaneous equations with holes](research/equation_holes.md) |
| What can a program tell if it also receives multiplication as input? | [One group, 62 implementations](reviews/group-extensions.md) · [From two answers to 8,192](book/en/group-operations.md) |
| What laws arise from SK reduction itself? | [When two terms merge](research/sk_choices.md) · [Why reduction lengths have no gaps](research/step_intervals.md) |
| Which parts of a proof can SK find or check? | [Searching for a recurrence certificate](research/hidden_proof.md) · [Two sizes for the same proof](research/sk_shared_proof.md) · [Finding and checking a minimum set of premises](research/sk_premises.md) |

## Topic index

[Two ways to write one](book/en/reading-one.md) · [Counting additional inputs](book/en/waiting.md) · [All realizable operations](research/waiting_numbers.md) · [Waiting forever in seven symbols](research/waiting_infinity.md)

[If every finite input agrees, what about ∞?](book/en/extending-waits.md) · [Constructing and counting every extension](research/waiting_extensions.md)

[Are two laws enough?](book/en/two-laws.md) · [Four optimal bases and the proofs they generate](research/waiting_identities.md)

[Give a proof to SK](book/en/two-laws.md#proof-as-input) · [Which lemmas pay for themselves?](research/sk_equations.md)

[What if we add associativity?](book/en/which-laws.md) · [All extra equational laws](research/waiting_theories.md) · [An SK solver that returns executable counterexamples](research/sk_consequence.md)

[Writing the shortest equivalent law in SK](book/en/which-laws.md#write-a-new-law) · [Why evaluating it first changes a quadratic cost to a linear one](research/sk_law_compression.md)

[A program that computes another program](book/en/compiling-a-splice.md) · [Pure SK compilation](research/splice_compiler.md) · [A sharp saving of 37 leaves and 24 steps](research/splice_costs.md)

[Majority recognizes every splice](book/en/majority-test.md) · [Which single SK tests suffice?](research/rectangle_tests.md)

[What can two objects make together?](book/en/generating-objects.md) · [Realizing any finite closure system in SK](research/closure_presentations.md)

[Divisibility without matching the primes](book/en/primes.md#anonymous-powers) · [Three sharp bounds and a synthesized SK test](research/anonymous_powers.md)

[The missing prime names](book/en/primes.md#anonymous-windows) · [Sharp recovery limits and a unique ambiguity](research/anonymous_windows.md)

[When one divisor answer is wrong](book/en/primes.md#divisor-noise) · [Sharp query bounds](research/divisor_noise.md)

[One parity row, four futures](book/en/primes.md#four-states) · [How much memory does an insertion cost?](research/four_states.md)

[Five numbers and a wrong product](book/en/primes.md#window-repair) · [Recovery thresholds and disjoint paths](research/window_products.md)

[Two neighbor pairs pin prime names](book/en/primes.md#successor-tags) · [Why even the order can be forgotten](research/successor_tags.md)

[Can three products recover a missing square?](book/en/primes.md#missing-squares) · [All shortest linear certificates](research/missing_squares.md)

[One encoding for every prime cutoff](book/en/primes.md#prime-cutoffs) · [Order of the shared change](research/prime_cutoffs.md)

[One neighbor per lamp](book/en/primes.md#divisor-chains) · [Changing coordinates and recovering hidden inputs](research/divisor_chains.md)

[Finding 1 with two lamps](book/en/primes.md#power-roots) · [When perfect powers leave several possible units](research/power_roots.md)

[Which unit should we borrow?](book/en/primes.md#common-paths) · [Rewrites valid in every numbering](research/common_paths.md)

[Why multiplying by 1 can unblock a calculation](book/en/primes.md#product-space) · [Space for local product rewrites](research/product_space.md)

[Two questions in one divisor](book/en/primes.md#divisor-batches) · [Five calls for 81 operations](research/divisor_batches.md)

[The middle of 6, 10 and 15](book/en/primes.md#divisor-median) · [Learning an operation on one edge](research/divisor_median.md)

[One observer, three parties](book/en/primes.md#split-views) · [Exact recovery criteria](research/split_views.md)

[Can a parity row still be edited?](book/en/primes.md#split-memory) · [Minimum extra memory](research/split_memory.md)

[One term to add and undo](book/en/primes.md#split-switch) · [Which steps commute?](research/split_switch.md)

[When does parity hide the difference?](book/en/primes.md#split-residues) · [How one extra count triples the threshold](research/split_residues.md)

[Count the divisors of each divisor](book/en/primes.md#divisor-labels) · [Smallest ambiguous decks](research/divisor_labels.md)

[Can adding 1 make a number smaller?](book/en/primes.md#one-sided-sums) · [Recovering addition from one orbit](research/one_sided_sums.md)

[Why does 1 plus 2 help with 1 plus 8?](book/en/primes.md#forced-sums) · [Four forced sums and the limits of finite samples](research/forced_sums.md)

[What can repeating a prime reveal?](book/en/primes.md#power-marks) · [Three distinct primes fail, four suffice for sufficiently large pairs](research/power_marks.md)

[Which unnamed prime is smaller?](book/en/primes.md#abundant-marks) · [Abundance marks, finite errors and sharp cutoffs](research/abundant_marks.md)

[Prime lab · How much can a number forget?](book/en/primes.md) Start with two cards and explore multiplication, memory and the cost of SK programs.

**[Start with natural numbers](book/en/natural-numbers.md)** · [Try the calculator](https://tertiozhang.github.io/algebra-in-sk/#numbers). Read the SK definitions of `0`, `1` and `2`, then step through successor, addition and multiplication. Learn about [zero tests and the predecessor](book/en/natural-numbers.md#what-happens-when-you-give-zero-to-a-number), then explore all 16 two-input truth tables.

[Compare two numbers](https://tertiozhang.github.io/algebra-in-sk/#numbers/compare) by pairing off equal steps or by subtracting first. The [search](research/number_order.py) finds all four shortest SK terms satisfying the two pairing rules.

[Use one comparison to choose a result](https://tertiozhang.github.io/algebra-in-sk/#numbers/choose). Keep the pairing step and change just the left endpoint. The [shortest test](research/number_choice.py) also tests for zero, using six S and K symbols.

[Can you put five beans into pairs?](book/en/natural-numbers.md#can-you-put-five-beans-into-pairs) Use the zero test as a flip and let the number repeat it. [Switch between two SK terms](https://tertiozhang.github.io/algebra-in-sk/#numbers/parity) to see why each flip can cost three fewer steps.

[Which part should go first?](book/en/natural-numbers.md#which-part-should-go-first) Five symbols suffice to swap zero and one. [Replay the same expression in two orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/flip) to see when copying repeats work.

[Eight beans in groups of three](book/en/natural-numbers.md#eight-beans-in-groups-of-three). One number sets the cycle length and the other counts the moves. [Try the remainder calculator](https://tertiozhang.github.io/algebra-in-sk/#numbers/remainder) and see how `I` can select two.

[How many full bags?](book/en/natural-numbers.md#how-many-full-bags) Count completed laps to [get the quotient and remainder in one pass](https://tertiozhang.github.io/algebra-in-sk/#numbers/division). The same term can return either number on its own.

[Does it divide evenly?](book/en/natural-numbers.md#does-it-divide-evenly) Skip the remainder table. Give the test [an input that keeps unfolding](https://tertiozhang.github.io/algebra-in-sk/#numbers/endless). With eight beans, nine layers suffice.

[Once, twice, four times](book/en/natural-numbers.md#once-twice-four-times). Doubling the block size brings the cost of reading d successor layers down from quadratic to linear. [Compare the layers](https://tertiozhang.github.io/algebra-in-sk/#numbers/blocks) to see why the new term pulls ahead at layer ten.

[Which six takes fewer steps?](book/en/natural-numbers.md#which-six-takes-fewer-steps) Reading all six actions favors `2 × 3`. Testing whether 6 divides 1 favors `3 × 2`. [Switch questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/sixes) to see why the search keeps both terms.

[What changes when we change the base?](book/en/natural-numbers.md#what-changes-when-we-change-the-base) Two ways of writing five each take 32 steps to read. [Switch from base two to base three](https://tertiozhang.github.io/algebra-in-sk/#numbers/fives) and see why the faster exponent changes.

[What if the exponent is another power?](book/en/natural-numbers.md#what-if-the-exponent-is-another-power) X beats Y when cubing any positive integer. [Raise two to the power of eight using 2³](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested) and Y saves seven steps.

[How many checks are enough?](book/en/natural-numbers.md#how-many-checks-are-enough) Can we replace a numeral without slowing down any complete positive arithmetic calculation? [Derive a finite test list from the two cost profiles](research/number_towers.md).

[What if we stop after five actions?](book/en/natural-numbers.md#what-if-we-stop-after-five-actions) Both readings take 96 steps to finish. [Pick a stopping point](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefixes) and see which one gets there first.

[What can one extra step change?](book/en/natural-numbers.md#what-can-one-extra-step-change) One successor doubles the worst deficit for one pair and makes substitution safe for another. [Skip repeated blocks in a double power](research/number_prefix_blocks.md).

[Which solution comes first?](book/en/natural-numbers.md#which-solution-comes-first) One SK search finds 50 as 1² + 7² or 5² + 5² depending on how it reads its coordinates. [Try another target](https://tertiozhang.github.io/algebra-in-sk/#numbers/squares) · [Why the search works](research/diophantine_squares.md).

[Can a smaller equation take more work?](book/en/natural-numbers.md#can-a-smaller-equation-take-more-work) Halve the target and swap the goal to keep the same first answer. Let a numeral transform the solver repeatedly. [Compare the costs](https://tertiozhang.github.io/algebra-in-sk/#numbers/descent) · [Derivation and limits](research/square_descent.md).

[Two halvings in one step](book/en/natural-numbers.md#two-halvings-in-one-step) A solver quarters the target whenever possible and doubles the returning pair. For positive powers of four we can predict the exact cost. [Check the counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/quarters) · [Read the proof](research/square_quarter.md).

[Which part of a number can we skip?](book/en/natural-numbers.md#which-part-of-a-number-can-we-skip) Deciding existence at 12,800 requires at least 63,997 reductions on the unary input. Keep the factors and one program answers in 5,365. [Change the exponent](https://tertiozhang.github.io/algebra-in-sk/#numbers/factors) · [Input and output bounds](research/square_guard.md).

[What changes if we switch off eight?](book/en/natural-numbers.md#what-changes-if-we-switch-off-eight) Changing one accepted remainder turns a steady answer into an alternating one. [Choose a question](https://tertiozhang.github.io/algebra-in-sk/#numbers/questions) · [Classify all 4,096](research/square_questions.md).

[When do both searches give the same answer?](book/en/natural-numbers.md#when-do-both-searches-give-the-same-answer) For questions about pairs of remainders modulo 12, just 126 comparisons cover every natural target. [Color the grid](https://tertiozhang.github.io/algebra-in-sk/#numbers/orders) · [Proof and sharp cutoff](research/square_orders.md).

[Can the same remainders come back?](book/en/natural-numbers.md#can-the-same-remainders-come-back) One SK step grows two solutions together. The grid has m groups for odd m and 3m/2 for even m. [Try the step](https://tertiozhang.github.io/algebra-in-sk/#numbers/pell) · [Proof for every modulus](research/square_moduli.md).

[Can two cells meet in one equation?](book/en/natural-numbers.md#can-two-cells-meet-in-one-equation) A gcd test decides whether two prescribed remainders can occur as the two searches’ answers at one target. Any connected pair needs at most two equations. [Try the test](https://tertiozhang.github.io/algebra-in-sk/#numbers/stars) · [Construction and proof](research/square_stars.md).

[Can the same step run backward?](book/en/natural-numbers.md#can-the-same-step-run-backward) Read one coordinate in reverse to reuse the same SK step. Every compatible request has a witness with n ≤ 442·(4096m²)⁴. [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/rewind) · [Bounds and counts](research/square_rewind.md).

[What if the first check tells us too little?](book/en/natural-numbers.md#what-if-the-first-check-tells-us-too-little) Try 169. Any fixed number of top squares certifies both answers for a vanishing fraction of solvable targets. [Try one more square](https://tertiozhang.github.io/algebra-in-sk/#numbers/windows) · [Count and proof](research/square_windows.md).

[Can we keep impossible pairs out of the search?](book/en/natural-numbers.md#can-we-keep-impossible-pairs-out-of-the-search) Use the smaller number and the gap to select a grid in SK. Fewer probes preserve the first answer but sometimes cost more reductions. [Compare paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/grids) · [Theorem and costs](research/square_grids.md).

[When is it safe to stop?](book/en/natural-numbers.md#when-is-it-safe-to-stop) Use 65 to skip entire groups of candidates. Modulo nine either representation takes 49 grids. Choosing per remainder takes 37. [Minimum covers and the criterion for a tie](research/square_covers.md).

[Can parentheses skip a search?](book/en/natural-numbers.md#can-parentheses-skip-a-search) Replace the last of three searches by a loop. Only one grouping still answers. [Leave a hole](https://tertiozhang.github.io/algebra-in-sk/#numbers/brackets) · [From demand to the Tamari order](research/square_brackets.md).

[Can two ways to write one change the winner?](book/en/natural-numbers.md#can-two-ways-to-write-one-change-the-winner) Both have 40 symbols and take 79 steps to read. Swapping them reverses which grouping is cheaper for 325. [Switch terms](https://tertiozhang.github.io/algebra-in-sk/#numbers/ties) · [Proof and full searches](research/square_ties.md).

[What must we multiply by?](book/en/natural-numbers.md#what-must-we-multiply-by) Read the same prime factorization as 15 or as the least multiplier 3 that makes it a sum of two squares. [Try both readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/primes) · [All possible multipliers](research/prime_readings.md).

[Which totals can we reach?](book/en/natural-numbers.md#which-totals-can-we-reach) Two natural counts and the order of two readers encode signed coefficients. [Solve an integer equation](https://tertiozhang.github.io/algebra-in-sk/#numbers/euclid) · [Proof and all solutions](research/euclid.md).

[What if we can only move forwards?](book/en/natural-numbers.md#what-if-we-can-only-move-forwards) A finite SK term describes an infinite sequence of solution counts. [Pair positions around the last gap](https://tertiozhang.github.io/algebra-in-sk/#numbers/forward) · [Reflection proof](research/forward_steps.md).

[How can two rules give the same count?](book/en/natural-numbers.md#how-can-two-rules-give-the-same-count) Merge equal parts or split even parts to pair the odd and distinct partitions of an integer. [Try the two maps](https://tertiozhang.github.io/algebra-in-sk/#numbers/partitions) · [Proof and family sizes](research/partitions.md).

[How many pairs change order?](book/en/natural-numbers.md#how-many-pairs-change-order) The same B that multiplies numbers shifts a swap one place. [Count crossings](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutations) · [Why parity survives composition](research/permutation_sign.md).

[How can 17 rearrange four cards?](book/en/natural-numbers.md#factoradic) Read one factorial word as a number, a deal and its inverse. [Choose a beginning](https://tertiozhang.github.io/algebra-in-sk/#numbers/factoradic) · [What one fixed stream can show](research/factoradic.md)

[What fraction hides in the digits of 17?](book/en/natural-numbers.md#factorial-fraction) Read the same three digits as 11/12. [Jump to a distant digit of (e−2)/12](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fraction) · [When is a jump safe?](research/factorial_fraction.md#jump)

[How many necklaces can four beads make?](book/en/natural-numbers.md#how-many-necklaces-can-four-beads-make) A greatest common divisor acts as an exponent. [Rotate the rings](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklaces) · [What divisibility forgets](research/necklaces.md).

[Which two factors are hidden in Pascal’s triangle?](book/en/natural-numbers.md#which-two-factors-are-hidden-in-pascals-triangle) Read a factor pair from a column and its remainder. [Try the rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal) · [Proof by rotation](research/pascal.md).

[When do two clocks ring together?](book/en/natural-numbers.md#when-do-two-clocks-ring-together) A shared schedule is another clock. The same clock can act as a filter. [Try the clocks](https://tertiozhang.github.io/algebra-in-sk/#numbers/clocks) · [Proof and SK definitions](research/clock_meet.md).

[Run a fraction as a program](book/en/natural-numbers.md#run-a-fraction-as-a-program) Every positive rational gives a unique sequence of two moves. Joining paths implements addition in two ways and remembers order when the moves mix. [Join two paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/rationals) · [Proof and SK definitions](research/rational_paths.md).

[Read the square root of two from a finite program](book/en/natural-numbers.md#read-the-square-root-of-two-from-a-finite-program) The action of 7/5 narrows two rational bounds. Moving the same two steps from the beginning to the end changes the limit to 3 − √2. [Choose a round](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-two) · [Search and proof](research/root_two.md).

[How the square root of two gives exactly two](book/en/natural-numbers.md#how-the-square-root-of-two-gives-exactly-two) Recover exact multiplication from the interval step. Repeating the same action from (1, 0) gives all natural solutions of a² − 2b² = 1. [Try both readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-actions) · [Proof and SK terms](research/quadratic_actions.md).

[Is seven still prime?](book/en/natural-numbers.md#is-seven-still-prime) In ℕ[√2], 7 is irreducible but divides a product without dividing either factor. [Try nine primes](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-primes) · [Classification and proof](research/quadratic_primes.md).

[What changes when we allow subtraction?](book/en/natural-numbers.md#what-changes-when-we-allow-subtraction) Build integer multiplication in SK, then pass it back as an input. Two routes give identical counts before cancellation. [Factor 7](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed) · [Proof](research/signed_quadratics.md).

[How many ways can we fill the boxes?](book/en/natural-numbers.md#how-many-ways-can-we-fill-the-boxes) Each difference requires one more box. Adjacent sums recover the starting sequence. [Build the triangle](https://tertiozhang.github.io/algebra-in-sk/#numbers/boxes) · [Proof](research/surjections.md).

[When is a return really the first?](book/en/natural-numbers.md#when-is-a-return-really-the-first) Separate first returns from repeats. Taking the larger of two valid counts at each step can force a negative number of states. [Inspect step six](https://tertiozhang.github.io/algebra-in-sk/#numbers/periods) · [Proof](research/period_inversion.md).

[Can two identical steps make one move?](book/en/natural-numbers.md#can-two-identical-steps-make-one-move) Two swaps have two square roots. Renaming two letters exchanges them. [Try both roots](https://tertiozhang.github.io/algebra-in-sk/#numbers/half-steps) · [Proof](research/permutation_roots.md).

[When one more input rules out every move](book/en/natural-numbers.md#when-one-more-input-rules-out-every-move) Two identical moves can subtract three on 0 through 5. Why does adding 6 defeat every choice? [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/subtract-steps) · [Proof](research/subtraction_roots.md).

[Where did the first step go?](book/en/natural-numbers.md#missing-step) Two and three steps can reveal a unique move, rule out every move or hide 41 moves forever. [Edit one cell](https://tertiozhang.github.io/algebra-in-sk/#numbers/missing-step) · [Reconstruction](research/missing_step.md) · [Counting](research/step_counts.md).

[Hide a number in the first step](book/en/natural-numbers.md#step-numerals) Identical second and third steps can hide every natural number. Read it back in at most two questions. [Try 3 + 4](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-numerals) · [Construction](research/step_numerals.md) · [Optimal queries](research/step_probes.md) · [Recovery rates](research/step_series.md) · [Read the branch without its label](research/step_forks.md).

[Two moves that forget](book/en/natural-numbers.md#alternating-zeros) Repeat either move to erase everything. Alternate them to run a program. [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/alternating-zeros) · [Synthesis](research/alternating_zeros.md) · [Twelve-letter minimum](research/minimal_option.md)

[Why two swaps cost less](book/en/natural-numbers.md#mirror-space) [Compare four routes](https://tertiozhang.github.io/algebra-in-sk/#numbers/mirror-space) · [Exact state costs](research/eraser_space.md) · [The first saving needs 17 points](research/eraser_saving.md)

[Same zero, same step back](book/en/natural-numbers.md#tower-numbers) [Why only one encoding supports addition](research/tower_numbers.md) · [Try cancellation](https://tertiozhang.github.io/algebra-in-sk/#numbers/identity-words) · [Exact word solver](research/identity_words.md) · [Finite tables as actions](research/action_monoids.md)

[A hint can be imprecise](book/en/natural-numbers.md#tower-hints) [Four heights share hint 4](https://tertiozhang.github.io/algebra-in-sk/#numbers/tower-hints) · [Which hints restore addition?](research/tower_hints.md)

[One light per prime](book/en/natural-numbers.md#prime-colors) · [Change a rule](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-colors) · [The exact cutoff at 1089](research/prime_colors.md)

[Three states recover every positive integer](book/en/natural-numbers.md#prime-streams) · [Run both readers](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-streams) · [Exact gap theorem and direct prime test](research/prime_decode.md)

[When SK asks the next question](book/en/natural-numbers.md#prime-questions) · [Play](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-questions) · [All smooth neighbors](research/prime_questions.md)

[Five primes or 78,498?](book/en/natural-numbers.md#prime-branches) · [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-branches) · [An infinite tree and a minimal SK switch](research/prime_branches.md)

[What must a product remember?](book/en/natural-numbers.md#prime-memory) · [Multiply in SK](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory) · [State bounds](research/prime_memory.md) · [Switch costs](research/prime_flip_cost.md)

[A prime with a much larger partner](book/en/natural-numbers.md#prime-partners) · [21 pairs through two million](research/prime_partners.md) · [22 pairs through ten million](research/prime_census.md)

[Which questions about multiples are essential?](book/en/primes.md#multiple-questions) · [Exact recovery and ambiguous hands](research/multiple_questions.md) · [Try the SK bounds](https://tertiozhang.github.io/algebra-in-sk/#numbers/multiple-questions)

[Which sums hit exactly 6?](book/en/primes.md#gcd-sums) · [Why two statistics suffice through five terms](research/gcd_sums.md) · [Compare SK counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-sums)

[Why three products can be necessary](book/en/primes.md#product-stride) · [The role of 24 and a factor of two in Bézout certificates](research/product_stride.md) · [Pick products](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-stride)

[Can a loop save two cells?](book/en/primes.md#counting-cells) · [Minimum dimensions for polynomial counts](research/counting_cells.md) · [Step through both SK programs](https://tertiozhang.github.io/algebra-in-sk/#numbers/counting-cells)

[Ten black beads and one more factor of five](book/en/primes.md#necklace-roots) · [Three digit comparisons and a lifting proof](research/necklace_roots.md) · [Compare digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-roots)

[Full-period necklaces](book/en/primes.md#necklace-layers) · [Counting prime factors and a correction at 16,843](research/necklace_layers.md) · [Change the black bead count](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-layers)

[A single proof for many equations](book/en/primes.md#common-proof) · [Joint synthesis in SK](research/sk_shared_proof.md) · [An unbounded gap in proof descriptions](research/sk_proof_rotation.md) · [Optimal literal pairings](research/sk_proof_cost.md) · [Compiling a proof](research/sk_proof_compile.md)

[A proof as a program](book/en/primes.md#proof-pairs) · [Build a proof](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-pairs) · [Cost of finding and checking it](research/sk_matching.md) · [Evidence for unequal coefficients](research/sk_verdict.md)

[Three cards and a prime](book/en/primes.md#prime-rigidity) · [Proof in arbitrary degree](research/prime_rigidity.md) · [SK checks a symbolic equation](book/en/primes.md#formal-equality) · [Discovering the elimination step](research/prime_elimination.md)

[Two rotations replace factorization](book/en/primes.md#prime-rotations) · [Pair search and the prime obstruction](research/prime_formula_search.md) · [Finite or infinite?](research/prime_orbits.md) · [SK costs](research/prime_rotations.md) · [Turn the wheels](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-rotations)

[Which formulas keep working?](book/en/primes.md#partner-formulas) · [Classification of rational functions and an SK proof](research/prime_polynomials.md)

[Read divisibility from a prime list](book/en/primes.md#power-support) · [Try the exceptions](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-support) · [Canonical unions and the shared-base classification](research/power_support.md)

[Why can adding one take 36 states?](book/en/natural-numbers.md#prime-successor) · [Which prime observations survive addition?](research/prime_successor.md)

[One number in two bases](book/en/primes.md#prefix-meet) · [Prescribed beginnings, offsets and the next simultaneous solution](research/prefix_meet.md) · [Fill the blanks](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-meet)

[Reversing the digits](book/en/primes.md#digit-weights) · [The symmetry criterion and a proof of equidistribution among nonzero residues](research/digit_weights.md) · [Compare the remainders](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors)

[Can one digit test another?](book/en/primes.md#digit-neighbors) · [Minimum states in two directions and a reversible digit code](research/digit_neighbors.md) · [Swap the digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors)

[Eight whole answers. What happens on the ninth try?](book/en/primes.md#factorial-tests) · [Why one input at 30 or eleven fixed prime checks suffice](research/factorial_tests.md) · [Try prime 43](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-tests)

[Two ways to read four cuts](book/en/primes.md#prime-spacing) · [How close can two equal sums be?](research/prime_spacing.md) · [Swap the inner cuts](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-spacing)

[Eleven ways, how many numbers?](book/en/primes.md#prime-blocks) · [Consecutive prime sums, parity and zero-density comparison](research/prime_blocks.md)

[Which pairs can share a prime?](book/en/primes.md#pair-clues) · [The two-choice and three-choice cases](research/pair_clues.md) · [Move one endpoint](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-clues)

[What if one prime becomes unavailable?](book/en/primes.md#prime-reserve) · [A sharp two-change bound for short runs](research/prime_reserve.md) · [Try rerouting](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-reserve)

[One carry changes every card](book/en/primes.md#divisor-moves) · [Exact distances and medians](research/divisor_moves.md) · [Replay a route](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moves)

[Is the first gap the widest?](book/en/primes.md#divisor-gaps) · [Two simultaneous minima](research/divisor_gaps.md) · [Try repairing a deck](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-gaps)

[When should we break a winning pair?](book/en/primes.md#short-packs) · [Sharp packing thresholds](research/short_packs.md) · [Try the rearrangement](https://tertiozhang.github.io/algebra-in-sk/#numbers/short-packs)

[Why can one fewer choice need more memory?](book/en/primes.md#split-counts) · [Counting and the gap above 3/8](research/split_counts.md) · [Try the counter](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts)

[A common divisor of all split sums](book/en/primes.md#split-sums) · [Optimal plans and finite states](research/split_sums.md) · [Try the sums](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-sums)

[Why does the fourth split fail?](book/en/primes.md#four-splits) · [The unique fractional exception](research/four_splits.md) · [Rearrange the blocks](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-splits)

[When do pairwise overlaps suffice?](book/en/primes.md#split-overlaps) · [Fixed questions and adaptive recovery](research/split_overlaps.md) · [Compare two splits of 210](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-overlaps)

[Squaring 5 via coprime products](book/en/primes.md#unitary-lamps) · [Recovering arithmetic from unitary divisibility and lamps](research/unitary_lamps.md) · [Try a substitution](https://tertiozhang.github.io/algebra-in-sk/#numbers/unitary-lamps)

[Why did the square change?](book/en/primes.md#finite-views) · [Learning arithmetic from finite answers](research/finite_views.md) · [Reveal a hidden divisor](https://tertiozhang.github.io/algebra-in-sk/#numbers/finite-views)

[Store a matching in one number](book/en/primes.md#lamp-matching) · [Defining arithmetic from divisibility and one predicate](research/lamp_matching.md) · [Toggle the lamps](https://tertiozhang.github.io/algebra-in-sk/#numbers/lamp-matching)

[Identifying primes with one bit per number](book/en/primes.md#successor-lamps) · [Minimum obstructions](research/successor_lamps.md) · [Remove a lamp](https://tertiozhang.github.io/algebra-in-sk/#numbers/successor-lamps)

[Recovering −2 from odd and even](book/en/primes.md#response-period) · [Least period and deletion bounds](research/response_period.md) · [Decode the lamps](https://tertiozhang.github.io/algebra-in-sk/#numbers/response-period)

[Let the answer choose the next question](book/en/primes.md#adaptive-probe) · [When adaptation helps](research/adaptive_probe.md) · [Follow a decision](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-probe)

[Applying the same operator twice](book/en/primes.md#peak-probe) · [Prime powers and minimum tests](research/peak_probe.md) · [Skip a test](https://tertiozhang.github.io/algebra-in-sk/#numbers/peak-probe)

[Closing a chain of prime pairs](book/en/primes.md#branch-ring) · [Two probes and the exact count](research/branch_ring.md) · [Move a branch](https://tertiozhang.github.io/algebra-in-sk/#numbers/branch-ring)

[Passing the original state to the next test](book/en/primes.md#tree-guards) · [42 essential filters](research/tree_guards.md) · [Chain filters](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-guards)

[Recognizing equal directions](book/en/primes.md#tree-pairs) · [427 possible relations](research/tree_pairs.md) · [Edit the pattern](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-pairs)

[Using a branch twice](book/en/primes.md#tree-copies) · [Four uses suffice](research/tree_copies.md) · [Design an operator](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-copies)

[When can a branch be replaced?](book/en/primes.md#tree-states) · [Seven states and 25 transformations](research/tree_states.md) · [Add a parent](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-states)

[A triangle of primes](book/en/primes.md#edge-bound) · [The edge bound and its gap](research/edge_bound.md) · [Compare seven graphs](https://tertiozhang.github.io/algebra-in-sk/#numbers/edge-bound)

[Count each multiple once](book/en/primes.md#overlap-weight) · [All possible overlap coefficients](research/overlap_weight.md) · [Inspect the groups](https://tertiozhang.github.io/algebra-in-sk/#numbers/overlap-weight)

[Seven digits saved, four read](book/en/primes.md#mixed-moments) · [Power order versus storage](research/mixed_moments.md) · [Cover three digits](https://tertiozhang.github.io/algebra-in-sk/#numbers/mixed-moments)

[Counting without seeing the list](book/en/primes.md#moment-gate) · [Sharp order and precision](research/moment_gate.md) · [Try the parity test](https://tertiozhang.github.io/algebra-in-sk/#numbers/moment-gate)

[Why five checks suffice](book/en/primes.md#known-degree) · [The only exceptional dimension](research/known_degree.md) · [Reveal the neighbours](https://tertiozhang.github.io/algebra-in-sk/#numbers/known-degree)

[One missing divisor](book/en/primes.md#lost-grid) · [All ambiguous three-prime grids](research/lost_grid.md) · [Put back a card](https://tertiozhang.github.io/algebra-in-sk/#numbers/lost-grid)

[Fewest choices at every step](book/en/primes.md#rotation-paths) · [The prime-power criterion](research/rotation_paths.md) · [Try a ring](https://tertiozhang.github.io/algebra-in-sk/#numbers/rotation-paths)

[Can the chosen prime change when the input stays put?](book/en/primes.md#prime-symmetry) · [How far symmetry survives](research/prime_symmetry.md) · [Turn seven primes](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-symmetry)

[Leave a way out for 225](book/en/primes.md#middle-pairs) · [All 716,160 middle pairings extend in the smallest five-prime case](research/middle_pairs.md)

[One permutation, a whole partition](book/en/primes.md#chain-tickets) · [Why the count is a factorial](research/chain_tickets.md) · [Change the order](https://tertiozhang.github.io/algebra-in-sk/#numbers/chain-tickets)

[Divisor chains in a mirror](book/en/primes.md#mirror-chains) · [When a partition is preserved by complementation](research/mirror_chains.md) · [Reflect a divisor](https://tertiozhang.github.io/algebra-in-sk/#numbers/mirror-chains)

[Count the cards left behind](book/en/primes.md#seam-counts) · [When representation counts are bounded](research/seam_counts.md) · [Compare overlaps](https://tertiozhang.github.io/algebra-in-sk/#numbers/seam-counts)

[Keep 37 in reserve](book/en/primes.md#thin-palettes) · [Two sparse sets of primes and sharp count bounds](research/thin_palettes.md) · [Try 1000](https://tertiozhang.github.io/algebra-in-sk/#numbers/thin-palettes)

[Both players want the last card](book/en/primes.md#two-palettes) · [Three thresholds for sums of distinct primes](research/two_palettes.md) · [Find a shared split](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-palettes)

[Why look back after filling a gap?](book/en/primes.md#inside-sums) · [When a longest run must use exterior marks](research/inside_sums.md)

[One pair at every stop](book/en/primes.md#unique-sums) · [Transferring unique sums from reals to primes](research/unique_sums.md) · [Add a ninth prime](https://tertiozhang.github.io/algebra-in-sk/#numbers/unique-sums)

[Can we rule out a choice before finishing?](book/en/primes.md#prime-prune) · [SK pruning and minimum rejection certificates](research/prime_prune.md) · [Five tests for 165 triples](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-prune)

[Which prime coins can we put away?](book/en/primes.md#prime-coins) · [Preserve the last gap with fewer denominations](research/prime_coins.md) · [Ask SK to choose coins](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-coins)

[How thin must the slices be?](book/en/primes.md#three-reciprocals) · [Three unit fractions near the lower bound](research/three_reciprocals.md) · [Try a prime band](https://tertiozhang.github.io/algebra-in-sk/#numbers/three-reciprocals)

[Where is the one remaining gap?](book/en/primes.md#sieve-cutoff) · [When can a prime scan stop?](research/sieve_cutoff.md) · [Compare the rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-cutoff)

[Every finite quiz has an answer](book/en/primes.md#sieve-limit) · [The completion under prime tests](research/sieve_limit.md) · [Ask more primes](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-limit)

[Add the same points to both rulers](book/en/primes.md#tuple-extensions) · [Shortest distinguishing extensions](research/tuple_extensions.md) · [Reverse the goal](https://tertiozhang.github.io/algebra-in-sk/#numbers/tuple-extensions)

[One point at a time](book/en/primes.md#nested-tuples) · [The cost of growing admissible tuples through size 50](research/nested_tuples.md) · [Try an ordering](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested-tuples)

[More tests, less memory](book/en/primes.md#sieve-states) · [Exact state counts for a sieve in both directions](research/sieve_states.md) · [Change the reading order](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-states)

[The last shortfall](book/en/primes.md#prime-links) · [Sixteen generalized Ramanujan primes](research/prime_links.md) · [Move the window](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-links)

[Counting in layers](book/en/primes.md#prime-layers) · [A prime between x and 8x/7 for every real x above 259/8](research/prime_layers.md)

[A proof or a counterexample?](book/en/primes.md#dual-goals) · [Complete linear tests](research/dual_goals.md) · [Change an assumption](https://tertiozhang.github.io/algebra-in-sk/#numbers/dual-goals)

[Give SK a proof to check](book/en/primes.md#linear-check) · [Finding and checking a linear induction step](research/linear_check.md) · [Edit a certificate](https://tertiozhang.github.io/algebra-in-sk/#numbers/linear-check)

[Which gaps are worth skipping?](book/en/primes.md#prime-cover) · [An optimal cover for the (6n, 7n) proof](research/prime_cover.md) · [Try a selection](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-cover)

[A search that changes its own question](book/en/primes.md#prime-filter) · [An elementary proof for (5n, 6n)](research/prime_filter.md) · [Compare the filters](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-filter)

[One prime can cover several inputs](book/en/primes.md#interval-carries) · [One proof for four prime intervals and its limit](research/interval_carries.md) · [Run the carry scan](https://tertiozhang.github.io/algebra-in-sk/#numbers/interval-carries)

[When only the whole chain can collapse](book/en/primes.md#clock-chains) · [A characterization of prime periods](research/clock_chains.md) · [Select a stretch](https://tertiozhang.github.io/algebra-in-sk/#numbers/clock-chains)

[Can two clocks become one?](book/en/primes.md#prime-clocks) · [Exact phase counts and the period bound](research/prime_clocks.md) · [Compare the clock programs](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-clocks)

[Let an answer choose the next question](book/en/primes.md#adaptive-carries) · [Adaptive depth and a sharp rectangle bound](research/adaptive_carries.md) · [Walk the decision tree](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-carries)

[Two carries, but where?](book/en/primes.md#carry-bound) · [Exact minimum for every prime and a constructive lower bound](research/carry_bound.md)

[Compare two carry counts](book/en/primes.md#three-carries) · [Three digits within one question of optimal](research/three_carries.md)

[Guess a number by counting carries](book/en/primes.md#carry-queries) · [All optimal two-digit query sets](research/carry_queries.md) · [Recover the number](https://tertiozhang.github.io/algebra-in-sk/#numbers/carry-queries)

[Find the start from the sieve alone](book/en/primes.md#phase-windows) · [Exact window lengths and word counts](research/phase_windows.md) · [Compare two starts](https://tertiozhang.github.io/algebra-in-sk/#numbers/phase-windows)

[Count three votes with primes](book/en/primes.md#prime-steps) · [Density of steps that realize all truth tables](research/prime_steps.md) · [Try 256 gates](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-steps)

[Choose a logic gate with one number](book/en/primes.md#prime-tables) · [Why prime sums realize every finite truth table](research/prime_tables.md) · [Edit the outputs](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-tables)

[One step for many prime patterns](book/en/primes.md#shared-step) · [Infinite recurrence and a finite optimum](research/shared_step.md)

[Prescribe the least Goldbach summands](book/en/primes.md#goldbach-words) · [A finite criterion and a counting theorem](research/goldbach_words.md) · [Try five labels](https://tertiozhang.github.io/algebra-in-sk/#numbers/goldbach-words)

[How much can a sum reveal?](book/en/primes.md#sum-probes) · [Optimal probe counts for any number of batches](research/sum_probes.md) · [Try three schedules](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-probes)

[How many factors must a proof compare?](book/en/primes.md#wide-splits) · [A linear lower bound on the support of a split](research/wide_splits.md) · [Add one prime factor](https://tertiozhang.github.io/algebra-in-sk/#numbers/wide-splits)

[When do we need to compare sums?](book/en/primes.md#split-search) · [Searching for a proof by cases](research/split_search.md) · [Try the comparisons](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-search)

[How many steps can a different proof rule save?](book/en/primes.md#deep-cuts) · [Exponential rounding depth or one case split](research/deep_cuts.md) · [Step through a proof](https://tertiozhang.github.io/algebra-in-sk/#numbers/deep-cuts)

[Why can a loop have a solution?](book/en/primes.md#strict-means) · [Strict averages, extremal counts and rounding in proofs](research/strict_means.md) · [Change the loop](https://tertiozhang.github.io/algebra-in-sk/#numbers/strict-means)

[Can a proof double as a number?](book/en/primes.md#proof-words) · [Reading the least prime count from a proof](research/proof_words.md) · [Change the premises](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-words)

[Why can’t it be smaller?](book/en/primes.md#hidden-proof) · [Recovering a double exponential and its proof in a template](research/hidden_proof.md) · [Run the SK search](https://tertiozhang.github.io/algebra-in-sk/#numbers/hidden-proof)

[Can two quotients give a third?](book/en/primes.md#prime-monomials) · [Monomial powers, large counterexamples and an SK root reader](research/prime_monomials.md) · [Run the roots](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-monomials)

[One iterator, two jobs](book/en/primes.md#prime-affine) · [Prime divisibility in affine systems and sharp degree bounds](research/prime_affine.md) · [Change the iterator](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-affine)

[Can a proof compute the quotient?](book/en/primes.md#prime-bridge) · [Two polynomial premises, a least power and an executable certificate](research/prime_bridge.md) · [Run both proofs](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-bridge)

[Can three claims share one proof?](book/en/primes.md#transfer-library) · [Common routes, a sharp conflict bound and held-out compression](research/transfer_library.md) · [Pick the claims](https://tertiozhang.github.io/algebra-in-sk/#numbers/transfer-library)

[When a proof is an SK term](book/en/primes.md#executable-proof) · [Primes and positive powers](research/prime_proof.md) · [Small proof checker](research/sk_evidence.py) · [Computing a quotient from two inputs](book/en/primes.md#proof-input) · [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-witness) · [Synthesis and compression](research/prime_transport.md) · [Running the proof without the exponent](book/en/primes.md#endless-proof)

[How many alternatives distinguish 6 from 30?](book/en/primes.md#alternatives) · [General criterion](research/prime_clauses.md) · [Three-way SK proof](research/prime_three.md) · [Primes and graph coloring](book/en/primes.md#prime-colors) · [Testing the seven questions](research/prime_blind.md)

[Why only three prime pairs in this class?](book/en/primes.md#one-prime) · [Classification and reverse search](research/prime_reverse.md)

[Four positions for prime partners](book/en/primes.md#four-positions) · [Run the counter](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-checksum) · [Why three cannot suffice](research/prime_checksum.md)

[Can two primes share a counter?](book/en/natural-numbers.md#prime-staircase) · [Exact minimum for two prime powers](research/prime_staircase.md)

[Can any move be zero?](book/en/natural-numbers.md#can-any-move-be-zero) One recovery equation determines addition after a choice of zero. The same SK term gives two different kinds of addition on four moves. [Try seven models](https://tertiozhang.github.io/algebra-in-sk/#numbers/one-law) · [Proof and lower bound](research/one_law.md).

[Can two points have two midpoints?](book/en/natural-numbers.md#can-two-points-have-two-midpoints) Compare clocks with the rational line and find which averages can produce other averages. [Try the clocks](https://tertiozhang.github.io/algebra-in-sk/#numbers/midpoints) · [Proofs](research/midpoints.md).

[What if we erase the divisors?](book/en/natural-numbers.md#what-if-we-erase-the-divisors) Recover the prime multiplicities from shuffled level sizes. Use the result to count the divisors of the square. [Reveal the levels](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-levels) · [Proof and stopping rule](research/divisor_levels.md).

[Can we multiply without the numbers?](book/en/natural-numbers.md#can-we-multiply-without-the-numbers) Turn divisibility answers into cards that multiply. Compare two ways to ask whether a target divides a product. [Run the trees](https://tertiozhang.github.io/algebra-in-sk/#numbers/order-product) · [Reconstruction and lower bounds](research/divisibility_product.md).

[Can 2 and 3 add to 25 with multiplication unchanged?](book/en/natural-numbers.md#prime-addition) Give every number an additive inverse. [Choose a target](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-addition) · [All possible sums of two distinct primes](research/prime_addition.md)

[Can we find a sum by asking only about adding one?](book/en/natural-numbers.md#recover-sum) Four answers verify a guess. [Reveal the clues](https://tertiozhang.github.io/algebra-in-sk/#numbers/recover-sum) · [Why finding the answer takes an unbounded number of queries in the worst case](research/recover_sum.md#lower-bound)

[Can one question tell us how to calculate?](book/en/natural-numbers.md#ordered-sum) With ordinary multiplication and order, associativity, identity 0, scaling and monotonicity leave only addition and maximum. Commutativity follows. [Ask for 1 ⊕ 1](https://tertiozhang.github.io/algebra-in-sk/#numbers/ordered-sum) · [Discrete proof](research/ordered_sum.md)

[Can divisor counts tell us how many primes two numbers share?](book/en/natural-numbers.md#shared-primes) Three familiar counts can fail. Two adaptive counts recover the paired exponents up to renaming. [Read the two ends](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-primes) · [Proof and limits](research/shared_primes.md)

[If every pair agrees, must the triples agree?](book/en/natural-numbers.md#common-primes) All pairwise divisor counts can agree while the common primes differ. For squarefree inputs one joint question suffices. [Compare two boxes](https://tertiozhang.github.io/algebra-in-sk/#numbers/common-primes) · [Optimal total weight](research/common_primes.md)

[One count reveals seven prime groups](book/en/natural-numbers.md#prime-scan) For squarefree inputs, powers 4, 6 and 12 encode all seven groups in a single divisor count. With unbounded exponents, no fixed finite list recovers all multiplicities, yet two adaptive questions suffice. [Five examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-scan) · [Search and proof](research/prime_scan.md)

[Can two extra questions save work?](book/en/natural-numbers.md#prime-split) For the same seven counts, minimum total exponent weight drops from 22 to 11 to 8 with one, two and three questions. A shorter run can have a much larger peak. [Compare four plans](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-split) · [Proof and measurements](research/prime_split.md)

[Can adding the divisors reveal the original number?](book/en/natural-numbers.md#divisor-moments) Both 6 and 11 give 12. Choose a second power from that first answer to recover any positive integer. The same SK solver can also recover the maximum of a bag of numbers. [Seven examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moments) · [Bounds and counterexamples](research/divisor_moments.md)

[Can we compare products without knowing which card is 1?](book/en/natural-numbers.md#step-balance) Six cards let you check an equation even when 36 is missing. Use the same SK calculation twice to turn composition into addition and then into a product test. [Choose the unit](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-balance) · [Recovering the unit](research/step_origins.md) · [Minimum step counts](research/step_balance.md) · [How many probes?](research/corner_probes.md)

[Can agreement on every pair hide a difference on triples?](book/en/natural-numbers.md#step-relations) Two decks give the same answers to 210 questions. One triple equation separates them. The first difference can be delayed to any number of factors. [Compare both decks](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-relations) · [Construction and proof](research/step_relations.md)

[When do we need a fourth card?](book/en/natural-numbers.md#step-threshold) Up to 767 cards, all triple answers determine every longer product comparison. At 768, two decks can first disagree on four factors. [Sharp bounds for every order](research/step_threshold.md)

[Can you read the exponents after losing a divisor?](book/en/natural-numbers.md#divisor-degrees) Start with at least three cards and erase one. The surviving coprime counts determine the prime exponents unless the original card count was even and the survivors form a star. [Remove a card](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-degrees) · [Proof](research/divisor_degrees.md)

[How can one more edge save three primes?](book/en/natural-numbers.md#prime-edges) Join two points when their labels share a prime. One extra edge can save n−2 primes, forcing at least n−1 labels to change between optimal assignments. [Edit the graph](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-edges) · [Proof and search](research/prime_edges.md)

[Is there just one cheapest representation?](book/en/natural-numbers.md#prime-families) A square with a hub has seven. All pairwise divisor counts can agree, yet triple tests recover every indispensable prime group. [Switch between 14 and 15](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-families) · [Uniqueness](research/prime_uniqueness.md) · [Counting on cycles](research/prime_families.md) · [Recovery and the information bound](research/prime_recovery.md)

[Can we add two unnamed primes?](book/en/natural-numbers.md#can-we-add-two-unnamed-primes) Two primes may have a known sum while their names remain uncertain. [Choose factorial marks](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-marks) · [Proof and limits](research/factorial_marks.md).

[What should we save besides the sum and product?](book/en/natural-numbers.md#what-should-we-save-besides-the-sum-and-product) The squared gap lets one SK term raise both hidden numbers to any natural power. [Try the calculation](https://tertiozhang.github.io/algebra-in-sk/#numbers/symmetric-card) · [Why the fourth power decides uniqueness](research/symmetric_card.md).

[How many pairs can hide behind one sum and product?](book/en/natural-numbers.md#how-many-pairs-can-hide-behind-one-sum-and-product) Three pairs agree modulo 18. One SK term separates them in two stages. [Compare the rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/residue-pairs) · [Why the modulus matters](research/residue_pairs.md).

[Can the longest sum reveal a hidden number?](book/en/natural-numbers.md#can-the-longest-sum-reveal-a-hidden-number) One odd divisor gives one run. Even the longest length alone, measured at suitable multiples, can reveal the original number. [Play the puzzle](https://tertiozhang.github.io/algebra-in-sk/#numbers/consecutive-runs) · [Proof and stopping rule](research/consecutive_runs.md).

[How can one table solve two addition puzzles?](book/en/natural-numbers.md#how-can-one-table-solve-two-addition-puzzles) A finite table records both the amount used and the space left. Swap the columns to solve a second minimum-length problem. [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-frontier) · [Proof and sharp bound](research/coin_frontier.md).

[How many shortest sums are there?](book/en/natural-numbers.md#how-many-shortest-sums-are-there) Add Fibonacci sums by their positions. Two counters find every tie, and the maximum count follows the same Fibonacci sequence. [Try 116](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci) · [Proof](research/zeckendorf.md).

[How many of the 24 divisors of 360 can four cards make?](book/en/natural-numbers.md#divisor-generators) With gcd and lcm only two starting hands reach the maximum of 22. Either missing divisor completes its hand. [Add a fifth card](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-generators) · [Proof](research/divisor_generators.md)

[Why does 11 have three shortest sums, but 27 only one?](book/en/natural-numbers.md#signed-powers) Add or subtract powers of two. The remainder modulo four guides one optimal choice. Finding every tie takes more information. Read one SK program for the sums, their count or their cost. [Filter by sign](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed-powers) · [Proof](research/signed_powers.md)

[Why can 7 take any color, yet 14 take none?](book/en/natural-numbers.md#schur-boxes) Exactly 42 independent patterns cover all 273 extremal four-color partitions. [Try a color](https://tertiozhang.github.io/algebra-in-sk/#numbers/schur-boxes) · [Proof and certificate](research/schur_boxes.md)

[Can the same 8 take exactly five steps?](book/en/natural-numbers.md#step-intervals) Any two complete SK reductions admit every intermediate length. [Choose a length](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-intervals) · [Proof](research/step_intervals.md)

[When does a third slot save an addition?](book/en/natural-numbers.md#when-does-a-third-slot-save-an-addition) Follow the three values that every shortest program for 395 still needs after four steps. [Replay the schedules](https://tertiozhang.github.io/algebra-in-sk/#numbers/addition-chains) · [Proof and storage rules](research/addition_chains.md).

[Can one more split give a smaller denominator?](book/en/natural-numbers.md#can-one-more-split-give-a-smaller-denominator) Build 1/12 from 1/20 and 1/30, then see why 122 splits need a much smaller minimum denominator than 121. [Try both counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/unit-fractions) · [Proof and search](research/unit_fractions.md)

[What two triangles can one route draw?](book/en/natural-numbers.md#what-two-triangles-can-one-route-draw) Supply different moves to one SK route. It can give a triangle, a different triangle or its own length. [Compare the trees](https://tertiozhang.github.io/algebra-in-sk/#numbers/pythagorean) · [How four targets force three trees](research/pythagorean.md)

[Can a divisor sum recover the number?](book/en/natural-numbers.md#can-a-divisor-sum-recover-the-number) Read one prime record two ways. Find the five odd divisor sums that can be side counts of constructible regular polygons. [Try both tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-sums) · [Proof and inverse search](research/inverse_sigma.md)

[Can the same total hide a gap?](book/en/natural-numbers.md#can-the-same-total-hide-a-gap) Both 66 and 70 have eight divisors totaling 144. Find the first missing sum with SK, then try making 18 beyond the gap. [Pick the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/practical) · [Constructive proof and search](research/practical_numbers.md)

[Can skipping the smallest entry save a choice?](book/en/natural-numbers.md#pascal-cover) Row 66 is the first where keeping column 1 costs an extra entry. [Run the SK filter](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-cover) · [Proof and search](research/pascal_cover.md)

[Which columns can we leave out?](book/en/natural-numbers.md#which-columns-can-we-leave-out) Read the running GCD of a Pascal row from a prime record. How can column 30 help in row 60 if it never changes a running GCD? [Pick columns](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-gcd) · [Proof and search](research/pascal_gcd.md)

[Can four terms certify a whole sequence?](book/en/natural-numbers.md#can-four-terms-certify-a-whole-sequence) For a second-order linear recurrence with positive integer seeds and coefficients, two equalities decide whether the GCD can move to the indices. [Change the seeds and stride](https://tertiozhang.github.io/algebra-in-sk/#numbers/strong) · [Proof and minimal tests](research/strong_divisibility.md)

[Will every entry be an integer?](book/en/natural-numbers.md#will-every-entry-be-an-integer) Replace the factors in a factorial by terms of a recurrence. A first fraction can wait until any prescribed even row, yet two equalities on the four positive integer parameters decide integrality. [Compare five triangles](https://tertiozhang.github.io/algebra-in-sk/#numbers/lucas-triangle) · [Proposed classification](research/lucas_triangle.md)

[Can one light reveal a whole cycle?](book/en/natural-numbers.md#can-one-light-reveal-a-whole-cycle) Four sequences have zeros every three steps. Switch the light to 1 to recover periods of 3, 6, 15 and 30. [Switch the light](https://tertiozhang.github.io/algebra-in-sk/#numbers/zero-returns) · [Prime gaps and a counterexample](research/zero_returns.md)

[How many steps does it take to transpose a diagram?](book/en/natural-numbers.md#how-many-steps-does-it-take-to-transpose-a-diagram) Number the diagrams with the same diagonal hook lengths. Transposition reverses the numbers. An odd-sized family has one symmetric diagram in the middle. [Flip a diagram](https://tertiozhang.github.io/algebra-in-sk/#numbers/diagonal-hooks) · [Counting and decoding](research/diagonal_hooks.md)

[Why do some staircases have no partner?](book/en/natural-numbers.md#why-do-some-staircases-have-no-partner) Use a single SK move in both directions. Unpaired staircases yield Euler’s pentagonal recurrence. For a specified family of scores, 31 tests cover 2,724 pairs. [Move a row](https://tertiozhang.github.io/algebra-in-sk/#numbers/franklin) · [Score model and minimal tests](research/franklin.md)

[Why are there six extra paths of even area?](book/en/natural-numbers.md#why-are-there-six-extra-paths-of-even-area) In a 4 × 4 square, 70 paths give 32 pairs and six paths that shrink into a 2 × 2 square. Change the pairing and see which paths survive. [Swap two steps](https://tertiozhang.github.io/algebra-in-sk/#numbers/path-parity) · [Why two north steps suffice to expose a bad rule](research/path_parity.md)

[How can two counts remember a block of addition?](book/en/natural-numbers.md#how-can-two-counts-remember-a-block-of-addition) Carries count prime factors of binomial coefficients. In reverse, two measurements recover the carry action of an entire block inside any larger addition. [Add higher columns](https://tertiozhang.github.io/algebra-in-sk/#numbers/kummer) · [Sharp bounds for two readings](research/kummer_blocks.md)

[How do we make a decimal repeat every twelve places?](book/en/natural-numbers.md#how-do-we-make-a-decimal-repeat-every-twelve-places) Periods 3 and 4 first coincide at 12. So do 6 and 4. Allowing the overlap lowers the denominator from 2727 to the minimum of 707. [Compare the cycles](https://tertiozhang.github.io/algebra-in-sk/#numbers/repetends) · [Search and proof of minimality](research/repetends.md)

[Can we find pair 1000 without listing the first 999?](book/en/natural-numbers.md#can-we-find-pair-1000-without-listing-the-first-999) Shift the Fibonacci positions of 999, add one and shift again to get 1618 and 2618. Which inputs distinguish this shift from other operators obeying the same two laws? [Change one output](https://tertiozhang.github.io/algebra-in-sk/#numbers/wythoff) · [Proof of the minimum tests](research/wythoff.md)

[How can a row of additions make a light blink?](book/en/natural-numbers.md#how-can-a-row-of-additions-make-a-light-blink) The parity of handshake counts gives two steps off and two on. Two patterns with four lights in eight steps require degrees 4 and 6 modulo 2. Fold each lap in half to see why. [Play the patterns](https://tertiozhang.github.io/algebra-in-sk/#numbers/differences) · [Least degree and synthesis](research/difference_clocks.md)

[Can three positions reveal all the brackets?](book/en/natural-numbers.md#can-three-positions-reveal-all-the-brackets) One SK tree writes a balanced word and encodes a triangulation. Put values at three positions and leave the rest blank to recover the hidden grouping. [Flip a diagonal](https://tertiozhang.github.io/algebra-in-sk/#numbers/catalan) · [Fixed and adaptive tests](research/catalan.md)

[How can three questions separate eight prime factors?](book/en/natural-numbers.md#how-can-three-questions-separate-eight-prime-factors) For this Carmichael number, no single divisibility chain separates all eight primes at any fixed coprime base. Three exponents at base 2 give eight distinct answers. [Compare the plans](https://tertiozhang.github.io/algebra-in-sk/#numbers/carmichael) · [Proof and construction](research/carmichael.md)

[Can one new rule tell two matching systems apart?](book/en/natural-numbers.md#can-one-new-rule-tell-two-matching-systems-apart) Use a pairing as a number and multiply two such operations in SK. Two matching diagrams modulo 15 become distinguishable when both gain inversion. [Try the shortest walk](https://tertiozhang.github.io/algebra-in-sk/#numbers/wilson) · [Proof and search](research/wilson.md)

[How do we multiply sums of four squares?](book/en/natural-numbers.md#how-do-we-multiply-sums-of-four-squares) Derive the two four-dimensional products from the sum-of-squares law. Reverse two rows representing 3 to turn three squares into one, then descend from 14 × 79 to 79. [Try the products](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-squares) · [Proof and search](research/four_squares.md)

[Can we count twos before adding fractions?](book/en/natural-numbers.md#can-we-count-twos-before-adding-fractions) Move the midpoint of four equally spaced odd numbers from 4 to 8 to 16. The numerator of their reciprocal sum gains a factor of two at each step. Switch to reciprocal squares and the count stays at two. [Change the midpoint](https://tertiozhang.github.io/algebra-in-sk/#numbers/harmonic)

[Can one program pick for two rows?](book/en/natural-numbers.md#can-one-program-pick-for-two-rows) For four picks, 80 ordered residue prefixes need the last card. Pairing them takes just 40 position selectors. [Try both rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-picks) · [Proof](research/shared_picks.md)

[Can we choose before the last number arrives?](book/en/natural-numbers.md#can-we-choose-before-the-last-number-arrives) Fill in a seventh number. The prepared SK term returns four positions and their integer average. When picking six positions, swapping two factors can change the witness. [Choose a last number](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-mean)

[How can two short cycles visit every nonzero residue?](book/en/natural-numbers.md#how-can-two-short-cycles-visit-every-nonzero-residue) Modulo 31, the actions of 6 and 15 have periods 6 and 10. Their product visits 15 residues. Use 15 twice and the resulting action visits all 30. Three power readings certify its period. [Change the action](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-roots)

[How can the same remainder table continue?](book/en/natural-numbers.md#how-can-the-same-remainder-table-continue) An integer polynomial giving zero everywhere modulo 8 has 64 possible tables modulo 16 as its representation varies. The first six readings determine the last two. [Choose which roots stop and see a polynomial](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-lifts)

[Which heap plays like this game?](book/en/natural-numbers.md#which-heap-plays-like-this-game) Combine heaps of 1 and 3 to get the value 2. Giving the first player a choice of heaps turns an equality test into a membership question. [Try an opening choice](https://tertiozhang.github.io/algebra-in-sk/#numbers/heap-probes)

[Can the distances identify the ruler?](book/en/natural-numbers.md#can-the-distances-identify-the-ruler) Five marks can always be recovered. Two six-mark rulers can give the same fifteen distances. [Compare their marks from the ends](https://tertiozhang.github.io/algebra-in-sk/#numbers/rulers)

[Which additions fit in one row of carries?](book/en/natural-numbers.md#which-additions-fit-in-one-row-of-carries) Build the addition rule from a circle of numbers. Read it backwards to tell when exactly half the totals through the last gap are reachable. [Try two step sets with the same last gap](https://tertiozhang.github.io/algebra-in-sk/#numbers/semigroup-carries)

[If two hook lengths are missing, which others must be missing?](book/en/natural-numbers.md#if-two-hook-lengths-are-missing-which-others-must-be-missing) A sum certifies an impossibility. When the sum cannot be made, SK builds a diagram containing the requested hook. [Inspect the cells](https://tertiozhang.github.io/algebra-in-sk/#numbers/core-hooks)

[Can three numbers hide behind the same sum and product?](book/en/natural-numbers.md#can-three-numbers-hide-behind-the-same-sum-and-product) Every sum from 19 onward has a product shared by two triples. Adding one to each entry separates them. [Grow both boxes](https://tertiozhang.github.io/algebra-in-sk/#numbers/triple-products)

[Can these paths share a tree?](book/en/natural-numbers.md#can-these-paths-share-a-tree) A single SK allocator returns executable paths. Keeping or dropping skipped branches switches whether paths must follow the given left-to-right order. [Assign and run three paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-paths)

[Can a fair coin choose among three?](book/en/natural-numbers.md#can-a-fair-coin-choose-among-three) Exact thirds need an open-ended stream. Choosing two digits jointly saves 2/3 of a toss on average. [Try the same tosses three ways](https://tertiozhang.github.io/algebra-in-sk/#numbers/fair-draws)

[Can the lamps tell you which buttons were pressed?](book/en/natural-numbers.md#can-the-lamps-tell-you-which-buttons-were-pressed) Reverse a divisibility pass by switching the order of two SK actions. The first lit position determines when the whole board returns. [Try the switchboard](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps)

[Where do the prime factors of a Pascal row come from?](book/en/natural-numbers.md#where-do-the-prime-factors-of-a-pascal-row-come-from) Read the row LCM as a function on primes and select every column that supplies a maximal exponent. [Choose a prime and a rank](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-lcm)

[What is the smallest integer with eight divisors?](book/en/natural-numbers.md#what-is-the-smallest-integer-with-eight-divisors) Fold the possible exponent lists in SK. When the divisor count is a prime power, one infinite stream gives successive minima. [Choose a divisor count](https://tertiozhang.github.io/algebra-in-sk/#numbers/least-divisor-counts)

[Can the same counts come from different part sizes?](book/en/natural-numbers.md#can-the-same-counts-come-from-different-part-sizes) Recover allowed sizes from partition counts and find the first total where a new copy limit becomes impossible. [Change the copy limit](https://tertiozhang.github.io/algebra-in-sk/#numbers/partition-alphabets)

[How long can the wait for a coprime integer be?](book/en/natural-numbers.md#how-long-can-the-wait-for-a-coprime-integer-be) Join neighboring gaps and find the endpoints of a longest run. [Change the new prime](https://tertiozhang.github.io/algebra-in-sk/#numbers/coprime-gaps)

[Can an extra pick save a selection?](book/en/natural-numbers.md#choice-depth) · [Repair costs, three shared Boolean tests and a change of observer](research/choice_depth.md)

[Three positions](book/en/natural-numbers.md#choice-maps) · [Fibonacci weights with every finite partial map](research/choice_maps.md)

[Let two SK terms decide which cards go together](book/en/natural-numbers.md#sk-choices) · [90 rules and five routes to the same Fibonacci weights](research/sk_choices.md) · [Pick cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/sk-choices)

[What must you remember halfway through?](book/en/natural-numbers.md#gap-memory) [A linear memory bound for exact one-pass equality](research/gap_memory.md)

[Can small swaps reach every representation?](book/en/natural-numbers.md#gap-limits) [Proofs for S-LID conjectures 2.8 and 2.9](research/gap_recurrences.md) · [Why three cards can require an unbounded replacement](research/gap_triples.md)

[Two pairs, one sum](book/en/natural-numbers.md#gap-sums) A distance rule forces the weights. A formal pair search exposes an addition law. [Mean and typical representation counts](research/gap_sums.md) · [Swap cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/gap-sums)

[Can seven totals reveal seven piles?](book/en/natural-numbers.md#can-seven-totals-reveal-seven-piles) Applying one SK operation twice makes every pile visible. Keeping only parity hides eight layouts behind each report. Replace three of the seven readings to recover them. [Change a pile](https://tertiozhang.github.io/algebra-in-sk/#numbers/line-sums) · [Proof and search](research/line_sums.md)

[Can one operation draw a line and find an intersection?](book/en/natural-numbers.md#can-one-operation-draw-a-line-and-find-an-intersection) Three marks on a dial define seven lines. Feed two answers straight back into the same SK term to recover a point or an entire line. [Try the dial](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-plane) · [Proof and search](research/cyclic_plane.md)

[Can a triangle fit the grid when no side can lie flat?](book/en/natural-numbers.md#can-a-triangle-fit-the-grid-when-no-side-can-lie-flat) Reverse four Gaussian divisions to place the triangle with sides 5, 29 and 30. Learn how a single squared distance can decide whether an entire planar set fits the grid. [Try the placements](https://tertiozhang.github.io/algebra-in-sk/#numbers/heron-grid) · [Proof and scope](research/heron_grid.md)

[Why can a longer perimeter give fewer triangles?](book/en/natural-numbers.md#why-can-a-longer-perimeter-give-fewer-triangles) Follow one triangle as its shortest and longest sides take turns growing. Two exact counts locate the starting perimeter from 3 onward. Keep only remainders and eight consecutive readings are necessary and sufficient. [Walk the paths](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangle-paths) · [Proof and scope](research/triangle_paths.md)

[Which numbers have exactly eight coprime partners?](book/en/natural-numbers.md#which-numbers-have-exactly-eight-coprime-partners) Read five answers, their count or their sum from one SK table. Then see how two primes together can reach a totient that a single prime can never reach. [Try the inverse search](https://tertiozhang.github.io/algebra-in-sk/#numbers/inverse-totients) · [Proof and scope](research/inverse_totients.md)

[How many cards can we keep without one dividing another?](book/en/natural-numbers.md#how-many-cards-can-we-keep-without-one-dividing-another) Reach every maximum selection by halving cards. The worst case takes three independent rounds for 26 cards and two for 28. Base-three digits act as SK operators to compute the bound. [Swap cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-moves) · [Proof and scope](research/primitive_moves.md)

[Can two small hands make one large hand?](book/en/natural-numbers.md#can-two-small-hands-make-one-large-hand) Combine the five hands on eight cards to make all 14 maximum selections on sixteen cards with no three in a divisibility chain. Each card defines an SK insertion, and the insertions commute. [Try swapping hands](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-layers) · [General proof](research/divisor_layers.md)

[Which selections multiply to a square?](book/en/natural-numbers.md#which-selections-multiply-to-a-square) Three switches give all seven nonempty selections from six cards. Read the cards in a different order and the same question can take more memory. [Flip the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/square-subsets) · [Proof and scope](research/square_subsets.md)

[Which selections multiply to a cube?](book/en/natural-numbers.md#cube-products) With five cards and one independent check, the count including the empty choice can be 8, 10 or 11, but never 9. At the lower bound, disjoint SK switches generate every answer. [Try eight hands](https://tertiozhang.github.io/algebra-in-sk/#numbers/cube-products) · [Proof of the gap](research/cube_products.md#a-boolean-support-lemma)

[Which neighbors can we build from three primes?](book/en/natural-numbers.md#which-neighbors-can-we-build-from-three-primes) Join (8, 9) and (9, 10) to get (80, 81). Fixed products of consecutive inputs give just one new rule that works for every start. [Switch primes](https://tertiozhang.github.io/algebra-in-sk/#numbers/smooth-pairs) · [Proof and scope](research/smooth_pairs.md)

[Can we keep just the smallest multiple?](book/en/natural-numbers.md#can-we-keep-just-the-smallest-multiple) Require the quotient to be k-full too. Keeping one answer can break associativity. Intersecting exponent sets preserves all choices, even when there are 2⁶⁴ minimal answers. [Try both orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-multiples) · [What must a future computation remember?](research/full_multiples.md#what-information-must-a-computation-retain)

[Can we multiply a square and a cube without factoring again?](book/en/natural-numbers.md#can-we-multiply-a-square-and-a-cube-without-factoring-again) Multiply two factored forms directly. For 5-full numbers, testing every pair would take 16 gcds. With fixed subsets followed by multiplication and exact division, the minimum is 9. [Try the tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-products) · [Why polynomial multiplication appears](research/full_products.md)

[How do you multiply two pairs of triangles?](book/en/natural-numbers.md#how-do-you-multiply-two-pairs-of-triangles) One flip turns 1 + 15 into 6 + 10. Sorting by size breaks associativity. Keeping one representative per flip class and requiring closure forces infinitely many generators even with just 5 and 13. [Flip the dots](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangular-pairs) · [Proof and scope](research/triangular_pairs.md)

[How many layers can we undo at once?](book/en/natural-numbers.md#how-many-layers-can-we-undo-at-once) Subtract a fixed sum of earlier outputs with nonnegative integer weights. One subtraction can undo five ternary tree layers. The first three entries rule out six. With branching rules 1, 2 and 2, splitting the layers gives a three-stage inverse where grouping whole layers needs four. [Try both depths](https://tertiozhang.github.io/algebra-in-sk/#numbers/forest-inverse) · [Construction and lower bound](research/forest_inverse.md)

[Can three consecutive numbers multiply to 12?](book/en/natural-numbers.md#can-three-consecutive-numbers-multiply-to-12) Every power of 12 admits a match, yet modulus 5 rules it out. One recursive SK operator counts ternary trees and supplies the coefficients of a local inverse. With six factors the first rejection can come at any test after the first. [Compare the tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-windows) · [Other lengths](research/product_windows.md)

[Why does 97 need another square?](book/en/natural-numbers.md#why-does-97-need-another-square) Give the target and the remainder separate labels. Three labels suffice for every prefix of the squares, and two cannot work. [Try the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-squares) · [Proof and SK search](research/distinct_squares.md)

[Where does alternating rounding stop?](book/en/natural-numbers.md#where-does-alternating-rounding-stop) Replace a sequence of rounds with one application of the least common multiple rule. [Exact bound](research/alternating_rounds.md)

[Does every way of splitting end with the same number of boxes?](book/en/natural-numbers.md#does-every-way-of-splitting-end-with-the-same-number-of-boxes) Removing three totals from 0 through 14 allows two incompatible final counts. [From twelve inputs to arbitrarily large differences](research/box_lengths.md)

[Can two answers recover a whole rule?](book/en/natural-numbers.md#two-readings) Two readings at 7 and 15 identify how every total from 0 to 23 splits. The same SK decoder works as the interval size doubles. [Try it](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-readings) · [Proof](research/two_readings.md)

[Can three odd-or-even answers count the blocks?](book/en/natural-numbers.md#shuffle-probe) [Shuffle two packets](https://tertiozhang.github.io/algebra-in-sk/#numbers/shuffle-probe) and [prove the optimal query cost](research/shuffle_probe.md).

[Can adjacent totals have four and six coin combinations?](book/en/natural-numbers.md#coin-pairs) Reuse the two rational-tree operators and add one copy operation to reach every positive pair. [Choose the counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-pairs) or [find their first occurrence](research/coin_pairs.md).

[Why jump from three coins to seven?](book/en/natural-numbers.md#coin-gaps) Two reversible exchanges connect all bags of a given amount. To reach the next possible length in one step from any bag, we need five. [Try 108](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-gaps) · [Proof for a family](research/coin_gaps.md)

[Which sum gives the largest product?](book/en/natural-numbers.md#distinct-product) SK generates distinct summands. At most six reverse moves find every runner-up. [Try 500](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-product) or [see why only five totals have ties for second](research/distinct_product.md).

[Can a change of notation require more memory?](book/en/natural-numbers.md#decimal-tail) The last nonzero decimal digit of n! needs 18 states on base-five input and unbounded memory on decimal input. [Try matching suffixes](https://tertiozhang.github.io/algebra-in-sk/#numbers/decimal-tail) or [read the bounds](research/decimal_tail.md).

[Can every instruction fit in three digits?](book/en/natural-numbers.md#factorial-unit) Turn base-five digits into SK operations on factorials. [Try a block](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-unit) or [distinguish eight states from sixteen actions](research/factorial_unit.md).

[Why is counting even hooks insufficient?](book/en/natural-numbers.md#hook-layers) Read prime exponents of constrained shuffle counts from a diagram boundary. [Highlight multiples](https://tertiozhang.github.io/algebra-in-sk/#numbers/hook-layers) or [see how five squares predict thirteen](research/hook_layers.md).

[Can a word have a unique factorization?](book/en/natural-numbers.md#lyndon) Let K and S serve as letters. [Test a rewrite](https://tertiozhang.github.io/algebra-in-sk/#numbers/lyndon) on one decisive input or [read the proof](research/lyndon.md).

[Can two repeating patterns lose every repeat?](book/en/natural-numbers.md#cyclic-boxes) Recover the left card on a circular board. [Shift the starts](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-boxes) or [count all complements for this tile](research/cyclic_boxes.md).

[Which two boxes make every sum once?](book/en/natural-numbers.md#which-two-boxes-make-every-sum-once) Generate the boxes from ordered factors, then feed two splitting programs to a third program. Why do precisely zero, one or four pairs commute? [Compare two rules](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-boxes)

[Can five numbers tell us all 28 sums?](book/en/natural-numbers.md#can-five-numbers-tell-us-all-28-sums) Recover all pair sums of a symmetric set from five readings. Without the symmetry clue, deciding uniqueness takes six in the worst case. [Try three different originals](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-sums)

[Which Fibonacci number is the first multiple of six?](book/en/natural-numbers.md#which-fibonacci-number-is-the-first-multiple-of-six) Certify a first hit, then recover every divisor that first appears there. [Build a divisor at position 105](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci-entry)

[Why does allowing four add three assignments?](book/en/natural-numbers.md#why-does-allowing-four-add-three-assignments) Count slot assignments by finite differences. When eligibility depends on the gcd, allowing exactly the squares gives an odd count at every size. [Change the rule](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-assignments)

[Can everyone choose a different slot?](book/en/natural-numbers.md#can-everyone-choose-a-different-slot) Move two seated people to make room for a third. If that fails, SK names the smallest group with too few choices. [Change a slot](https://tertiozhang.github.io/algebra-in-sk/#numbers/representatives)

[Which end should choose first?](book/en/natural-numbers.md#prime-run) Give consecutive composites distinct prime divisors. Starting from the right saves 2197. [Try both directions](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-run) · [All starts through length 30](research/prime_run.md)

[How small can the shared multiplier be?](book/en/natural-numbers.md#how-small-can-the-shared-multiplier-be) Give 2, 4, 8 and 15 distinct prime labels after multiplying them all by 21. Two counts rule out every smaller multiplier. [Change a card](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-multiplier) · [General proof](research/prime_multiplier.md)

[Can we recover numbers from their pairwise gcds?](book/en/natural-numbers.md#gcd-recovery) Four cards suffice to witness a contradiction. To keep the labels distinct and small, the same SK seating program assigns prime factors. [Proof and experiment](research/gcd_recovery.md)

[Can four primes serve eight cards?](book/en/natural-numbers.md#prime-pairs) Partners must be coprime and other cards must share a prime. Every seven cards work, yet all eight cannot. [Two budgets, one bound](research/prime_pairs.md)

[If the tables agree today, will they agree tomorrow?](book/en/natural-numbers.md#gcd-windows) Seven consecutive cards give 36 gcd tables, yet prediction needs 60 states. [Recovering every start](research/gcd_windows.md)

[Can every circle have a different size?](book/en/natural-numbers.md#distinct-cycles) Distinct cycle lengths always suffice for maximum order. When can everyone move?

[When do the halves add up to nines?](book/en/natural-numbers.md#midy) Recover two factors of a denominator from the sum and difference of the repeating blocks.

[Can three ones pass three tests together?](book/en/natural-numbers.md#sparse-digits) Every pair of 7, 29 and 43 admits a decimal multiple made of zeros and exactly three ones. Together they forbid every length.

[Why leave a gap when turning multiplication into addition?](book/en/natural-numbers.md#schur-weights) With prime weights and three colors, full tables stop at 20. Leaving index 11 blank reaches 21. [Proof and search](research/schur_weights.md)

[Why must 42 stay empty when 43 and 44 can be used?](book/en/natural-numbers.md#multiplication-labels) Turn products on 2 through 21 into sums of labels. A cutoff needs 45. A lookup with a gap needs 44. [Proof and search](research/multiplication_labels.md)

[How many clues bring back the addition table?](book/en/natural-numbers.md#successor-clues) With all products through 82, eight successor facts can exclude every single prime swap. Unique recovery needs nine. [Proof and check](research/successor_clues.md)

[Which card divides the other?](book/en/natural-numbers.md#divisor-arrows) From eight cards onward, at most one arrow can remain ambiguous. This gives a formula for OEIS A356831. [Proof and check](research/divisor_arrows.md)

[Why can drawing the same card three times be easier?](book/en/natural-numbers.md#coprime-cards) Given coprimality and the unit, one minimum product determines all possible result cards. [Proof and check](research/coprime_cards.md)

[How can adding a number leave fewer classes?](book/en/natural-numbers.md#coprime-quotient) Preserve coprimality and multiplication with overflow. The minimum drops from 283 to 282 at 300, and the drop repeats infinitely often. [Proof and check](research/coprime_quotient.md)

[If every pair eventually separates, how can we still save about 7.2%?](book/en/natural-numbers.md#quotient-density) Two ranges of limits let 18 and 24 merge. The minimum fraction of classes needed for coprimality and multiplication with overflow has a limit. [Proof and bounds](research/quotient_density.md)

[How many ways can the same minimum win?](book/en/natural-numbers.md#how-many-ways-can-the-same-minimum-win) Three lists of 61 numbers add and multiply to 72. Adding twos eventually preserves every winner. The number of ties has no universal bound. [Grow the lists](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-sum) · [Proof](research/product_sum.md)

[How can five ones and three ones both mean 31?](book/en/natural-numbers.md#how-can-five-ones-and-three-ones-both-mean-31) Let a numeral run either of two actions. Append a digit or keep only the remainder. See how a cycle leads to two ways to write 8191. [Try another pair of bases](https://tertiozhang.github.io/algebra-in-sk/#numbers/repunits).

[What is the smallest positive multiple of 12 written with zeros and ones?](book/en/natural-numbers.md#suffix-tests) Use SK selectors to read digits and answer questions. Divisors 7 and 64 both need seven states, yet identifying one takes six or three adaptive tests in the worst case. [Play through the questions](https://tertiozhang.github.io/algebra-in-sk/#numbers/suffix-tests) · [Proof and limits](research/suffix_tests.md)

[The proper divisors add up to 74. Can we keep exactly 70?](book/en/natural-numbers.md#weird-numbers) Replace a subset search with a first-exit test on remainders. [Try the SK decision](https://tertiozhang.github.io/algebra-in-sk/#numbers/weird-numbers) · [Proof draft for Iannucci's upper bound on weird numbers of the form 2ᵏpq](research/weird_numbers.md#proof-draft-for-the-upper-bound)

[Why is there just one equal split of the divisors of 70?](book/en/natural-numbers.md#divisor-halves) Moving 2 closes a gap of 4. For a family of weird numbers the remainder itself flips a switch that decides whether every allowed choice works or none do. [Six examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-halves) · [Counting and repeated halving](research/divisor_halves.md)

[Why do 220 and 284 lead back to each other?](book/en/natural-numbers.md#why-do-220-and-284-lead-back-to-each-other) Apply the same SK term twice to sum proper divisors. See [how two unit fractions can produce a pair](research/amicable.md#working-backwards-from-a-fraction) and why some candidates only work one way. [Try a starting number](https://tertiozhang.github.io/algebra-in-sk/#numbers/amicable).

[If 3 and 5 work, does 15 work too?](book/en/natural-numbers.md#if-3-and-5-work-does-15-work-too) Feed the same denominator program to two readers to test a split into unit fractions and produce the two denominators. [Try 15/16](https://tertiozhang.github.io/algebra-in-sk/#numbers/opposite-divisors) · [When prime-power tests suffice](research/opposite_divisors.md#when-local-tests-suffice)

[Can waiting save two programs?](book/en/natural-numbers.md#can-waiting-save-two-programs) Two different hands can leave behind the very same SK term for the last card. Accepting any optimal prime labels takes 27 states instead of 29. [Change the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/late-labels) · [Why a forest counts the states](research/late_labels.md)

[Why does 36 get skipped twice?](book/en/natural-numbers.md#why-does-36-get-skipped-twice) Give the same exponent different SK actions to find an earlier pair or count every integer-ratio witness. Why do 288 and 800 have the same exponents but different numbers of earlier pairs? [Change the ratio rule](https://tertiozhang.github.io/algebra-in-sk/#numbers/greedy-ratios) · [Proof](research/greedy_ratios.md)

[What changes when every 1 becomes a 2?](book/en/natural-numbers.md#what-changes-when-every-1-becomes-a-2) Two shortest formulas for 33 turn into 240 and 258. See why tripling 11 creates new formulas and every tripling after 33 preserves exactly six polynomial readings. [Change the input](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-complexity) · [Proof](research/integer_complexity.md)

[Can eight letters contain every three-letter word?](book/en/natural-numbers.md#can-eight-letters-contain-every-three-letter-word) Build a shortest universal ring in SK and test which local orders finish the tour. [Choose the exits](https://tertiozhang.github.io/algebra-in-sk/#numbers/word-rings)

[Can everyone have the requested number of friends?](book/en/natural-numbers.md#can-everyone-have-the-requested-number-of-friends) Construct a labelled graph in SK, then switch two edges to see what degrees can hide. [Try a degree list](https://tertiozhang.github.io/algebra-in-sk/#numbers/degree-lists)

[Can counting dots recover an area?](book/en/natural-numbers.md#can-counting-dots-recover-an-area) Give one SK boundary different edge rules, then recover the area of a lattice polygon from three dilations, even with holes. [Compare polygons](https://tertiozhang.github.io/algebra-in-sk/#numbers/lattice-area)

[Which points can you see from the origin?](book/en/natural-numbers.md#which-points-can-you-see-from-the-origin) Decide exact visibility patterns with one closed SK term and construct completely hidden squares in a lattice of positive visible density. [Choose a pattern](https://tertiozhang.github.io/algebra-in-sk/#numbers/visible-patches)

[When does a remainder map stay reversible?](book/en/natural-numbers.md#when-does-a-remainder-map-stay-reversible) Compare three realizations of one table mod 3, then decide bijectivity at every higher prime power from two readings per residue. [Inspect the permutations](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutation-lifts)

[What divides every value of a polynomial?](book/en/natural-numbers.md#what-divides-every-value-of-a-polynomial) Compute the fixed divisor from consecutive values or from coefficients, and prove the worst-case query bound when the leading coefficient is one. [Try a polynomial](https://tertiozhang.github.io/algebra-in-sk/#numbers/fixed-divisors)

[How many positions certify an infinite cover?](book/en/natural-numbers.md#how-many-positions-certify-an-infinite-cover) Test equality of counting streams, construct a last-position counterexample, and merge the forced rows at a maximal prime-power period. [Inspect a cover](https://tertiozhang.github.io/algebra-in-sk/#numbers/exact-covers)

[Where does the first large coefficient come from?](book/en/natural-numbers.md#where-does-the-first-large-coefficient-come-from) Build a cyclotomic factor from its primes and read a signed coefficient. Three shifts explain the first −2, and clusters of primes give every integer. [Select a coefficient](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclotomic)

[How can a route describe an integer solution?](book/en/natural-numbers.md#how-can-a-route-describe-an-integer-solution) Read a Markov triple as a route, then run it by replacing coordinates or composing functions on columns. [Compare the realizations](https://tertiozhang.github.io/algebra-in-sk/#numbers/markov-routes)

[Same arrival times. Same paths?](book/en/natural-numbers.md#power-meetings) Modulo 2048, powers 6 and 10 agree on every destination and arrival time but disagree on when paths meet. [Change the time interval](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-meetings) · [Classification and query bounds](research/power_meetings.md)

[Can squaring skip a power?](book/en/natural-numbers.md#can-squaring-skip-a-power) Recover the unique idempotent among all positive powers and decide whether repeated squaring hits it. Only moduli 8 and 24 need a common exponent larger than that of the unit group. [Compare the orbits](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-arrivals)

[Which residues can tell factors apart?](book/en/natural-numbers.md#which-residues-can-tell-factors-apart) Recover coprime factors from a residue that survives squaring. Two such residues can distinguish four prime-power factors. [Change the residues](https://tertiozhang.github.io/algebra-in-sk/#numbers/idempotent-splits)

[Which divisors can we add in two different ways?](book/en/natural-numbers.md#which-divisors-can-we-add-in-two-different-ways) Build 28 from 7, recover 7 from 28, and account for every equal pair of divisor sums with two exchanges. [Choose a target](https://tertiozhang.github.io/algebra-in-sk/#numbers/perfect-divisors)

[Which multiplier first tells 5 and 10 apart?](book/en/natural-numbers.md#factorial-fiber) Two distinct numbers first dividing the same factorial separate at a prime power. [Try both numbers](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fiber) · [Why index 16 is easier than 15](research/factorial_fiber.md)

[Can a factorial end in exactly five zeros?](book/en/natural-numbers.md#can-a-factorial-end-in-exactly-five-zeros) Two integer endpoints give every answer. Bases 5, 10 and 120 count the same zeros on every factorial, and the first nonzero reading explains why. [Change the base](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-zeros)

[Which cards can you keep in increasing order?](book/en/natural-numbers.md#which-cards-can-you-keep-in-increasing-order) Pile numbers give a longest selection and prove its length. Keep the pile numbers fixed and construct decks with the fewest or most longest selections. [Deal the cards](https://tertiozhang.github.io/algebra-in-sk/#numbers/patience-ranks)

[How many cars can park?](book/en/natural-numbers.md#how-many-cars-can-park) Pick two offsets to build a successful preference list for three cars. The vacant space on a circle tells you how to decode them. [Change the street or the code](https://tertiozhang.github.io/algebra-in-sk/#numbers/parking-flow)

[How many pairs must the triples use?](book/en/natural-numbers.md#how-many-pairs-must-the-triples-use) Three triples need at least six pairs, and the fourth can add none. Read the same binomial digits to reverse the question and find the maximum under a pair budget. [Choose the triples](https://tertiozhang.github.io/algebra-in-sk/#numbers/colex-faces)

[When can a whole chip board become one number?](book/en/natural-numbers.md#when-can-a-whole-chip-board-become-one-number) Predict the stable ending from its holes. Test two drop programs on just the empty board to decide whether they agree on every starting board. [Try both firing orders](https://tertiozhang.github.io/algebra-in-sk/#numbers/chip-path)

[Which power first tells two lists apart?](book/en/natural-numbers.md#which-power-first-tells-two-lists-apart) Compare triples with equal sums and square sums. A reflection test tells exactly which pairs come from shifting and exchanging two lists. [Compare the triples](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-twins)

[Can sums reveal the numbers around a circle?](book/en/natural-numbers.md#can-sums-reveal-the-numbers-around-a-circle) Recover all nonnegative circles from labelled sums, then count how many answers would survive one more reading. [Edit the readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/window-fibers)

[What does a domino strip remember at its ends?](book/en/natural-numbers.md#what-does-a-domino-strip-remember-at-its-ends) One SK action counts tilings on open, cylindrical and half-twisted strips. Sixteen ordinary measurements predict the effect of any extensions. [Remove squares](https://tertiozhang.github.io/algebra-in-sk/#numbers/domino-strips)

[What can a balance weigh after losing a weight?](book/en/natural-numbers.md#what-can-a-balance-weigh-after-losing-a-weight) Three pan choices give powers of three. After a loss, covering each remaining kit’s full range and maximizing a common interval lead to different kits. [Find a placement](https://tertiozhang.github.io/algebra-in-sk/#numbers/balance-weights)

[Which label goes out on a given turn?](book/en/natural-numbers.md#which-label-goes-out-on-a-given-turn) Remove every second dot from a circle. One odd number identifies the turn and the label. With the circle size hidden, the SK solver returns no sizes, one size or an infinite list. [Ask in either direction](https://tertiozhang.github.io/algebra-in-sk/#numbers/circle-order)

[Can three labels describe a whole tree?](book/en/natural-numbers.md#can-three-labels-describe-a-whole-tree) Decode a labelled tree from a Prüfer word and run its edges back through the SK encoder. Two letter counts determine how many trees with these degrees contain a chosen edge. [Try all three entries](https://tertiozhang.github.io/algebra-in-sk/#numbers/prufer-trees)

[Can two factorizations have different lengths?](book/en/natural-numbers.md#can-two-factorizations-have-different-lengths) The two decompositions of 441 modulo 4 have the same length. Modulo 5, the lengths for 1296 are two and four. [Run the same SK enumerator in three systems](https://tertiozhang.github.io/algebra-in-sk/#numbers/hilbert-factors)

**[Mathematics from S and K · Book One](book/en/README.md)** · [中文版](book/zh/README.md)

[Start with Lesson 1](book/en/01-reading.md). Read a short expression, substitute your own inputs and expand the names to check each step. Meet ordered pairs, associativity, groups and infinite sequences. In [Lesson 8](book/en/08-counting.md), the same operator that composes actions also multiplies numbers. Eight lessons include 24 exercises with worked answers.

## Verified experiments

[Explore the interactive operator atlas](https://tertiozhang.github.io/algebra-in-sk/) · [Rectangular band](https://tertiozhang.github.io/algebra-in-sk/#splice) · [Half adder](https://tertiozhang.github.io/algebra-in-sk/#half)

Choose an input to see its result, inspect a finite counterexample or read the closed SK term. The [data generator](research/atlas.py) cross-checks each step for every cell of finite tables such as the rectangular band. Some topics export SK terms for the browser with selected examples checked during generation. Regenerate the tables with `python3 -B research/atlas.py --write` after changing an operator.

**Reproducing a known structure.** The [square symmetry search](https://tertiozhang.github.io/algebra-in-sk/#swap) recovered all eight maps. The displayed quarter turn and reflection generate the group D₄. Each result must meet every requirement of its own search. The Archive keeps counterexamples to additional properties separate.

## Objects and operations share one language

In `F a b →* c`, all four expressions can be trees built from S, K and application. The same term can play different roles. K can represent truth or select the left input. An operation can itself be an input or an output, as in `G F →* H`. How much mathematics can we reconstruct from just these terms and two rewrite rules? Finite terms can describe particular objects and computations. They cannot name every real number or implement uncomputable functions.

## Search for the objects too

Start with associativity, a two-sided identity and two-sided inverses. Which closed SK terms can serve as elements, multiplication, identity and inverse? [Run the joint search](research/joint_groups.py) with `python3 -B research/joint_groups.py`. It grows carriers by closure under candidate programs. No target multiplication table or encoding is supplied.

Within the stated bounds, 62 implementations on three distinct sets of terms give one group up to isomorphism. In the [cyclic group demo](https://tertiozhang.github.io/algebra-in-sk/#group), switch from A to B. The two terms exchange roles as the identity and generator. Multiplying the generator by itself takes 9 steps in A and 12 in B. C uses a different pair and takes 8. The notebook also explains how the search recovers a group by identifying equivalent terms.

One term even does two jobs at once. In both A and B, `S K K` computes the inverse. As an element it is the identity in A and the generator in B.

## Can one counterexample rule out a whole family?

[Require idempotence instead of inverses](https://tertiozhang.github.io/algebra-in-sk/#idem) on the same two elements. Every candidate of the form `K u` ignores its left input, so it cannot satisfy the right identity law for two distinct elements. We can discard the family before choosing `u`.

The [partial-term search](research/require_idempotence.py) runs expressions with holes, rejecting branches when the required outputs conflict. For representation A it constructs 1,048 of 11,418 complete normal forms up to eight leaves. An independent enumeration in the same reduction budget confirms exactly the same 36 solutions. These counts measure completed candidates, not elapsed time.

## What if the program stays fixed?

[One term, two laws](https://tertiozhang.github.io/algebra-in-sk/#carrier) keeps both multiplication and identity fixed. The pair `{e, a}` forms a group, while `{e, z}` forms a semilattice. Both are associative. Their three-element union is closed but loses associativity. The [search](research/carrier_change.py) uses symbolic inputs to rule out entire classes of representations before testing concrete elements.

[Adjoin an absorbing zero](https://tertiozhang.github.io/algebra-in-sk/#zero) by changing a single product. The [two-hole search](research/adjoin_zero.py) uses the row independent of the first hole to solve the second one first. Out of 255,618 possible pairs, only 14 need compilation. All 14 realize the associative table under an extended replay budget.

The [hole-order experiment](research/hole_order.py) derives the order of three unknowns from symbolic reduction. It finds 68 fillings compiling to 56 distinct SK terms for that same operation. Matching all tests in one row is insufficient for merging candidates. In the two-hole control, six candidates pass the same first row but admit between one and seven completions each.

When [two holes depend on each other](research/coupled_holes.py), the search can still refine one node at a time. One solution exposes a useful distinction. Replacing a subexpression with an identity shrinks the compiled program from 50 to 43 leaves, yet the nine products take 284 SK steps instead of 283. Recognizing the old multiplication as well brings the cost down to 29 leaves and 226 steps.

[Beyond the table](https://tertiozhang.github.io/algebra-in-sk/#reader) shows three multiplication programs with identical results and step counts on all nine inputs. Pass each program to the same SK reader and it returns e, a or z. The [construction](research/rewrite_scope.py) works for any closed SK term w. The reader uses an input outside the carrier.

[What if the carrier grows by application?](research/selector_quotient.py) Applying the three elements to one another produces infinitely many normal forms. Multiplication loses associativity. Requiring associativity and allowing equals to replace equals in both operations forces a unique nontrivial quotient with exactly three elements.

[Partial application](https://tertiozhang.github.io/algebra-in-sk/#partial) lets a multiplication program read itself. With H = C w, the [search](research/partial_reader.py) found `H e (H a) →* w`. Using two different programs gives `Hₓ e (Hᵧ a) →* y`. The resulting operation is right projection, even when the inputs are programs.

Does every implementation support this trick? [Compare H and J](https://tertiozhang.github.io/algebra-in-sk/#reader). They agree on all nine products and on the same external probe. Yet no fixed expression built from J, e, a, z and application can retrieve the stored value for all three choices. The [proof](research/internal_observation.py) tracks seven states and covers expressions of arbitrary size.

## Where the laws come from

Take two tiny programs. One always returns its left input. The other always returns its right input. Write down **every equation** that holds for both. Must a program satisfying those equations always return one of its inputs?

![A red circle combined with a blue square produces a red square. The color comes from the left and the shape from the right.](docs/splice.svg)

No. The red square is a third object. The operation that takes the left color and the right shape satisfies every shared equation. The missing word was **or**. “The result equals the left input **or** the right input” expresses a choice that those equations cannot capture.

This repository explores how mathematics grows by abstracting from examples. We can extract laws from programs or supply axioms directly. Some experiments search jointly for representations and operators. Others start with finite tables and construct encodings by hand. We deliberately reconstruct known mathematics first. The [notebook](研究日志.md) records what we knew going in, what the search found, proofs, failed attempts and open questions.

## Try the first experiment

Use Python 3.11 or newer and the standard library. No installation or network access is needed after cloning. Leave Python assertions enabled.

For the optional [C11 reducers and Metal search](native/README.md), run `make -C native`. The shared `reduce_both` entry point will then use two C traversals. Set `SK_ENGINE=python` to compare with the Python pair. Run `python3 -B verify.py -j 6` to check independent experiments in parallel. The Python batch functions `boolean_tables` and `boolean_grid` and the `build/sk-search` command select CPU or Metal automatically. Run `make -C native check-metal` for the full suite on a Mac with a Metal device, or `make -C native check` for portable checks.

```sh
git clone https://github.com/tertiozhang/algebra-in-sk.git
cd algebra-in-sk
python3 -B research/first_last.py
```

Look for `66 9 210` on the first line. The program builds 66 expressions with up to three variable occurrences. It groups them into nine classes by the two programs' outputs, giving 210 pairs of expressions that agree. It selects three rules and searches operation tables on one to four elements.

| Rule | What disappears |
|---|---|
| x ⋆ x = x | A repeated input |
| (x ⋆ y) ⋆ z = x ⋆ z | The middle input, left grouping |
| x ⋆ (y ⋆ z) = x ⋆ z | The middle input, right grouping |

Why does a finite experiment say anything about **all** equations? The two programs read the first and last variables of any expression. Repeatedly applying the last two rules leaves just those endpoints. The first rule handles matching endpoints. This argument covers arbitrary lengths, independently of the search bound.

Four is the smallest size where both inputs can contribute. The structure is called a **rectangular band**. Every element has a row and a column, and `(a,b) ⋆ (c,d) = (a,d)`. The [full argument](研究日志.md) explains how to recover those coordinates from the table alone.

## What is SK?

An SK program is a tree built from two symbols and function application. Application groups to the left. Evaluation repeatedly replaces a matching subtree using one of two rules.

```text
K x y    → x
S f g x  → f x (g x)
```

Our starting programs are `K` and `S K`. For instance, `S K x y → K y (x y) → y`. The new program operates on **pairs**. Encode a pair by how it answers a selector, `P a b u = u a b`. Then `p K` reads the first field and `p (S K)` reads the second. The program `J p q = P (p K) (q (S K))` splices them. The experiment compiles J into 42 occurrences of S and K, then checks all 16 input pairs and a symbolic reduction with four free variables.

This change of domain matters. On arbitrary opaque inputs, a closed SK term reducing `F x x` to a free `x` can only select one input when given two arguments. The same reduction steps still work after distinguishing the two copies. Encoded pairs give the program observable structure to work with.

## Follow the experiments

| Question | Result to check | Program |
|---|---|---|
| Can we recover geometry from the operation table? | Allowing either input order leaves the eight symmetries of a square among 24 permutations. | [square.py](research/square.py) |
| [Can programs themselves form a group?](https://tertiozhang.github.io/algebra-in-sk/square.html) | Two synthesized SK terms compose and invert the eight symmetries. Equality means agreement on the four corners. | [program_group.py](research/program_group.py) |
| [Can a program be shorter than every normal form for the same task?](https://tertiozhang.github.io/algebra-in-sk/square.html#iteration) | Threefold iteration needs at least 11 leaves in normal form. A 10-leaf term expands to 16 leaves. | [cube_certificate.py](research/cube_certificate.py) |
| [What changes when we supply only one argument?](https://tertiozhang.github.io/algebra-in-sk/square.html#extensions) | The same SK term gives right projection on 139 five-element sets. Retaining its partial applications separates them into four isomorphism classes under normal-form equality. | [partial_extensions.py](research/partial_extensions.py) |
| [Can one right projection support any finite transition map?](https://tertiozhang.github.io/algebra-in-sk/square.html#states) | Each state encodes the rule. A fixed SK reader distinguishes the states, and all 27 three-state maps share one binary table. | [observable_states.py](research/observable_states.py) |
| [Which transitions survive addition modulo 3?](https://tertiozhang.github.io/algebra-in-sk/square.html#addition) | Six permutations work. Associativity of direct SK application leaves three shifts. Keeping 0 as its identity leaves one. | [row_factor.py](research/row_factor.py) |
| [Can two different groups share a reset and a splice?](https://tertiozhang.github.io/algebra-in-sk/groups.html) | Direct SK application reveals C₄ or V₄. Two fixed squares recover the labeled table. One product cannot always identify the group. | [hidden_groups.py](research/hidden_groups.py) |
| [Does the best first test give the best two tests?](https://tertiozhang.github.io/algebra-in-sk/groups.html#capacity) | With five shapes, an encoding optimal for one test can distinguish only four colors forever. Another reaches nine in two tests. | [color_capacity.py](research/color_capacity.py) |
| [Can a state supply its own constructor?](https://tertiozhang.github.io/algebra-in-sk/groups.html#reuse) | A fixed 17-leaf SK term recovers the constructor in this encoding. The color probe shrinks from 3,015 to 37 leaves at a cost of 176 extra steps per input. | [recover_builder.py](research/recover_builder.py) |
| [What survives a change of encoding?](https://tertiozhang.github.io/algebra-in-sk/groups.html#uniform) | Exactly the states generated by reset and application can be recovered uniformly. For six states, five pairs generate the whole set. | [uniform_recovery.py](research/uniform_recovery.py) |
| [How many functions can one mark unlock?](https://tertiozhang.github.io/algebra-in-sk/cycle.html) | A marked cycle of length n with least period d admits exactly nᵈ uniform unary functions. On eight positions, a single mark increases the count from 8 to 16,777,216. | [marked_cycle.py](research/marked_cycle.py) |
| [Which check should come first?](https://tertiozhang.github.io/algebra-in-sk/cycle.html#order) | Reversing three checks cuts a reset program from 551 to 491 leaves without changing any input’s step count. A search over 240 patterns compares 14,991,360 decision trees via 19,216 subproblems. | [cycle_order.py](research/cycle_order.py) |
| [Can a recursive equation have solutions that no uniform program can choose?](https://tertiozhang.github.io/algebra-in-sk/cycle.html#equation) | A 68-leaf program finds the first mark without knowing the cycle length. On a finite graph, uniform solutions to the stop-or-continue equation exist exactly when every cycle longer than one contains a mark. | [first_mark.py](research/first_mark.py) |
| [Can one move distinguish three counts?](https://tertiozhang.github.io/algebra-in-sk/cycle.html#counts) | Any pair of 2, 7 and 11 iterations can be distinguished with at most three states. One move for all three needs six. Both a permutation and an irreversible map attain the minimum. | [count_separation.py](research/count_separation.py) |
| [Three counters, one move](https://tertiozhang.github.io/algebra-in-sk/cycle.html#parallel) | Loops of 3, 4 and 5 positions visit 60 distinct triples. A one-time starting position gives a 61st reading. No reversible system of independent counters with 13 positions in total can do that. | [parallel_counts.py](research/parallel_counts.py) |
| [From a move to addition](https://tertiozhang.github.io/algebra-in-sk/carry.html) | One SK term turns 27 moves into nine tables representing two groups up to isomorphism. One fixed extra input separates all 27 implementations, even up to relabeling. | [carry_groups.py](research/carry_groups.py) |
| [When are two infinite streams equal?](https://tertiozhang.github.io/algebra-in-sk/streams.html) | For a fixed cell constructor, a normal result reached in k steps depends on at most the first ⌈k/2⌉ entries. With just head and tail laws, S can distinguish streams that agree at every position. | [stream_equality.py](research/stream_equality.py) |
| [Can two stream operations generate the integers?](https://tertiozhang.github.io/algebra-in-sk/integers.html) | The smallest equivalence preserving action equality, composition and direction exchange identifies exactly equal shifts. Substitution gives multiplication. The program K itself represents +1. | [stream_integers.py](research/stream_integers.py) |
| [One SK multiplier, four rings](https://tertiozhang.github.io/algebra-in-sk/quadratic.html) | Preserving equality under a particular substitution forces AB = BA. Changing one input sets t² and gives different quadratic rings on the same additive group. | [quadratic_words.py](research/quadratic_words.py) |
| [Can addition keep track of order?](https://tertiozhang.github.io/algebra-in-sk/quadratic.html#order) | For this free-group substitution, two tests decide associativity for square rules of any length. Exactly A and the group powers of B work. | [free_products.py](research/free_products.py) |
| [Can associativity detect equality?](https://tertiozhang.github.io/algebra-in-sk/probe.html) | An SK stack decides the square rule. For d = u⁻¹v one question about ddA detects equality. An adaptive two-question program often takes fewer SK steps. | [associativity_probe.py](research/associativity_probe.py) |
| [How many questions identify a word?](https://tertiozhang.github.io/algebra-in-sk/grid.html) | On a 4 × 4 grid, 15 fixed prefix questions are necessary. Adaptive prefixes or fixed prefixes and suffixes need just 6. Two SK readers recover a rectangular band. | [probe_grid.py](research/probe_grid.py) |
| [One question, any subset](https://tertiozhang.github.io/algebra-in-sk/copy.html) | Reusing a word and its inverse lets one associativity test select any subset of a promised finite domain. Four questions identify sixteen words, with a higher reduction cost in this implementation. | [copy_grid.py](research/copy_grid.py) |
| [Does copying alone help?](https://tertiozhang.github.io/algebra-in-sk/copy.html#direction) | On the free group grid, any number of forward copies has the same selection power as one. A word and its inverse together can isolate any pair in different rows and columns. | [directional_words.py](research/directional_words.py) |
| [What does each question cost?](https://tertiozhang.github.io/algebra-in-sk/budget.html) | On a 4 × 4 grid, the minimum worst-case uses of the unknown or its inverse fall from 16 to 9 when four questions can adapt to earlier answers. With six questions both plans need six uses. | [four_copies.py](research/four_copies.py) |
| [Can one question pick an infinite diagonal?](https://tertiozhang.github.io/algebra-in-sk/copy.html#infinite) | No bounded number of group-word questions can test i = j on the integer grid. Running the word on an inverted alphabet makes one question enough. | [infinite_grid.py](research/infinite_grid.py) |
| [From a line to a parabola](https://tertiozhang.github.io/algebra-in-sk/polynomial.html) | Fixed group substitutions select finite unions of lines and points or the entire plane. A word that supplies its own next alphabet can test j = P(i + j) for every integer polynomial P. | [word_polynomials.py](research/word_polynomials.py) |
| [Can every pair of laws work while a triple fails?](https://tertiozhang.github.io/algebra-in-sk/compatibility.html) | On the four-point splice, four triples are minimally inconsistent. Three SK programs cover all 23 feasible targets. | [law_bundles.py](research/law_bundles.py) |
| What changes if a transformation may lose information? | A rotation, a reflection and a reset generate all 28 allowed maps on four points. | [folds.py](research/folds.py) |
| Does resetting a whole attribute still suffice with three colors? | Reset reaches 153 maps. Merging just two colors reaches all 1,449 when combined with the reversible generators. | [merge_cost.py](research/merge_cost.py) |
| Can copying combine two independent inputs? | Copying expands the four-point set of maps from 28 to 36. Each output field still reads at most one input field. | [duplicate.py](research/duplicate.py) |
| How many more operations make serial composition universal? | A conditional swap and a one-point reset suffice. No single extra map can do both jobs. | [local_gates.py](research/local_gates.py) |
| What if two serial branches can splice their results once? | One new operation suffices. On four points, a half adder is one of 48 choices. | [final_join.py](research/final_join.py) |
| Can a yes/no question require every state? | Equality of the two indices needs only two answers, but preserving future splices requires all n² states. | [shared_state.py](research/shared_state.py) |
| Does state count determine the cost of distinguishing states? | Two yes/no observations require all 256 states on a 16×16 grid. One needs 15 fixed two-sided probes, the other only 4. | [probes.py](research/probes.py) |
| How many operations satisfy associativity and commutativity? | Four named elements give 1,140 tables and 58 classes up to renaming. | [semigroups.py](research/semigroups.py) |
| Can a closed term keep time and retain a value? | Two disjoint 81-step cycles under one fixed reduction strategy. | [clock_bit.py](research/clock_bit.py) |

## Ask for a program by its laws

```sh
python3 -B research/synthesize.py F 'F(x,x)=x' 'F(F(x,y),z)=F(x,F(y,z))' --trace
python3 -B research/synthesize.py F,G,H 'F(G(x,y))=x' 'H(G(x,y))=y' --all --trace
python3 -B verify.py
```

The first query returns `K` and `S K`. The second searches for a constructor and two projections together. A common reduct is evidence for an equation under arbitrary substitution. Exhausting the search budget leaves the question open. The [solver](research/synthesize.py) defaults to bodies with at most three leaves and 64 reduction steps per side.

The [joint search](research/equation_holes.md) reduces equations while their operators still have holes. If both projections have the form `S K □`, both return their input. The same `G x y` would have to equal both `x` and `y`. A single contradiction rules out the whole branch. The solver can also change which equation or hole to try next. Only a proof of **every** requested equality admits a solution.

In the [solver's notation](research/equation_holes.md#what-a-name-means), an **unknown operator** is what we seek, a **free variable** is an arbitrary input, and a **hole** marks an unfinished part of a candidate. The equations determine how much of each hole must be specified.

Try `python3 -B research/synthesize.py k 'k=K' --body 1 --all`. Only `k = K` survives. Here `k` is an unknown operator and `K` is a primitive. In a query where `k` is undeclared, it is a free variable.

See `EXPERIMENTS` in [verify.py](verify.py) for the current checks, including [the first code block in each of the eight lessons in both editions](research/book_replay.py) and independent replay of saved synthesis and transfer results. A [separate sample of numeral readings](reviews/numeral_readings.py) covers examples in Natural numbers and the Prime lab. For optional C++ builds, raw traces, search budgets and negative results, see the [experiment guide](EXPERIMENTS.zh-CN.md). The [2018 monadic snapshot](code/project/monadic/) preserves the original solver. Current experiments live in [research](research/).

## How to read a claim

We distinguish a search over a finite space, an executable SK witness and a proof for all sizes. We choose starting operators, useful representations and mathematical targets with prior knowledge. The code makes the enumerations and checks reproducible. The notes identify the remaining reasoning and where an experiment can fail. This is an ongoing research project developed with AI assistance. Corrections, smaller witnesses and counterexamples are welcome in [Issues](https://github.com/tertiozhang/algebra-in-sk/issues).

## License and citation

| Material | Terms |
|---|---|
| Project software, including the historical source, build scripts and code examples | [MIT](LICENSE). Retain the copyright and permission notices when redistributing copies or substantial portions. |
| Original prose in the READMEs, introductory textbook, experiment guide and research notebook, and original diagrams | [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Credit the creators, link to the license and indicate changes when sharing. |

Suggested credit for the documentation: [Algebra in SK](https://github.com/tertiozhang/algebra-in-sk) by tertiozhang and contributors, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Preserve any specific credits. Third-party works retain their own terms. These notices impose no restrictions on mathematical facts or raw results outside copyright and related rights. No separate license is granted here for standalone datasets.

For academic use, see [CITATION.cff](CITATION.cff) or choose **Cite this repository** on GitHub. Please include the commit you ran for reproducibility.
