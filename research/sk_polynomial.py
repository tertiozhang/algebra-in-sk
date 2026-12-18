"""Check identities of formal integer polynomials by closed SK reduction."""
import argparse
import ast
from functools import cache
from itertools import product

from clock_bit import abstract, leaves
from natural_numbers import I, K, NEXT, PLUS, app
from number_steps import ZERO
from observable_states import selector
from sk_engine import BudgetExhausted, reduce_both
from strong_divisibility import EQUAL

# Monomials are functions on coordinates, returning a Church exponent.
# A polynomial folds signed monomials against two arbitrary handlers.
MONO_MUL = abstract("uve", app(PLUS, ("u","e"), ("v","e")))
SINGLE = abstract("cpnz", app("p","c","z"))
ONE = (SINGLE, (K,ZERO))
EMPTY = abstract("pnz", "z")
ADD = abstract("abpnz", app("a","p","n",app("b","p","n","z")))
NEG = abstract("apn",app("a","n","p"))


def distribute(p, n):
    def action(f):
        return abstract("v", (f,app(MONO_MUL,"u","v")))
    return abstract("u",app("b", action(p), action(n)))


MUL = abstract("abpn",app("a",distribute("p","n"),distribute("n","p")))


@cache
def equal_monomial(size):
    if size<=0:
        raise ValueError("at least one coordinate required")
    body = K
    for j in reversed(range(size)):
        basis = abstract("q", app("q",*(I if i==j else ZERO for i in range(size))))
        body = app(EQUAL, ("a",basis), ("b",basis), body, ZERO)
    return abstract("ab",body)


@cache
def checker(size, *, row=False):
    same = equal_monomial(size)
    increment = abstract("v", app(same,"u","v",NEXT,I))
    skip = (K,I)
    count_p = app("p",increment,skip,ZERO)
    count_n = app("p",skip,increment,ZERO)
    balanced = app(EQUAL,count_p,count_n)
    if row:
        test = abstract("uzi",app("i",app(balanced,"yes","no"),"z"))
        return abstract("p",app("p",test,test,(K,"end")))
    test = abstract("uz",app(balanced,"z",ZERO))
    return abstract("p",app("p",test,test,K))


def symbols(size):
    return tuple((SINGLE,abstract("e",("e",selector(size,i)))) for i in range(size))


def add(a,b):
    return app(ADD,a,b)


def sub(a,b):
    return add(a,(NEG,b))


def mul(a,b):
    return app(MUL,a,b)


def compile_pair(lhs, rhs):
    """Literal syntax only. No host evaluation, rearrangement or simplification."""
    if not lhs.isascii() or not rhs.isascii() or "#" in lhs+rhs:
        raise ValueError("use ASCII variables and no comments")
    trees = [ast.parse(t,mode="eval").body for t in (lhs,rhs)]
    names = sorted({t.id for tree in trees for t in ast.walk(tree)
                    if isinstance(t,ast.Name)})
    size = max(1,len(names))
    inputs = dict(zip(names,symbols(size)))

    def encode(t):
        if isinstance(t,ast.Name):
            return inputs[t.id]
        if isinstance(t,ast.Constant) and type(t.value) is int and t.value in (0,1):
            return ONE if t.value else EMPTY
        if isinstance(t,ast.BinOp) and type(t.op) in (ast.Add,ast.Sub,ast.Mult):
            action = {ast.Add:add, ast.Sub:sub, ast.Mult:mul}[type(t.op)]
            return action(encode(t.left),encode(t.right))
        raise ValueError("expected names, 0, 1, addition, subtraction and multiplication")

    return size, encode(trees[0]), encode(trees[1])


def check_identity(left, right, budget=20000000):
    size, lhs, rhs = compile_pair(left,right)
    t = app(checker(size),sub(lhs,rhs),"yes","no")
    answer,cost = reduce_both(t,budget)
    assert answer in ("yes","no")
    return answer=="yes",cost


def check_rows(left, right, budget=1000000):
    """Check occurrence i, releasing the reduction workspace between calls."""
    size, lhs, rhs = compile_pair(left,right)
    table = app(checker(size,row=True),sub(lhs,rhs))
    successor = abstract("iab",("b","i"))
    index = K
    costs = []
    while True:
        tag,steps = reduce_both((table,index),budget)
        costs.append(steps)
        if tag in ("no","end"):
            return tag=="end",costs
        if tag!="yes":
            raise ValueError("unrecognized proof row")
        index = (successor,index)


def cubic_samples():
    """Independent exhaustive oracle for all expressions with up to three atoms."""
    points = tuple(product((-1,0,1,2),repeat=2))
    samples = {"0":(0,)*16,"1":(1,)*16,
               "x":tuple(a for a,b in points),"y":tuple(b for a,b in points)}
    layers = {1:list(samples)}
    for size in (2,3):
        layers[size] = []
        for split in range(1,size):
            for a,b in product(layers[split],layers[size-split]):
                for op,f in (("+",int.__add__),("-",int.__sub__),("*",int.__mul__)):
                    expr = f"({a}{op}{b})"
                    samples[expr] = tuple(map(f,samples[a],samples[b]))
                    layers[size].append(expr)
    assert len(samples)==1204
    return samples


def cubic():
    samples = cubic_samples()
    pairs = true = cost = 0
    for i,a in enumerate(samples):
        for b in samples:
            ok, steps = check_identity(a,b)
            assert ok == (samples[a]==samples[b]), (a,b)
            pairs += 1
            true += ok
            cost += steps
        if (i+1)%100==0:
            print(i+1,"of",len(samples),"left inputs",pairs,true,cost,flush=True)
    print(len(set(samples.values())),"classes,",pairs,"pairs,",true,"identities,",cost,"steps")


def audit(full=False):
    # Different source trees, identified independently by exact interpolation.
    # Each variable has degree at most 2. Three samples per variable suffice.
    points = tuple(product((-1,0,1),repeat=2))
    atoms = {"0":lambda x,y:0, "1":lambda x,y:1,
             "x":lambda x,y:x, "y":lambda x,y:y}
    ops = {"+":int.__add__, "-":int.__sub__, "*":int.__mul__}
    samples = {a:tuple(f(*p) for p in points) for a,f in atoms.items()}
    for a,b,op in product(atoms,atoms,ops):
        samples[a+op+b] = tuple(ops[op](atoms[a](*p),atoms[b](*p)) for p in points)
    count = hits = steps = 0
    for i,(a,b) in enumerate(product(samples,repeat=2)):
        if not full and i%11:
            continue
        ok, cost = check_identity(a,b)
        assert ok == (samples[a]==samples[b]), (a,b)
        count += 1
        hits += ok
        steps += cost
    print(count,"pairs,",hits,"identities,",steps,"steps")
    examples = [
        ("(a-b)*(a+b)", "a*a-b*b", True),
        ("s*k", "k*s", True),
        ("s*k", "S*K", False),
        ("x*x", "x", False),
        ("(1+1)*x", "x", False),
        ("a*b-b*a", "0", True),
        ("0", "x-x", True),
        ("0*(x-y)", "0", True),
        ("(0-a)*(0-b)", "b*a", True),
        ("(x+1)*(x+1)", "x*x+x+1", False),
        ("x*y", "x*z", False),
    ]
    for a,b,expected in examples:
        assert check_identity(a,b)[0]==expected
        assert check_rows(a,b)[0]==expected
    for t in ("x/y","f(z)","x**y","x+2","True","k-ｋ","a # + b"):
        try:
            compile_pair(t,"0")
        except ValueError:
            continue
        raise AssertionError("accepted unsupported expression")
    try:
        check_identity("a","a",budget=1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("budget is not a negative judgment")
    print("Checker sizes for 1 to 6 names:",[leaves(checker(i)) for i in range(1,7)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--cubic", action="store_true")
    args = parser.parse_args()
    audit(args.full)
    if args.cubic:
        cubic()
