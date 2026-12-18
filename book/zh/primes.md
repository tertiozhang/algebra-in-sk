# 素数实验课 · 一个数字可以忘掉多少信息？

[English](../en/primes.md) · [全书](README.md) · [自然数](natural-numbers.md)

准备两张卡片，背面分别写 5 和 24。正面按同一条规则填。把背面的数和它的下一个数相乘，然后把出现过的素数各写一次。

| 背面 | 乘积 | 正面 |
|---:|---|---|
| 5 | $5\times6=2\times3\times5$ | 2、3、5 |
| 24 | $24\times25=2^3\times3\times5^2$ | 2、3、5 |

把卡片翻到正面。现在怎么知道哪一张背后是素数？只问一句就能分开这两张。**5 出现了奇数次还是偶数次？**

这里的 5 可以有三种身份。它是卡片背后的数，是正面的一项，也可以指令我们检查某一个位置。沿着这三种用法试下去。

## 第一站 · 改变保留的信息

[用一盏灯报告每个素数](natural-numbers.md#prime-colors) · [动手改规则](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-colors)

先让每个素数只亮灯或灭灯。每盏灯都能根据自己出现的次数采用不同规则。若背面的数在 1 到 1,088 之间，有办法让素数和非素数的灯光图案全部分开。把范围再加一，任何这样的规则都会撞车。

[每个素数有三种状态](natural-numbers.md#prime-streams) · [试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-streams)

把「没有」「出现奇数次」「出现正偶数次」分开。这样甚至能找回原数，且不必限制它有多大。这里用了历史上的 Størmer 引理。[还原证明](../../research/prime_decode.md)

## 第二站 · 让算式自己提问

[七个可能的背面](natural-numbers.md#prime-questions) · [回答三个问题](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-questions)

正面写着 2、3、5、7。依次试「奇、偶、奇」，看看哪一步提到了 7。重来一次，第一步就答「偶」，比较接下来的问题。这个例子中，提前列好所有问题最少要四个，边问边决定只要三个。换成只判断是否为素数，答案会怎样？

## 第三站 · 区分两张卡，还是判断素数？

[五个问题和 78,498 个问题](natural-numbers.md#prime-branches) · [找第一次失效](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-branches)

现在按下标 k 每次造两张卡，目标是让同一对的答案不同。试 6、42、5334。只要允许提问 2，就能一次处理所有奇下标。把 2 从可问名单里拿走，代价怎样变化？这一节不需要知道背面是不是素数。

[素数的合数同伴](natural-numbers.md#prime-partners) · [完整名单](../../research/prime_partners.md)

再回到判素。给定完整正面，事先固定七个问题，就能识别背面的数是否属于一百万以内的素数。这里背面的数可以超过一百万。请找出为什么 65,537 这个问题不能省掉。

## 第四站 · 把素数当作操作

[32 种记忆](natural-numbers.md#prime-memory) · [用 SK 做乘法](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory)

回到第三站的五个问题，专门研究它们会在什么下标一起失效。把下标拆成一串素因子。点 ×337、×5、×3。乘积每次都变，开关状态却可能不变。尝试解释为什么 1 和 5 此时可以当作一样，加入加法后却必须分开。

再试试 2 和 3。碰见其中任意一个就记一次，记满两次就停。想一想，2 和 3 此时有相同的记录，分别加一以后呢？[从 3 种记录到 36 种](natural-numbers.md#prime-successor)

最后再比较两种程序。它们都能把 $K$ 和 $S\,K$ 互换。

```text
A = S S (K (K K))
T = S A S
U = S A (K (S K))
```

T 短了两个符号，连用 20 次再看结果，按最左最外顺序却要多做 11,133 步。[用两个分支推导步数](../../research/prime_flip_cost.md)

<a id="four-positions"></a>

## 第五站 · 四个位置能把素数和它的同伴分开吗？

```text
I  = S K K
H₀ = I
H₁ = K H₀
H₂ = K H₁
H₃ = K H₂

Stay x = I x
One  x = x H₃
Two  x = x H₃ H₃

H₃ H₃ → H₂
H₂ H₃ → H₁
H₁ H₃ → H₀
H₀ H₃ →* H₃
```

从 H₃ 出发，按上面走过的顺序给四个位置标上 0、1、2、3。选一个数 n，把 n(n + 1) 拆成素因子。每碰到 2 就用 Two，碰到 11 就用 Stay，碰到其它素数就用 One。[自己转一圈](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-checksum)。

* 选 5，得到 30。素因子是 2、3、5。一共走 2 + 1 + 1 格，回到 0。
* 选 80，得到 6,480。素因子是四个 2、四个 3 和一个 5。一共走 8 + 4 + 1 格，停在 1。

两边出现的素数名单完全相同。转盘把它们分开了。保留**不重复的素数名单和最后停下的位置**，再去对照表中找有没有哪个素数同时符合这两条。这样足以判断 n 是不是两百万以内的素数，哪怕 n 本身很大。单看转盘做不到。

再试试下拉菜单里的 Counterexample。较长的名单里多了 38 个 2，还各多了一个 17、241、433、38,737。恰好多走 80 格，整整 20 圈，停在了同一个位置。[为什么三态不够，以及四态规则在哪个例子上失效](../../research/prime_checksum.md)

---

**读结果时记住两件事。** 每一站先说清楚已经拿到了哪些信息，再问哪些计算可以省略。规律和上下界由外部数学推理证明。程序负责搜索、核对有限范围和重放 SK 表达式。素因子名单作为输入的实验都要另付获得名单的成本。
