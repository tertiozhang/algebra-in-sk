# How many position selectors must we keep?

[Try two rows](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-picks) · [First example](../book/en/natural-numbers.md#can-one-program-pick-for-two-rows) · [Replay](shared_picks.py) · [中文推导](../研究日志.md#shared-picks)

For n = 4, write down six numbers in each row. Supply the **same** seventh number x to both.

```text
position    1 2 3 4 5 6 7
A           0 0 0 1 1 1 x
B           2 3 3 2 2 3 x
```

One closed SK term sees x alone. At x = 2 it returns positions 1, 4, 5, 7. They give sums 4 and 8. No single mean works, but the same positions do. This page counts how many different functions of x suffice for **all** ordered prefixes.

## What counts as a state?

Fix n. A sender reads the first 2n−2 natural numbers and sends a single state. A receiver sees only that state and the last natural number x. It must return n distinct positions among the 2n−1 whose values sum to a multiple of n. All answers must be correct. No randomness, access to the original prefix, or additional information in the output order is needed. Positions start at 1. We identify lists with the same set of positions. One state may be implemented by one closed SK term. The library and the encoder are fixed in advance.

This differs from the [earlier compiler](integer_mean.md), which must also return the integer mean. Here the number of states measures the number of different response functions needed at a single cut. It does not count leaves in those functions, storage for the encoder, or steps. Restricting inputs to 0 through n−1 gives lower bounds even for selectors that can see the full last integer. Our constructions only need residues.

For n ≥ 2 write

$$
E=\binom{2n-2}{n},\qquad
T=\frac{n\varphi(n)}2\binom{2n-2}{n-1}.
$$

Here $\varphi(n)$ counts the residues coprime to n. The minimum is **E + T for odd n and for n = 2**, and **E + T/2 for even n ≥ 4**. For n = 1 always take the lone position.

| n | Early sets E | Prefixes requiring x, T | Minimum states |
|---:|---:|---:|---:|
| 2 | 1 | 2 | 3 |
| 3 | 4 | 18 | 22 |
| 4 | 15 | 80 | 55 |
| 5 | 56 | 700 | 756 |
| 6 | 210 | 1,512 | 966 |

## Separate the unavoidable answers

For any n earlier positions F, put ones precisely there and zeros elsewhere. If x = 0, the only answer is F. There are just n−1 zeros, and a mix of zeros and ones cannot sum to a multiple of n. This forces E distinct states. Each must exclude the late position at x = 0. Conversely, E constant selectors cover every prefix with any earlier solution. A dynamic program on cardinality and residue can find such a solution while retaining one witness per state.

The [Erdős–Ginzburg–Ziv theorem](https://nonagon.org/ExLibris/sites/default/files/pdf/Erdos-Ginzburg-Ziv-Theorem-1961.pdf#page=1) ensures a solution after x arrives. The known **inverse theorem** describes a prefix that has no earlier solution. It must contain n−1 copies each of two residues a,b. Their difference generates the residues modulo n. See the length 2n−2 case of [Flores and Ordaz, 1996](https://doi.org/10.1016/0012-365X%2894%2900328-G) and the [historical statement on page 1](https://www.impan.pl/shop/publication/transaction/download/product/83105#page=1).

Indeed, with these multiplicities the number j of b's in any early selection ranges from 1 to n−1. Its sum is congruent to j(b−a), never zero exactly when b−a is a unit. There are $n\varphi(n)/2$ unordered residue pairs and $\binom{2n-2}{n-1}$ choices of positions for the first residue. This accounts for T ordered residue prefixes. They must always include x, so they cannot reuse the E forced states above. Call such prefixes tight.

## Necessity of a half turn

Put N = n−1. Write A for the N positions containing a and use the other N positions for b. For x, set

$$
i=(a-x)(b-a)^{-1}\pmod n,\qquad 0\le i\le N.
$$

The selected N earlier positions must contain exactly i copies of b, since their sum with x is congruent to $-a+i(b-a)+x$. Every i occurs once as x runs over the n residues. Index a candidate selector's earlier sets by i and call them $R_i$. For two N-subsets let $\rho(U,V)=\#(U\setminus V)$, half their symmetric difference, the number of replacements needed. Then

$$
\rho(A,R_i)=i,\qquad R_0=A,\qquad R_N=A^c .
$$

Suppose the same selector works on another tight prefix, with c at C and d at its complement. Write $f(i)$ for the distance from C to $R_i$. Then

$$
f(i)\equiv (c-a+i(b-a))(d-c)^{-1}\pmod n .
$$

This is a permutation. The first move from $R_0$ to $R_1$ changes only one position, so the distance to C changes by at most one. It cannot stay equal. Thus the slope is +1 or −1 modulo n. Swapping the names c and d complements C and reverses the sign. Use the orientation with slope +1.

Now $f(i)=s+i\pmod n$ with $s=\rho(C,A)$. The unique index j with $R_j=C$ has $j=\rho(A,C)=s$, while $f(j)=0$. Hence $2s=0\pmod n$. For s = 0 the two prefixes coincide. Otherwise n = 2h and s = h. Since b−a is odd, necessarily

$$
c=a+h,\qquad d=b+h\pmod n,\qquad C=R_h.
$$

This also fixes C, so no third distinct tight prefix can share this response. For n = 2 the shift merely interchanges the labels and the two positions, giving the original prefix again.

## Construct the shared answer and cover every prefix

For n = 2h ≥ 4, choose A,C at distance h and label them as above. A and C have h−1 common positions, and h−1 positions lie outside both. Let $D_r$ start at the intersection and replace r of its members by r from outside both, in fixed order. Set $W_0=A\setminus C$ and $W_1=C\setminus A$. Write $i=qh+r$ with q equal to 0 or 1. Return

$$
D_r\cup W_q\cup\{2n-1\}.
$$

The two distances are r and h+r when q = 0, and h+r and r when q = 1. This is exactly the required shift by h. For a single prefix at any n, just replace i positions of A with i from its complement.

For the global count, the half turn pairs up unordered residue pairs. No pair is fixed, since a difference of h is not a unit for h ≥ 2. Between the two families of position sets, join A to C whenever their distance is h. This bipartite graph has constant positive degree $\binom{n-1}{h}^2$ on both sides. Any k left vertices have at least k neighbors by counting incident edges. Thus a perfect matching exists by Hall's theorem. The program finds one by augmenting paths. One selector per matched pair attains T/2. This proves the bound for the whole library.

## What breaks if the mean must also be shared?

Take the representatives a,b,c,d in 0 through n−1. The sum of the earlier entries in the first row is $Na+(b-a)i$. For the second it is $Nc+(d-c)((i+h)\bmod n)$. If the exact means agreed for every x, these sums would agree for every i. From i = 0 to 1 their increments force b−a = d−c. From h−1 to h they force b−a = (1−n)(d−c), a contradiction. The proof uses h ≥ 2. This rules out sharing the mean on those tight residue rows. It gives no general state count for a richer output format.

## Implementation and evidence

Python chooses the residue representatives, constructs the matching and compiles the banks. In a paired selector the closed term computes i from x using addition, multiplication and the remainder of division. A second division produces q,r. Two selected list builders concatenate their positions onto the singleton tail. The [textbook](../book/en/natural-numbers.md#can-one-program-pick-for-two-rows) gives the compressed terms. SK returns the list. The browser and the audit separately check both sums. Host reasoning proves the count. We make no literature priority claim for the selector problem.

* Run `python3 -B research/shared_picks.py --full`. For n = 2 through 4 the host checks every ordered prefix against all earlier n-subsets. For n = 2 through 6 it independently tests every pair of tight prefixes for a common solution at every x by intersecting masks of legal answers. Compatible unordered pairs number 0, 0, 360, 0 and 75,600. They need not form disjoint pairs until a matching is chosen.
* The full library replay covers 9,868 state/residue calls at n = 2 through 6. The maximum is 2,454 ordinary contractions in a call. The two normal-order reducers compare trees and step counts. The limit is 500,000 per call and exhaustion stops verification as unknown. The short run samples states at n = 5, 6. Additional tests cover three periods on paired examples at n = 4, 6, 8.
* `node research/check_symbols.js` checks the public four- and six-pick programs over three periods, including the effect of adding n. The finite tests support the implementation. The inverse theorem and the arguments above supply the general result.
