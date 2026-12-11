# A dissipative path remembers its holes

Number the cells from 1 to $n$, with $m=n+1$ and absorbing ends 0 and $m$. An occupied cell may fire if it holds at least two chips. It loses two and sends one to each neighbor. A chip reaching either end disappears. At $n=1$ both chips disappear. A stable board is specified by its increasing list of empty cells (holes). Two stable boards are equal when their labelled cell contents agree.

## Why does every legal order give the same answer?

Let $c_j$ be the number of chips at cell $j$. Each firing lowers $\sum_j j(m-j)c_j$ by exactly two, including at the ends. This nonnegative integer guarantees termination. Take one complete legal schedule with counts $v_j$. No second legal schedule can be the first to exceed $v_j$ at some cell $j$. Just before that move it has already fired $j$ exactly $v_j$ times, and each neighbor has supplied at most as many chips as in the completed schedule. Cell $j$ would therefore have at most its final stable content, which is at most one. This contradiction bounds all legal counts by $v$. Interchanging two complete schedules proves that both their firing counts and their final boards are identical. Stabilizing between additions or placing all the chips at the beginning gives the same ending: every firing in the staged schedule remains legal with the extra chips present.

This is the abelian chip-firing model. The general graph theory and the use of modular invariants on recurrent states precede this experiment. [Björner, Lovász and Shor, *Chip-firing games on graphs*](https://doi.org/10.1016/S0195-6698(13)80111-4) · [Dhar, Ruelle, Sen and Verma, *Algebraic aspects of abelian sandpile models*](https://arxiv.org/abs/cond-mat/9408022)

## One chip, any cell

Dropping onto a hole fills it. Otherwise take the nearest holes $l<i<r$ bracketing the drop at $i$, treating the sinks as holes when necessary. Fill the two real bounding holes and leave a new hole at $l+r-i$. All other cells retain their contents. Thus the shorter SK calculation needs the two neighboring holes and the drop position, even when there are many firings.

To see why, fire the occupied interval $l+1,\ldots,r-1$ once, starting at $i$ and moving outwards on each side. Each cell receives enough to fire legally. The two bounding sites each receive a chip. Within the interval this wave leaves its old contents plus the extra chip at $i$, less one at each inner endpoint (less two if they coincide). If $i$ is an endpoint, this is stable and the other endpoint is the new hole. If $i$ is strictly inside, repeat on the interval shortened by one at each end. The final hole is the reflection of $i$ in the original interval; the sum of the two bounds stays $l+r$. In particular the number of times a real cell $j$ fires is

$$u_j=\max(0,\min(j-l,r-j,i-l,r-i)).$$

The closed SK term `Drop m i` walks the sorted list, holding its predecessor pending until it knows which gap contains $i$. It preserves earlier holes, consumes the bounds of this gap and emits the reflected index. A zero predecessor denotes the left sink and an empty tail supplies the right sink.

## Exactly when one number suffices

The weighted sum $\sum_j j c_j$ is invariant modulo $m$ under every firing. A drop at $i$ increases it by $i$. On stable boards it is equivalent to recording the sum of the hole positions modulo $m$, with the opposite sign and a fixed offset. In general this residue loses information. On four cells the empty and full boards both have hole sum 0 modulo 5.

On the $m$ boards with at most one hole, use its position $h$ as the state and $h=0$ for a full board. The interval rule says that an arrival at $i$ takes $h$ to $h-i\pmod m$. These boards form a closed class under all additions; additions at 1 already visit every one in a cycle. Every other stable board reaches that class by endpoint additions, as the next paragraph shows. This proves that these are precisely the recurrent stable boards for the dynamics allowing a drop at any cell. Two arbitrary boards with distinct residues can never coalesce under the same future additions. Equal residues guarantee coalescence after sufficiently many common left-end additions.

Let the holes be $h_1<\cdots<h_k$. One left-end addition moves the first hole one cell to the left or removes it if it is already at 1. Hence the **exact** time to enter the recurrent class is

$$d(H)=\sum_{j=1}^{k-1}h_j,$$

with zero for zero or one hole. The last hole remains where it was up to that entrance. To skip $t$ left-end additions, consume as many initial holes as their position costs allow. If $t'<h$ remains at the first unpaid hole $h$, replace it by $h-t'$ and keep its tail. If the whole list is consumed, the board is full at that instant; its eventual hole is $-t'\pmod m$. This is the closed SK operator `Skip`. It scans the holes once at the level of this rule. The cost of Church arithmetic, the remainder operation, and SK readout is separate.

## One board tests every word of additions

Let $U,V$ denote finite sequences of drops at arbitrary sites; repetitions and the empty word are allowed. Their operators are equal on every stable board **if and only if they agree on the empty board**. Every stable starting board $B$ is obtainable from empty by a word $W_B$ that drops once at each of its occupied cells. Uniqueness of stabilization lets us commute all addition operators. Writing $B_0$ for the empty board, we get $U(B)=W_B(U(B_0))$. If $U$ and $V$ have the same empty-board reading, applying $W_B$ proves equality at $B$. Different empty-board readings already witness inequality.

This gives exactly $2^n$ distinct word actions. A stable board $A$ represents the action of adding its occupied sites. Conversely each action is represented by its result on empty. Board addition followed by stabilization corresponds to composition of those actions. A single input therefore suffices in place of a $2^n$-row operation check. The promise that both programs are drop words matters: unrestricted functions may agree at one argument and disagree at another. As an example, drops at 1 and 2 and a single drop at 3 agree on a full four-cell board; they build different boards from empty. Dropping twice at 1 and dropping once at 2, however, agree everywhere. In SK, `Act m word` returns a function. Its right fold applies the last listed drop first, which preserves the stable ending by commutativity. `ReadAction n` takes that function as data and runs it on the empty board. This realizes the action of the commutative sandpile monoid on itself. [Babai and Toumpakari, *A Structure Theory of the Sandpile Monoid for Directed Graphs*](https://people.cs.uchicago.edu/~laci/REU10/evelin.pdf)

## Equality of operators on all stable boards

Write $E$ for one left-end addition followed by stabilization. The greatest possible transient length is $T=n(n-1)/2$, attained by the empty board. For $a<b$,

$$E^a=E^b\text{ on every stable board}\quad\Longleftrightarrow\quad a\ge T\ \text{and}\ m\mid(b-a).$$

Once every board is in the recurrent cycle this follows from its exact period $m$. Before time $T$ the initially empty board witnesses inequality: its remaining transient length decreases strictly at every step, then becomes zero. Thus the shortest universally equivalent power of $E^t$ is $t$ if $t<T$, and $T+((t-T)\bmod m)$ otherwise. There are exactly $T+m$ different endpoint actions. This distinguishes equality of the *operators* from agreement on a particular input. The SK term `Canon T m` computes these representatives.

For four cells, $T=6$ and $m=5$. Empty and full boards still differ after five endpoint drops. After six, both have just the hole at 4. Six and eleven endpoint drops now induce exactly the same function on **all sixteen** stable inputs, whereas zero and five agree on the full board and disagree on the empty board. Starting at an arbitrary unstable board amounts to stabilizing it first.

## Reproduction and scope

Run `python3 -B research/chip_path.py`. The model, sorted-hole encoding, interval rule and operator constructions were chosen by hand. An independent simulator follows every legal next move, memoizing converging configurations. For all 3,586 single arrivals from stable boards of lengths 1 through 8 it checks the final cells and every individual firing count. It also checks 19,962 endpoint prefixes and all 1,364 arbitrary inputs with 1 to 5 cells and 0 through 3 chips per cell. The simulator also checks 6,948 word/input pairs against the representative obtained from empty. Two SK reducers check the list outputs, entrance times, operator powers, empty-board probes and an unobserved composition in both orders (317 readings, peak 6,161 steps, limit 500,000). The host supplies indices, encodes the sorted holes and reads the results. The SK terms themselves implement insertion, cancellation, skipping and canonical powers. The general proofs above are external mathematics; the experiment reconstructs known sandpile dynamics and makes no literature priority claim.

[Executable experiment](chip_path.py) · [Textbook](../book/en/natural-numbers.md#when-can-a-whole-chip-board-become-one-number) · [Interactive boards](https://tertiozhang.github.io/algebra-in-sk/#numbers/chip-path)
