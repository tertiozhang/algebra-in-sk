"""Add Fibonacci representations on their indices and count all shortest sums."""
from analyze import fmt
from clock_bit import abstract, leaves
from factorial_marks import vector
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, convert, number, reduce_both

# Indices start at 0 for weight 1 and 1 for weight 2. The tail is canonical.
def put(i,t):
    return app("g","g",i,t)


up = NEXT,"i"
carry = put(up,"t")
low = P,(P,"i")
double = app("i",(K,app(CONS,low,carry)),carry)
front = app(CONS,"i",app(CONS,"j","t"))
before = choose(V6,up,"j",front,put((NEXT,"j"),"t"),front)
after = put("j",put("i","t"))
PLACE = abstract("gijt",choose(V6,"i","j",before,double,after))
LOOP = abstract("gil",app("l",app(PLACE,"g","i"),app(CONS,"i",NIL)))
PUT = LOOP,LOOP
ADD = abstract("ab",app(FOLD,PUT,"b","a"))

# Count histories with the previous edge skipped (a) or taken (b).
# With the previous edge taken, the current index has moved left by one.
three = NEXT,(NEXT,up)
hit = choose(V6,three,"j",ZERO,"a",app("i",(K,"b"),"a"))
STEP = abstract("giabjt",app("g","g","j","t",app(PLUS,"a","b"),hit))
WALK = abstract("gitab",app("t",app(STEP,"g","i","a","b"),app(PLUS,"a","b")))
BEGIN = abstract("it",app(WALK,WALK,"i","t",I,ZERO))
COUNT = abstract("l",app("l",BEGIN,I))


def encode(indices):
    return vector([numeral(i) for i in indices])


def check(a,b):
    out = app(ADD,encode(a),encode(b))
    result,cost = convert(out)
    answer,steps = reduce_both(app(COUNT,out,"f","x"))
    return result,number(answer),cost,steps


def build():
    return {k:fmt(t).upper() for k,t in dict(add=ADD,count=COUNT).items()}


def weights(limit):
    w = [1,2]
    while w[-1] <= limit:
        w.append(w[-1]+w[-2])
    return w


def canonical(n,w):
    chosen = []
    for j in reversed(range(len(w))):
        if w[j] <= n:
            chosen.append(j)
            n -= w[j]
    assert n == 0
    return tuple(reversed(chosen))


def histories(z):
    a,b = 1,0
    for i,j in zip(z,z[1:]):
        assert j-i >= 2
        a,b = a+b, a if j-i == 3 or (i,j) == (0,2) else b if j-i == 2 else 0
        assert 0 <= b <= a
    return a+b


def alternatives(z):
    """Generate exact minimizers, without visiting any longer sum."""
    if len(z) < 2:
        yield z
        return
    i,j = z[:2]
    for t in alternatives(z[1:]):
        yield (i,)+t
    if j-i == 3 or (i,j) == (0,2):
        for t in alternatives((j-1,)+z[2:]):
            yield (j-1,)+t


def independent(w,limit):
    # Unbounded change, processed by denomination to count unordered multisets.
    best = [(0,1)]+[(limit+1,0)]*limit
    for x in w:
        for n in range(x,limit+1):
            length,count = best[n-x]
            old,ways = best[n]
            if length+1 <= old:
                best[n] = length+1,count+(ways if length+1 == old else 0)
    return best


def audit(limit=150000):
    w = weights(limit)
    best = independent(w,limit)
    for n,(length,count) in enumerate(best):
        z = canonical(n,w)
        assert (len(z),histories(z)) == (length,count)
        assert count <= w[max(0,length-1)]
        unique = all(j-i != 3 and (i,j) != (0,2) for i,j in zip(z,z[1:]))
        assert unique == (count == 1)
        if n <= 4096:
            answers = list(alternatives(z))
            assert len(set(answers)) == len(answers) == count
            assert all(len(t) == length and tuple(sorted(t)) == t
                       and sum(w[i] for i in t) == n for t in answers)
    bounds = weights(10**12)
    for m in range(1,51):
        assert histories(tuple(range(0,3*m,3))) == bounds[m-1]
    assert set(alternatives((0,3,5))) == {(0,3,5),(2,2,5),(2,4,4)}
    assert best[116] == (4,5)
    print("independent minima and counts through",limit,"explicit sets through 4096")
    samples = [(x,y) for x in range(16) for y in range(16)]
    samples.extend([(22,94),(6,13),(12,12),(11,11),(12,20),(27,89),(116,377)])
    peak = 0
    for x,y in samples:
        z,c,s,t = check(canonical(x,w),canonical(y,w))
        assert z == canonical(x+y,w) and c == best[x+y][1]
        peak = max(peak,s,t)
    print("two reducers:",len(samples),"sums and counts, peak",peak,
          "steps, SK leaves",leaves(ADD),leaves(COUNT))


if __name__ == "__main__":
    audit()
