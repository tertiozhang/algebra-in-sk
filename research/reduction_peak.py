"""Exact minimum peak for one closed term, counting leaves in unshared SK trees."""
from analyze import next_sk
from sk_engine import try_reduce


A = ("s", ("s", "s"))
START = (((A, "s"), (A, "k")), "k")
GOAL = ("k", ("k", "k"))


def leaves(term):
    if isinstance(term, str):
        return 1
    return leaves(term[0]) + leaves(term[1])


def path(term, *, smallest):
    """Preorder breaks ties. Choosing a smallest successor is a local heuristic."""
    sizes = [leaves(term)]
    for _ in range(249):
        moves = list(next_sk(term))
        if not moves:
            assert term == GOAL
            peak = max(sizes)
            return len(sizes) - 1, peak, sizes.index(peak)
        term = min(moves, key=leaves) if smallest else moves[0]
        sizes.append(leaves(term))
    raise AssertionError("Expected this particular path to terminate by step 248")


def below_peak(start, cap):
    """Exhaust the finite graph under cap. No step limit or strategy restriction."""
    assert leaves(start) <= cap
    seen = {start}
    pending = [start]
    exits = 0
    while pending:
        term = pending.pop()
        moves = list(next_sk(term))
        # Check before filtering. An exit over the cap is still a redex.
        if not moves:
            raise AssertionError(f"Reached a normal form under cap {cap}")
        for nxt in moves:
            if leaves(nxt) > cap:
                exits += 1
            elif nxt not in seen:
                seen.add(nxt)
                pending.append(nxt)
    return len(seen), exits


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the replay")
    assert leaves(START) == 9 and leaves(GOAL) == 3
    normal = path(START, smallest=False)
    greedy = path(START, smallest=True)
    assert normal == (248, 586, 104)
    assert greedy == (64, 49, 23)
    check = try_reduce(START, 64, max_budget=256)
    assert (check.status, check.value, check.attempts, check.steps) == ("ok", GOAL, 2, normal[0])
    states, exits = below_peak(START, greedy[1] - 1)
    assert (states, exits) == (5552, 7734)
    print("steps, peak leaves, first peak step:", normal, greedy)
    print("states below peak:", states, "over-cap moves:", exits)
    print("minimum peak:", greedy[1])
