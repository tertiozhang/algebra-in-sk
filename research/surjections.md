# Requiring a box is taking a difference

[Beginner lesson](../book/en/natural-numbers.md#how-many-ways-can-we-fill-the-boxes) · [Interactive triangle](https://tertiozhang.github.io/algebra-in-sk/#numbers/boxes) · [Executable terms](surjections.py)

Put n distinct items in k required and r optional boxes. All boxes are named. Order within a box is immaterial. Write F(n,k,r) for the number of assignments using every required box. Empty assignments count once if k = 0, even if r = 0. We take 0⁰ = 1 for this reason.

## Two independent choices of what to add

**Add a box.** With no requirements the count is rⁿ. Allow one more optional box, then subtract all assignments that avoid it. Exactly the assignments using that box remain. Relabel it as required. Thus

```text
F(n,k+1,r) = F(n,k,r+1) − F(n,k,r).
```

For Δf(x) = f(x+1)−f(x) and pₙ(x) = xⁿ we obtain F(n,k,r) = Δᵏpₙ(r). Expanding the k differences gives inclusion–exclusion,

```text
F(n,k,r) = Σᵢ₌₀…ₖ (−1)ⁱ C(k,i) (r+k−i)ⁿ.
```

Here C(k,i) counts ways to forbid i required boxes. To see the cancellation directly, take an assignment and a subset of the required boxes that it missed. The subset specifies one signed occurrence in the sum. If any required box was missed, toggle the first missed box in that subset. This pairs occurrences of opposite signs without changing the assignment. An assignment missing none occurs just once, positively.

**Add an item.** Start with F(0,k,r) = 1 for k = 0 and 0 otherwise. If every required box has already been used, the last item has k+r choices. If it is the only item in a required box, choose which box in k ways. All earlier items must avoid that box and meet the other k−1 requirements. The cases are disjoint.

```text
F(n+1,k,r) = (k+r) F(n,k,r) + k F(n,k−1,r).
```

Omit the second summand at k = 0. This proof uses natural counts throughout. The two moves explain why signed differences of these particular power sequences remain nonnegative.

## Why the algorithms agree as operators

Let E shift a sequence one place and let X multiply its entry at x by x. Write Id for the identity operator. Direct substitution gives Δ = E−Id and ΔX = XΔ + E. Since E commutes with Δ, induction gives, for k ≥ 1,

```text
Δᵏ X = X Δᵏ + k E Δᵏ⁻¹.
```

Substitute E = Id + Δ and evaluate at r. If g(k) = Δᵏf(r), the transformed sequence for Xf is exactly (k+r)g(k) + k g(k−1). The zero entry is r g(0). Thus a single multiplication in the original sequence becomes the last-item recurrence in difference coordinates. Starting with f(x) = 1 gives the row [1,0,0,…]. After n steps we have pₙ. The operator identity works for arbitrary integer sequences, while the exported `Grow` uses natural arithmetic for the nonnegative rows here.

**No information lost.** At origin zero, `Encode f` reads entry zero after repeated applications of E−Id. `Decode g` does the same with E+Id. To see both compositions, for any integer c define T_c f(j) = ((E+c Id)ʲ f)(0). The binomial theorem gives

```text
T_d(T_c f)(m) = Σⱼ C(m,j) dᵐ⁻ʲ ((E+c Id)ʲ f)(0)
              = ((E+(c+d) Id)ᵐ f)(0).
```

Hence T₁ and T₋₁ are mutual inverses. Each output needs only a finite prefix. At origin r this reconstructs precisely the tail starting at r. In the box problem the inverse also has a direct meaning. Choose which j of m additional boxes actually get used, then require exactly those boxes and keep the r original boxes optional. Summing C(m,j)F(n,j,r) gives (m+r)ⁿ.

## Existing mathematics and the SK realization

For r = 0 these are surjections onto k named boxes. The count is k! times a Stirling number of the second kind, as in [NIST DLMF 26.8.6](https://dlmf.nist.gov/26.8.E6). In the general case insert a distinct marker in each optional box. This yields a partition of n+r objects into k+r nonempty blocks with the r markers separated. Their blocks are already named. The other k blocks can be named in k! ways. This identifies the count with k! times [Broder's r-Stirling number of the second kind, Theorem 2](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/stanford/Stanford_CS_TR_Collection_2025-12-12/OCR/CS-TR-82-949-ocr.pdf#page=6). The inverse uses [binomial inversion](https://users.math.msu.edu/users/hensh/courses/481/fall25/lectures/Inversion_P1.pdf). We reproduce these facts without a priority claim.

The terms were designed by hand and compiled by bracket abstraction. `Power n x` uses the application `n x` to represent xⁿ. `Delta` consumes a function with signed values and returns another. `Diff` iterates it k times. `Fill` instead iterates `Grow r` n times on a function of k. Signed pairs (a,b) and (c,d) compare equal when a+d = b+c. The observed natural numbers are counts of applications to a fresh argument.

Run `python3 -B research/surjections.py`. Two reducers check both routes for 0 ≤ n ≤ 4, 0 ≤ k ≤ 3, r in {0,1}, and (4,4,0), alongside direct assignment enumeration. Five examples also cancel the pair inside SK. There are 24 signed round trips on three sequences and an explicit failure of truncated subtraction. Separate integer checks cover n,k from 0 through 20 and r from 0 through 5. Run `node research/check_symbols.js` for all 20 three-box controls and every entry of their triangles.

The 500,000-step cap applies per observation. In a separate test of (4,3,1), `Diff` returned (304,244) and `Fill` returned 60. The extra observation of `Trim (Diff 4 3 1)` exhausted the cap. Its reduction is recorded as unknown. This does not affect the equality of the counts. The browser subtracts the two observed counts for display.
