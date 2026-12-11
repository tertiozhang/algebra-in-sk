# Which gcd permissions give an odd number of assignments?

People and slots carry the same labels 1 through n. Each person takes exactly one slot and each slot has one occupant. A rule f(d) chooses whether a person i may take slot j solely from d = gcd(i,j). Fix n. **Exactly one permission list on 1 through n gives an odd number of assignments. It allows precisely the perfect squares.** If the first disagreement with that rule is at d, every size below d has an odd count and every size from d onward has an even count, however the rule continues. The empty assignment counts once at size zero.

At size four, allowing only gcd 1 gives four assignments. Also allowing gcd 4 changes only the cell (4,4). Assignments using that new cell correspond one-to-one to the three assignments on labels 1 through 3. The new total is seven. In general, changing permission n on a board of size n changes the count by the size-(n−1) permanent, added or subtracted according to the direction of the change. The proof of persistence for *all larger* sizes uses divisibility.

## An exact count by taking differences

Let c be the permission column of one slot, with a zero or one for each person. Let v give the number of private alternatives already available to each person. With no shared slots to require, the number of independent choices is the product of the entries of v. Define an operator on counting functions by

$$\Delta_c F(v)=F(v+c)-F(v).$$

After requiring a family T of distinguished slots, interpret F(v) as the number of choices in which each slot in T is used at least once. Several people may still choose the same distinguished slot. Adding c to the private counts offers one additional choice to each eligible person. Label all these new choices with the new slot. Outcomes in which nobody picks it are counted by F(v). Subtraction keeps exactly the outcomes using the new slot and every slot in T. This also proves each subtraction has a nonnegative result. At the end, n people use all n slots with no private alternatives. Every slot must therefore be used exactly once.

The product of these difference operators at the zero vector computes the **permanent** of any square Boolean permission matrix. Expanding the differences gives one product of row sums per subset of columns, with alternating signs. There are 2^n such terms before simplification. This is Ryser's inclusion–exclusion formula. Church numerals and saturating subtraction suffice throughout the nested evaluation because of the nonnegativity argument. The formula counts terms of an arithmetic expression. Its SK reduction cost also depends on how the numerals and differences execute. [Ryser, *Combinatorial Mathematics*](https://doi.org/10.5948/UPO9781614440147.004)

## Why only the squares work

For a Boolean matrix A, each allowed bijection contributes one term to its permanent. The determinant gives the same term a sign according to its permutation. Modulo two, both signs equal one, so the parity of the count is the determinant over the field with two elements.

For a gcd rule write its permission values as divisor sums modulo two. There is a unique sequence h with

$$f(m)=\sum_{d\mid m}h(d)\pmod 2.$$

Recover h in increasing order by removing the contributions of proper divisors. Let Z be the n-by-n matrix with entry 1 at (i,d) when d divides i. It is triangular with ones on its diagonal. The matrix whose (i,j) entry is f(gcd(i,j)) factors over this field as

$$A=Z\,\operatorname{diag}(h(1),\dots,h(n))\,Z^{\mathsf T}.$$

Indeed the common divisors of i and j are precisely the divisors of their gcd. Both outer factors have determinant one. Thus the assignment count is odd exactly when *every* h(d) is one. In that case f(m) is the parity of the number of divisors of m. Divisors pair as d and m/d, with one unpaired divisor exactly at a square. Conversely, the square indicator is the divisor sum of the all-ones sequence modulo two, so it works. This is an application of the classical gcd-matrix determinant factorization. [H. J. S. Smith, *On the Value of a Certain Arithmetical Determinant*](https://doi.org/10.1112/plms/s1-7.1.208)

At the first difference d from the square indicator, all earlier recovered entries equal one and h(d) equals zero. This diagonal factor persists in every longer prefix, even when all later permissions change. More precisely the rank equals the number of ones among h(1), …, h(n). The theorem concerns square boards on the full initial segment 1 through n. For a general permission matrix the determinant still measures parity, but a square-indicator test on the labels has no such meaning. An even count can be positive, as the four-person coprime example shows.

## Closed SK operators

Lists use Scott constructors `Cons` and `Nil`. Permissions use selectors K (allowed) and 0 = K I (forbidden). Counts and slot labels use Church numerals. A column is a list of selectors ordered by person. A board lists these columns in order. The generic count expects n columns of length n, including the empty board. The specialized tests take only the permitted-gcd list. We compare counts by observing each Church successor and selectors by applying two distinct tags.

```text
Bump := [c] FoldList ([bfv] v ([xt] Cons (b (N x) x) (f t)) Nil) (K Nil) c
Product := FoldList B 1
Delta := [cfv] Sub (f (Bump c v)) (f v)
Cover := [c] FoldList Delta Product c
Ways := [c] Cover c (Map (K 0) c)
Indexed := [lf] FoldList ([btfi] Cons (f i) (t f (N i))) (K (K Nil)) l f 1
Cell := [lji] Head (Gcd i j Tail (Cons 0 l))
Table := [l] Indexed l ([j] Indexed l (Cell l j))
CountRule := [l] Ways (Table l)
All := FoldList ([bt] b t 0) K
GcdOdd := [l] All (Recover l)
Marks := [gu] Cons K (u (Cons 0) (g g (N (N u))))
Squares := Marks Marks 2
Compare := [btvi] v ([au] Xor b a i (t u (N i))) i
Fault := [l] FoldList Compare (K (K 0)) l Squares 1
```

`Bump` adds a column to the per-person counts. `Product` multiplies Church numerals with B. `Delta` takes a *function*, returns a new function, and can be applied repeatedly by `Cover`. `Ways` supplies the zero vector. `Indexed` builds an entry for each positive label over the length of the input. `Cell` computes a gcd with the existing Euclidean term and uses that numeral to walk to its permission. `CountRule` thus generates the entire board and its count from the very same rule that the two parity terms receive. The earlier SK divisibility switchboard already computes h from f. Composing its inverse `Recover` with `All` yields the parity. [Divisor switchboard](divisor_lamps.md)

`Fault` computes the first discrepancy or returns 0 if the finite prefix agrees. `Squares` is an infinite list with two forbidden entries after 1, four after 4, six after 9, and so on. `Compare` walks along this stream and the rule together, stopping at the first difference. For the infinite rule that allows only gcd 1, both specialized terms terminate. `Fault` gives 4. `GcdOdd` gives the even tag, certifying even counts for every size at least four by the prefix proof. The same discrepancy reading succeeds with a fresh unknown tail after position four. When given the square stream itself as an infinite rule, the comparison can keep agreeing forever. Every finite prefix can still be followed by a disagreement, so observing a finite prefix alone cannot certify equality of two unrestricted infinite rules.

## Reproduce the checks

Run `python3 -B research/gcd_assignments.py`. For all 66,067 Boolean square matrices of sizes zero through four, direct permutation counts, subset dynamic programming and inclusion–exclusion agree, and binary elimination checks the parity. For all 2,047 gcd rule prefixes through length ten, exact subset counts check the parity criterion, and elimination checks the predicted rank. Four additional SK evaluations check private alternatives and zero through three required columns for two people. Two ordinary SK reducers read 24 square-board counts (maximum 200,251 steps), all 15 rule-to-board-to-count compositions through size three (maximum 122,647 steps), and 73 pairs of finite parity and discrepancy results (maximum 7,035 steps per reading). The infinite coprimality example takes 912 steps for its discrepancy and 1,412 for the even tag. The budget is 500,000 steps per observation.

The constructors and arithmetic factorization were chosen by hand. The rule enumeration is exhaustive within its stated bounds. The classification for every finite size follows from the external proof. The atlas runs both specialized SK terms, counts with the general SK term through size three from the rule itself and uses subset dynamic programming for larger totals. Run `node research/check_symbols.js` to check the displayed results. [Source](gcd_assignments.py) · [Worked example](../book/en/natural-numbers.md#why-does-allowing-four-add-three-assignments) · [Try a gcd rule](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-assignments)
