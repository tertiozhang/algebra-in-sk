# Assigning executable paths in a binary tree

Given a finite list of nonnegative lengths, assign one word in L and R to each request. Two different requests must receive distinct words, neither a prefix of the other. A second version also requires the words to appear in the given order when the tree is read from left to right. The empty list succeeds. A length-zero request takes the root and can only occur alone.

## An allocation is a list of programs

A word acts on two functions and a seed. In the [textbook definitions](../book/en/natural-numbers.md#can-these-paths-share-a-tree), `Root l r x` returns x, `Left p l r x` reduces to `l (p l r x)`, and `Right` appends r the same way. For instance LLR with successor, doubling and seed 1 returns 6. Exchanging the two functions gives 5. To distinguish words, apply them to fresh symbols l, r, x and compare the resulting normal forms. Particular numerical readings can coincide.

The closed term `Pack` receives a policy, a list of Church numerals, a continuation for the completed list of words, and a failure value. Its internal `Take` can also accept one request at a time. It passes a word and the updated free forest to its success continuation. Choosing the policy requires one argument. `Keep = Cons` saves any free branches skipped while looking for a large enough one. `Drop = 0` discards them. Earlier assignments stand in both cases.

## Why the free forest suffices

Start with the root. List the maximal available subtrees from left to right. Their depths strictly decrease. To meet a request of depth d, take the first subtree of depth b ≤ d. Split left repeatedly until depth d, reserving each right sibling. In spatial order the new siblings have depths d, d−1, …, b+1. All skipped subtrees had depth greater than d and all later ones had depth less than b, so the invariant is preserved. With b = d there are no new siblings.

With Keep, the forest represents all unused space. A depth-d word occupies the fraction 2⁻ᵈ. If no available subtree has depth ≤ d, all available fractions have distinct exponents greater than d. Their finite sum is strictly less than 2⁻ᵈ. It follows that every request can be served whenever the total requested fraction is at most one. Conversely the assigned intervals are disjoint, so their fractions cannot sum to more than one. This is the binary Kraft inequality and its constructive online form. [Kraft's 1949 thesis](https://dspace.mit.edu/entities/publication/77df9efd-cec6-4ae8-8b45-2a3a5e93d2ba) · [Chaitin, 1975, Theorem 2](https://users.cs.fiu.edu/`giri/teach/5420/f01/papers/p329-chaitin.pdf)

With Drop, the forest represents the entire available suffix after the preceding word. Earlier branches too small to serve the next request can be discarded because using a later branch puts them to the left of the new word. Taking the first fitting subtree and splitting toward the left chooses the earliest possible endpoint.

To state this test arithmetically, fix a maximum depth D and divide the tree into N = 2ᴰ cells. A request d has width w = 2^(D−d) and starts at a multiple of w. From endpoint e, the earliest attainable new endpoint is

```text
e₀ = 0
eᵢ = (ceil(eᵢ₋₁ / wᵢ) + 1) wᵢ .
```

This update is increasing in the weak sense. Induction gives a componentwise lower bound on the endpoints of every ordered assignment, attained at every step by Drop whenever the endpoint is at most N. Thus the last endpoint being at most N is necessary and sufficient. This is the ordered (alphabetic) code-length criterion in cell units. [Yeung, *Alphabetic codes revisited*](https://iest2.ie.cuhk.edu.hk/`whyeung/publications/journal.html) · [Statement of the criterion, Lemma 5](https://stanford.edu/`boyd/papers/pdf/near_opt_depth_constr_codes.pdf)

For lengths (3,1,3), Keep returns LLL, R, LLR. Drop reaches endpoints 1, 8, 9 on eight cells. Indeed a length-one middle word occupies an entire half and leaves space on just one side. For (1,3,3) both policies return L, RLL, RLR.

## How little occupied space can already force an ordering failure?

For D ≥ 2, among lists of depths at most D whose total fraction is at most one, the smallest fraction that can fail in a prescribed order is **1/2 + 2/2ᴰ**. The unique ordered list attaining this minimum is **(D,1,D)**. No capacity-feasible list fails in order at D = 0 or 1.

Take the shortest failing prefix of a list whose total width is at most N. Let it have n requests of total width W. A width-N request can only occur alone. If there are two requests, both widths are at most N/2 and one can be placed in each half. Thus n ≥ 3. The first request wastes no cells. Before each later request i the alignment gap is at most wᵢ−1 cells. Therefore

```text
eₙ ≤ W + Σᵢ₌₂ⁿ (wᵢ−1) = 2W − w₁ − (n−1).
```

Both eₙ and N are multiples of wₙ. Overflow implies eₙ ≥ N+wₙ, hence 2W ≥ N+w₁+wₙ+n−1 ≥ N+4. Equality forces n = 3 and w₁ = w₃ = 1. The middle width must then be N/2. No later request can be appended without raising the total. Conversely (1,N/2,1) gives endpoints 1, N, N+1 and has total width at most N for D ≥ 2.

Consequently every finite list of total fraction at most one half fits in every order. For any larger proposed universal cutoff, increasing D eventually gives a failing list below it. The fixed-depth minimum and uniqueness follow from the endpoint criterion above. We give the derivation without claiming historical priority.

## Reproduction and scope

Run `python3 -B research/prefix_paths.py`. For all 341 lists of up to four requests of depths 0 through 3, the script compares the two host allocations with independent backtracking over actual words and with their arithmetic criteria. A separate dynamic program checks the minimum obstruction and the number of minimizing lists through D = 10. It merges histories at the same endpoint because the future depends only on that endpoint, retaining the least accumulated width and its multiplicity. Widths are positive and endpoints strictly advance, so the search has no cycles.

The SK definitions are hand-constructed and compiled by bracket abstraction. Two reducers independently evaluate 72 observations of returned words, failure, or numerical execution. The largest observation takes 4,415 steps within a 500,000-step bound. These finite checks exercise the implementation. The arguments above quantify over all finite request lists. [Source](prefix_paths.py) · [Interactive example](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-paths)
