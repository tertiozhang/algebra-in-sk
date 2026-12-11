# Parking preferences as a queue action and a circular code

There are $L$ spaces in a row, numbered $1$ through $L$. Each labelled car requests one space. It takes the first available space at or to the right of its request. If it reaches the end, it leaves. A preference list for which every car parks is called a *parking function* (here the street length is specified). The preference at each index belongs to a particular car.

## Count the cars crossing each boundary

Write $h_j$ for the number of requests for space $j$. In any arrival order, a car moves only to the right. The first car to reach a vacant space takes it. If $q_{j-1}$ cars cross into space $j$ from the left, exactly one of the $q_{j-1}+h_j$ cars reaching it parks there whenever that sum is positive. Consequently $q_0=0$ and $q_j=(q_{j-1}+h_j-1)_+$, with $x_+=\max(x,0)$. This determines the final occupied spaces and total losses. Exchanging two cars can still exchange their individual spaces.

Expanding the recurrence shows
$$b=q_L=\max_{0\le j\le L}\left(\sum_{i>j}h_i-(L-j)\right).$$
Each suffix supplies a lower bound because all its cars must park within it. The recurrence attains the largest bound (the empty suffix contributes zero). Thus a suffix witnessing the maximum certifies exactly how many cars fail. Equivalently, for $m\le L$ cars with sorted requests $s_1\le\cdots\le s_m$, success means $s_i\le L-m+i$ for every $i$. Indeed the last $m-i+1$ requests need that many spaces starting at $s_i$, and every nonempty suffix of requests is covered by one of these tests.

## Use a street segment as an operator

Starting empty, a segment has $a$ unoccupied spaces and $b$ cars leaving its right end. Send in $q$ additional cars from the left. By the boundary recurrence the order is immaterial, so insert them last. They consume the first $\min(q,a)$ vacancies. The outgoing queue is
$$f(q)=b+(q-a)_+.$$
A segment of length $L$ has $a\le L$, so $b=f(0)$ and $a=L+b-f(L)$. The SK term `Record` takes the *action* $f$ as input and recovers both numbers from those two probes. The pair describes passage across boundaries. It discards the locations of interior holes. For instance counts $[0,2,1]$ and $[1,0,2]$ have equal boundary actions but leave different spaces empty.

Joining $(a,b)$ followed by $(c,d)$ consumes $\min(b,c)$ holes in the second segment. The joined pair is
$$(a+(c-b)_+,\ d+(b-c)_+).$$
If each segment has as many local requests as spaces, then $a=b$ and $c=d$ by conservation. The loss on the joined street equals $\max(b,d)$. Two copies of the street with requests $[2,2]$ illustrate this: the combined requests $[2,2,4,4]$ lose just one car.

## Encode a successful list without trial and rejection

Use a circle of $L+1$ spaces numbered $0$ through $L$ and park $1\le m\le L$ labelled cars. Their $m$ preferences can be any circle labels. Every list fills $m$ spaces. Of its $L+1$ rotations, exactly $L+1-m$ place an empty spot at 0. For a nonempty list the rotations are distinct, since its first preference moves. With 0 empty, no car requested or crossed 0, so the same list works on the original street. Conversely every successful linear list leaves 0 empty on the circle. There are $(L+1-m)(L+1)^{m-1}$ successful lists. The empty list gives one further case when $m=0$. This is Pollak's circular argument for the classical count. [Stanley and Wang, §1](https://math.mit.edu/~rstan/papers/pf.pdf#page=1)

For $L=m=n\ge1$ each rotation class has exactly one successful list. Record each later preference's clockwise displacement from the first. These $n-1$ digits are independent choices in $\{0,\ldots,n\}$. To decode, prepend 0, park on the circle, find its unique vacancy $e$ and subtract $e$ modulo $n+1$ from every preference. Reading the offsets back cancels the rotation. Conversely, applying this decoding to the offsets of any successful list restores the unique rotation with vacancy 0. This proves a bijection in both directions. For digits $[3,3]$ the base list is $[0,3,3]$. Cars occupy $0,3,1$, leaving 2. The rotation gives $[2,1,1]$, which parks in spaces $2,1,3$.

**One linear scan finds the circular vacancy.** Scan the base histogram from 0 through $n$ without wrapping. Let $e$ be the last empty space and let the scan leave $a$ vacancies. Exactly $a-1$ cars leave the end, since there is one more space than car. Cut immediately after $e$. Scanning the part after $e$ starts with queue zero and leaves $a-1$ cars after label $n$. Feed these into the part from 0 through $e$. They fill its first $a-1$ vacancies and leave $e$ vacant. This cut accommodates every car without crossing $e$. Thus the same cars park on the circle with $e$ empty, and one need never try different cuts. In SK the `Hole` fold retains the current index, latest vacant index and queue length. Its result is used only on inputs with at least one vacancy.

**What does an offset count mean?** Choose exactly $r-1$ of the $n-1$ digits to be zero. The rest each have $n$ choices. Exactly $\binom{n-1}{r-1}n^{n-r}$ successful lists therefore have $r$ cars sharing the first car's requested space. The same word is a Prüfer code for a tree on labels $0,\ldots,n$. A vertex occurs in its word exactly its degree minus one times, so the number sharing the first preference is precisely the degree of vertex 0 under this bijection. The earlier tree reader `Degree 0` can operate directly on the SK parking code. For three cars the distribution for $r=1,2,3$ is $9,6,1$. [Earlier Prüfer construction](prufer_trees.py)

## Implementation and checks

The transfer law, representation, circular construction and choice of statistic were supplied by mathematical reasoning. Bracket abstraction compiles the definitions to S, K and application. Counts use Church numerals (equality by reading iterations on two fresh symbols), sequences use ordered Scott lists (equality entry by entry). The vacancy computation scans counts once given the histogram; the supplied histogram builder separately counts each label in the preference list. No runtime bound for the expanded SK term follows from the number of histogram passes.

Run `python3 -B research/parking_flow.py`. Independent literal parking simulations check 60,283 labelled arrival lists for up to six cars on streets of up to six spaces, including shorter lists. For 5,461 histograms of lengths zero through six with entries zero through three, tests check transfer actions, all cuts, and the balanced cyclic rotations. All 18,248 codes through six cars round-trip and give the stated sharing counts. Two reducers agree on 374 readings (peak 58,555 elementary steps with a 500,000-step limit per reading), including all complete decoders through three cars. The general statements follow from the proofs above. This reconstructs known parking-function mathematics; defective lists have also been studied directly. [Cameron et al., *Counting defective parking functions*](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r92)

[SK source](parking_flow.py) · [Beginner's lesson](../book/en/natural-numbers.md#how-many-cars-can-park) · [Interactive street and decoder](https://tertiozhang.github.io/algebra-in-sk/#numbers/parking-flow)
