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
    return _shadow(t[0]), _shadow(t[1])


def reference(t, budget=500000):
    """Original dual traversal. Kept independent of the C implementations."""
    other = _shadow(t)
    for i in range(budget+1):
        u, v = next(next_sk(t), None), step(other)
        if u is None:
            assert v is None and _shadow(t) == other
            return t, i
        assert v is not None
        t, other = u, v
    raise BudgetExhausted(budget)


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


def _attempt(t, budget):
    if native is not None:
        # Only a fuel stop maps to None. Invalid input, memory exhaustion
        # and disagreement between the C traversals remain errors.
        return native.reduce(t, budget, True, True)
    try:
        return reference(t, budget)
    except BudgetExhausted:
        return None


def try_reduce(t, budget=500000, *, max_budget=None):
    """Return a normal form or an explicit unknown. Retry at most once.

    steps describes the final attempt. total_steps includes the first attempt
    when restarting with a larger limit. Neither doubles the verification cost.
    """
    budget = index(budget)
    cap = budget if max_budget is None else index(max_budget)
    if not 0 <= budget <= cap:
        raise ValueError("expected 0 <= budget <= max_budget")
    result = _attempt(t, budget)
    spent, attempts = 0, 1
    if result is None and cap > budget:
        spent, attempts = budget, 2
        result = _attempt(t, cap)
    if result is None:
        return Reduction("unknown", None, cap, attempts, spent + cap, "budget")
    value, steps = result
    return Reduction("ok", value, steps, attempts, spent + steps)


def reduce_both(t, budget=500000, *, max_budget=None):
    """Strict compatibility API. Unknowns cannot pass as normal forms."""
    if max_budget is None:
        budget = index(budget)
        if budget < 0:
            raise ValueError("negative SK budget")
        result = _attempt(t, budget)
        if result is None:
            raise BudgetExhausted(budget)
        return result
    result = try_reduce(t, budget, max_budget=max_budget)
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
