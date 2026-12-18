"""Rotate a word by one place. Compare a fastest literal proof with a shared proof."""
import argparse
from itertools import product
from math import comb

from clock_bit import leaves
from natural_numbers import I, app, numeral
from sk_engine import reduce_both
from sk_proof_compile import compile_list, join, numeric, one, read, repeat
from sk_proof_cost import SHORT_ZERO, frontier, program, proof


def rotate_program(k):
    """A closed proof for every rotation of length 2**k+1, independent of letters."""
    n = 2**k
    count = numeric(n,(numeral(k),numeral(2)))
    assert count.work==21*n//2-12
    run = repeat(n,count,one(numeric(1,I)))
    p = join(run,one(numeric(0,SHORT_ZERO)))
    assert p.work==33*n//2+3
    assert p.size==leaves(p.term)==5*k+30
    assert read(p.term,(1,)*n+(0,))==p.work
    return p


def expression(s):
    # Balance syntax only. The two lists keep their original left-to-right order.
    if len(s)==1:
        return s[0]
    j = len(s)//2
    return "("+expression(s[:j])+"+"+expression(s[j:])+")"


def trial(word,shared,*,compress=False):
    n = len(word)
    greedy,_ = frontier(word+"x","x"+word)
    assert greedy==tuple(int(c=="y") for c in word)+(0,)
    size,t = program(expression(word+"x"),expression("x"+word))

    def verify(term):
        out,steps = reduce_both(app(t,term,"yes","no"),5000000)
        assert out=="yes"
        return steps

    base = verify(proof(greedy,False))
    alt = verify(shared.term)
    assert alt-base==(79+size)*word.count("x")-9*n//2-22
    if compress:
        smallest = compile_list(greedy)[0]
        assert read(smallest.term,greedy)==smallest.work
        assert verify(smallest.term)==base-(19*(n+1)+3+3+3*word.count("x")+2*word.count("y"))+smallest.work
        return smallest.size
    return base,alt


def audit():
    for k in range(1,11):
        n = 2**k
        p = rotate_program(k)
        word = "xy"*(n//2)
        print(n,p.size,*trial(word,p),flush=True)
    for k in (1,2,3):
        p = rotate_program(k)
        for word in product("xy",repeat=2**k):
            trial("".join(word),p,compress=True)


def sweep():
    """All balanced 16-letter inputs, with fresh verification of each program."""
    n = 16
    p = rotate_program(4)
    winners = count = total = 0
    worst = (0,"")
    for letters in product("xy",repeat=n):
        if letters.count("y")!=n//2:
            continue
        word = "".join(letters)
        length = trial(word,p,compress=True)
        count += 1
        total += length
        winners += p.size<length
        worst = max(worst,(length,word))
        if count%2000==0:
            print(count,winners,total,worst,flush=True)
    assert count==comb(n,n//2)
    print(count,winners,total,worst,flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--balanced",action="store_true")
    args = parser.parse_args()
    audit()
    if args.balanced:
        sweep()
