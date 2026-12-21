# Editing after the original blocks have been forgotten

[First example](../book/en/primes.md#four-states) · [Try the four labels](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts) · [SK terms and tests](four_states.py) · [Earlier memory bound](split_memory.md)

Group equal prime factors into blocks. Write a_d for the number of
blocks of size d. The observable row consists of the coefficients of

    F(t) = product over d of (1 + t^d)^a_d   modulo 2,

from degree zero through the last nonzero coefficient. Its degree is
the total size W. The constant row 1 represents no blocks. A flip at d
adds two d-blocks when a_d modulo four is 0 or 1 and removes two when
it is 2 or 3. Insertions add one block of any specified positive size.

## A closed implementation for flips at sizes 1 and 2

Store just two flags alongside the row. Let u and v be the second
binary digits of a₁ and a₂, respectively, counting from the low end.
They tell the flips which direction to take. A flip toggles its own
flag. To insert a single block, the low digits matter too. Write fᵢ
for coefficient i, reading zero beyond the end. Then

    low(a₁) = f₁
    low(a₂) = f₂ XOR u.

Indeed a total of two uses one size-2 block or two size-1 blocks.
The parity of the number of pairs among a₁ blocks equals u, as is
also seen by squaring 1+t in characteristic two. Thus insertion at
size 1 toggles u if f₁ is set. At size 2 it toggles v if f₂ XOR u
is set. Larger insertions leave both flags alone. All tests use the
old state. No step has to reconstruct the shape.

Insertion multiplies by 1+t^d. A flip multiplies or divides by
1+t^(2d), since the middle term cancels modulo two. In the code,
MUL zips the shifted row with the original using XOR, stopping at
the shifted length. To divide by 1+t^w the output satisfies

    yᵢ = fᵢ XOR yᵢ₋w,    yⱼ = 0 for j < 0.

DIV_STEP supplies w zeros before the recursive reference. Each
requested coefficient therefore depends only on earlier ones. TAKE
keeps exactly the input length minus w coefficients. The selected
division is exact for every valid state. This establishes correctness
under any finite sequence by induction. No behavior is required on
unreachable input states.

The SK state accepts a continuation and supplies u, v and a finite
Scott list. Equality means equal flags and identical finite rows under
VIEW, not identical unreduced trees. The bound counts persistent
labels alongside that row. It places no bound on working space, pending
reductions or execution time.

## A command can change the memory requirement

**Flips alone.** For any finite set D of editable sizes, exactly
2^|D| labels suffice and are necessary in the worst case. Keep one
direction flag per size. For the lower bound start with three blocks
of each size in the union of D and its doubles. For any subset of D,
replace one block of size 2d with two of size d for each chosen d.
This preserves the parity row. At an editable size the count is 2
or 3 if unchosen and 4 or 5 if chosen, even when the size also
participates as someone else's double. All flag patterns occur on
the same row. A flip on a differing flag separates two patterns by
output degree.

**With single insertions.** For D = {1,2,4}, the shapes (1,1,1,1)
and (4) have the same row 10001 and flags 000. Insert a size-4 block,
then flip size 4. One shape gains two blocks and the other loses two.
Three flags no longer suffice.

More generally take k ≥ 2 and D = {1,2,4,…,2^(k−1)}. The earlier
bound gives 4^(k−1) labels. Here is a direct representation and the
**smallest total size that requires all these labels on a single row**:

    W = 3(2^k − 2).

Use u,v for the first two sizes and store each remaining editable
count modulo four. The low digits recovered above determine the full
residues of the first two counts. These records suffice because each
instruction updates the residues and the row. Different residue vectors
on a common row are distinguishable. At a differing coordinate the
directions already differ, or a single common insertion there makes
them differ. A flip then gives different degrees.

For necessity of the size threshold, to need every label the row must
allow all label combinations. Fix f₂. Choose u so that f₂ XOR u is 1,
then choose v=1. Size 2 must occur at least three times. Set every
larger stored residue to 3 as well. These blocks alone weigh at least
3 times the sum of 2,4,…,2^(k−1).

For attainment start with 2u size-1 blocks and 1−u+2v size-2 blocks.
Choose 0 through 3 copies of each larger editable size independently.
The initial weight is at most W and congruent to 2 modulo four, as
is W. Fill the gap with size-1 blocks, preserving u. Every size is
a power of two, so every resulting row is (1+t)^W modulo two by
repeated squaring. Thus every label is needed. The first thresholds
are 6, 18 and 42. The browser uses the earlier weight-eight example
to compare the two representations on the same input.

## Checks

Run `python3 -B research/four_states.py`. The host chose the representation,
encoded the initial row and flags, and used exact block lists as an
independent oracle. It did not pass those lists to the SK terms.
The two reducers checked 469 single instructions on all shapes through
weight eight and 185 nested words. These include all length-two and
length-three words from empty over two flips and insertions at 1,2,3,
plus seven words on five shapes. The pair (4,4) and (2,2,2,2) starts
with identical records. No intermediate decoding is used. Peak costs
were 9,214 and 69,925 contractions respectively within 500,000.
Four additional readouts check that flipping 1 then 2 separates the
four weight-eight witnesses by length alone. The browser checks 20
combinations of initial label and instruction sequence.

The following host checks reproduce the additional bounds from the
research directory. The general arguments are external. Only the
two-size case above is implemented as a running SK machine.

```python
from collections import Counter, defaultdict
from itertools import combinations, product
from four_states import row, shapes

for m in range(1,7):
    for D in combinations(range(1,7),m):
        start = Counter({d:3 for d in set(D)|{2*d for d in D}})
        seen = set()
        for choice in product((0,1),repeat=m):
            a = start.copy()
            for d,x in zip(D,choice):
                a[d] += 2*x
                a[2*d] -= x
            assert row(tuple(a.elements())) == row(tuple(start.elements()))
            seen.add(tuple(a[d]//2%2 for d in D))
        assert len(seen)==2**m

for k in range(2,8):
    w = 3*(2**k-2)
    seen = set()
    for u,v in product(range(2),repeat=2):
        for z in product(range(4),repeat=k-2):
            a,b = 2*u,1-u+2*v
            rem = w-a-2*b-sum(x*(4<<i) for i,x in enumerate(z))
            assert rem>=0 and rem%4==0
            shape = (1,)*(a+rem)+(2,)*b+tuple(4<<i for i,x in enumerate(z) for _ in range(x))
            assert row(shape)==row((1,)*w)
            seen.add(tuple(shape.count(1<<i)%4 for i in range(k)))
    assert len(seen)==4**(k-1)

for n in range(19):
    groups = defaultdict(set)
    for s in shapes(n):
        groups[row(s)].add(tuple(s.count(d)%4 for d in (1,2,4)))
    assert (max(map(len,groups.values()))==16)==(n==18)
```
