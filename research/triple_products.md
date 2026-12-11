# When do a sum and a product hide two triples?

We use unordered multisets of exactly three positive integers. Repetitions within a triple are allowed. For a prescribed sum s we ask whether **some** product occurs at least twice. The answer is yes for 13, 14, 16, 17 and every s ≥ 19. At 13 the first ambiguity is (1,6,6) and (2,2,9), of product 36.

The threshold 19 is classical. Kelly also distinguished it from the threshold 23 obtained when all six entries must be distinct. Below is a constructive proof for the repetition-allowed case, together with a closed SK witness program. See [Kelly, *Partitions with equal products* (1964)](https://doi.org/10.1090/S0002-9939-1964-0168542-2), [Cha et al., Theorem 1.1](https://arxiv.org/pdf/1811.07451) and the [sequence of qualifying sums](https://oeis.org/A060275).

## Make the product agree before searching

Take positive u,t and set z = u+t, v = u+2t. Try two triples (au,bv,cz) and (bu,cv,az), where 0<a<b<c. Their products agree identically. The difference between their sums is (2b−a−c)t. Thus the remaining constraint is exactly a+c = 2b. An exhaustive search of the 220 coefficient triples with c ≤ 12 returns the 30 arithmetic progressions. The equivalence for all coefficients follows from the identity. The spaced factors and the rotation of the coefficients were selected by hand. The first qualifying coefficient triple is (1,2,3).

The resulting witnesses are

```text
X = (u, 2v, 3z)        Y = (2u, 3v, z)
sum = 6u + 7t         product = 6uzv
```

The minimum of X is u. Every entry of Y is larger than u, so no reordering identifies them. With u=t=1 this gives the first example.

## Cover all large sums and count the products this constructs

For a prescribed s, write s−1 = 6q+r with 0≤r<6. Put t=r+1 and u=q−t. Since s=6q+t, this gives 6u+7t=s. For s≥43 we have q≥7 and 1≤t≤6, so these are positive. Equivalently, after reserving one 6 and one 7, the problem is the two-step reachability problem at s−13. The largest missed sum for the positive-parameter family is 42.

We can recover **all parameters of this construction**. Use z = u+t. Then t=s−6z and u=7z−s. Exactly the integers s/7 < z < s/6 work. In increasing order of z their products are strictly increasing: each product is 6z(z²−t²), with positive z increasing and positive t decreasing. Thus

```text
L(s) = ceil(s/6) − floor(s/7) − 1,      s ≥ 1,
L(s+42) = L(s)+1.
```

For every sum s the construction certifies at least L(s) **different shared products**, each with at least two triples. In particular its lower bound grows without bound even when every sum beyond a threshold must be covered. The number of triples for any *one* product is a different question. At sum 85 the parameters (6,7) and (13,1) give products 9,360 and 16,380. At 42 there are no parameters at all, but product 288 gives a pair. The lower bound does not count all coincidences.

## The finite part of the proof

For s from 1 through 42, enumerate a=1,…,⌊s/3⌋ and b=a,…,⌊(s−a)/2⌋, with c=s−a−b. These bounds include every unordered positive triple exactly once. Group the rows by abc. For sums 1 through 12 the counts of triples and distinct products agree termwise at 0, 0, 1, 1, 2, 3, 4, 5, 7, 8, 10, 12. For 15 these counts are both 19, and for 18 both 27. Those sums admit no pair. Every other small sum either belongs to the family above or has one of the following certificates.

| Sum | Product | First triple | Second triple |
|---:|---:|---|---|
| 14 | 40 | (1,5,8) | (2,2,10) |
| 16 | 90 | (2,5,9) | (3,3,10) |
| 17 | 144 | (3,6,8) | (4,4,9) |
| 21 | 96 | (1,8,12) | (2,3,16) |
| 22 | 360 | (5,8,9) | (6,6,10) |
| 23 | 360 | (4,9,10) | (5,6,12) |
| 24 | 240 | (2,10,12) | (3,5,16) |
| 28 | 176 | (1,11,16) | (2,4,22) |
| 29 | 360 | (2,12,15) | (3,6,20) |
| 30 | 420 | (3,7,20) | (4,5,21) |
| 35 | 280 | (1,14,20) | (2,5,28) |
| 36 | 546 | (2,13,21) | (3,7,26) |
| 42 | 288 | (1,9,32) | (2,4,36) |

An independent reconstruction starts with (s,p). The smallest entry a must divide p, and the other two entries solve a quadratic with sum s−a and product p/a. Test whether (s−a)²−4p/a is a nonnegative square; then check parity and the lower bound b≥a. This exactly recovers the rows, including repeated roots. The implementation compares both procedures on all 26,487 occupied (s,p) bins through s=100. Their agreement checks the program. The exhaustive bound 42 and the large-sum identity establish the classification.

## A single extra reading recovers the triple

Let s=a+b+c, p=abc and q=ab+bc+ca. Adding one to each entry gives product p′=p+q+s+1. Hence knowing s,p,p′ recovers q. The polynomial (X−a)(X−b)(X−c)=X³−sX²+qX−p then determines the three positive integer roots as a multiset, with multiplicities. Equivalently, any common nonzero translation k separates two triples with the same s,p and different q, since the translated products differ by k times the difference in q. Two triples in such a pair also cannot share an entry: removing it would leave two numbers with the same sum and product, hence the same quadratic roots. For sum 13 and product 36 the translated volumes are 98 and 90.

## Which parts actually run in SK?

`Forge u t` returns a pair of triples. A triple itself takes a reader, so `Grow` can return a triple and `Volume` can take its result directly. `Auto` performs division, predecessor and subtraction in SK. Its positive-parameter precondition holds for all s≥43 and some smaller s. `Ask s Rules` is the total interface. It reads a cell of a zero-indexed stream of rules and supplies the general construction as a lazy optional result. Rules for impossible small sums select the empty option. Rules for the 13 exceptional positive cases select a stored pair. Other rules pass the general option on. After position 42 the stream keeps returning this last rule. Finite rule cells are generated from the bounded host catalogue and compiled into the published SK term. On a given numeral the solver executes using S and K only.

The two reducers agree on 171 observations (budget 500,000 each, largest 8,570). These include all option tags and both returned triples for every successful sum from 0 to 50, direct uses of the constructor, and both complete volume readouts at 13. Numerals are compared by iteration on fresh symbols. The theorem and completeness argument are external mathematics. In the browser the pair and its grown form are read from SK, and the displayed decimal volumes are calculated from those decoded factors.

[Run the experiment](triple_products.py) · [Beginner lesson](../book/en/natural-numbers.md#can-three-numbers-hide-behind-the-same-sum-and-product) · [Interactive boxes](https://tertiozhang.github.io/algebra-in-sk/#numbers/triple-products)
