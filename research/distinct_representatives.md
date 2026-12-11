# Who must share a slot?

Each person supplies a finite row of acceptable slots. Slots have natural-number labels. A system of distinct representatives chooses one entry from every row with no slot chosen twice. Rows may repeat, rows may be empty and two entries in one row may name the same slot. People are distinct even when their rows agree. Hall's theorem says that an assignment exists exactly when every group of people can collectively use at least as many slots as there are people in the group. [Hall, *On Representatives of Subsets* (1935)](https://doi.org/10.1112/jlms/s1-10.37.26)

## Follow an occupied slot to its owner

Keep an assignment for the people processed so far. Give the next person a free acceptable slot if one is found. To try an occupied slot, visit its owner and try to move that person. Each visit remembers the person across every later branch of this search. Each newly visited person scans their row at most once. Start a fresh set of visits for the next arrival.

A free slot at the end of a chain lets the search unwind. The last person moves to the free slot, their old slot goes to the preceding person, and so on back to the new arrival. Every move uses a listed slot. People on the chain are distinct, and the previously occupied slots on it had distinct owners. Reversing the chain therefore adds exactly one person to the assignment. An exhausted branch passes its updated visit list to the next choice and leaves the previous matching intact. Finitely many people and finite rows guarantee termination. The graph search scans at most the sum of the visited row lengths per arrival. Each equality comparison, membership test and map lookup has its own cost in SK. [Berge, *Two Theorems in Graph Theory* (1957)](https://doi.org/10.1073/pnas.43.9.842)

## Why failure identifies the least deficient group

Let r be the first arrival for whom the search exhausts all branches. Let C be the visited people, including r, and N(C) the union of their slot lists. Every slot in N(C) is occupied. Its owner was visited, either on this edge or earlier. Conversely, each visited person other than r was reached through the slot they held. The old matching therefore pairs N(C) bijectively with C minus r. In particular, |N(C)| = |C| − 1. Anyone can check this obstruction by reading just the rows in the report. Together with the successful construction this proves the finite Hall criterion.

Why does this procedure single out one group? Suppose another group T in this first failing prefix has fewer slots than people. It must contain r, since everyone else already had a distinct slot. The previous matching assigns |T| − 1 distinct slots to the other members of T. These exhaust N(T). Hence every move from a person in T through an acceptable slot to its owner stays in T. The search starts at r, so C is contained in T. Since C itself is deficient, it is the unique least deficient group in this prefix. Its membership is independent of the old matching and of the order in which slots are tried. An order change may affect the *list* in which those people are returned.

This gives an exact single-deletion test. Removing r restores the old assignment. For any other person d in C, take a simple chain from r to d, remove d and augment along the chain to the slot d has just freed. Removing someone outside C leaves the shortage intact. Thus the report lists **every person whose individual removal repairs this prefix**. This is the fundamental circuit of a transversal matroid. A longer family can contain independent shortages elsewhere, so a single removal need not repair its unprocessed suffix. [Edmonds and Fulkerson, *Transversals and Matroid Partition* (1965)](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf)

## The closed SK term

Lists use `Nil` and `Cons`, and `Pair a b h` applies h to a and b. A person card is a pair of the 1-based label and the row of slots. Both people and slots use Church numerals, and `Equal` compares their numerical values. Read an assignment map m by applying it to a slot. An occupied slot passes its card to the first continuation. An empty slot selects the second continuation. The initial map is `K 0`, so every slot starts empty. Brackets bind variables using the project's SK bracket abstraction.

```text
Some := [xch] c x
Put := [jcmv] Equal v j (Some c) (m v)
Member := [il] FoldList ([at] Equal a i K t) 0 l
Try := [hmcyjtv] ([w] m j ([b] h h m b v w t) (w m)) ([u] y (Put j c u))
Seek := [hmcvyn] Member (c K) v (n v) (FoldList (Try h m c y) n (c 0) (Cons (c K) v))
Match := [lyn] FoldList ([rtim] Seek Seek m (Pair i r) Nil (t (N i)) n) ([im] y m) l 1 (K 0)
Report := [la] Match l ([m] Cons 1 (Map ([j] m j ([c] c K) 0) a)) (Cons 0)
```

`Try` receives the next slot j, the remaining search t and the visit list v. Its success continuation w installs the current card c in j. A free slot calls w immediately. An occupied slot calls the same search on the old owner and supplies w for success and t for failure. In `Seek`, revisiting a person calls the failure continuation with the accumulated visit list. `Match` folds the rows in input order and returns either a higher-order map or the people in the first shortage. `Report` asks the map about a supplied list of slots. Its first numeral is 1 for success and 0 for a shortage. The rest names the owners at the requested slots (zero for unused), or the visited people in reverse discovery order. The observation list can omit slots without changing the search. For a complete assignment read every slot occurring in a row.

## Reproduce the experiment

Run `python3 -B research/distinct_representatives.py`. The host audit enumerates 70,170 labelled graphs over seven pairs of side sizes, including every 4-by-4 graph. Direct enumeration of injections checks feasibility independently. For the 32,085 rejected inputs, a separate subset scan checks that every deficient group in the first failing prefix contains the reported set. Direct assignment tests after each of 95,463 single deletions check exactly who can be removed. Two SK reducers observe 32 reports including sparse slot labels, repeated entries, an unused slot, an empty family and a chain of two reassignments. The largest reading took 9,520 steps, with a 500,000-step budget per reading. The browser reducer checks all 512 three-person, three-slot graphs in `node research/check_symbols.js`.

The algorithm, data encoding and compilation scheme were chosen by hand. The choices, reassignments and shortage labels in each SK report arise by reduction of a single closed term. The argument above proves the claims for arbitrary finite inputs externally. The exhaustive counts and individual reductions are finite checks of this reconstruction of established mathematics. [Source](distinct_representatives.py) · [Work through the example](../book/en/natural-numbers.md#can-everyone-choose-a-different-slot) · [Change a slot](https://tertiozhang.github.io/algebra-in-sk/#numbers/representatives)
