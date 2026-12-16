"""Select the dual SK evaluator. Importing never builds or downloads code."""
from dataclasses import dataclass
import importlib.util
from operator import index
import os
from pathlib import Path
from sysconfig import get_config_var

from analyze import next_sk
from transfer.terms import step


def _native():
    path = Path(__file__).resolve().parents[1] / "build" / ("_sknative"+get_config_var("EXT_SUFFIX"))
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("_sknative", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# Only lowercase s and k are operators at this API. Preserve uppercase
# free atoms when passing to the independent, uppercase reference.
_ATOMS = {"s": "S", "k": "K", "S": object(), "K": object()}


def _shadow(t):
    if isinstance(t, str):
        return _ATOMS.get(t,t)
    if not isinstance(t, tuple) or len(t) != 2:
        raise TypeError("expected SK atoms (strings) and pairs")
    return _shadow(t[0]), _shadow(t[1])


def _recursive_reference(t, budget):
    other = _shadow(t)
    for i in range(budget+1):
        u, v = next(next_sk(t), None), step(other)
        if u is None:
            assert v is None and _shadow(t) == other
            return t, i
        assert v is not None
        t, other = u, v
    raise BudgetExhausted(budget)


def _head_normal(t, budget):
    """Iterative left spine. A neutral head needs every argument in order."""
    pending, values, steps = [t], [], 0
    join = object()
    while pending:
        head = pending.pop()
        if head is join:
            right = values.pop()
            values[-1] = values[-1], right
            continue
        args = []
        while True:
            while isinstance(head, tuple):
                head, arg = head
                args.append(arg)
            if head == "k" and len(args) >= 2:
                if steps == budget:
                    return None
                head = args.pop()
                args.pop()
            elif head == "s" and len(args) >= 3:
                if steps == budget:
                    return None
                head, y, z = args.pop(), args.pop(), args.pop()
                args.extend(((y, z), z))
            else:
                values.append(head)
                for arg in args:
                    pending.extend((join, arg))
                break
            steps += 1
    assert len(values) == 1
    return values[0], steps


def _tree_normal(t, budget):
    """Independent preorder walk. Each frame holds the other child."""
    path, steps = [], 0
    while True:
        if isinstance(t, tuple):
            left, z = t
            if isinstance(left, tuple) and left[0] == "k":
                nxt = left[1]
            elif (isinstance(left, tuple) and isinstance(left[0], tuple)
                  and left[0][0] == "s"):
                nxt = (left[0][1], z), (left[1], z)
            else:
                path.append((True, z))
                t = left
                continue
            if steps == budget:
                return None
            t = nxt
            steps += 1
            # Only the first three left ancestors can become new redexes.
            for _ in range(3):
                if not path or not path[-1][0]:
                    break
                t = t, path.pop()[1]
            continue
        while path:
            on_left, sibling = path.pop()
            if on_left:
                path.append((False, t))
                t = sibling
                break
            t = sibling, t
        else:
            return t, steps


def _deep_reference(t, budget):
    """Replay a deep input without recursing, even when comparing results."""
    pending = [t]
    seen = set()
    while pending:
        node = pending.pop()
        if isinstance(node, str):
            continue
        if not isinstance(node, tuple) or len(node) != 2:
            raise TypeError("expected SK atoms (strings) and pairs")
        if id(node) not in seen:
            seen.add(id(node))
            pending.extend(node)
    a, b = _head_normal(t, budget), _tree_normal(t, budget)
    if a is None and b is None:
        raise BudgetExhausted(budget)
    if a is None or b is None or a[1] != b[1]:
        raise AssertionError("Python reducers disagree on termination or cost")
    pairs = [(a[0], b[0])]
    while pairs:
        u, v = pairs.pop()
        if isinstance(u, tuple) and isinstance(v, tuple):
            pairs.extend(zip(u, v))
        elif u != v:
            raise AssertionError("Python reducers disagree on the normal form")
    return a


def reference(t, budget=500000):
    """Keep the original two oracles on ordinary terms. Replay deep terms iteratively."""
    budget = index(budget)
    if budget < 0:
        raise ValueError("negative SK budget")
    try:
        return _recursive_reference(t, budget)
    except RecursionError:
        # The recursive pair may hit its limit during conversion, a rewrite,
        # or final equality. Restart from the immutable input with the same fuel.
        pass
    return _deep_reference(t, budget)


MODE = os.environ.get("SK_ENGINE","auto")
if MODE not in ("auto", "python", "native"):
    raise ValueError("SK_ENGINE must be auto, python or native")
native = None if MODE == "python" else _native()
if MODE == "native" and native is None:
    raise ImportError("Run make -C native python with the same PYTHON interpreter")


class BudgetExhausted(RuntimeError):
    """A strict call did not reach a normal form within the selected budget."""

    def __init__(self, budget):
        self.budget = budget
        super().__init__("Unknown: partition budget exhausted")


@dataclass(frozen=True)
class Reduction:
    status: str
    value: str | tuple | None
    steps: int
    attempts: int
    total_steps: int
    reason: str | None = None
    rules: tuple[str, ...] = ()


def _attempt(t, budget):
    if native is not None:
        # Only a fuel stop maps to None. Invalid input, memory exhaustion
        # and disagreement between the C traversals remain errors.
        return native.reduce(t, budget, True, True)
    try:
        return reference(t, budget)
    except BudgetExhausted:
        return None


def try_reduce(t, budget=500000, *, max_budget=None, shortcuts=False):
    """Return a normal form or an explicit unknown. Retry at most once.

    With shortcuts=True, plan guarded replacements before starting the engine.
    rules lists applied IDs. All step counts refer to the selected SK term.
    steps describes the final attempt. total_steps includes the first attempt
    when restarting with a larger limit. Neither doubles the verification cost.
    """
    budget = index(budget)
    cap = budget if max_budget is None else index(max_budget)
    if not 0 <= budget <= cap:
        raise ValueError("expected 0 <= budget <= max_budget")
    rules = ()
    if shortcuts:
        from shortcut_rules import optimize
        t, rules = optimize(t)
    result = _attempt(t, budget)
    spent, attempts = 0, 1
    if result is None and cap > budget:
        spent, attempts = budget, 2
        result = _attempt(t, cap)
    if result is None:
        return Reduction("unknown", None, cap, attempts, spent + cap, "budget", rules)
    value, steps = result
    return Reduction("ok", value, steps, attempts, spent + steps, rules=rules)


def reduce_both(t, budget=500000, *, max_budget=None, shortcuts=False):
    """Strict compatibility API. Unknowns cannot pass as normal forms."""
    if max_budget is None and not shortcuts:
        budget = index(budget)
        if budget < 0:
            raise ValueError("negative SK budget")
        result = _attempt(t, budget)
        if result is None:
            raise BudgetExhausted(budget)
        return result
    result = try_reduce(t, budget, max_budget=max_budget, shortcuts=shortcuts)
    if result.status == "unknown":
        raise BudgetExhausted(result.steps)
    return result.value, result.steps


def _batch(terms, definitions, backend, workers, return_info, max_budget):
    if native is None:
        raise RuntimeError("Build the native module for batched Boolean probes")
    if backend not in ("auto", "cpu", "metal"):
        raise ValueError("backend must be auto, cpu or metal")
    if workers and backend == "metal":
        raise ValueError("workers controls CPU execution only")
    device = None if backend == "auto" else backend == "metal"
    return native.tables(terms, workers, device, definitions, return_info, max_budget)


def boolean_tables(terms, *, backend="auto", workers=0, return_info=False, metal=None,
                   max_budget=64):
    """Ordered (label, contractions) pairs for closed lowercase SK terms.

    Each of 00, 01, 10, 11 starts with 64 steps. A higher max_budget retries
    only undecided cells on the CPU. Stop at the first stuck ('-') or
    unknown ('?') observation. A positive worker count selects CPU. Explicit
    metal=True/False is kept for callers of the original native API.
    """
    if metal is not None:
        if not isinstance(metal, bool) or backend != "auto":
            raise ValueError("use either backend or the legacy metal flag")
        backend = "metal" if metal else "cpu"
    return _batch(terms, None, backend, workers, return_info, max_budget)


def boolean_grid(templates, definitions, *, backend="auto", workers=0,
                 return_info=False, max_budget=64):
    """One row per closed definition of M, one column per SK template.

    Each occurrence of 'M' in a template takes the same value in that row.
    With return_info=True both batch functions return (results, dispatch_info).
    """
    if definitions is None:
        raise TypeError("expected a sequence of definitions")
    return _batch(templates, definitions, backend, workers, return_info, max_budget)
