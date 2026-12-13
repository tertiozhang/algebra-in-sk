"""Select the dual SK evaluator. Importing never builds or downloads code."""
import importlib.util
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
    raise RuntimeError("Unknown: partition budget exhausted")


MODE = os.environ.get("SK_ENGINE","auto")
if MODE not in ("auto", "python", "native"):
    raise ValueError("SK_ENGINE must be auto, python or native")
native = None if MODE == "python" else _native()
if MODE == "native" and native is None:
    raise ImportError("Run make -C native python with the same PYTHON interpreter")


def reduce_both(t, budget=500000):
    if budget < 0:
        raise ValueError("negative SK budget")
    if native is None:
        return reference(t,budget)
    return native.reduce(t,budget)


def _batch(terms, definitions, backend, workers, return_info):
    if native is None:
        raise RuntimeError("Build the native module for batched Boolean probes")
    if backend not in ("auto", "cpu", "metal"):
        raise ValueError("backend must be auto, cpu or metal")
    if workers and backend == "metal":
        raise ValueError("workers controls CPU execution only")
    device = None if backend == "auto" else backend == "metal"
    return native.tables(terms, workers, device, definitions, return_info)


def boolean_tables(terms, *, backend="auto", workers=0, return_info=False, metal=None):
    """Ordered (label, contractions) pairs for closed lowercase SK terms.

    Each of 00, 01, 10, 11 gets 64 steps. Stop at the first stuck ('-') or
    unknown ('?') observation. A positive worker count selects CPU. Explicit
    metal=True/False is kept for callers of the original native API.
    """
    if metal is not None:
        if not isinstance(metal, bool) or backend != "auto":
            raise ValueError("use either backend or the legacy metal flag")
        backend = "metal" if metal else "cpu"
    return _batch(terms, None, backend, workers, return_info)


def boolean_grid(templates, definitions, *, backend="auto", workers=0, return_info=False):
    """One row per closed definition of M, one column per SK template.

    Each occurrence of 'M' in a template takes the same value in that row.
    With return_info=True both batch functions return (results, dispatch_info).
    """
    if definitions is None:
        raise TypeError("expected a sequence of definitions")
    return _batch(templates, definitions, backend, workers, return_info)
