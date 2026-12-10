"""Read unnamed prime axes using unlabeled factorial marks on the divisor order."""
from itertools import combinations, permutations
from math import factorial

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, B, NEXT, PLUS, TWO, app, numeral
from number_choice import V6, choose
from number_divisibility import TEST
from number_steps import ZERO
from partitions import CONS, NIL, FOLD, number, reduce_both
from divisibility_product import axes, interval

# A profile is one row of heights. The other rows form a list.
TOTAL = app(FOLD, PLUS, ZERO)
NONE = ZERO
SOME = abstract("uyz", ("y","u"))
LIFT = abstract("gv", app("v", app(B,SOME,"g"), NONE))
COUNT = abstract("ehr", choose(V6, (TOTAL,"h"), "e", "r", NONE, app(LIFT,NEXT,"r")))
RANK = abstract("et", app("e", (K,app(FOLD,(COUNT,"e"),(SOME,I),"t")), NONE))
LOCATE = abstract("ht", app(RANK, (TOTAL,"h"),"t"))

# For n>=2 try d=2,3,..., stopping at n or the first proper divisor.
TRIAL = abstract("ngd", choose(V6,"d","n",
                 app(TEST,"n","d",NONE,("g",(NEXT,"d"))),K,K))
PRIME = abstract("n", app("n",(TRIAL,"n"),(K,K),TWO))
SCAN = abstract("ghn", app(PRIME,"n",("h","n"),app("g","g","h",(NEXT,"n"))))
ADVANCE = abstract("hu", app(SCAN,SCAN,"h",(NEXT,"u")))
AT_PRIME = abstract("i", app("i",ADVANCE,I,I))
NAME = abstract("ht", app(LIFT,AT_PRIME,app(LOCATE,"h","t")))
BOTH = abstract("gabyz", app("a",abstract("u",app("b",
                abstract("v",("y",app("g","u","v"))),"z")),"z"))
ADD = BOTH, PLUS
VALUE = app(FOLD,(BOTH,B),(SOME,I))

# Distinct atoms may have a known sum even when neither has a name.
NEIGHBORS = abstract("i", app(PLUS,(AT_PRIME,"i"),(AT_PRIME,(NEXT,"i"))))
separate = app(ADD,app(NAME,"a",app(CONS,"b","t")),app(NAME,"b",app(CONS,"a","t")))
equal = app(LIFT,NEIGHBORS,app(RANK,(TOTAL,"a"),"t"))
same = choose(V6,(TOTAL,"a"),(TOTAL,"b"),NONE,K,NONE)
JOINT = abstract("abt",app(same,equal,separate))
READ = abstract("utfx", ("t",app("u","f","x")))


def vector(items):
    out = NIL
    for t in reversed(items):
        out = app(CONS,t,out)
    return out


def ask(row,others,op=NAME):
    def encode(h):
        return vector(list(map(numeral,h)))
    return app(op,encode(row),vector(list(map(encode,others))))


def observe(t):
    h = abstract("u",app(READ,"u","hit","f","x"))
    result,steps = reduce_both(app(t,h,"none"))
    if result == "none":
        return None,steps
    assert result[0] == "hit"
    return number(result[1]),steps


def profiles(down, marks):
    """The order and marked nodes are given. Do not read their numerical names."""
    return {chain[0]:tuple(sum(z in down[m] for z in chain) for m in marks)
            for chain in axes(down)}


def valuation(n,p):
    t = 0
    while n % p == 0:
        n //= p
        t += 1
    return t


def last_tie(p,q):
    return p*((p-1)//(q-p)+1)-1


def prime_list(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,p))]


# A, B, C, D in the atlas are deliberately out of numerical order.
ORDER = (5,2,7,3)
MARKS = (5,7,9)


def sample():
    d = interval(factorial(max(MARKS)))
    tags = {x:"u"+str(i) for i,x in enumerate(reversed(d))}
    rel = {tags[x]:frozenset(tags[y] for y in d[x]) for x in d}
    rows = profiles(rel,[tags[factorial(n)] for n in MARKS])
    return [rows[tags[p]] for p in ORDER]


def build():
    terms = dict(locate=LOCATE, name=NAME, add=ADD, joint=JOINT, value=VALUE, read=READ)
    return dict(rows=sample(), marks=MARKS, terms={k:fmt(t).upper() for k,t in terms.items()})


def audit():
    ps = prime_list(100)
    for i,p in enumerate(ps[:7],1):
        assert observe(app(SOME,(AT_PRIME,numeral(i))))[0] == p
    ties = 0
    for p,q in combinations(ps,2):
        # Count contributions directly from the successive factors, without a floor sum.
        gap = 0
        for n in range(1,p*p+1):
            gap += valuation(n,p)-valuation(n,q)
            assert gap >= 0
            if not gap:
                last = n
        assert last == last_tie(p,q) and gap > 0
        ties += 1
    print(ties,"last ties through prime 97")

    # Compare the compressed fingerprint with every permutation fixing the marks.
    small = [factorial(i) for i in range(2,12)]
    primes = prime_list(11)
    inspected = 0
    for mask in range(1 << len(small)):
        marks = [m for i,m in enumerate(small) if mask >> i & 1]
        rows = [tuple(valuation(m,p) for m in marks) for p in primes]
        totals = list(map(sum,rows))
        assert totals == sorted(totals, reverse=True)
        for perm in permutations(range(len(primes))):
            assert all(totals[i] == totals[j] for i,j in enumerate(perm)) == all(
                rows[i] == rows[j] for i,j in enumerate(perm))
            inspected += 1
    print(inspected,"marked permutation checks")

    rows = sample()
    assert rows == [tuple(valuation(factorial(n),p) for n in MARKS) for p in ORDER]
    cases = sums = joint = saved = 0
    for mask in range(1,8):
        data = [tuple(h for i,h in enumerate(row) if mask >> i & 1) for row in rows]
        totals = list(map(sum,data))
        answers = []
        for i,row in enumerate(data):
            others = data[:i]+data[i+1:]
            expected = ORDER[i] if totals[i] and totals.count(totals[i]) == 1 else None
            rank = ps.index(expected)+1 if expected else None
            assert observe(ask(row,others,LOCATE))[0] == rank
            t = ask(row,others)
            assert observe(t)[0] == expected
            answers.append((t,expected))
            cases += 1
        for a,x in answers:
            for b,y in answers:
                assert observe(app(ADD,a,b))[0] == (x+y if x and y else None)
                sums += 1
        coded = [vector(list(map(numeral,h))) for h in data]
        # Check the criterion without assuming the two queried names are known.
        for i,j in combinations(range(4),2):
            others = vector([t for k,t in enumerate(coded) if k not in (i,j)])
            answer = observe(app(JOINT,coded[i],coded[j],others))[0]
            possible = {xs[i]+xs[j] for xs in permutations(ORDER)
                        if all(totals[k] == totals[ORDER.index(p)] for k,p in enumerate(xs))}
            fixed = bool(totals[i] and totals[j]) and len(possible) == 1
            assert answer == (ORDER[i]+ORDER[j] if fixed else None)
            saved += fixed and answers[i][1] is None
            joint += 1
        if mask == 3:
            five,two,seven,three = [t for t,_ in answers]
            left = app(ADD,five,seven)
            right = (VALUE,vector([two,two,three]))
            assert observe(left)[0] == observe(right)[0] == 12
            assert observe(app(ADD,right,two))[0] == 14
    assert observe(ask((0,),[]))[0] is None
    assert observe((VALUE,NIL))[0] == 1
    print(cases,"SK ranks and names,",sums,"sums including abstentions, 5+7=2*2*3")
    for row,other in (((0,),[]),((1,),[(1,)])):
        v = vector(list(map(numeral,row)))
        t = vector([vector(list(map(numeral,h))) for h in other])
        assert observe(app(JOINT,v,v,t))[0] is None
    print(joint,"distinct pairs,",saved,"resolved only by joint reading")
    print("S/K leaves:",[leaves(t) for t in (LOCATE,AT_PRIME,NAME,ADD,VALUE,JOINT)])


if __name__ == "__main__":
    audit()
