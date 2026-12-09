"""三个不同问题：方程是否有解、迭代是否成环、直接自应用能否读出值。
在项目根目录运行 python3 -B research/paradox.py。只用标准库。
"""
from itertools import product
from collections import Counter
from analyze import next_sk, parse, replay, step

# (f x y) 表示 ((f x) y)。布尔选择器 T x y = x，F x y = y。
S, K = "s", "k"
T, F, I = K, (S, K), ((S, K), K)


def app(t, *args):
    for arg in args:
        t = (t, arg)
    return t


def rewrite(t, path=""):
    """在给定位置使用一条普通 SK 规则，0 为左子树，1 为右子树。"""
    if path:
        a, b = t
        return (rewrite(a, path[1:]), b) if path[0] == "0" else (a, rewrite(b, path[1:]))
    left, z = t
    head, y = left
    if head == K:
        return y
    assert head[0] == S
    return ((head[1], z), (y, z))


def diagonal():
    # D x → x x F T。以下每个位置都在同一个初始 D D 子树内。
    d = app(S, app(S, app(S, I, I), (K, F)), (K, T))
    term = (d, d)
    # 先展开两层 S，消去两个常量 K，再展开 S I I，化简两个 I。
    paths = ["", "0", "1", "01", "00", "000", "000", "001", "001"]
    for path in paths:
        nxt = rewrite(term, path)
        assert nxt in next_sk(term)
        term = nxt
    assert term == app((d, d), F, T)
    # 在新项最左侧的 D D 上可以逐步重放同一组规则。
    for path in paths:
        term = rewrite(term, "00" + path)
    assert term == app((d, d), F, T, F, T)
    print(f"直接自指    D D →* (D D) F T →* (D D) F T F T，每轮 {len(paths)} 步")


def two_ors():
    # 使用搜索实验中基础组和加入 SKK 组的首个 OR。对照只需两项，均展开成 SK。
    from reuse.check import table, parse as parse_compact
    from pathlib import Path
    rows = Path(__file__).with_name("reuse").joinpath("results.txt").read_text().splitlines()
    hits = {line.split()[1]: line.split()[-1] for line in rows
            if line.startswith("hit ") and line.split()[2] == "7"}
    b, w = [hits[key] for key in ("base", "((SK)K)")]
    assert table(parse_compact(b)) == table(parse_compact(w)) == 7
    b, w = parse(b.lower()), parse(w.lower())
    assert w == app(S, I, I)
    assert len(replay((w, w))) == 3
    t = (b, b)
    for _ in range(8):
        op, t = step(t)
        assert op
    assert t == (K, K) and not step(t)[0]
    print("同为 OR    B B 在 8 步后停于 K K，W W 在 3 步后回到原式")


def orbit(f, start):
    visited = []
    while start not in visited:
        visited.append(start)
        start = f[start]
    return visited[visited.index(start):]


def classify(n):
    counts = Counter()
    for f in product(range(n), repeat=n):
        fixed = any(t == x for x, t in enumerate(f))
        cycles = any(len(orbit(f, x)) > 1 for x in range(n))
        counts[fixed, cycles] += 1
    assert counts[False, False] == 0
    assert counts[False, True] == (n - 1)**n
    print(f"{n} 个状态的 {n**n} 种确定性更新    无固定点 {counts[False, True]}，"
          f"固定点与非平凡环共存 {counts[True, True]}，只收敛到固定点 {counts[True, False]}")


def tick():
    # NOT b = b F T。先给初值，下一拍只读上一拍已经确定的布尔量。
    def negate(b):
        term = app(b, F, T)
        for _ in range(4):
            if term in (T, F):
                return term
            term = next(next_sk(term))
        raise AssertionError("no Boolean result")
    assert negate(T) == F and negate(F) == T
    value = F
    out = []
    for _ in range(7):
        out.append(int(value == T))
        value = negate(value)
    print("带初值修订 ", out)
    a = parse("((s s) k)")
    assert len(replay(app(a, a, a))) == 3
    print("原项目的 A A A    表达式周期 3，不指定读出规则就没有布尔输出")
    for mode in ("同步", "先更新 p", "先更新 q"):
        p, q = F, F
        states = ["00"]
        for _ in range(4):
            if mode == "同步":
                p, q = negate(q), negate(p)
            elif mode == "先更新 p":
                p = negate(q)
                q = negate(p)
            else:
                q = negate(p)
                p = negate(q)
            states.append(f"{int(p==T)}{int(q==T)}")
        print(mode, " → ".join(states))


if __name__ == "__main__":
    diagonal()
    two_ors()
    tick()
    for n in (2, 4):
        classify(n)
