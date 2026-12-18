"""Compile integer-valued polynomials to addition-only SK counting cells."""
import argparse
from dataclasses import dataclass
from itertools import product
from math import comb

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, NEXT, PLUS, app, numeral
from partitions import number, reduce_both


def differences(samples):
    """The input specifies the unique polynomial of degree < len(samples)."""
    row = tuple(samples)
    if not row or any(type(x) is not int for x in row):
        raise ValueError("expected a nonempty list of integer samples")
    out = []
    while row:
        out.append(row[0])
        row = tuple(y-x for x,y in zip(row,row[1:]))
    while len(out)>1 and out[-1]==0:
        out.pop()
    return tuple(out)


def advance(row):
    return tuple(x+y for x,y in zip(row,row[1:]))+row[-1:]


def lower_bound(coeff):
    """State bound from the two highest binomial coefficients."""
    if len(coeff)==1:
        return 1
    return len(coeff)+max(0,-(coeff[-2]//coeff[-1]))


@dataclass(frozen=True)
class Plan:
    prefix: tuple
    tail: tuple

    @property
    def seed(self):
        return self.prefix+self.tail

    def step(self,values):
        s = len(self.prefix)
        return values[1:s+1]+advance(values[s:])

    def program(self):
        # Run n h applies reader h to the complete state after n ticks.
        names = [f"x{i}" for i in range(len(self.seed))]
        s = len(self.prefix)
        args = names[1:s+1]+[app(PLUS,x,y) for x,y in zip(names[s:],names[s+1:])]
        return compile_cells(self.seed,names,args+names[-1:])


def constant(n):
    """Keep large seed terms shallow by composing doublings."""
    if n<=32:
        return numeral(n)
    twice = app(B,numeral(2),constant(n//2))
    return (NEXT,twice) if n%2 else twice


def compile_cells(seed,names,args):
    tick = abstract(["h"]+names,app("h",*args))
    run = abstract("nh",app("n",tick,"h",*map(constant,seed)))
    return run,tuple(abstract(names,x) for x in names)


def alternating(d):
    if d<2 or d%2:
        raise ValueError("positive even degree required")
    return tuple(1-i%2 for i in range(d+1))


def feedback(d,*,distributed=False):
    """Feed in 2^d copies at once or double at each of d links."""
    alternating(d)
    names = [f"x{i}" for i in range(d+2)]
    if distributed:
        args = [names[1]]
        for x,y in zip([names[0]]+names[2:-1],names[2:]):
            args.append(app(PLUS,x,app(B,numeral(2),y)))
    else:
        power = (numeral(d),numeral(2))
        args = [names[1],app(PLUS,names[0],app(B,power,names[2]))]
        args += [app(PLUS,x,y) for x,y in zip(names[2:],names[3:])]
    return compile_cells((1,)+(0,)*d+(1,),names,args+names[-1:])


def plan(samples):
    row = differences(samples)
    if row[-1]<0:
        raise ValueError("negative leading coefficient")
    prefix = []
    while min(row)<0:
        if row[0]<0:
            raise ValueError(f"negative value at {len(prefix)}")
        prefix.append(row[0])
        row = advance(row)
    return Plan(tuple(prefix),row)


def observe(program,n,i=0,budget=500000):
    run,readers = program
    out,steps = reduce_both(app(run,numeral(n),readers[i],"f","x"),budget)
    return number(out),steps


EXAMPLES = ((6,3,1),(1,2,4),(5,2,1),(21,15,10))


def terms():
    def sk(t):
        return fmt(t).upper()
    result = []
    for samples in EXAMPLES+(alternating(4),):
        run,readers = plan(samples).program()
        item = dict(samples=samples,run=sk(run),readers=list(map(sk,readers)))
        if len(samples)==5:
            run,readers = feedback(4)
            item["cycle"] = dict(run=sk(run),readers=list(map(sk,readers)))
        result.append(item)
    return result

def evaluate(coeff,n):
    return sum(c*comb(n,j) for j,c in enumerate(coeff))


def check_quadratics(limit):
    passed = rejected = 0
    for samples in product(range(limit+1),repeat=3):
        x,y,z = samples
        b,a = y-x,z-2*y+x
        if a<=0:
            continue
        # A quadratic's first difference is nonnegative by step limit.
        expected = [x+b*n+a*n*(n-1)//2 for n in range(limit+4)]
        try:
            machine = plan(samples)
        except ValueError:
            assert min(expected)<0
            rejected += 1
            continue
        assert min(expected)>=0
        assert len(machine.seed)==lower_bound((x,b,a))
        state = machine.seed
        for value in expected:
            assert state[0]==value and min(state)>=0
            state = machine.step(state)
        passed += 1
    print("Quadratic triples, valid and rejected",passed,rejected)


def check_cycles(last):
    for d in range(2,last+1,2):
        samples = alternating(d)
        coeff = differences(samples)
        assert coeff==(1,)+tuple((-1)**k*2**(k-1) for k in range(1,d+1))
        chain = plan(samples)
        assert len(chain.seed)==2*d and lower_bound(coeff)==d+2
        state = chain.seed
        loop = (1,)+(0,)*d+(1,)
        for n in range(3*d+1):
            assert state[0]==loop[0]==evaluate(coeff,n)
            assert loop[2:]==tuple(comb(n,j) for j in reversed(range(d)))
            state = chain.step(state)
            loop = (loop[1],loop[0]+2**d*loop[2])+advance(loop[2:])
    print("All even degrees through",last)


def check_sk(full):
    cells = peak = 0
    for xs in EXAMPLES+(alternating(4),):
        machine = plan(xs)
        code = machine.program()
        state = machine.seed
        for n in range(13):
            for i,x in enumerate(state):
                value,cost = observe(code,n,i)
                assert value==x
                cells += 1
                peak = max(peak,cost)
            state = machine.step(state)
    print("SK one-way cell observations",cells,"peak",peak)
    for d in ((2,4,6,8) if full else (2,4)):
        code = feedback(d)
        light = feedback(d,distributed=True)
        chain = plan(alternating(d)).program()
        coeff = differences(alternating(d))
        last = 12 if d<=4 else d+1
        for n in range(last+1):
            target = evaluate(coeff,n)
            count,s = observe(chain,n)
            value,t = observe(code,n,budget=2000000)
            scaled,u = observe(light,n,budget=2000000)
            assert count==target==value==scaled
            if d<=4:
                tail = [evaluate(coeff,n+1)]+[comb(n,j) for j in reversed(range(d))]
                for i,x in enumerate(tail,1):
                    assert observe(code,n,i)[0]==x
        print("Degree, step, output, chain, feedback, distributed",d,last,target,s,t,u)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="increase arithmetic and SK bounds")
    args = parser.parse_args()
    for bad in [(),(-1,),(3,2,1),(1,0,0,-1),(6,3,1,0,-1)]:
        try:
            plan(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    check_quadratics(32 if args.full else 12)
    check_cycles(60 if args.full else 16)
    check_sk(args.full)
