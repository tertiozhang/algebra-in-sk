# A dial that joins points and intersects lines

[Try the two rings](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-plane) · [Learn the SK definitions](../book/en/natural-numbers.md#can-one-operation-draw-a-line-and-find-an-intersection) · [Source](cyclic_plane.py) · [中文记录](../研究日志.md#cyclic-plane)

On seven ticks, mark 0, 1 and 3. Call a point $x$ incident with a line $i$ if $x+i$ lands on a mark, wrapping around the dial. The lines through point 2 are 1, 5 and 6. The lines through point 5 are 2, 3 and 5. Only line 5 occurs twice. Read the same rows the other way round and you learn that **lines 2 and 5 meet at point 5**.

The symmetry comes from a choice of labels. With line $i$ labeled by the translate $D+i$, the test would involve a difference. Label the line $D-i$ by $i$ instead and the test becomes symmetric. This is the [Hall polarity, equation (1) in Chan, Law and Wong](https://msp.org/iig/2011/12-1/iig-v12-n1-p04-p.pdf#page=5). We reconstruct known finite geometry and use its symmetry to implement both operations with one closed SK term per dial.

## What forces a unique answer?

Take an integer $q$ at least 2. We want $k=q+1$ marks in $v=q^2+q+1$ positions. Write $D$ for the marks and do arithmetic modulo $v$.

For two different points $x,y$, a line $i$ through both gives two marks $a=x+i$ and $b=y+i$ with $b-a=y-x$. Conversely such a pair gives exactly one common line $i=a-x$. Thus the requirement on lines is **equivalent** to every nonzero directed difference occurring exactly once. There are exactly $k(k-1)=v-1$ ordered pairs of distinct marks. This explains both the dial size and why a repeated difference kills a partial solution permanently. Such a set is called a cyclic perfect difference set.

The same reasoning with the roles exchanged proves unique intersection. Every line has $k$ points. For the nondegeneracy axiom, pick two points on a line, then a third off it. Their three joining lines cover $3k-3=3q$ points. This leaves $(q-1)^2$ choices for a fourth point off all three. We have a projective plane of order $q$.

The tempting marks 0, 1, 2 on seven ticks give two lines through 0 and 1, and none through 0 and 3. We keep this rejected case only as a test. Equal inputs have a different specification. A point paired with itself returns all lines through it, and a line paired with itself returns all its points.

## A proof that decides which marks must travel together

Here is a counting proof of the case $\lambda=1$ of the [multiplier theorem of Hall and Ryser, Theorem 3.1](https://doi.org/10.4153/CJM-1951-050-8). It turns a number-theoretic condition into a way to prune the search **before choosing the first mark**.

Let $p$ be any prime divisor of $q$. Since $v=q(q+1)+1$, both $p$ and $k$ are invertible modulo $v$. Let $c_t$ count ordered pairs of marks with $pa-b=t$.

1. **Every shift occurs.** Count tuples of marks satisfying $a_1+\cdots+a_p-b=t$. Fix the first $p-1$ entries. The remaining difference has either one representation or $k$ if it is zero. Both counts are 1 modulo $p$. There are $k^{p-1}$ ways to choose the fixed entries, again 1 modulo $p$. Rotate the first $p$ entries cyclically, leaving $b$ fixed. Orbits have size $p$ except when all the $a_i$ coincide. The fixed tuples are counted by $c_t$. Hence $c_t$ is 1 modulo $p$, and in particular positive.
2. **All the excess falls on one shift.** The sum of $c_t$ is $k^2$. Two distinct pairs counted at the same shift satisfy $p(a-a')=b-b'$. For each nonzero difference on the right, there is exactly one ordered pair on each side. Thus the sum of $c_t(c_t-1)$ is $v-1$. Put $e_t=c_t-1$. Then $e_t$ is nonnegative, $\sum e_t=q$ and $\sum e_t^2=v-1-q=q^2$. Expanding the square of the sum forces every product between different entries to vanish. One shift has $c_t=k$, so $pD=D+t$.
3. **One translation works for every prime.** Translate $D$ until its sum is zero. The offset is unique because $k$ is invertible. Now the sums of the two sides of $pD=D+t$ give $kt=0$, hence $t=0$. The centered solution is a union of entire orbits under multiplication by the prime divisors of $q$.

For $q=6$, even multiplication by 3 alone cycles through all 42 nonzero ticks. Its powers with exponents 6, 14 and 21 are 41, 36 and 42 modulo 43. These exclude all proper divisors of 42 as the order. The only orbit sizes are 1 and 42. Seven is impossible. This argument rules out this cyclic construction, without enumerating any of the 32,224,114 seven-element subsets. It makes no inference about arbitrary incidence structures from failure of a cyclic search.

## What the search returned

Python visits unions of distinct orbits in a fixed order. It skips oversize orbits, rejects repeated differences immediately, and checks the sum at the target size. A node is one visit to a partial union including the empty root. The collision column counts attempted extensions that repeated a difference. Oversize extensions contribute to neither column.

| Order | Ticks | Centered sets | Nodes | Collisions |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 7 | 2 | 4 | 0 |
| 3 | 13 | 4 | 10 | 0 |
| 4 | 21 | 2 | 7 | 3 |
| 5 | 31 | 10 | 32 | 35 |
| 6 | 43 | 0 | 2 | 0 |
| 7 | 57 | 12 | 349 | 280 |
| 8 | 73 | 8 | 10 | 0 |
| 9 | 91 | 12 | 58 | 43 |
| 10 | 111 | 0 | 3 | 1 |
| 11 | 133 | 36 | 4,384 | 36,694 |
| 12 | 157 | 0 | 2 | 0 |
| 13 | 183 | 40 | 34,807 | 188,533 |
| 14 | 211 | 0 | 2 | 0 |
| 15 | 241 | 0 | 2 | 0 |
| 16 | 273 | 12 | 55 | 65 |

For orders 2 through 4 separate exhaustive subset checks recover exactly the same centered sets. Across the table there are 138 centered encodings. For each successful order the program also checks that multiplying any one representative by all units produces exactly the centered solutions. Thus each successful row has just one class under translations and unit multiplication. This is a finite classification under these relabelings. It proves no general prime-power or uniqueness conjecture.

## What actually runs in SK

For display, translate each solution so the unique step of length one goes from 0 to 1, then take the lexicographically first tuple for each of the first two orders. The search supplies (0, 1, 3) and (0, 1, 3, 9). These displayed translates need not have sum zero.

We wrote the construction by hand and used bracket abstraction. It contains one rotating pattern of marks and a scan of the dial, with no pair-to-answer table. On each dial the same closed term handles both directions. The compiler currently supports widths 7 and 13. Each label is a one-item Church list of a Church numeral. For lists with multiple items, the operation concatenates the common labels for each input pair in order, retaining repetitions. Only the singleton case is used as a geometric join or meet. Equality of outputs here means identical ordered lists of observed natural numbers.

To see why the scan works, fix two labels and a list handler h. With no steps left the accumulator is `K z`, so starting at any label returns the tail z. If r handles the next m labels at any starting position, `Take x y h r i` first tests i. It prepends i via h exactly when both tests succeed, and leaves the remaining m positions to `r (N i)`. Induction gives a scan of precisely 0 through $v-1$ when started at 0 with v steps. If just one label j matches, the result applied to **any** h and z acts as `h j z`, the defining behavior of `Tag j`. That explains why a line can go straight back into the same term.

Here are two examples on seven ticks in list notation.

```text
Cross (Cross [2] [5]) (Cross [2] [6])  ⇓  [2]
Cross (Cross [0] [1]) (Cross [0] [3])  ⇓  [0, 1, 3]
```

The second example draws the same line twice. The two inner SK outputs are themselves valid inputs. Neither expression needs a host to choose a winner, decode a line, or re-encode it.

Run `python3 -B research/cyclic_plane.py` from the repository root. Two ordinary SK reducers independently normalize each observation, checking the same result and step count. All 49 + 169 ordered inputs, six nested examples and the two rejected-mask probes finish within 500,000 contractions per observation. Crossing that limit would leave an unknown. The largest single-pair counts are 7,226 and 58,672. The two closed Cross terms have 686 and 1,370 S/K leaves respectively, counting repetitions in the tree. We have no minimality result for these program sizes.

`node research/check_symbols.js` replays all 218 pairs and eight nested examples from the exported terms. The geometric argument and the multiplier proof above are external mathematical reasoning. Neither the SK terms nor the browser search for the marks or formally prove the theorems.

## Optional check of every selection on the page

Run the following from the repository root to check all ordered triples of distinct points against direct modular arithmetic. The output columns give the dial size, total triples and collinear triples. The rows are `7 210 42` and `13 1716 312`. As a check on the last column, each line contains $k(k-1)(k-2)$ such triples and no triple belongs to two different lines.

```sh
node - <<'JS'
const fs = require("node:fs"), vm = require("node:vm");
const assert = require("node:assert/strict");
const source = ["actions","symbols"].map(
  name => fs.readFileSync("docs/"+name+".js","utf8")).join("\n");
const {rows,meet} = vm.runInNewContext(
  source+"\n;Symbolic.cyclicPlaneTools(SK_NUMBERS)");
for (const row of rows) {
  const {marks,v} = row, labels = Array.from({length:v},(_,i)=>i);
  const common = (x,y) => labels.filter(
    i => marks.includes((x+i)%v) && marks.includes((y+i)%v));
  let n=0, collinear=0;
  for (const x of labels) for (const y of labels) for (const z of labels) {
    if (new Set([x,y,z]).size !== 3) continue;
    const [u]=common(x,y), [w]=common(x,z);
    const {left,right,points} = meet(row,x,y,z);
    assert.deepEqual(Array.from(left),[u]);
    assert.deepEqual(Array.from(right),[w]);
    assert.deepEqual(Array.from(points),common(u,w));
    n++;
    if (u===w) collinear++;
  }
  console.log(v,n,collinear);
}
JS
```
