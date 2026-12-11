# The Josephus order from the odd part of a reflected label

Use labels 1,…,n, with n ≥ 1, in their natural circular order. Skip one live label and mark the next, starting with label 2 when n ≥ 2. Remove marked labels from the circle, and record the last survivor at turn n. Each label appears once. Halbeisen and Hungerbühler give an explicit formula for the forward permutation for step two. Here both directions are expressed through odd parts, and the same arithmetic classifies all circle sizes compatible with an observation from the end. [Halbeisen and Hungerbühler, *The Josephus problem*](https://www.numdam.org/item/JTNB_1997__9_2_303_0/)

## One interval, one odd number per turn

At turn j let r = n−j denote the number of later marks. For any positive y, its odd part is what remains after dividing by two as long as it is even. Define Rise(n,d) as the first member of d, 2d, 4d, … strictly greater than n, for d positive.

For the label x marked on turn j,

```text
odd_part(2n + 1 − x) = 2r + 1.
```

To prove this, write n = 2s+b with b equal to zero or one. The first s marks are 2,4,…,2s. For x = 2j the reflected number is already the odd number 2(n−j)+1. With n odd and greater than one, the next mark is 1: after marking 2s the count skips 2s+1 and reaches 1. Its reflection is 2n, whose odd part is n, exactly 2(n−s−1)+1.

The remaining s labels in the new starting order are x = 2u−1+2b for u = 1,…,s. For even n the scan restarts at 1, and for odd n it restarts at 3 after 1 has been marked. The new process skips its first live label. Reflection in the old and new circles gives

```text
2n + 1 − (2u−1+2b) = 2(2s + 1 − u).
```

Removing one factor two preserves the odd part. The number of marks following u in the smaller circle is the same as the number following x in the original circle. This proves the claim by induction, starting at n = 1, where the reflection is 2 and r = 0. For n = 3 the order is 2,1,3. Restarting at 1 immediately after deleting the evens would incorrectly predict 2,3,1.

Reflection sends labels 1,…,n onto the integers in (n,2n]. Every odd d in 1,…,2n−1 has exactly one representative there under repeated doubling. If d ≤ n, its first crossing is at most 2n. If d > n it is already in the interval. A further doubling leaves the interval. Consequently both queries have direct answers.

| Input | Answer |
| --- | --- |
| Turn j | Set d = 2(n−j)+1. The label is 2n+1−Rise(n,d). |
| Label x | Set d = odd_part(2n+1−x). The turn is n−(d−1)/2. |
| Final turn | Write n = 2ᵃ+t with 0 ≤ t < 2ᵃ. Its odd number is 1, so the survivor is 2t+1. |

Halving or doubling takes at most a logarithmic number of arithmetic rounds. Reading unary Church inputs, performing comparisons and replaying the expanded SK terms have separate costs.

## Recovering every possible circle size

Now fix x ≥ 1 and r ≥ 0 and leave n unknown. Set d = 2r+1. The condition is 2n+1−x = d·2ᵗ for some t ≥ 0, together with n ≥ x and n > r.

- **Even x = 2b.** The left side is odd, so t = 0 and n = r+b. It is legal exactly when r ≥ b, since b ≥ 1.
- **Odd x = 2b+1.** The left side is even, so t ≥ 1 and n = b+d·2ᵘ with u = t−1 ≥ 0. The label fits exactly when d·2ᵘ > b. Every such size exceeds r, and every such size works by the odd-part theorem. Thus the first size is b+Rise(b,d). Double the second summand successively to get every later size in increasing order.

Two marks after label 4 force n = 4. Two marks after label 6 are impossible. Two marks after label 5 give exactly 7, 12, 22, 42, … . The strict cutoff matters: with two later marks and label 11, b and d both equal 5. Size 10 has no label 11, so the first admissible size is 15.

## Closed SK operators and checks

The [textbook](../book/en/natural-numbers.md#which-label-goes-out-on-a-given-turn) defines the actual programs using bracket abstraction. Positive labels, turns and sizes are Church numerals. `Pick n` and `When n` are maps inverse to one another on 1,…,n. `Sizes r x` returns a Scott list. Empty, singleton and infinite lists are distinguished by their head/tail observations. `Clip t` requests at most t elements and closes the tail. In the odd case the list has a finite SK description and yields a finite result for every finite request. Equality of numerical observations is equality of the number of applications to a fresh function and seed. No finite prefix test alone establishes that the list is an entire infinite solution set; the two-case proof establishes that.

The interval, the choice of coordinates and the SK definitions were supplied by hand. The SK program computes the answers from its arguments. It has no table of orders and no external list of candidate circle sizes. The browser also displays a separate queue replay beside the answer.

Run `python3 -B research/circle_order.py`. A queue checks both formulas at all 32,896 turns for n = 1,…,256. For every 0 ≤ r < 256 and 1 ≤ x ≤ 256 the generated sizes through 256 agree with the queue records, including empty families. Two independent SK reducers check both queries for every n ≤ 8, three direct compositions and finite observations of seven size families (depths 0, 1 and 4). All 96 observations terminate within 72,871 steps each under a 500,000-step limit. The coverage of the queue check and the SK replay is finite. The induction and the inverse classification apply to all valid inputs. [Run the interactive lesson](https://tertiozhang.github.io/algebra-in-sk/#numbers/circle-order)
