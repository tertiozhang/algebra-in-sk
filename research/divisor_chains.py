"""A self-inverse change from divisor sums to doubling chains."""
from analyze import fmt
from clock_bit import abstract
from divisor_lamps import LIGHT, NOT, ZERO, encode, observe, light
from natural_numbers import K, app
from partitions import CONS, NIL

XOR = abstract("xy", app("x", (NOT, "y"), "y"))
TAIL = abstract("x", app("x", ZERO, NIL))
HEAD = abstract("x", app("x", K, ZERO))


def columns(n):
    # Odd basis vectors stay put. Even columns are strict divisor sums.
    out = [None]
    for j in range(1, n+1):
        if j % 2:
            out.append({j})
        else:
            support = set()
            for i in out[j//2]:
                support.symmetric_difference_update(range(2*i, n+1, i))
            out.append(support)
    return out[1:]


def compile_map(cols):
    cells, tail = [], "r"
    for _ in cols:
        cells.append((HEAD, tail))
        tail = TAIL, tail
    board = NIL
    for i in range(len(cols), 0, -1):
        args = [x for x, col in zip(cells, cols) if i in col]
        value = args[-1]
        for x in reversed(args[:-1]):
            value = app(XOR, x, value)
        board = app(CONS, value, board)
    return abstract("r", board)


def chain(n):
    return compile_map([{i, 2*i} for i in range(1, n+1)])


def build(n=16):
    return {name: fmt(t).upper() for name,t in
            [("change", compile_map(columns(n))), ("local", chain(n))]}


def recover(history, n):
    """Use only positions above n//2. Samples are indexed by (time, position)."""
    x = []
    for d in range(1, n+1):
        k = (n//d).bit_length()-1
        site = d << k
        diff = [history[t,site] for t in range(k+1)]
        for _ in range(k):
            diff = [a ^ b for a,b in zip(diff, diff[1:])]
        # Remove earlier positions' contributions to the k-th difference.
        row = x + [0]*(site-len(x))
        for _ in range(k):
            row = [a ^ b for a,b in zip(light(row), row)]
        x.append(diff[0] ^ row[-1])
    return tuple(x)


def check():
    from itertools import product
    peak = calls = boards = 0
    for n in [*range(1,7), 8, 16]:
        cols = columns(n)
        c, local = compile_map(cols), chain(n)
        samples = (product((0,1), repeat=n) if n<=6 else
                   [tuple(int(i==j) for i in range(n)) for j in range(n)]
                   + [tuple(int(i%3==0) for i in range(n)), (1,)*n])
        for x in samples:
            boards += 1
            shifted = tuple(a ^ (x[i//2-1] if i%2==0 else 0)
                            for i,a in enumerate(x,1))
            changed = tuple(sum(a for a,s in zip(x,cols) if i in s)%2
                            for i in range(1,n+1))
            t = encode(x)
            for expr,want in [((c,t), changed), ((c,(c,t)), x),
                              ((local,t), shifted), ((c,(LIGHT,(c,t))), shifted),
                              ((c,(local,(c,t))), light(x))]:
                y,steps = observe(expr)
                assert y==want
                peak=max(steps,peak)
                calls+=1
            history = {}
            y=x
            for time in range(n.bit_length()):
                for site in range(n//2+1,n+1):
                    if time < (site & -site).bit_length():
                        history[time,site]=y[site-1]
                y=light(y)
            assert len(history)==n and recover(history,n)==x
    print("boards, observations, peak", boards, calls, peak)


if __name__ == "__main__":
    check()
