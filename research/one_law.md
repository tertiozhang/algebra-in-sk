# One recovery law determines an abelian heap

[Beginner lesson](../book/en/natural-numbers.md#can-any-move-be-zero) · [Change the origin](https://tertiozhang.github.io/algebra-in-sk/#numbers/one-law) · [Proof checker and search](one_law.py)

The [four-slot copying problem](subtraction_roots.md#from-copying-to-computing) left one equation for an unknown operation. Write [x,y,z] for M(x,y,z). On a nonempty set assume only that M is a total ternary operation and that

```text
(L)    [a,[a,c,d],[b,c,d]] = b
```

for all four inputs. This says that after the same move x ↦ [x,c,d] has acted on a and b, knowing a and the two outputs suffices to recover b by M itself.

**Result.** This equation is equivalent to being an abelian heap. Pick any point o. Then x + y = [x,o,y] makes the set an abelian group with zero o, and [x,y,z] = x − y + z in that group. There is no finiteness, cancellation, or invertibility assumption. Three occurrences of M are optimal even if we allow a family of equations in this signature.

The standard heap identities and the correspondence with groups are described in [Brzeziński, Rybołowicz and Saracco, §2.1, equations (2.1)–(2.5)](https://arxiv.org/pdf/2006.16624#page=5). The proof below starts with the particular recovery equation from our experiment. We make no claim of bibliographic priority for this presentation or the bound.

## Derivation from L

Use the word *move* for any map p(x) = [x,c,d] with c and d fixed. Then L reads [a,p(a),p(b)] = b. The following proof avoids turning injectivity into surjectivity on an infinite set.

1. **D.** For any x,y there is a move p sending x to y. Take p(t) = [t,[x,x,x],[y,x,x]] and use L. Now [x,y,y] = [x,p(x),p(x)] = x.
2. **U.** The move p(t) = [t,x,x] is the identity by D. Substitution in L gives [x,x,y] = y.
3. **R.** Fix any move p and two points a,b. Put q(t) = [t,p(a),p(b)]. We have q(a) = b by L and q(p(a)) = p(b) by U. Apply L to the move q and the inputs a,p(a). This gives [a,b,p(b)] = p(a). A move is completely determined by its value at a single point.
4. **I.** For the same q, R gives q(x) = [x,a,q(a)] = [x,a,b]. Thus [x,p(a),p(b)] = [x,a,b].
5. **C.** In I put x = p(a). By U, [p(a),a,b] = p(b).
6. **S.** Put p(t) = [t,y,z] in C with a = y and b = x. By U, [x,y,z] = [z,y,x].
7. **A.** The following chain uses S, R, C, S in order.

```text
[[x,y,z],u,v]
 = [[z,y,x],u,v]
 = [[z,y,x],z,[z,u,v]]
 = [[z,u,v],y,x]
 = [x,y,[z,u,v]].
```

D, U, S and A are the abelian heap identities. The function `derivation()` replays all seven deductions as 19 substitutions in context, in either direction, using only L and earlier deductions. Variables remain formal. This is a human-designed equational proof checked by a small Python program. No testing of finite carriers enters its validity. These rewrites are distinct from S and K contractions.

Define x + y = [x,o,y] and −x = [o,x,o]. D and U give both unit laws, S gives commutativity and A gives associativity. By A, [x,o,[o,x,o]] = [[x,o,o],x,o] = o. Finally

```text
(x + (−y)) + z = [[x,o,[o,y,o]],o,z] = [[x,y,o],o,z] = [x,y,z].
```

Moving the zero from o to u carries x to [x,o,u]. In the old coordinates this adds u to x, has inverse subtraction by u and preserves sums when the target addition uses the new zero. Conversely a − (a − c + d) + (b − c + d) = b in every abelian group. This proves the equivalence.

## Why fewer occurrences cannot work

Count all occurrences of M on both sides of all axioms. Use only variables, M and ordinary universally quantified equations. No named constants, extra operations, inequalities, side assumptions or implications are available. An equation with no M valid in every abelian heap is trivial.

* **One occurrence per equation.** Up to orientation the form is [x,y,z] = w, with possible coincidences of variables. Testing in the integers forces the multisets {x,z} and {y,w} to coincide. Thus every such equation follows from D or U. On two points the operation returning z when x = y and x otherwise obeys both but violates L. For example M(0,1,0) = 0 and M(1,1,0) = 0, so the two distinct inputs already collide.
* **Two occurrences in one equation.** On two points take F(x,y,z) = x ⊕ y ⊕ z ⊕ 1. In every term the extra bit occurs once per operation, in addition to the exclusive or of the leaves. Any identity valid for ordinary ternary exclusive or with an even total number of operation symbols also holds for F. Yet F(x,x,x) is the opposite of x. This obstruction works for every single equation with an even total count.

These cases cover every proposed basis of total cost at most two. L attains three. The bound concerns operation symbols. It does not minimize SK leaves, variable count or proof length. For a finite cross-check `short_laws()` places six leaves in each of the four shapes with two occurrences. For each shape 16 equality patterns of the leaves survive coefficient balance over the integers. All pass on F.

## One SK term, seven sets of arguments

```text
B    := S (K S) K
M    := B (B B) B
Add  := [moxy] m x o y
Neg  := [mox]  m o x o
Move := [muvx] m x u v

M x y z h →* x (y (z h))
```

Square brackets in SK code denote bracket abstraction. Here M is a particular implementation of the abstract operation above. The operator has 16 S and K leaves. It receives other programs as data. We observe a router on four fresh arguments. For example 0321 denotes `[habcd] h a d c b`. Output slots are numbered from zero. Two terms count as equal when they give the same ordered list, including repetitions. This equality respects composition because each output list specifies which four arguments are passed to the next program.

We chose four slots and searched positive composition words of length at most three over x,y,z, allowing every one of the 256 four-slot maps as an element. On a nontrivial model every variable must occur. D and U force the first and last to matter. If the middle one were ignored, D and U would force the first and last to agree on all inputs. This leaves the six orders of three distinct letters. The search is complete in that grammar, with no minimality claim among general SK programs.

D implies x³ = x. For the two orders with y in the middle, D and U give x²z = z and zx² = z for all elements. Hence x²z² equals both z² and x². For each other order, one cancellation law gives xzx = z and the other gives x²z = z or zx² = z. In the first case compute x²zx in two ways to obtain zx = xz. In the second compute xzx² for the same result. Commutativity now gives both absorption laws and the same conclusion. **All members have the same square**, which need not be assumed to be the identity on the four slots.

Of the 256 maps, 110 satisfy x³ = x. Sorting them by their square gives four buckets of size 1, 24 of size 2, twelve of size 4 and one of size 10. This cuts the number of four-element subsets from 174,792,640 to 12 + 210 = 222 before choosing a word. We check closure and L for each remaining pair.

| Composition word | Accepted four-element subsets |
| --- | ---: |
| xyz, zyx | 7 each |
| xzy, yxz, yzx, zxy | 4 each |

There are 30 word/subset pairs. All seven distinct subsets work with xyz. Each surviving member turned out to be a permutation whose square is the identity. The three cyclic models have two elements solving x + x = o, the four Klein groups have four. These counts refer to labeled subsets, not isomorphism classes.

One cyclic example is especially instructive. The maps U,V,W,X with codes 0321, 1032, 2103, 3210 are precisely the four reflections t ↦ i − t modulo four. Each undoes itself. Their ternary composition is the reflection with index i − j + k. With U as zero, adding V repeatedly gives U → V → W → X → U. In the model 0123, 1032, 2301, 3210 the same addition template returns to U after adding V twice. Even the router V is unchanged.

The reflection construction works on every abelian group. Let R(a) send t to a − t. The maps are distinct by evaluation at 0, each squares to the identity and R(a) ∘ R(b) ∘ R(c) = R(a − b + c). This general mathematical construction requires a representation and computable operations to run in SK. The four-slot experiment supplies them for its finite examples.

## Reproduce

Run `python3 -B research/one_law.py`. For two and three slots the pruned search agrees with full enumeration. Neither supports a four-element model in this grammar. For four slots two SK reducers independently check all 1,920 ternary entries from the 30 pairs. The 7,680 instances of L use the resulting tables. One nested instance per pair also runs directly. For xyz the reducers check 28 origins and all 112 changes of origin, including the identity changes. Each observation has a 500,000-contraction limit. Exhaustion means unknown and none occurred.

Run `node research/check_symbols.js` to check the seven models in the [interactive lesson](https://tertiozhang.github.io/algebra-in-sk/#numbers/one-law). The browser computes the group tables, inverses and changes from the first origin by reducing the displayed family of SK terms. The search over short words and subsets, the compiler, and the equational proof checker run in Python.
