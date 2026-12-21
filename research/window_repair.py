"""Independent paths recover a prime count despite one incorrect window."""
from itertools import product
from clock_bit import abstract
from natural_numbers import app, numeral
from number_choice import V6, choose
from sk_engine import reduce_both
from window_products import decoder

# Among three results at least two agree. Return x if x=y, otherwise z.
VOTE = abstract("xyz",choose(V6,"x","y","z","x","z"))


def routes(r,i):
    size = r+3
    paths = [(0,j,1) for j in range(3,size-1)]+[(0,2,size-1,1)]
    return [tuple(((u+i)%size,(v+i)%size) for u,v in zip(path,path[1:]))
            for path in paths]


def edges(path):
    return [tuple(sorted(pair)) for pair in path]


def check():
    for r in range(2,51):
        for i in range(r+2):
            paths = routes(r,i)
            used = [e for path in paths for e in edges(path)]
            assert len(used)==len(set(used)) and len(paths)==r
            assert all(2<=b-a<=r+1 for a,b in used)
            assert all(path[0][0]==i and path[-1][1]==i+1 for path in paths)
    plans = [[(decoder(path),edges(path)) for path in routes(3,i)] for i in range(5)]
    calls = peak = 0
    for row in product(range(2),repeat=5):
        correct = {(i,i+w):sum(row[i:i+w]) for w in range(2,5) for i in range(6-w)}
        for bad in correct:
            for replacement in (0,5):
                if correct[bad]==replacement:
                    continue
                data = {key:numeral(replacement if key==bad else v)
                        for key,v in correct.items()}
                for i,plan in enumerate(plans):
                    args = [app(t,*(data[e] for e in es)) for t,es in plan]
                    value,cost = reduce_both(app(VOTE,*args,"f","z"))
                    assert value==("z",("f","z"))[row[i]]
                    peak = max(peak,cost)
                    calls += 1
    print("repair calls, peak",calls,peak)


if __name__=="__main__":
    check()
