[中文目录](README.md) · [English](../en/natural-numbers.md) · [动手演算](https://tertiozhang.github.io/algebra-in-sk/#numbers)

# 从自然数开始

把手指放在纸上的一点，叫它 `x`。把“往右走一格”这个动作叫作 `f`。现在读下面三行，从最里面的 `x` 开始，每遇到一个 `f` 就走一格。

```text
0 f x →* x
1 f x →* f x
2 f x →* f (f x)
```

把动作换成“拍一下手”，次数仍然一样。**在这种表示里，一个自然数告诉你把同一个动作重复多少次。** 这叫丘奇数。这里从零开始计数。

## 每个符号都能展开

`u v` 表示把 `v` 交给 `u`。`u v w` 就是 `(u v) w`。`:=` 给右边的式子起个短名字。`→` 走一步，`→*` 走零步或多步。基础规则只有两条。

```text
K a b   → a
S a b c → a c (b c)
```

字母 `a`、`b`、`c` 是可以换成任何表达式的位置。下面左列给出定义，右列展示把输入交进去会发生什么。

| 符号的定义 | 给它输入 |
| --- | --- |
| `I := S K K` | `I x →* x`，原样交回 |
| `B := S (K S) K` | `B g h x →* g (h x)`，先做 h 再做 g |
| `N := S B` | `N n f x →* f (n f x)`，多做一次 |
| `A := B S (B B)` | `A m n f x →* m f (n f x)`，把两批动作接起来 |

```text
0 := K I      1 := I      2 := N 1      3 := N 2      …
m + n := A m n            m × n := B m n
```

例如 `2` 全部展开是 `S (S (K S) K) (S K K)`。读数时再给它 `f` 和 `x`。我们先来核对最短的几步。

```text
S K K x → K x (K x) → x
0 f x   = K I f x → I x →* x
1 f x   = I f x →* f x
N 0 f x →* f (0 f x) →* f x
```

为什么 `N 0` 和 `I` 都可以表示一？保留两个不同的占位符 `f` 和 `x`，只按 S、K 规则化简。如果两边都得到相同层数的 `f` 包着 `x`，我们就把它们读成同一个自然数。这里的两个写法都恰好有一层。

## 用同一对数做两道题

```text
2 + 3 := A 2 3
A 2 3 f x →* 2 f (3 f x)
          →* 2 f (f (f (f x)))
          →* f (f (f (f (f x))))

2 × 3 := B 2 3
B 2 3 f x →* 2 (3 f) x
          →* 3 f (3 f x)
          →* f (f (f (f (f (f x)))))
```

第一题先走三格，再走两格，得到五。第二题把“走三格”当作一个新动作，做两遍，得到六。**同一个 `B`，用来组合动作时叫复合，用在这两个数上就给出乘法。**

## 为什么换别的数也可以

<details>
<summary>展开后继、加法和乘法的推导</summary>

```text
B g h x →* S (K g) h x →* g (h x)

N n f x →* B f (n f) x →* f (n f x)

A m n f x →* S (B B m) n f x
          →* B B m f (n f) x
          →* B (m f) (n f) x
          →* m f (n f x)

B m n f x →* m (n f) x
```

`m` 和 `n` 在推导中始终没有换成具体的数。零给出零层，每用一次 `N` 就多一层，因此每个有限的自然数都有这样的写法。若 `m` 和 `n` 分别表示两种次数，`m f (n f x)` 把两批次数相加，`m (n f) x` 把一批 n 次重复 m 遍。任一批为零时也适用。

</details>

[到交互页试试](https://tertiozhang.github.io/algebra-in-sk/#numbers)把第二个数换成零。加法和乘法各留下几层 `f`？页面为了便于手动核对，输入只列出 0 到 5。点开 “Expand into S and K” 可以逐步检查。

[接着读第八课](08-counting.md)，把一个数交给另一个数。那一课用括号抽象写出另一种加法，两种写法都能得到 `m f (n f x)`。
