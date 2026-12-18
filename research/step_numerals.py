"""A family of iteration roots indexed by every Church natural number."""
from analyze import fmt
from clock_bit import abstract, leaves
from missing_step import analyze, observe, then
from natural_numbers import I, K, NEXT, PLUS, TIMES, app, numeral
from number_choice import V6, choose
from number_steps import ZERO
from partitions import reduce_both
from step_counts import count
from step_probes import cost

# The first handler of a state is called only by Y_i. It receives X_i.
# Other states pass the second handler their seven-way tagged payload.
TAGS = "ztxvwpq"
OTHER = abstract("dab", ("b", "d"))
Z = OTHER, abstract(TAGS, "z")
T = OTHER, abstract(TAGS, "t")


def family(tag):
    return abstract("i", (OTHER, abstract(TAGS, (tag, "i"))))


X, V, W, P, Q = map(family, "xvwpq")
Y = abstract("iab", ("a", (X, "i")))

# All states have the same behavior except for T and possibly X_j.
BUILD = abstract("yru", app("u", (K, Z), abstract("d", app("d", Z, "y", "r", Y, V, W, P))))
BASE = app(BUILD, Z, V)
special = choose(V6, "i", "j", (V, "i"), app("b", (V, "i"), T), (V, "i"))
ACTIVE = abstract("jb", app(BUILD, (Y, "j"), abstract("i", special)))

# State is (current action, next case is ordinary, next index).
START = abstract("g", app("g", BASE, K, ZERO))
advance = abstract("cbj", app("g", app(ACTIVE, "j", "b"), app("b", ZERO, K),
                                 app("b", "j", (NEXT, "j"))))
SHIFT = abstract("ug", ("u", advance))
MAKE = abstract("n", app("n", SHIFT, START, abstract("cbj", "c")))

# Distinguish T from V_i. Only the answers actually reached need handlers.
IS_T = abstract("u", app("u", (K, ZERO), abstract("d", app("d", ZERO, K, (K,ZERO),
                                                           (K,ZERO), (K,ZERO), (K,ZERO), (K,ZERO)))))
odd = NEXT, app(TIMES, numeral(2), "i")
encode = abstract("i", app(IS_T, ("f", "x"), NEXT, I, odd))
get_x = abstract("d", app("d", ZERO, ZERO, encode, I, I, I, I))
follow = abstract("x", app("x", I, get_x))
INDEX = abstract("f", app("f", T, follow, (K, ZERO)))
ADD = abstract("fg", (MAKE, app(PLUS, (INDEX, "f"), (INDEX, "g"))))


# A returned state acts as a continuation selector. The result of SECOND
# is the second answer (Z when no follow-up is needed), not the index.
SECOND = abstract("f", app("f", T, "f", (K, Z)))


def build():
    """Export operators and a continuation-based state reader, without rows."""
    ordinary = abstract("d", app("d", *TAGS))
    selected = abstract("u", app("u", I, abstract("d", app("d", "z", "t", "y", "v", "w", "p", "q"))))
    reader = abstract(TAGS+"yu", app("u", selected, ordinary))
    terms = dict(make=MAKE, index=INDEX, add=ADD, hub=T, source=X, second=SECOND, read=reader)
    return {name: fmt(term).upper() for name, term in terms.items()}


def read_number(t):
    out, steps = reduce_both(app(t, "tick", "end"), 3_000_000)
    n = 0
    while out != "end":
        tick, out = out
        assert tick == "tick"
        n += 1
    return n, steps


def action(n):
    return MAKE, numeral(n)



def states(k):
    return [Z, T] + [(op, numeral(j)) for op in (Y, X, V, W, P, Q) for j in range(k)]


def read_state(t, k):
    # Y_i passes X_i to the first handler. Other tags use the second one.
    slots = [abstract("n", app(tag, app("n", "tick", "end"))) for tag in "xvwpq"]
    reader = abstract("d", app("d", "zero", "hub", *slots))
    out, steps = reduce_both(app(t, abstract("u", ("yellow", app("u", I, reader))), reader), 3_000_000)
    if out in ("zero", "hub"):
        return int(out == "hub"), steps
    tag, count = out
    if tag == "yellow":
        name, count = count
        assert name == "x"
        tag = "y"
    j = 0
    while count != "end":
        tick, count = count
        assert tick == "tick"
        j += 1
    assert j < k
    return 2+"yxvwpq".index(tag)*k+j, steps


def rows(k):
    # Named states in order Z, T, all Y, X, V, W, P, Q.
    base = [0,0]+[0]*k+list(range(2+2*k, 2+3*k))+list(range(2, 2+k))+list(range(2+2*k,2+5*k))
    yield tuple(base)
    for j in range(k):
        plain = base.copy()
        plain[1] = 2+j
        yield tuple(plain)
        plain[2+k+j] = 1
        yield tuple(plain)


def audit(k):
    fs = list(rows(k))
    a, b = observe(fs[0])
    plan = analyze(a, b)
    assert count(plan) == 2*k+1 and cost(plan) == (k+1, 2)
    assert list(map(observe, fs)) == [(a,b)]*len(fs)
    peak = 0
    for i, f in enumerate(fs):
        op = action(i)
        assert read_number((INDEX, op))[0] == i
        expected = 0 if not i else f[2+k+(i-1)//2]
        assert read_state((SECOND,op), k)[0] == expected
        for x, term in enumerate(states(k)):
            for expected in (f[x], a[x], b[x]):
                term = op, term
                actual, steps = read_state(term, k)
                assert actual == expected, (i,x,actual,expected)
                peak = max(peak, steps)
    print("Branches, states, roots, fixed, adaptive, max steps:", k,len(a),len(fs),*cost(plan),peak)


def products(k):
    fs = list(rows(k))
    a, b = observe(fs[0])
    pairs = set()
    for m, f in enumerate(fs):
        for n, g in enumerate(fs):
            h = then(g, f)
            assert (h == a) == (n == 0 or n%2 == 1 or m in (n-1,n))
            pairs.add(h)
    assert len(pairs) == k*k+1
    assert all(then(h, f) == b for h in pairs for f in fs)
    fourth = then(b, fs[0])
    fifth = then(fourth, fs[0])
    assert fifth == (0,)*len(a)
    assert len(set(fs) | pairs | {b, fourth, fifth}) == k*k+2*k+5


if __name__ == "__main__":
    print("Leaves:", *(leaves(t) for t in (MAKE, INDEX, ADD)))
    for k in (1,2,3,5,8):
        audit(k)
    for k in range(1,13):
        products(k)
    for n in range(33):
        assert read_number((INDEX,action(n)))[0] == n
    for m in range(9):
        for n in range(9):
            assert read_number((INDEX,app(ADD,action(m),action(n))))[0] == m+n
    print("3+4:", read_number((INDEX,app(ADD,action(3),action(4)))))
