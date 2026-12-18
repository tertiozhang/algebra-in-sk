"""Exact open SK consequences of finitely many word = identity laws."""
from itertools import product

from clock_bit import abstract, leaves
from natural_numbers import I, app
from partitions import reduce_both


def split_once(rules):
    """Return two overlapping rules and the identity words replacing them."""
    ordered = sorted(rules, key=lambda w:(len(w),w))
    for a in ordered:
        for b in ordered:
            if len(a) < len(b):
                for i in range(len(b)-len(a)+1):
                    if b[i:i+len(a)] == a:
                        return (b,), (b[:i]+b[i+len(a):],)
            for k in range(1,min(len(a),len(b))):
                if a[-k:] == b[:k]:
                    # u z = z v = 1 forces z, then u and v, to act as I.
                    # For a self-overlap, one split already implies both laws.
                    if a == b:
                        return (a,), (a[:-k],a[-k:])
                    return (a,b), (a[:-k],a[-k:],b[k:])
    return None


def simplify(words,log=None):
    rules = {tuple(w) for w in words if w}
    while (change := split_once(rules)) is not None:
        old,new = change
        if log is not None:
            log.append(change)
        rules.difference_update(old)
        rules.update(new)
    return tuple(sorted(rules))


def normal(w, rules):
    """For simplified rules, one possible deletion per incoming letter."""
    stack = []
    for a in w:
        stack.append(a)
        for row in rules:
            if len(row) <= len(stack) and tuple(stack[-len(row):]) == row:
                del stack[-len(row):]
                break
    return tuple(stack)


def consequence(words, left, right):
    rules = simplify(words)
    return normal(left,rules) == normal(right,rules)


def act(operators, w, seed="p"):
    for a in reversed(w):
        seed = operators[a],seed
    return seed


def prefix_tree(rules):
    tree = {}
    for row in rules:
        branch = tree
        for a in row:
            branch = branch.setdefault(a,{})
    return tree


def machine(alphabet, rules):
    """Compile simplified rules to closed SK actions and an empty stack."""
    if split_once(rules) is not None:
        raise ValueError("simplify the defining words first")
    letters = tuple(sorted(set(alphabet)))
    if any(not row or not set(row).issubset(letters) for row in rules):
        raise ValueError("expected nonempty rules over the given alphabet")
    handlers = tuple("tag"+str(i) for i in range(len(letters)))+("empty",)
    nil = abstract(handlers,"empty")
    push = {a:abstract(("rest",)+handlers,(tag,"rest")) for a,tag in zip(letters,handlers)}
    trie = prefix_tree(rules)

    def compile_letter(a):
        if a not in trie:
            return push[a]
        fallback = push[a],"input"

        def inspect(branch, depth):
            tail = "rest"+str(depth) if depth else "input"
            if not branch:
                return tail
            child = "rest"+str(depth+1)
            cases = [abstract((child,),inspect(branch[b],depth+1) if b in branch else fallback)
                     for b in letters]
            return app(tail,*cases,fallback)

        if not trie[a]:
            return I
        body = inspect(trie[a],0)
        return abstract(("input",),body)

    return {a:compile_letter(a) for a in letters},nil,push

def read_stack(t, letters, budget=100000):
    """Free tag observations of an encoded finite stack."""
    out = []
    while True:
        answer,_ = reduce_both(app(t,*("tag"+str(i) for i in range(len(letters))),"nil"),budget)
        if answer=="nil":
            return tuple(out)
        tag,t = answer
        assert tag.startswith("tag")
        out.append(letters[int(tag[3:])])


def replay(words, alphabet, probes):
    """Every original law on free p. Evaluate comparison words on the empty stack."""
    letters = sorted(set(alphabet))
    ops,nil,_ = machine(letters,simplify(words))
    counts = []
    for w in words:
        out,cost = reduce_both(act(ops,w),100_000)
        assert out=="p"
        counts.append(cost)
    observed = []
    for probe in probes:
        out = read_stack(act(ops,probe,nil),letters)
        assert out == normal(probe,simplify(words))
        observed.append(out)
    return ops,nil,counts,observed


def query(names, laws, goal, show_terms=False):
    """Same expression syntax as synthesize.py. Accept the exact fragment only."""
    from equation_terms import parse, show
    from equation_units import word

    symbols = set(names)
    if (not symbols or len(symbols)!=len(names) or symbols.intersection(("S","K"))
            or not all(t.isidentifier() for t in symbols)):
        raise ValueError("use distinct operator names other than S and K")

    def pair(s):
        (a,x),(b,y) = map(word,parse(s,symbols,{}))
        if x is None or x!=y:
            raise ValueError("expected two chains on the same free input in "+s)
        return a,b

    def fmt(t):
        return " ".join(t) or "empty word"

    words = []
    for law in laws:
        a,b = pair(law)
        if a and b:
            raise ValueError("one side of each assumption must be the input alone")
        words.append(a or b)
    a,b = pair(goal)
    log = []
    rules = simplify(words,log)
    for old,new in log:
        print("Replace",list(map(fmt,old)),"by",list(map(fmt,new)))
    print("Erase:",list(map(fmt,rules)))
    first,second = normal(a,rules),normal(b,rules)
    print("Residuals:",fmt(first),"and",fmt(second))
    if first==second:
        print("Forced on every open input.")
        return True
    print("Not forced. The stack construction distinguishes the residuals.")
    ops,nil,counts,seen = replay(words,symbols,(a,b))
    assert seen[0]!=seen[1]
    print("Law contractions on free input:",counts)
    print("Observed stacks:",seen)
    print("Leaves:",{k:leaves(v) for k,v in ops.items()})
    if show_terms:
        for key,value in ops.items():
            print(key,"=",show(value))
        print("Empty stack =",show(nil))
    return False

def build():
    from analyze import fmt

    examples = [
        (["AB","BC"], "B","", "B has an inverse on each side. That forces B to leave every input alone. Then A and C must do so too."),
        (["AB","AC"], "B","C", "A can undo two different moves. The two moves need not be equal."),
        (["ABC","BCD"], "BC","CB", "The shared block BC has an inverse on each side. The order inside the block matters."),
        (["ABAB"], "AB","", "Treat AB as a single move. Repeating it twice restores every input. Try BA instead."),
        (["ABAC","ABAD"], "C","D", "These two words share a beginning. A common beginning alone does not allow cancellation."),
    ]
    cases = []
    for laws,a,b,note in examples:
        letters = sorted(set("".join(laws)))
        ops,nil,_,_ = replay(laws,letters,(a,b))
        cases.append(dict(laws=laws, alphabet=letters, left=a, right=b, note=note,
                          erase=["".join(w) for w in simplify(laws)],
                          ops={k:fmt(t).upper() for k,t in ops.items()}, nil=fmt(nil).upper()))
    return cases


def audit():
    from functools import cache
    from itertools import combinations_with_replacement

    @cache
    def residuals(t,rules):
        answers = set()
        for r in rules:
            for i in range(len(t)-len(r)+1):
                if t[i:i+len(r)]==r:
                    answers.update(residuals(t[:i]+t[i+len(r):],rules))
        return answers or {t}

    def strings(alphabet,n):
        return [w for k in range(n+1) for w in product(alphabet,repeat=k)]

    tallies = [0]*4
    for alphabet,n,m in (("AB",4,5),("ABC",3,3)):
        probes = strings(alphabet,m)
        catalog = {}
        for words in combinations_with_replacement(strings(alphabet,n)[1:],2):
            rules = simplify(words)
            if rules not in catalog:
                ops,nil,_ = machine(alphabet,rules)
                catalog[rules] = ops
                for w in probes:
                    r = normal(w,rules)
                    assert residuals(w,rules)=={r}
                    got = read_stack(act(ops,w,nil),alphabet)
                    assert got==r
                    tallies[3] += 1
                tallies[1] += 1
            for w in words:
                assert reduce_both(act(catalog[rules],w),100000)[0]=="p"
                tallies[2] += 1
            tallies[0] += 1
    print("Presentations, machines, open law checks, stack probes:",*tallies)
    assert consequence(["ABC","BCD"],"AD","")
    assert consequence(["ABC","BCD"],"BC","")
    assert not consequence(["ABC","BCD"],"CB","")
    assert not consequence(["AB","AC"],"B","C")
    assert not consequence(["ABAB"],"BA","")
    assert consequence(["ABAB"],"AB","")
    # A failed longer match inside a relator must preserve the entire input.
    for words in (("ABAC","ABAD"),("ABAB","BCA"),("ABC","BCD"),("AAAB",)):
        letters = set("".join(words))
        _,_,counts,_ = replay(words,letters,strings(sorted(letters),2))
        print("Open replay:",words,counts)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names",nargs="?",help="comma-separated names as in synthesize.py")
    parser.add_argument("laws",nargs="*")
    parser.add_argument("--query",help="test a word equality on a free input")
    parser.add_argument("--terms",action="store_true",help="print the counterexample as closed SK")
    args = parser.parse_args()
    if args.names is None and args.query is None:
        audit()
    elif args.names is None or not args.query:
        parser.error("specify operator names and --query")
    else:
        from sk_engine import BudgetExhausted

        try:
            query(args.names.split(","),args.laws,args.query,args.terms)
        except (BudgetExhausted,MemoryError,RecursionError) as exc:
            raise SystemExit("Incomplete computation. No replay certificate: "+str(exc))
        except (ValueError,SyntaxError) as exc:
            parser.error(str(exc))
