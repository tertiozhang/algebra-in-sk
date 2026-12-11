# Two SK realizations of the Markov tree

A solution is a positive triple satisfying $x^2+y^2+z^2=3xyz$. We identify coordinate permutations by keeping $x\le y\le z$. Its height is $z$. SK numbers are compared by their action on two fresh symbols, and an exact three-coordinate reading tests all entries in order.

## Descent and its two exceptions

Replacing $z$ by $u=3xy-z$ exchanges the two roots of $P(t)=t^2-3xyt+x^2+y^2$. This exchange preserves the cubic difference $x^2+y^2+z^2-3xyz$ even off the solution set. It is an involution over integers. On solutions, $zu=x^2+y^2$, so the second root is a positive integer.

If $x=y=1$, the roots are 1 and 2. In every other case $P(y)=x^2+(2-3x)y^2<0$: for $x=1$ this is $1-y^2$, and for $x\ge2$ use $x^2\le y^2$. Since $P(y)=(y-z)(y-u)$ and $z\ge y$, we have $0<u<y<z$. Replacing either smaller coordinate produces a new largest entry: $3xz-y\ge2z$ and $3yz-x\ge2z$. Thus every nonroot sorted solution has a unique smaller neighbor. Continuing must reach $(1,1,2)$ and then $(1,1,1)$. Reversing the steps constructs all solutions.

Pairwise coprimality follows by reversing descent from the root. A move preserves the gcd of the two fixed entries as well as each gcd with the replaced entry, since $3xy-z\equiv-z$ modulo both $x$ and $y$. So equal smaller entries must both be 1. After the single edges $(1,1,1)\to(1,1,2)\to(1,2,5)$, the sorted solution tree branches in two at every node.

Starting at $(1,1,2)$, L retains $x,z$ and appends $3xz-y$. R retains $y,z$ and appends $3yz-x$. Name the single first edge L. Thus the legal addresses from this start are the empty word and all words beginning with L. The unique parent and distinct children prove uniqueness of the **whole triple's** address. Recovering a triple from its largest number alone is a separate question. The classical tree and matrix trace constructions are described by Reutenauer, following earlier work by Cohn. [Reutenauer, *Christoffel Words and Markoff Triples* (2009)](https://arxiv.org/abs/0809.3410)

## Recognizing a candidate with the same descent

The closed term `Step t a b l r m` dispatches the two initial triples to $a,b$ and rejects nonpositive or out-of-order input to $m$. For $y>1$ it computes $u=3xy-z$ with natural subtraction. A zero, including the result of a truncated subtraction, is rejected. It also rejects $u\ge y$. Otherwise it sorts $(x,u,y)$ and passes the parent to $l$ when $x\le u$, or $r$ when $u<x$. These cases tell which entry of the parent was kept. Even on an arbitrary candidate, every permitted move strictly reduces the sum. Every accepted move reverses an exact integer move. Reaching a valid initial triple is therefore necessary and sufficient for membership. For $(1,4,10)$ the first step is allowed, but its parent $(1,2,4)$ fails. A descending step by itself does not certify a solution.

`Route` accumulates a continuation during descent. Given numbers and add-one handlers, it computes depth. Given matrix actions and function-building handlers, it produces a representation of the solution on columns. A failed descendant propagates the fallback unchanged. The special root $(1,1,1)$ takes its own handler.

## Lifting the route to column actions

On pairs of naturals let $U(p,q)=(p+q,q)$ and $V(p,q)=(p,p+q)$. Write $XY$ for function composition, applying $Y$ first. In SK this is precisely $B\,X\,Y$. Initially store the pair $X=UV$, $Y=VU$, with matrices

$$X=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad Y=\begin{pmatrix}1&1\\1&2\end{pmatrix}.$$

Their determinants are one. The three traces of $X,Y,XY$ are $3,3,6$. Decode a pair by dividing each trace by three. On L retain $(X,XY)$ and on R retain $(Y,XY)$. Each new state uses only selection, pairing and composition. To read the trace of a function, apply it to $(1,0)$ and $(0,1)$ and add the two diagonal entries of the resulting columns.

For any two-by-two matrix of determinant one, direct multiplication gives $X^2-(\operatorname{tr} X)X+I=0$. Multiply by $Y$ and take traces. This yields

$$\operatorname{tr}(X^2Y)=\operatorname{tr}(X)\operatorname{tr}(XY)-\operatorname{tr}(Y).$$

The L branch therefore appends $3xz-y$ after division by three. On R, cyclic invariance gives $\operatorname{tr}(YXY)=\operatorname{tr}(Y^2X)=\operatorname{tr}(Y)\operatorname{tr}(XY)-\operatorname{tr}(X)$, giving $3yz-x$. The invariant is exactly the three decoded coordinates for every legal word, by induction from $(1,1,2)$. The pair representation starts at that triple, with the exceptional root handled separately. The arithmetic and functional realizations follow the same path. No reduction-speed comparison follows from counting constructors in the two formulas.

## Search and verification

With a cap $H\ge2$, stop exploring any branch as soon as its largest coordinate exceeds $H$. Strict height increase makes this pruning exact. If there are $N$ retained triples, the generator visits $2N-1$ states including those immediately over the cap: one initial visit, one child from each of the first two triples, and two from each remaining retained triple. At $H=100{,}000$ this is **61 visits for 31 solutions**.

Run `python3 -B research/markov_routes.py`:

* Up to height 64, directly test the equation on all 45,760 sorted positive triples, including nonsolutions. Both the generator and the descent recognizer agree.
* Independently check the height-100,000 list by solving the quadratic in $z$ with an exact integer square root. Apart from the root, $z$ is the larger root, hence $3xy\le 2H$. There are 375,526 candidate pairs after this bound and the complete solution sets agree. The counts refer to tree visits and discriminant tests, respectively.
* Through depth eight from $(1,1,2)$, ordinary integer matrix products check all 256 states, their determinants, exact traces and recovered addresses.
* Two independent SK reducers agree on 48 observations. These include accepted and rejected addresses, both representations of five routes, and three fused numerical-triple → functional-actions → numerical-triple round trips. The peak is 268,354 elementary steps within the 500,000-step budget per observation, with no unresolved cases. The atlas reads each parent before passing it to the next `Step`. Its two forward realizations compose raw terms before the final reading.

The moves, descent proof and matrix representation were chosen by hand and compiled by bracket abstraction. The program enumerates solutions under a stated bound and verifies the constructions. The unbounded claims follow from descent and trace identities. No literature priority is claimed.

[Executable terms](markov_routes.py) · [Beginner's lesson](../book/en/natural-numbers.md#how-can-a-route-describe-an-integer-solution) · [Compare the realizations](https://tertiozhang.github.io/algebra-in-sk/#numbers/markov-routes)
