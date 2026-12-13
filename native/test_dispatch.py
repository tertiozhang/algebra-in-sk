"""Integration tests for the Python interface, routing, and backend parity."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess
import sys
import unittest

from test_engine import app, I, K, S, oracle, terms
from sk_engine import BudgetExhausted, boolean_grid, boolean_tables, reduce_both, try_reduce

METAL = os.environ.get("SK_TEST_METAL") == "1"
DELTA = app(S, I, I)
OMEGA = DELTA, DELTA


def substitute(t, value):
    if isinstance(t, str):
        return value if t == "M" else t
    return substitute(t[0], value), substitute(t[1], value)


class PythonAPI(unittest.TestCase):
    def test_legacy_and_explicit_modes(self):
        inputs = [K, (S, K), app(S, S, K)]
        want = [("0011", 10), ("0101", 14), ("0001", 23)]
        self.assertEqual(boolean_tables(iter(inputs)), want)
        self.assertEqual(boolean_tables(inputs, metal=False), want)
        self.assertEqual(boolean_tables(inputs, backend="cpu"), want)
        self.assertEqual(reduce_both(app(K, "M", OMEGA), 1), ("M", 1))

    def test_empty_and_limits(self):
        self.assertEqual(boolean_tables([]), [])
        self.assertEqual(boolean_grid([], [K, S]), [[], []])
        self.assertEqual(boolean_grid(["M"], [K]*256), [[("0011",10)]]*256)
        for definitions in ([], [K]*257, ["M"], [("M", S)], ["X"]):
            with self.subTest(definitions=definitions), self.assertRaises(ValueError):
                boolean_grid(["M"], definitions)
        with self.assertRaises(TypeError):
            boolean_grid(["M"], None)
        with self.assertRaises(TypeError):
            boolean_grid([(K,)], [S])

    def test_reject_invalid_inputs(self):
        for opts in (dict(workers=-1), dict(workers=65), dict(backend="gpu"),
                     dict(backend="metal", workers=1), dict(backend="cpu",metal=True)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                boolean_tables([K], **opts)
        with self.assertRaises(ValueError):
            boolean_tables(["M"])
        with self.assertRaises(ValueError):
            boolean_grid(["x"], [S])
        with self.assertRaises(ValueError):
            reduce_both(S, -1)

    def test_grid_against_independent_tree_rewrites(self):
        patterns = list(terms("skM",4))
        definitions = list(terms("sk",3))
        want = [[oracle(substitute(t, d)) for t in patterns] for d in definitions]
        self.assertEqual(sum(map(len,want)), 10362)
        for mode in (["cpu","auto","metal"] if METAL else ["cpu","auto"]):
            with self.subTest(backend=mode):
                self.assertEqual(boolean_grid(iter(patterns),iter(definitions),backend=mode),want)

    def test_deterministic_workers(self):
        inputs = list(terms("sk",6))*4
        one, info = boolean_tables(inputs, workers=1, return_info=True)
        self.assertEqual((info["backend"],info["workers"]),("cpu",1))
        many, info = boolean_tables(inputs, workers=4, return_info=True)
        self.assertEqual(info["workers"],4)
        self.assertEqual(one,many)
        self.assertEqual(one,boolean_tables(inputs))

    def test_concurrent_callers(self):
        def evaluate(i):
            value = [K,S,(S,K),OMEGA][i%4]
            grid = boolean_grid(["M",("M","M")]*513,[value],workers=2)
            self.assertEqual(grid[0],[oracle(value),oracle((value,value))]*513)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(evaluate,range(16)))

    def test_deep_python_reference(self):
        root = Path(__file__).resolve().parents[1]
        script = """
import sys
from natural_numbers import K, app, numeral
from sk_engine import native, reduce_both, try_reduce
assert native is None
limit = sys.getrecursionlimit()
depth = max(20000, limit + 10)
assert reduce_both(app(K,K,numeral(1500)),1) == (K,1)
assert reduce_both(app(K,K,numeral(depth)),1) == (K,1)
t = app("s","a","b",app("s","k","k","K"))
for _ in range(depth):
    t = "S",t
assert try_reduce(t,4).status == "unknown"
r = try_reduce(t,4,max_budget=5)
assert (r.status,r.steps,r.attempts,r.total_steps)==("ok",5,2,9)
v = r.value
for _ in range(depth):
    assert v[0] == "S"
    v = v[1]
assert v == (("a","K"),("b","K"))
t = "x"
for _ in range(depth):
    t = t,"s"
v,steps = reduce_both(t,0)
assert steps == 0
for _ in range(depth):
    assert v[1] == "s"
    v = v[0]
assert v == "x" and sys.getrecursionlimit() == limit
"""
        subprocess.run([sys.executable,"-B","-c",script], cwd=root/"research",
                       env=dict(os.environ,SK_ENGINE="python"),check=True)

    def test_python_reference_without_extension(self):
        root = Path(__file__).resolve().parents[1]
        subprocess.run([sys.executable,"-B","-c",
                        "from sk_engine import native, reduce_both, try_reduce\n"
                        "t=((('s','k'),'k'),'x')\n"
                        "assert try_reduce(t,1).status=='unknown'\n"
                        "assert try_reduce(t,1,max_budget=2).value=='x'\n"
                        "assert native is None\n"
                        "assert reduce_both((('k','S'),'x'),1)==('S',1)\n"
                        "assert reduce_both((('K','S'),'x'),0)[1]==0"],
                       cwd=root/"research",env=dict(os.environ,SK_ENGINE="python"),check=True)


class BudgetSemantics(unittest.TestCase):
    def test_248_step_example(self):
        a = S, (S, S)
        t = app(a, S, (a, K), K)
        expected = (K, (K, K))
        stop = try_reduce(t, 64)
        self.assertEqual((stop.status, stop.reason, stop.value, stop.steps),
                         ("unknown", "budget", None, 64))
        for cap in (247,248,256):
            result = try_reduce(t, 64, max_budget=cap)
            self.assertEqual(result.attempts, 2)
            self.assertEqual(result.steps, min(cap,248))
            self.assertEqual(result.total_steps, 64 + result.steps)
            if cap < 248:
                self.assertEqual(result.status, "unknown")
                with self.assertRaises(BudgetExhausted) as exc:
                    reduce_both(t, 64, max_budget=cap)
                self.assertEqual(exc.exception.budget, cap)
            else:
                self.assertEqual((result.status, result.value), ("ok", expected))
                self.assertEqual(reduce_both(t, 64, max_budget=cap), (expected,248))
        self.assertEqual(try_reduce(t, 248, max_budget=256).attempts, 1)

    def test_no_false_success_or_retry_on_errors(self):
        self.assertEqual(try_reduce(K,0).value,K)
        self.assertEqual(try_reduce((I,"x"),0,max_budget=2).value,"x")
        self.assertEqual(try_reduce(OMEGA,1,max_budget=256).status,"unknown")
        with self.assertRaises(ValueError):
            try_reduce(K,2,max_budget=1)
        with self.assertRaises(TypeError):
            try_reduce((K,),0,max_budget=2)
        for limit in (63, 1<<22):
            with self.assertRaises(ValueError):
                boolean_tables([S],max_budget=limit)

    def test_final_head_before_budget(self):
        from check_synthesis import upper
        from transfer.terms import BOOL, observe

        def delay(t, n):
            for _ in range(n):
                t = (K,t),K
            return t

        a = S,(S,S)
        t = S,((a,S),a)
        self.assertEqual([observe(upper(t),*BOOL[0],n) for n in (63,64,65)],
                         ["?","-","-"])
        inputs = [t,delay(t,1),delay(K,61),delay(K,62)]
        first = [("-",64),("?",64),("0011",254),("?",64)]
        final = [("-",64),("-",65),("0011",254),("0011",258)]
        for mode in (["cpu","metal"] if METAL else ["cpu"]):
            with self.subTest(backend=mode):
                self.assertEqual(boolean_tables(inputs,backend=mode),first)
                self.assertEqual(boolean_grid(["M"],inputs,backend=mode),[[v] for v in first])
                results,info = boolean_tables(inputs,backend=mode,max_budget=65,
                                              return_info=True)
                self.assertEqual(results,final)
                self.assertEqual((info["budget_replays"],info["budget_decided"],
                                  info["prior_steps"]), (2,2,128))

    def test_retry_only_unknown_cells(self):
        term = "M"
        for _ in range(67):
            term = (K,term),OMEGA
        patterns,defs = [term, "M", S], [K, OMEGA]
        first = boolean_grid(patterns,defs)
        self.assertEqual(first[0][0], ("?",64))
        self.assertEqual(first[0][2], ("-",11))
        for mode in (["cpu","metal"] if METAL else ["cpu"]):
            rows,info = boolean_grid(patterns,defs,backend=mode,
                                     max_budget=256,return_info=True)
            self.assertEqual(rows, [[oracle(substitute(t,d),256) for t in patterns]
                                    for d in defs])
            self.assertEqual(rows[0][0], ("0011",278))
            self.assertEqual(rows[1][1], ("?",256))
            self.assertEqual((info["budget_replays"],info["budget_decided"],
                              info["prior_steps"]), (3,1,192))
            self.assertEqual(boolean_tables([OMEGA,K],backend=mode,max_budget=129),
                             [("?",129),("0011",10)])

    def test_undecided_equations_are_not_refutations(self):
        from synthesize import check_law, solve
        eq = (I,"x"), "x"
        self.assertEqual(check_law(eq,{},1),("unknown",None))
        status,certificate = check_law(eq,{},1,max_fuel=2)
        self.assertEqual(status, "proved")
        self.assertEqual(certificate[0][-1], certificate[1][-1])
        self.assertEqual(check_law((S,K),{},0),("refuted",None))
        self.assertEqual(check_law((OMEGA,K),{},8,max_fuel=16),("unknown",None))
        hits,stats,_ = solve("F",["F(x)=x"],bound=1,fuel=1)
        self.assertEqual((hits,stats["unknown"]),([],1))
        hits,stats,_ = solve("F",["F(x)=x"],bound=1,fuel=1,max_fuel=2)
        self.assertEqual((hits,stats["unknown"]),([{"F":I}],0))
        self.assertEqual(stats["tested"],sum(stats[k] for k in ("proved","refuted","unknown")))


class Scheduling(unittest.TestCase):
    def test_small_and_large(self):
        result, info = boolean_tables([K], return_info=True)
        self.assertEqual((info["reason"],info["workers"],info["samples"]),("small",1,0))
        self.assertEqual(result,[("0011",10)])
        matrix, info = boolean_grid(["M"]*32768, [K]*16, return_info=True)
        self.assertEqual((info["backend"], info["reason"]),("cpu","cpu_cost"))
        self.assertEqual(info["estimated_steps"],5242880)
        self.assertEqual(matrix,[[("0011",10)]*32768]*16)

    def test_deep_spine_avoids_gpu(self):
        spine = K
        for _ in range(80):
            spine = spine, K
        values, info = boolean_tables([spine]*4096, return_info=True)
        self.assertEqual((info["backend"],info["reason"]),("cpu","stack"))
        self.assertEqual(info["sample_overflows"],info["samples"])
        self.assertEqual(values, [oracle(spine)]*4096)

    @unittest.skipUnless(METAL,"requires Metal")
    def test_auto_metal_and_overflow_replay(self):
        # One outlier outside the sampled columns must replay with the same M.
        spine = "M"
        for _ in range(80):
            spine = spine, K
        patterns = [spine]+["M"]*32767
        definitions = [OMEGA]*15+[K]
        # 970 sampled contractions per column. Cross the 32M cost threshold.
        _, info = boolean_grid(patterns,definitions,return_info=True)
        self.assertEqual((info["backend"], info["estimated_steps"]),("cpu",31784960))
        patterns.extend(["M"]*2048)
        grid, info = boolean_grid(patterns,definitions,return_info=True)
        self.assertEqual((info["backend"],info["retries"]),("metal",16))
        for row,value in zip(grid,definitions):
            self.assertEqual(row,[oracle(substitute(spine,value))]+[oracle(value)]*(len(patterns)-1))
        self.assertEqual(boolean_tables([S,K],metal=True),boolean_tables([S,K],backend="cpu"))


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions must be enabled")
    unittest.main(verbosity=2)
