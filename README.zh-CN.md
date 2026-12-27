# Algebra in SK · 用 SK 演算子复现和探索数学

[English](README.md) · [研究日志](研究日志.md) · [每日回顾](reviews/README.md) · [实验方法与原始数据](EXPERIMENTS.zh-CN.md)

[计算捷径速查](research/shortcuts.md) · [自动替换与测速](research/shortcut_rules.md) · [按问题查实验、源码与证明](research/methods.md)

## 长期研究纲领

从 S、K 两个基本组合子出发，实验性地重构数学，探索数学对象、运算与规律的产生机制，寻找更简单、更统一的数学知识组织方式，并系统地探索现有数学尚未充分涉足的结构。

<a id="original-idea"></a>

### 原始动机与开放问题

项目发起人的原话

> 明白, 我的原始想法是: 既然SK是图灵完备的, 它的世界里也会出现所有的数学, 包括已经发现的和还没有被发现的.
>
> 既然这样, 我们就在里面把所有的数学构造出来.

把 SK 看成一个可以重新发现数学的世界。只从两条规约规则出发，逐步构造对象、运算和证明，哪些概念会反复出现？哪些取决于[怎样表示和观察对象](book/zh/reading-one.md)？这样长成的知识体系会和今天的数学一样吗？会不会出现一个还没有名字的结构，把几个熟悉的分支联系起来？

“所有的数学”是长期愿景。[图灵完备性](https://arxiv.org/pdf/1507.06944#page=3)保证 SK 可以实现任何可计算过程。例如，给定一个能有效编码、能机械检查证明的形式系统，可以依次生成有限字符串，检查哪些是证明，读出其中的结论。这里可能有尚无人发现的定理。这并不保证能穷举一切数学真理，也不保证每个抽象对象都有单独的有限 SK 表示。

即使可以列出大量定理，[哪些规律值得发现、证明和复用](研究日志.md#proof-reuse)？一条规律能否缩短其他证明、加快计算，或让我们构造出新的运算？这些问题各自需要检验。

<a id="substitution"></a>

### 一个猜想，替换 SK 表达式怎样扩展数学？

> 补充一下, 我发现这种数学的扩展, 实际上是通过替换SK表达式造成的

保留上层的组合方式，替换表示对象和运算的子项，哪些关系能延续，哪些规律会新出现？例如固定 `I = S K K`、`D[A] = S A I`，就有 `D[A] x →* A x x`。把自然数加法换成[整数加法](book/zh/natural-numbers.md#允许相减后会发生什么)，再把 n 嵌入为表示 n − 0 的数对，二倍运算就从自然数延伸到了整数。若把加法换成乘法，同一模板给出平方。这是一种类比。

要确认扩展，须说明旧对象如何嵌入，并按约定的相等判据验证旧运算得到保留，例如 `ι(A x y) = A′ (ι x) (ι y)`。替换负责构造新项，规约仍只用 S、K 两条规则。能否给模板[留出空位](research/equation_holes.md)，搜索既保留旧关系又产生新结构的替换？

## 从零开始读

1. 先读[第一课](book/zh/01-reading.md)，用两条规约规则看懂一个式子。[第一册目录和练习](book/zh/README.md)
2. 再读[自然数](book/zh/natural-numbers.md)，展开 `0`、`1` 和加法，试一试[计算器](https://tertiozhang.github.io/algebra-in-sk/#numbers)。`I` 和 `N 0` 都能读作一，为什么无法从其中一个直接化到另一个？
3. 接着做[素数实验](book/zh/primes.md)，看丢掉一部分信息后，还能判断什么。

## 从演算到数学

[项目回顾与方向建议](reviews/2026-12-27-audit.md)给出复现记录和证据边界。可以从四个问题入手。

| 想知道什么 | 从哪里看 |
|---|---|
| 只给出运算规律，能否连同对象一起找到？ | [群的联合搜索](research/joint_groups.py) · [联立方程的占位符搜索](research/equation_holes.md) |
| 把乘法程序也当成输入，能看见什么新差别？ | [同一个二阶群的 62 个实现](reviews/2026-12-27-audit.md#shared-extensions) · [从两种答法到 8,192 种](book/zh/group-operations.md) |
| 从 SK 本身能读出什么规律？ | [两项何时合并](research/sk_choices.md) · [规约步数为什么没有空档](research/step_intervals.md) |
| 证明的哪一部分也能交给 SK？ | [寻找并检查递推证书](research/hidden_proof.md) · [同一份证明的两种长度](research/sk_shared_proof.md) · [选择最少前提并核验](research/sk_premises.md) |

## 专题阅读索引

[两个“一”](book/zh/reading-one.md) · [把等待当成数](book/zh/waiting.md) · [每种可实现的运算](research/waiting_numbers.md) · [七个符号写出无限等待](research/waiting_infinity.md)

[所有有限输入都一样，加上 ∞ 呢？](book/zh/extending-waits.md) · [每种延伸的构造与计数](research/waiting_extensions.md)

[两条规律够用吗？](book/zh/two-laws.md) · [四组最短公理、证明生成与最短性](research/waiting_identities.md)

[把证明也交给 SK](book/zh/two-laws.md#proof-as-input) · [保存哪些引理才值得？](research/sk_equations.md)

[如果再要求结合律呢？](book/zh/which-laws.md) · [两种小结构决定全部等式](research/waiting_theories.md) · [让 SK 求解并直接用反例演算](research/sk_consequence.md)

[让 SK 写出最短的等价规律](book/zh/which-laws.md#write-a-new-law) · [为什么先算出它能把二次代价降到一次](research/sk_law_compression.md)

[让一个程序算出另一个程序](book/zh/compiling-a-splice.md) · [纯 SK 改写](research/splice_compiler.md) · [为什么至少省 37 个符号和 24 步？](research/splice_costs.md)

[用多数认出所有拼接](book/zh/majority-test.md) · [哪些单个 SK 运算能做到？](research/rectangle_tests.md)

[两个对象放在一起，能多算出什么？](book/zh/generating-objects.md) · [任意有限闭包的两套 SK 表示](research/closure_presentations.md)

[配不回素因子，能判断整除吗？](book/zh/primes.md#anonymous-powers) · [三条精确界限和搜出的 SK 判断式](research/anonymous_powers.md)

[擦去素数名称后，能读出什么？](book/zh/primes.md#anonymous-windows) · [恢复界限与最小歧义的唯一性](research/anonymous_windows.md)

[辨认运算时，有一次回答错了](book/zh/primes.md#divisor-noise) · [最少调用次数与证明](research/divisor_noise.md)

[同一行记录，四种后续结果](book/zh/primes.md#four-states) · [多一种指令，要多留多少记忆？](research/four_states.md)

[五个数和一条错记录](book/zh/primes.md#window-repair) · [恢复条件、最短路径和纠错证明](research/window_products.md)

[用两对相邻数认出素数](book/zh/primes.md#successor-tags) · [连大小顺序都可省略的证明](research/successor_tags.md)

[三条记录能找回平方规律吗？](book/zh/primes.md#missing-squares) · [所有最短线性证明的形式](research/missing_squares.md)

[多种因数求和共用一种表示](book/zh/primes.md#prime-cutoffs) · [为什么周期取决于素数个数](research/prime_cutoffs.md)

[每盏灯只问一个邻居](book/zh/primes.md#divisor-chains) · [把因数求和变成独立的链](research/divisor_chains.md)

[擦掉数字，哪张牌是 1？](book/zh/primes.md#power-roots) · [完全幂标记与单位元歧义](research/power_roots.md)

[两张牌都能当 1，借哪张才有用？](book/zh/primes.md#common-paths) · [所有编号共同有效的替换路径](research/common_paths.md)

[乘以 1 为什么能让计算继续？](book/zh/primes.md#product-space) · [局部替换的空间界限](research/product_space.md)

[一次问两个问题](book/zh/primes.md#divisor-batches) · [五次辨认 81 种运算](research/divisor_batches.md)

[6、10、15 的中间点](book/zh/primes.md#divisor-median) · [用一条边辨认整张图上的运算](research/divisor_median.md)

[只看一方能否恢复三方分拆计数？](book/zh/primes.md#split-views) · [一般判据与精度界限](research/split_views.md)

[只记奇偶还能继续算吗？](book/zh/primes.md#split-memory) · [最少需要多少附加信息](research/split_memory.md)

[同一条指令加入和撤销素数幂块](book/zh/primes.md#split-switch) · [哪些步长可以换序？](research/split_switch.md)

[只记奇偶，什么时候会认错？](book/zh/primes.md#split-residues) · [多记一个数，歧义门槛提高到三倍](research/split_residues.md)

[给因子再数一次因子](book/zh/primes.md#divisor-labels) · [最早出现歧义的卡片数](research/divisor_labels.md)

[反复加 1，数会变小吗？](book/zh/primes.md#one-sided-sums) · [只观察一条轨迹就能确定普通加法](research/one_sided_sums.md)

[知道 1 加 2，为什么能算出 1 加 8？](book/zh/primes.md#forced-sums) · [四种必然和式与有限样例的界限](research/forced_sums.md)

[同一个素数多用几次，能看到什么？](book/zh/primes.md#power-marks) · [三种素因子的反例与四种的适用范围](research/power_marks.md)

[看不见素数的名字，怎么知道哪个小？](book/zh/primes.md#abundant-marks) · [因数和标记、有限误标和观察界限](research/abundant_marks.md)

[素数实验课 · 一个数字可以忘掉多少信息？](book/zh/primes.md)　从两张卡片走到乘法、记忆与 SK 程序的代价。

**[从自然数开始](book/zh/natural-numbers.md)** · [打开交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers)　从 `0`、`1`、`2` 的 SK 定义出发，试算后继、加法和乘法，逐步展开每一次规约。再看[判零和前驱](book/zh/natural-numbers.md#把零交给一个数会得到什么)，怎样只用数写出全部 16 种二元真假运算，为什么从 1 退回 0 却要多记一件事。

[比较两个自然数](https://tertiozhang.github.io/algebra-in-sk/#numbers/compare)，可以先减再判零，也可以两边各消去一步。[搜索程序](research/number_order.py)找齐了满足两条配对规则的四个最短 SK 项。

[用一次比较选择结果](https://tertiozhang.github.io/algebra-in-sk/#numbers/choose)。只换左边的终点，就能分出小于、等于和大于。[程序找到的六叶判别式](research/number_choice.py)也能直接判零。

[五能分成一对一对吗？](book/zh/natural-numbers.md#五能分成一对一对吗) 把判零当作翻转，让数字自己决定翻几次。[切换两种写法](https://tertiozhang.github.io/algebra-in-sk/#numbers/parity)，看判奇和判偶每次能省几步。

[先算哪一部分？](book/zh/natural-numbers.md#先算哪一部分) 只让零和一互换，五个符号就够了。[用同一个式子判奇](https://tertiozhang.github.io/algebra-in-sk/#numbers/flip)，看为什么先算里面能省去重复的计算。

[八颗豆子，每三颗一组](book/zh/natural-numbers.md#八颗豆子每三颗一组)。除数决定循环有多长，被除数决定走几步。[试算余数](https://tertiozhang.github.io/algebra-in-sk/#numbers/remainder)，看同一个 `I` 怎样在三种位置中选出二。

[装满了几袋？](book/zh/natural-numbers.md#装满了几袋) 给循环加上圈数，就能[一次取出商和余数](https://tertiozhang.github.io/algebra-in-sk/#numbers/division)。同一个算式也能只交出其中一个数。

[能不能正好分完？](book/zh/natural-numbers.md#能不能正好分完) 只问整除性，可以省去余数表。把一个[永远能再加一的式子](https://tertiozhang.github.io/algebra-in-sk/#numbers/endless)交给它，八颗豆子只需看前九层。

[一次、两次、四次](book/zh/natural-numbers.md#一次两次四次)。用另一种写法给出同样的无限后继，把读取前 d 层的总步数从平方增长降到线性增长。[逐层对比](https://tertiozhang.github.io/algebra-in-sk/#numbers/blocks)，看看为什么到第十层才反超。

[两种六，哪种更快？](book/zh/natural-numbers.md#两种六哪种更快) 完整读数时，`2 × 3` 先到。只问 6 能否整除 1 时，`3 × 2` 先到。[切换问题](https://tertiozhang.github.io/algebra-in-sk/#numbers/sixes)，看搜索时为什么值得保留两种表示。

[两个五，换个底数会怎样？](book/zh/natural-numbers.md#两个五换个底数会怎样) 两种写法读出五都花 32 步。[把底数从二换成三](https://tertiozhang.github.io/algebra-in-sk/#numbers/fives)，看看哪一列改变了胜负。

[同一个三，连续做两次乘方](book/zh/natural-numbers.md#同一个三连续做两次乘方) 用 X 写三，算任何正整数的三次方都比用 Y 快。[再算 2^（2³）](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested)，这次 Y 省了七步。

[做几道题才够？](book/zh/natural-numbers.md#做几道题才够) 对两种指定写法，怎样保证在任意后续正整数算式里完整读数都不变慢？[从两行步数算出有限的比较清单](研究日志.md#L2970)。

[如果只读到第五次呢？](book/zh/natural-numbers.md#如果只读到第五次呢) 同一道题，两边都用 96 步做完。[点选停止位置](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefixes)，看看谁先露出第五个动作。

[只差一步，加一以后会怎样？](book/zh/natural-numbers.md#只差一步加一以后会怎样) 同样在前面加一次后继，一对写法中途的最大差距翻倍，另一对从此可以安全替换。[怎样跳过中间的重复块](研究日志.md#L3144)。

[哪一组解先出现？](book/zh/natural-numbers.md#哪一组解先出现) 把 50 写成两个平方的和。同一个 SK 搜索程序用两种坐标分别找到 (1,7) 和 (5,5)。[换个数试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/squares) · [为什么不会漏解](研究日志.md#L3235)。

[题目变小了，计算就更快吗？](book/zh/natural-numbers.md#题目变小了计算就更快吗) 把 50 的问题交给 25，交换搜索目标才能保留首解。让一个自然数决定把求解程序改写几次。[比较规约成本](https://tertiozhang.github.io/algebra-in-sk/#numbers/descent) · [推导与边界](研究日志.md#L3289)。

[两次减半合成一步](book/zh/natural-numbers.md#两次减半合成一步) 求解器自己判断何时除以四，返回时把两数都加倍。目标是四的正整数次幂时，可以在运行前精确预测步数。[核对预测](https://tertiozhang.github.io/algebra-in-sk/#numbers/quarters) · [逐步推导](研究日志.md#L3349)。

[一个数的哪一部分可以不读？](book/zh/natural-numbers.md#一个数的哪一部分可以不读) 同一个 12,800，逐层加一写出来时，判断有解至少要 63,997 步。保留乘四的记录后，程序用 5,365 步就能回答。[改变指数](https://tertiozhang.github.io/algebra-in-sk/#numbers/factors) · [输入与输出的下界](研究日志.md#L3442)。

[关掉余数八会怎样？](book/zh/natural-numbers.md#关掉余数八会怎样) 同一组解，改动一个余数就能让答案从稳定变成一直交替。[试选 12 个余数](https://tertiozhang.github.io/algebra-in-sk/#numbers/questions) · [4,096 个问题的分类](研究日志.md#L3503)。

[两种搜索什么时候会给出相同答案？](book/zh/natural-numbers.md#两种搜索什么时候会给出相同答案) 只比较 126 道方程，就能判断一个模 12 的余数对问题在所有自然数上是否与选解顺序无关。[涂格子找第一个反例](https://tertiozhang.github.io/algebra-in-sk/#numbers/orders) · [证明与边界](研究日志.md#L3571)。

[同样的余数能回来吗？](book/zh/natural-numbers.md#同样的余数能回来吗) 用一个 SK 动作同时变换两组解。模数 m 为奇数时余数表分成 m 组，偶数时分成 3m/2 组。[试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/pell) · [任意模数的证明](研究日志.md#L3630)。

[两个格子能在同一道题里相遇吗？](book/zh/natural-numbers.md#两个格子能在同一道题里相遇吗) 给定两种选法各自的余数，用最大公约数判断能否构造同一道方程。同组两格最多用两道题就能连起来。[展开例子](https://tertiozhang.github.io/algebra-in-sk/#numbers/stars) · [证明与边界](研究日志.md#L3704)。

[同一步能倒着走吗？](book/zh/natural-numbers.md#同一步能倒着走吗) 换个方式读第二个数，用同一个 SK 动作倒推起点。任何相容的两格都能在 n ≤ 442·(4096m²)⁴ 时同题。[试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/rewind) · [上下界和计数](研究日志.md#L3762)。

[一次没看出来怎么办？](book/zh/natural-numbers.md#一次没看出来怎么办) 用 169 看清短证明何时会漏掉正确答案。固定只看几层平方数，能同时证明两种首解的题目占可解题目的比例趋于零。[多看一层](https://tertiozhang.github.io/algebra-in-sk/#numbers/windows) · [计数和搜索下界](研究日志.md#L3836)。

[能让不可能的数对根本不出现吗？](book/zh/natural-numbers.md#能让不可能的数对根本不出现吗) 换成较小的数和两数之差，输入自己选择网格。保留首解并减少候选，SK 规约步数有时反而上升。[比较路径](https://tertiozhang.github.io/algebra-in-sk/#numbers/grids) · [模数与代价的证明](研究日志.md#L3900)。

[找到一个解就能停吗？](book/zh/natural-numbers.md#找到一个解就能停吗) 从 65 学会跳过整组候选。模 9 时，两种表示都需要 49 张网格，按余数选用只要 37 张。[最少网格与换表示的判据](研究日志.md#L3979)。

[括号会让一次搜索消失吗？](book/zh/natural-numbers.md#括号会让一次搜索消失吗) 同样三个搜索，最后一个换成循环项，只有一种括号仍能给出答案。[把输入留空](https://tertiozhang.github.io/algebra-in-sk/#numbers/brackets) · [从搜索的依赖关系到 Tamari 序](研究日志.md#L4057)。

[两个一样长的 1，放进算式还一样快吗？](book/zh/natural-numbers.md#两个一样长的-1放进算式还一样快吗) 两个 1 都有 40 个符号，单独读都要 79 步。换一个写法，合并 325 的解时省步数的括号就换了边。[切换表示](https://tertiozhang.github.io/algebra-in-sk/#numbers/ties) · [推导与完整搜索](研究日志.md#L4146)。

[至少要乘几](book/zh/natural-numbers.md#至少要乘几) 同一份素因数分解，既能读出 15，又能读出让它成为两平方和的最小正乘数 3。[切换读法](https://tertiozhang.github.io/algebra-in-sk/#numbers/primes) · [全部可行乘数](研究日志.md#L4231)。

[哪些位置能走到](book/zh/natural-numbers.md#哪些位置能走到) 从两个步长算出最大公因数，交换两个读法就能表示后退。[解整数方程](https://tertiozhang.github.io/algebra-in-sk/#numbers/euclid) · [推导与通解](研究日志.md#L4279)。

[如果只能前进](book/zh/natural-numbers.md#如果只能前进) 一个有限 SK 项给出无限多个方程的解数。用 5 和 8 走路，为什么 27 是最后一个缺口？[点选对称位置](https://tertiozhang.github.io/algebra-in-sk/#numbers/forward) · [一般证明](研究日志.md#L4332)。

[两条规则怎么会数出同一个答案](book/zh/natural-numbers.md#两条规则怎么会数出同一个答案) 合并相同的项，拆开偶数项，给奇数分拆与互异分拆配对。[挑一种分拆试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/partitions) · [证明与每组大小](研究日志.md#L4398)。

[有多少对交换了顺序](book/zh/natural-numbers.md#有多少对交换了顺序) 做乘法的 B 也能让交换动作往后移一格。[数交叉点](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutations) · [交换群能保留什么](研究日志.md#L4449)。

[17 怎么把四张牌重新排队？](book/zh/natural-numbers.md#factoradic) 同一个阶乘进制表达式可以读数、取牌、还原。[指定开头三张牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/factoradic) · [一条流能给出哪些极限](research/factoradic.md)

[17 那三位还能读成几分之几？](book/zh/natural-numbers.md#factorial-fraction) 同一组数字给出 11/12，一直输出 1 的项又给出 e−2。[跳读第 51 位](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fraction) · [什么位置开始能跳](research/factorial_fraction.md#jump)

[四颗珠子能串出几种项链](book/zh/natural-numbers.md#四颗珠子能串出几种项链) 最大公因数直接充当指数。[试着转动项链](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklaces) · [精确计数和费马小定理](研究日志.md#L4500)。

[杨辉三角里藏着哪两个因子](book/zh/natural-numbers.md#杨辉三角里藏着哪两个因子) 取第一个非零余数和它的列号。[换一行试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal) · [用旋转证明](研究日志.md#L4563)。

[两只钟什么时候一起响](book/zh/natural-numbers.md#两只钟什么时候一起响) 共同响铃的时刻又是一只钟。把钟变成筛选动作，还能完整取回它。[试着合并时钟](https://tertiozhang.github.io/algebra-in-sk/#numbers/clocks) · [一般证明](研究日志.md#L4615)。

[把一个分数当作程序](book/zh/natural-numbers.md#把一个分数当作程序) 每个正有理数给出唯一的左右走法。只向左或只向右，拼接都实现自然数加法。混合两个方向，顺序就可能改变结果。[试着拼接两条路径](https://tertiozhang.github.io/algebra-in-sk/#numbers/rationals) · [一般证明](研究日志.md#L4685)。

[用有限的程序读出根号二](book/zh/natural-numbers.md#用有限的程序读出根号二) 把 7/5 当作动作，逐轮夹住 √2。把同样的两步从开头移到末尾，极限变成 3 − √2。[改变轮数](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-two) · [搜索与证明](研究日志.md#L4765)。

[根号二乘自己怎样得到精确的二](book/zh/natural-numbers.md#根号二乘自己怎样得到精确的二) 从区间迭代反推乘法，同一个动作从 (1, 0) 出发生成 a² − 2b² = 1 的全部自然数解。[试试两种读法](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-actions) · [推导与证明](研究日志.md#L4860)。

[七还是素数吗](book/zh/natural-numbers.md#七还是素数吗) 在 ℕ[√2] 中，7 不可约却能整除一个乘积而不整除任一因子。[试试九个素数](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-primes) · [完整分类与证明](研究日志.md#L4962)。

[允许相减后会发生什么](book/zh/natural-numbers.md#允许相减后会发生什么) 把构造好的整数乘法再交给同一个 SK 算子。先取差或先加入 √2，连抵消前的四份计数都一致。[动手分解 7](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed) · [推导与证明](研究日志.md#L5070)。

[怎样让每个盒子都装到东西](book/zh/natural-numbers.md#怎样让每个盒子都装到东西) 每做一轮差分，就多要求一个盒子不能为空。相邻相加还能恢复最初的数列。[试着装盒子](https://tertiozhang.github.io/algebra-in-sk/#numbers/boxes) · [推导与证明](研究日志.md#L5163)。

[第几步才是第一次回来](book/zh/natural-numbers.md#第几步才是第一次回来) 按因数反演分离最短周期。两台机器的回归数逐项取大，为什么会推出负的状态数？[查看第六步](https://tertiozhang.github.io/algebra-in-sk/#numbers/periods) · [推导与证明](研究日志.md#L5248)。

[同一个动作做两遍能得到什么](book/zh/natural-numbers.md#同一个动作做两遍能得到什么) 两对交换有两个平方根，给字母换名就能让它们互换。[试试两个根](https://tertiozhang.github.io/algebra-in-sk/#numbers/half-steps) · [推导与证明](研究日志.md#L5333)。

[多一个输入就能排除所有解吗](book/zh/natural-numbers.md#多一个输入就能排除所有解吗) 在 0 到 5 上能用两次相同的动作减三。加上 6 为什么就无解了？[改动输入范围](https://tertiozhang.github.io/algebra-in-sk/#numbers/subtract-steps) · [推导与证明](研究日志.md#L5408)。

[第一步去了哪里](book/zh/natural-numbers.md#missing-step) 看到两步和三步的结果，可能有唯一解、无解，也可能有 41 种动作永远分不清。 [改一格](https://tertiozhang.github.io/algebra-in-sk/#numbers/missing-step) · [判定](research/missing_step.md) · [计数](research/step_counts.md).

[用第一步藏一个自然数](book/zh/natural-numbers.md#step-numerals) 同一套二、三步记录可以藏下全部自然数。读数至多问两次。 [试算 3 + 4](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-numerals) · [构造](research/step_numerals.md) · [最少询问](research/step_probes.md) · [唯一恢复的概率](research/step_series.md) · [不用点名读出支路序号](research/step_forks.md).

[两个会忘事的动作](book/zh/natural-numbers.md#alternating-zeros) 任意一个连做两次都会清空，交替做却能运行程序。[动手试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/alternating-zeros) · [联立求解](research/alternating_zeros.md) · [十二个字母的下界](research/minimal_option.md)

[为什么交换两对反而更省地方](book/zh/natural-numbers.md#mirror-space) [比较四种路线](https://tertiozhang.github.io/algebra-in-sk/#numbers/mirror-space) · [最少状态数](research/eraser_space.md) · [为什么要到十七点才第一次省下位置](research/eraser_saving.md)

[同一个零，同一个前驱](book/zh/natural-numbers.md#tower-numbers) [为什么只有一种能加](research/tower_numbers.md) · [交互消去](https://tertiozhang.github.io/algebra-in-sk/#numbers/identity-words) · [判定和反例生成](research/identity_words.md) · [有限乘法表与全局单位元](research/action_monoids.md)

[给一条不必精确的提示](book/zh/natural-numbers.md#tower-hints) [四个数共用提示 4](https://tertiozhang.github.io/algebra-in-sk/#numbers/tower-hints) · [什么提示足以让 K 层恢复加法](research/tower_hints.md)

[每个素数一盏灯，能认出素数吗？](book/zh/natural-numbers.md#prime-colors) · [自己改一条规则](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-colors) · [为什么恰好到 1089 就不行了](research/prime_colors.md)

[每个素数有三种状态会怎样](book/zh/natural-numbers.md#prime-streams) · [分别判素与还原](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-streams) · [为什么间距恰好只能是 1 和 2](research/prime_decode.md)

[让还没算完的式子提问](book/zh/natural-numbers.md#prime-questions) · [亲自回答](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-questions) · [完整枚举与提问下界](research/prime_questions.md)

[一个素数为什么能省下几万个问题](book/zh/natural-numbers.md#prime-branches) · [亲自试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-branches) · [无限分叉和最短翻转算子](research/prime_branches.md)

[乘积需要记住什么](book/zh/natural-numbers.md#prime-memory) · [把素数当作指令](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-memory) · [状态数的紧界](research/prime_memory.md) · [翻转的代价](research/prime_flip_cost.md)

[一个素数和它大得多的同伴](book/zh/natural-numbers.md#prime-partners) · [两百万内的 21 对](research/prime_partners.md) · [一千万内的 22 对](research/prime_census.md)

[能省掉关于 30 的那一问吗？](book/zh/primes.md#multiple-questions) · [任意牌数的恢复定理与歧义分布](research/multiple_questions.md) · [在线试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/multiple-questions)

[怎样恰好凑出 6？](book/zh/primes.md#gcd-sums) · [两种统计量能算到五项，为什么六项起就不够了](research/gcd_sums.md) · [比较 SK 计数](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-sums)

[为什么有时要用三个乘积作证？](book/zh/primes.md#product-stride) · [24 从哪里来，换一种证明为什么会相差一倍](research/product_stride.md) · [在线挑选乘积](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-stride)

[让数字绕一圈，能省几格？](book/zh/primes.md#counting-cells) · [多项式计数需要的最少格数](research/counting_cells.md) · [同时运行两种 SK 写法](https://tertiozhang.github.io/algebra-in-sk/#numbers/counting-cells)

[固定十颗黑珠，怎样多得到一个 5？](book/zh/primes.md#necklace-roots) · [三次比较与逐位提升证明](research/necklace_roots.md) · [逐位比较](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-roots)

[数一数不重复的项链](book/zh/primes.md#necklace-layers) · [素因子有几层，为什么 16,843 多一层](research/necklace_layers.md) · [改变黑珠数](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklace-layers)

[用一份证明解多道题](book/zh/primes.md#common-proof) · [在 SK 中联立求解](research/sk_shared_proof.md) · [证明的长度比可以没有上限](research/sk_proof_rotation.md) · [怎样配对最优](research/sk_proof_cost.md) · [压缩证明](research/sk_proof_compile.md)

[把证明交给另一个算子](book/zh/primes.md#proof-pairs) · [自己配一次](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-pairs) · [找证明与检查证明的成本](research/sk_matching.md) · [等式不成立的证据](research/sk_verdict.md)

[三张卡与一个素数](book/zh/primes.md#prime-rigidity) · [任意次数的分类证明](research/prime_rigidity.md) · [用 SK 检查一行证明](book/zh/primes.md#formal-equality) · [从前提中找出消元步骤](research/prime_elimination.md)

[两个转盘代替分解](book/zh/primes.md#prime-rotations) · [搜索公式与素数限制](research/prime_formula_search.md) · [有限还是无穷](research/prime_orbits.md) · [SK 代价](research/prime_rotations.md) · [转动两个转盘](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-rotations)

[哪些公式能一直造出同伴？](book/zh/primes.md#partner-formulas) · [有理函数分类与 SK 整除证明](research/prime_polynomials.md)

[从名单读出指数的整除关系](book/zh/primes.md#power-support) · [试试例外](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-support) · [名单合并与同底幂分类](research/power_support.md)

[加一为什么要记住 36 种状态？](book/zh/natural-numbers.md#prime-successor) · [哪些素因子信息能用有限状态保留](research/prime_successor.md)

[两种写法一起填空](book/zh/primes.md#prefix-meet) · [指定开头、固定偏移和下一个共同解](research/prefix_meet.md) · [逐步填空](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-meet)

[倒过来读，为什么余数不变？](book/zh/primes.md#digit-weights) · [倒序对称判据与非零余数等分布证明](research/digit_weights.md) · [比较余数](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors)

[一个数字能检查另一个数字吗？](book/zh/primes.md#digit-neighbors) · [正反两种读法的最少状态与可逆编码](research/digit_neighbors.md) · [交换两个数位](https://tertiozhang.github.io/algebra-in-sk/#numbers/digit-neighbors)

[前八次都整除，第九次呢？](book/zh/primes.md#factorial-tests) · [一次代入 30 与十一项素数检查的最小性](research/factorial_tests.md) · [试试素数 43](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-tests)

[把同一段加到两边](book/zh/primes.md#prime-spacing) · [两个等和段可以隔多近](research/prime_spacing.md) · [交换中间两个切口](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-spacing)

[十一种写法，能写出十一个数吗？](book/zh/primes.md#prime-blocks) · [连续素数和、奇偶偏差与零密度对照](research/prime_blocks.md)

[两个数有共同的素因子，能反推出起点吗？](book/zh/primes.md#pair-clues) · [两种与三种选择的分界](research/pair_clues.md) · [移动一个位置](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-clues)

[禁用一个素数后怎样改派](book/zh/primes.md#prime-reserve) · [最多两处改派的有界证明](research/prime_reserve.md) · [试算备用素因子](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-reserve)

[一次进位换掉整副牌](book/zh/primes.md#divisor-moves) · [最短路与中位点](research/divisor_moves.md) · [试算换牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moves)

[第一个缺口和最大缺口](book/zh/primes.md#divisor-gaps) · [两种成本同时最小](research/divisor_gaps.md) · [试算补牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-gaps)

[什么时候该拆开已经配好的一对](book/zh/primes.md#short-packs) · [短组的保证门槛](research/short_packs.md) · [试算重排](https://tertiozhang.github.io/algebra-in-sk/#numbers/short-packs)

[少一种选择为什么反而需要更多记忆](book/zh/primes.md#split-counts) · [计数与 3/8 以上的缺口](research/split_counts.md) · [试算命中数](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-counts)

[分拆和的共同约数](book/zh/primes.md#split-sums) · [最少分拆与有限状态](research/split_sums.md) · [试算分拆和](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-sums)

[三份都能做，第四份为什么放不下](book/zh/primes.md#four-splits) · [四份分拆的唯一分数例外](research/four_splits.md) · [重新安排整块](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-splits)

[两两都有一个，三个也有吗](book/zh/primes.md#split-overlaps) · [互素分拆的还原与提问次数](research/split_overlaps.md) · [比较 210 的两种方案](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-overlaps)

[只给互素的乘法，能算 5 × 5 吗](book/zh/primes.md#unitary-lamps) · [互素分拆与后继灯如何定义算术](research/unitary_lamps.md) · [试着替换第二个 5](https://tertiozhang.github.io/algebra-in-sk/#numbers/unitary-lamps)

[看起来是平方，为什么后来又变了](book/zh/primes.md#finite-views) · [稳定猜测与保证停机](research/finite_views.md) · [揭开隐藏的约数](https://tertiozhang.github.io/algebra-in-sk/#numbers/finite-views)

[把一张配对表存进一个数](book/zh/primes.md#lamp-matching) · [只用整除和一类标记定义加法、乘法](research/lamp_matching.md) · [切换灯光](https://tertiozhang.github.io/algebra-in-sk/#numbers/lamp-matching)

[一盏灯能认出素数吗](book/zh/primes.md#successor-lamps) · [最小冲突与素数命名](research/successor_lamps.md) · [试着拿掉一盏灯](https://tertiozhang.github.io/algebra-in-sk/#numbers/successor-lamps)

[只告诉你奇偶，能找回 −2 吗](book/zh/primes.md#response-period) · [最小周期与撤回时的记忆下界](research/response_period.md) · [点亮奇偶表](https://tertiozhang.github.io/algebra-in-sk/#numbers/response-period)

[先听回答，再决定第二个问题](book/zh/primes.md#adaptive-probe) · [何时自适应测试能节省次数](research/adaptive_probe.md) · [走一遍决策树](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-probe)

[同一个算子，算两次又回来了](book/zh/primes.md#peak-probe) · [最高次幂与最少测试数](research/peak_probe.md) · [试着省掉几项测试](https://tertiozhang.github.io/algebra-in-sk/#numbers/peak-probe)

[接上最后一条边，会改变什么](book/zh/primes.md#branch-ring) · [两次探测与精确计数](research/branch_ring.md) · [移动环上的分枝](https://tertiozhang.github.io/algebra-in-sk/#numbers/branch-ring)

[答对以后，把谁交给下一步](book/zh/primes.md#tree-guards) · [42 个基本过滤器与最少串联次数](research/tree_guards.md) · [切换保留的输入](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-guards)

[能认出相同，能认出不同吗](book/zh/primes.md#tree-pairs) · [427 种关系与十字约束](research/tree_pairs.md) · [修改九格表](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-pairs)

[同一个分枝用两次](book/zh/primes.md#tree-copies) · [为什么四次就够](research/tree_copies.md) · [按目标求解算子](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-copies)

[什么样的分枝可以互换](book/zh/primes.md#tree-states) · [七种状态与 25 种连接效果](research/tree_states.md) · [试着添加新根](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-states)

[把素数连成三角形](book/zh/primes.md#edge-bound) · [极值与四分之三界](research/edge_bound.md) · [比较七张图](https://tertiozhang.github.io/algebra-in-sk/#numbers/edge-bound)

[同一个数只算一次](book/zh/primes.md#overlap-weight) · [容斥系数的范围与素数需求](research/overlap_weight.md) · [看看每一组](https://tertiozhang.github.io/algebra-in-sk/#numbers/overlap-weight)

[存七格，读四格](book/zh/primes.md#mixed-moments) · [为什么节省存储反而要更高的次数](research/mixed_moments.md) · [遮住三格](https://tertiozhang.github.io/algebra-in-sk/#numbers/mixed-moments)

[不看名单，判断倍数个数的奇偶性](book/zh/primes.md#moment-gate) · [幂和的阶数与精度下限](research/moment_gate.md) · [试试四格旋转](https://tertiozhang.github.io/algebra-in-sk/#numbers/moment-gate)

[为什么看五张就够](book/zh/primes.md#known-degree) · [唯一的例外维数](research/known_degree.md) · [试着翻牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/known-degree)

[丢了一张因数卡](book/zh/primes.md#lost-grid) · [三种素数的全部歧义与修补](research/lost_grid.md) · [放回一张卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/lost-grid)

[每步都能保留最少的答案吗？](book/zh/primes.md#rotation-paths) · [素数幂判据与计数](research/rotation_paths.md) · [试试圆环](https://tertiozhang.github.io/algebra-in-sk/#numbers/rotation-paths)

[输入没变，选出来的素数能变吗？](book/zh/primes.md#prime-symmetry) · [轮换对称性在哪一层必须消失](research/prime_symmetry.md) · [转动七张牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-symmetry)

[给 225 留一条出路](book/zh/primes.md#middle-pairs) · [五素因子最小情形的 716,160 种中央配对都能延伸](research/middle_pairs.md)

[换一个排列就换一整套链](book/zh/primes.md#chain-tickets) · [为什么恰有阶乘种排法](research/chain_tickets.md) · [切换排列](https://tertiozhang.github.io/algebra-in-sk/#numbers/chain-tickets)

[把因数排成能翻转的链](book/zh/primes.md#mirror-chains) · [哪些指数允许整套链保持不变](research/mirror_chains.md) · [试试 450](https://tertiozhang.github.io/algebra-in-sk/#numbers/mirror-chains)

[数用掉的牌，也可以数剩下的牌](book/zh/primes.md#seam-counts) · [表示次数有界的充要条件](research/seam_counts.md) · [试试镜像相加](https://tertiozhang.github.io/algebra-in-sk/#numbers/seam-counts)

[留下 37，再决定要不要拿这张牌](book/zh/primes.md#thin-palettes) · [两个稀疏素数集合与最优计数常数](research/thin_palettes.md) · [试凑 1000](https://tertiozhang.github.io/algebra-in-sk/#numbers/thin-palettes)

[两个人都要最后一张牌](book/zh/primes.md#two-palettes) · [互异素数和的三个门槛](research/two_palettes.md) · [试试一次分好](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-palettes)

[补了一个空，为什么还得回头看？](book/zh/primes.md#inside-sums) · [哪些最长数列必须借助区间外的位置](research/inside_sums.md)

[每一站恰好有一种配对](book/zh/primes.md#unique-sums) · [把唯一和从实数搬到素数](research/unique_sums.md) · [试加第九个素数](https://tertiozhang.github.io/algebra-in-sk/#numbers/unique-sums)

[还没选完，怎样知道这条路走不通](book/zh/primes.md#prime-prune) · [SK 剪枝与最少失败证据](research/prime_prune.md) · [五问排除 165 种搭配](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-prune)

[哪些素数硬币可以收起来](book/zh/primes.md#prime-coins) · [保住最后缺口所需的最少面额](research/prime_coins.md) · [让 SK 选择硬币](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-coins)

[要把一块饼切得多细](book/zh/primes.md#three-reciprocals) · [三个单位分数的最大分母下界](research/three_reciprocals.md) · [换个素数区间](https://tertiozhang.github.io/algebra-in-sk/#numbers/three-reciprocals)

[同样只剩一个空位，填在哪里](book/zh/primes.md#sieve-cutoff) · [查到哪个素数可以停](research/sieve_cutoff.md) · [对照两种规则](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-cutoff)

[每次都能找到一个数，它到底是几](book/zh/primes.md#sieve-limit) · [素数观察下的完备化](research/sieve_limit.md) · [增加素数提问](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-limit)

[同样添一个点，谁先出局](book/zh/primes.md#tuple-extensions) · [最短区分与未来等价](research/tuple_extensions.md) · [交换目标](https://tertiozhang.github.io/algebra-in-sk/#numbers/tuple-extensions)

[能不能每次只加一个点](book/zh/primes.md#nested-tuples) · [五十个素数候选位置的嵌套代价](research/nested_tuples.md) · [试着排一次](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested-tuples)

[多查一个数，反而少记一些](book/zh/primes.md#sieve-states) · [筛法的精确状态数](research/sieve_states.md) · [改变读入方向](https://tertiozhang.github.io/algebra-in-sk/#numbers/sieve-states)

[最后一次少一个素数](book/zh/primes.md#prime-links) · [16 个广义拉马努金素数](research/prime_links.md) · [移动窗口](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-links)

[把重复计数拆成几层](book/zh/primes.md#prime-layers) · [每个实数 x > 259/8，x 和 8x/7 之间都有素数](research/prime_layers.md)

[证明还是反例](book/zh/primes.md#dual-goals) · [有限探针的完整性](research/dual_goals.md) · [切换一个前提](https://tertiozhang.github.io/algebra-in-sk/#numbers/dual-goals)

[把证明交给 SK 检查](book/zh/primes.md#linear-check) · [搜索并核对素数幂估计的归纳步骤](research/linear_check.md) · [改动证明试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/linear-check)

[哪些空档值得跳过](book/zh/primes.md#prime-cover) · [自动选择证明 (6n, 7n) 的区间](research/prime_cover.md) · [试着自己选择](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-cover)

[让计算自己改变查找条件](book/zh/primes.md#prime-filter) · [从三个分界点证明 (5n, 6n) 有素数](research/prime_filter.md) · [比较两个周期](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-filter)

[用一个素数照顾一段输入](book/zh/primes.md#interval-carries) · [四段素数区间的统一证明与适用边界](research/interval_carries.md) · [逐组检查进位](https://tertiozhang.github.io/algebra-in-sk/#numbers/interval-carries)

[五步能合并，两步为什么不行](book/zh/primes.md#clock-chains) · [用整段捷径刻画素数周期](research/clock_chains.md) · [选择连续片段](https://tertiozhang.github.io/algebra-in-sk/#numbers/clock-chains)

[两只钟能合成一只吗](book/zh/primes.md#prime-clocks) · [初相位计数与周期上限](research/prime_clocks.md) · [比较两种程序](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-clocks)

[让答案自己挑下一问](book/zh/primes.md#adaptive-carries) · [自适应提问与已知最高位时的精确界](research/adaptive_carries.md) · [查看决策树](https://tertiozhang.github.io/algebra-in-sk/#numbers/adaptive-carries)

[同样是两次进位，发生在哪里](book/zh/primes.md#carry-bound) · [每个素数下的三位数最少提问次数与反例构造](research/carry_bound.md)

[把两个进位次数放在一起看](book/zh/primes.md#three-carries) · [三位数最少提问次数的上下界只差一](research/three_carries.md)

[只听进位次数，能猜出一个数吗](book/zh/primes.md#carry-queries) · [两位数的全部最优问法](research/carry_queries.md) · [从进位还原数字](https://tertiozhang.github.io/algebra-in-sk/#numbers/carry-queries)

[只看哪些数被筛掉，能找回起点吗](book/zh/primes.md#phase-windows) · [最短观察长度与不同序列数](research/phase_windows.md) · [比较两个起点](https://tertiozhang.github.io/algebra-in-sk/#numbers/phase-windows)

[三个人投票，素数能判断多数吗](book/zh/primes.md#prime-steps) · [能表达所有真值表的步长占多少](research/prime_steps.md) · [试试 256 种运算](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-steps)

[用一个自然数选出一个逻辑运算](book/zh/primes.md#prime-tables) · [为什么素数能表达任意有限真值表](research/prime_tables.md) · [改写真值表](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-tables)

[锁定步长，指定两个位置上的素数加数](book/zh/primes.md#shared-step) · [同一步长下的无限次重现及有限最优值](research/shared_step.md)

[等差数列上的最小哥德巴赫加数](book/zh/primes.md#goldbach-words) · [任意长度的有限判据与计数证明](research/goldbach_words.md) · [改动五个位置](https://tertiozhang.github.io/algebra-in-sk/#numbers/goldbach-words)

[只问一个素数能除和几次](book/zh/primes.md#sum-probes) · [任意批数的最少提问次数](research/sum_probes.md) · [比较三种提问顺序](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-probes)

[一个证明必须同时看多少个因子？](book/zh/primes.md#wide-splits) · [一次分情况所需的变量数没有固定上限](research/wide_splits.md) · [移动一个素因子](https://tertiozhang.github.io/algebra-in-sk/#numbers/wide-splits)

[什么时候必须比较两个和？](book/zh/primes.md#split-search) · [自动选择证明中的分情况](research/split_search.md) · [试选比较式](https://tertiozhang.github.io/algebra-in-sk/#numbers/split-search)

[换一种证明规则，能省多少步？](book/zh/primes.md#deep-cuts) · [指数轮取整与一次分情况](research/deep_cuts.md) · [逐轮看证明](https://tertiozhang.github.io/algebra-in-sk/#numbers/deep-cuts)

[绕一圈，为什么这回还有解？](book/zh/primes.md#strict-means) · [严格平均、最低重数的极值与取整位置](research/strict_means.md) · [改变循环](https://tertiozhang.github.io/algebra-in-sk/#numbers/strict-means)

[一份证明，能直接当成数字用吗？](book/zh/primes.md#proof-words) · [从证明读出素数的最低重数](research/proof_words.md) · [换条件试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/proof-words)

[为什么不能更小？](book/zh/primes.md#hidden-proof) · [在证明模板内同时求出双指数公式和下界证明](research/hidden_proof.md) · [运行 SK 搜索](https://tertiozhang.github.io/algebra-in-sk/#numbers/hidden-proof)

[两个商能算出第三个商吗？](book/zh/primes.md#prime-monomials) · [单项式整除、反例的大小和纯 SK 开方](research/prime_monomials.md) · [试一试](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-monomials)

[同一张指令卡，能用两次吗？](book/zh/primes.md#prime-affine) · [多元一次式的素数整除判据与证明次数上界](research/prime_affine.md) · [试着换卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-affine)

[证明能算出商吗？](book/zh/primes.md#prime-bridge) · [两个多项式整除条件、最小幂次与可执行证明](research/prime_bridge.md) · [运行两份证明](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-bridge)

[三道真命题能共用一份证明吗？](book/zh/primes.md#transfer-library) · [共用证明的判据、冲突上界和引理在新题上的收益](research/transfer_library.md) · [选择题组](https://tertiozhang.github.io/algebra-in-sk/#numbers/transfer-library)

[当证明本身是一个 SK 项](book/zh/primes.md#executable-proof) · [素数整除正次幂](research/prime_proof.md) · [小型证明检查器](research/sk_evidence.py) · [只给两项数据，证明能算出商吗？](book/zh/primes.md#proof-input) · [试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-witness) · [乘积证明合成与压缩](research/prime_transport.md) · [不给指数的幂次证明程序](book/zh/primes.md#endless-proof)

[几个备选结论才能区分 6 和 30？](book/zh/primes.md#alternatives) · [一般判据](research/prime_clauses.md) · [三选一的 SK 证明](research/prime_three.md) · [素因子与图着色](book/zh/primes.md#prime-colors) · [七问的极限](research/prime_blind.md)

[为什么这一类只有三对同伴？](book/zh/primes.md#one-prime) · [完整分类和反向搜索](research/prime_reverse.md)

[只用四格来区分素数和合数同伴](book/zh/primes.md#four-positions) · [逐步计算](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-checksum) · [为什么三格一定不够](research/prime_checksum.md)

[两个素数能共用一个计数器吗？](book/zh/natural-numbers.md#prime-staircase) · [从指定周期反推最少状态数](research/prime_staircase.md)

[哪个动作都能当零吗](book/zh/natural-numbers.md#哪个动作都能当零吗) 一条恢复等式就能推出交换群的加法。同一个 SK 项怎样在四个动作上给出两种不同的加法？[切换七组表示](https://tertiozhang.github.io/algebra-in-sk/#numbers/one-law) · [证明与下界](研究日志.md#L5512)。

[两个点会有两个中点吗](book/zh/natural-numbers.md#两个点会有两个中点吗) 比较钟面与有理数直线。为什么用二数平均算不出三数平均？[改变刻度与平均数](https://tertiozhang.github.io/algebra-in-sk/#numbers/midpoints) · [推导与证明](研究日志.md#L5590)。

[擦掉因数还能看出什么](book/zh/natural-numbers.md#擦掉因数还能看出什么) 只剩每层几个点，连顺序都打乱，仍能算出原数的平方有多少个因数。[逐层揭开](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-levels) · [证明与停止条件](研究日志.md#L5671)。

[不看数字也能相乘吗](book/zh/natural-numbers.md#不看数字也能相乘吗) 只保留整除关系，乘法和加法的命运为何不同？[试试判断乘积的两种问法](https://tertiozhang.github.io/algebra-in-sk/#numbers/order-product) · [证明与搜索](研究日志.md#L5740)。

[乘法不变，2 和 3 能加出 25 吗？](book/zh/natural-numbers.md#prime-addition) 让每个数都有加法逆元。[换一个目标](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-addition) · [两个不同素数的和可以取哪些值](research/prime_addition.md)

[只能问加 1，怎么知道 2 和 3 的和？](book/zh/natural-numbers.md#recover-sum) 四次询问足够验算一个正数答案。[逐步增加线索](https://tertiozhang.github.io/algebra-in-sk/#numbers/recover-sum) · [为什么求解的提问次数没有统一上限](research/recover_sum.md#lower-bound)

[只问一次，就知道怎么算吗？](book/zh/natural-numbers.md#ordered-sum) 保留通常乘法和大小顺序，满足结合律、分配律、双侧单位元 0 且两边都保序的运算只有加法和取较大值。无需假设交换律。[试试 1 ⊕ 1](https://tertiozhang.github.io/algebra-in-sk/#numbers/ordered-sum) · [离散证明](research/ordered_sum.md)

[只数约数，能认出共用的素数有几种吗？](book/zh/natural-numbers.md#shared-primes) 分别问两个数及其乘积可能失手。先问乘积，再按答案选幂，两次就能复原所有素因子在两边的重数，只差名字。[读出共同种数](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-primes) · [证明和边界](research/shared_primes.md)

[每一对都一样，合起来也一样吗？](book/zh/natural-numbers.md#common-primes) 每一对的所有约数计数都相同，三个数却可能没有共同素因子。对无平方因子数，一次联合询问足够。[比较两盒数](https://tertiozhang.github.io/algebra-in-sk/#numbers/common-primes) · [最少总份数的证明](research/common_primes.md)

[一次计数，读出七组素数](book/zh/natural-numbers.md#prime-scan) 三个无平方因子正整数分别取 4、6、12 次幂，乘积的约数个数就记录了每种位置组合的素数种数。允许指数任意大时，任何预设的有限问题清单都不能恢复全部重数，按首答选第二问却能做到。[切换五个例子](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-scan) · [搜索与证明](research/prime_scan.md)

[多问两次，为什么反而更快？](book/zh/natural-numbers.md#prime-split) 同样读出七组数量，允许一、二、三问时，最小总幂次从 22 降到 11 再降到 8。步数减少时，展开树的峰值仍可能增大。[切换四种问法](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-split) · [证明和实测](research/prime_split.md)

[把约数相加，能认出原来的数吗？](book/zh/natural-numbers.md#divisor-moments) 6 和 11 的约数和都是 12。让第一次的答案决定第二次取几次幂，能保证找回任意正整数。去掉整除关系，同一个求解器还能找出一袋数的最大值。[切换七个数](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-moments) · [保证范围与反例](research/divisor_moments.md)

[不知道哪张卡是 1，还能比较乘积吗？](book/zh/natural-numbers.md#step-balance) 六张卡里没有 36，仍能判断 6 × 6 = 3 × 12。把同一条 SK 演算连用两次，从函数复合得到加法，再得到比较乘积的办法。[自己换一张卡作 1](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-balance) · [找回单位元](research/step_origins.md) · [最少规约步数](research/step_balance.md) · [能省几处观察](research/corner_probes.md)

[两张卡的题全答得一样，三张卡呢？](book/zh/natural-numbers.md#step-relations) 两副牌在 210 道题上完全一致，换成三张卡，恰好一道题分出了差别。第一次分歧可以推迟到任意多个因子。[比较两副牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-relations) · [构造与证明](research/step_relations.md)

[什么时候非问第四张不可？](book/zh/natural-numbers.md#step-threshold) 每副至多 767 张牌时，三卡题的答案决定所有更长的比较。到 768 张才可能首次在四个因子上分出差别。[各阶最小牌数和证明](research/step_threshold.md)

[抽走一张约数卡，还能读出素因子重数吗？](book/zh/natural-numbers.md#divisor-degrees) 原来至少三张，恰好抽走一张。只看每张剩余卡有几个互素伙伴，唯一的歧义来自原卡数为偶数、剩下的卡连成星形。[自己抽卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-degrees) · [证明](research/divisor_degrees.md)

[多连一条线，为什么反而能少用三种素数？](book/zh/natural-numbers.md#prime-edges) 两点连线表示两数有共同素因子。n 个点只加一条线，最多能省 n−2 种素数，达到上限时至少要改 n−1 个数字。[任意连线](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-edges) · [证明和搜索](research/prime_edges.md)

[最省的表示只有一种吗？](book/zh/natural-numbers.md#prime-families) 正方形加一个中心有七份同样省素数的表示。任意两点的全部约数计数仍可能分不清它们，三点的共同素因子测试足以恢复不可删的分组。[切换 14 与 15](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-families) · [唯一性判据](research/prime_uniqueness.md) · [环上的计数](research/prime_families.md) · [恢复与信息量下界](research/prime_recovery.md)

[不知道两个素数的名字也能求和吗](book/zh/natural-numbers.md#不知道两个素数的名字也能求和吗) 两个点都未认出，和却已经确定。[试着标出几个阶乘](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-marks) · [无穷多个标记为何足够](研究日志.md#L5813)。

[除了和与积还该保存什么](book/zh/natural-numbers.md#除了和与积还该保存什么) 存下差的平方，就能只用加乘更新两个数的任意次幂的和、积与差的平方。[改变次数](https://tertiozhang.github.io/algebra-in-sk/#numbers/symmetric-card) · [为什么第四次方就能选出唯一的多项式](研究日志.md#L5885)。

[同样的和与积能藏住几对数](book/zh/natural-numbers.md#同样的和与积能藏住几对数) 模 18 下三对数的和与积都一样。同一个 SK 项换两种读法，就能看出它们在哪里不同。[试着区分三对数](https://tertiozhang.github.io/algebra-in-sk/#numbers/residue-pairs) · [三种读法的界限](研究日志.md#L5960)。

[只看最长的连加能猜出原数吗](book/zh/natural-numbers.md#只看最长的连加能猜出原数吗) 一个奇因数给出一种写法。只问在不同倍数上最多能写几项，也能认出任意正整数。[猜盒子里的数](https://tertiozhang.github.io/algebra-in-sk/#numbers/consecutive-runs) · [什么时候能停](研究日志.md#L6031)。

[一张表怎样回答两道拼数题](book/zh/natural-numbers.md#一张表怎样回答两道拼数题) 记下每个位置用了多少、剩下多少。把两列交换，同一张表就能解另一道最少项数问题。[动手交换](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-frontier) · [为什么搜索一定会停](研究日志.md#L6125)。

[最短的写法有几种](book/zh/natural-numbers.md#最短的写法有几种) 直接把两串斐波那契数的位置相加。只用两个计数就能找出有多少种最短写法，数量上限又是斐波那契数列。[试一试 116](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci) · [一般证明](研究日志.md#L6208)。

[360 的 24 个因数，四张卡能造出几个？](book/zh/natural-numbers.md#divisor-generators) 只用最大公因数和最小公倍数，四张卡最多造出 22 张。恰有两组起点能达到上限，补上任一缺项即可造出全部。[挑选第五张卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-generators) · [一般证明](research/divisor_generators.md)

[为什么 11 有三种最短写法，27 却只有一种？](book/zh/natural-numbers.md#signed-powers) 允许加减 2 的幂。除以 4 的余数足够挑出一种最短写法，要保留所有并列答案则需要更多信息。用同一段 SK 演算列举、计数或计算最少项数。[按正负号筛选](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed-powers) · [证明](research/signed_powers.md)

[为什么 7 随便涂，14 却没法涂？](book/zh/natural-numbers.md#schur-boxes) 四色的 273 个答案最少能压成 42 个独立填空的图案。[换一种颜色](https://tertiozhang.github.io/algebra-in-sk/#numbers/schur-boxes) · [证明与证书](research/schur_boxes.md)

[同一个 8，可以恰好算五步吗？](book/zh/natural-numbers.md#step-intervals) 两条完整 SK 路线之间的步数一个也不会漏。[选择步数](https://tertiozhang.github.io/algebra-in-sk/#numbers/step-intervals) · [一般证明](research/step_intervals.md)

[第三格从什么时候开始有用](book/zh/natural-numbers.md#第三格从什么时候开始有用) 追踪算出 395 的每条最短加法链，看看为什么第四步后有三个数都不能擦掉。[一步步演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/addition-chains) · [证明与规则边界](研究日志.md#L6330)。

[多一种拆法会让分母变小吗](book/zh/natural-numbers.md#多一种拆法会让分母变小吗) 从 1/12 = 1/20 + 1/30 出发，看为什么恰好有 122 种拆法时，最小分母反而比 121 种时小得多。[选一组拆法](https://tertiozhang.github.io/algebra-in-sk/#numbers/unit-fractions) · [完整证明](研究日志.md#L6454)。

[同一条路线能画出哪两个三角形](book/zh/natural-numbers.md#同一条路线能画出哪两个三角形) 给同一条 SK 路线换一组动作，它能画出不同的三角形，还能读出自身长度。[换树试一试](https://tertiozhang.github.io/algebra-in-sk/#numbers/pythagorean) · [从四个必达点推回三棵树](研究日志.md#L6560)。

[知道因数之和能找回原数吗](book/zh/natural-numbers.md#知道因数之和能找回原数吗) 换一种读法，把素因数记录变成因数和。再看为什么只有五个奇数同时是因数和与尺规可作正多边形的边数。[试试两种判定](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-sums) · [完整证明](研究日志.md#L6697)。

[同样多的因数能拼出同样的数吗](book/zh/natural-numbers.md#同样多的因数能拼出同样的数吗) 66 和 70 各有八个正因数，总和都是 144。用 SK 找出第一个拼不出的数，再看怎样越过缺口拼出 18。[动手挑牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/practical) · [实用数的构造证明](研究日志.md#L6823)

[不选最小的数，反而能少选一个？](book/zh/natural-numbers.md#pascal-cover) 第 66 行首次出现固定第一列要多选一项的情形。[让 SK 筛选](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-cover) · [证明和搜索](research/pascal_cover.md)

[杨辉三角里哪些列不能省](book/zh/natural-numbers.md#杨辉三角里哪些列不能省) 从素因数记录读出前几项的最大公因数。第 30 列从来不改变逐列读数，怎么会让第 60 行的选法更短？[亲手选列](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-gcd) · [完整推导](研究日志.md#L6915)

[只看四项就能判断整条数列吗](book/zh/natural-numbers.md#只看四项就能判断整条数列吗) 对正整数初值和系数的二阶线性递推，检查两条等式就能决定是否可以先对下标求最大公因数。[改动初值和步长](https://tertiozhang.github.io/algebra-in-sk/#numbers/strong) · [任意步长与最少检查次数](研究日志.md#L7066)

[每一格都会是整数吗](book/zh/natural-numbers.md#每一格都会是整数吗) 把阶乘里的自然数换成递推数列。首个分数可以迟到任意指定的偶数行，但对四个正整数参数做两次等式判断就能决定整张表的整数性。[切换数列](https://tertiozhang.github.io/algebra-in-sk/#numbers/lucas-triangle) · [分类证明草稿](研究日志.md#L7220)

[一盏灯能看见整个周期吗](book/zh/natural-numbers.md#一盏灯能看见整个周期吗) 四条数列都每三步出现一次零。只把灯的条件改成等于 1，就能读出 3、6、15、30 四种周期。[切换灯光](https://tertiozhang.github.io/algebra-in-sk/#numbers/zero-returns) · [素数间隔与反例](研究日志.md#L7363)

[把一张图翻过来需要几步](book/zh/natural-numbers.md#把一张图翻过来需要几步) 给钩长相同的分拆图逐一编号。总数和编号已知时，转置只需对编号做一次减法。奇数张图的正中间恰好是唯一的对称图。[翻一张图](https://tertiozhang.github.io/algebra-in-sk/#numbers/diagonal-hooks) · [计数与反向构造](研究日志.md#L7443)

[为什么有些阶梯找不到搭档](book/zh/natural-numbers.md#为什么有些阶梯找不到搭档) 用同一个 SK 动作来回移动一排格子。两种不动的阶梯给出欧拉五边形数递推。对指定的计分规则，31 个例子就能覆盖 2724 对图。[移动格子](https://tertiozhang.github.io/algebra-in-sk/#numbers/franklin) · [计分模型与最少测试](研究日志.md#L7530)

[为什么偶数面积的路径多出六条](book/zh/natural-numbers.md#为什么偶数面积的路径多出六条) 在 4 × 4 的方格里，70 条路径配成 32 对，留下六条能缩进 2 × 2 的路径。换一套配对，留下的路径也会变。[试着交换两步](https://tertiozhang.github.io/algebra-in-sk/#numbers/path-parity) · [两步向上的反例就够了](研究日志.md#L7637)

[怎样用两次计数记住一段加法](book/zh/natural-numbers.md#怎样用两次计数记住一段加法) 进位能数出组合数里的素因子。反过来，把一段加法放进两个算式，各读一次总数，就能重建它在更长加法里怎样计数。[接上高位](https://tertiozhang.github.io/algebra-in-sk/#numbers/kummer) · [两次测量的最小代价](研究日志.md#L7699)

[怎样让小数恰好每十二位重复一次](book/zh/natural-numbers.md#怎样让小数恰好每十二位重复一次) 周期 3 和 4 能拼成 12，换成 6 和 4，分母从 2727 降到最小的 707。再看怎样给大周期找到最小分母。[对照循环节](https://tertiozhang.github.io/algebra-in-sk/#numbers/repetends) · [搜索与最小性证明](研究日志.md#L7794)

[不写前面九百九十九行能找到第一千对吗](book/zh/natural-numbers.md#不写前面九百九十九行能找到第一千对吗) 把 999 的斐波那契位置升一格，加一，再升一格，就找到 1618 和 2618。反过来，哪些输入能把这个移位和其他满足同样两条规律的算子区分开？[试着改一个值](https://tertiozhang.github.io/algebra-in-sk/#numbers/wythoff) · [最少检查点的证明](研究日志.md#L7882)

[一排加法怎样让灯按时亮起](book/zh/natural-numbers.md#一排加法怎样让灯按时亮起) 握手总数的奇偶让灯灭两步、亮两步。两种八步亮四次的图样，模 2 时最低次数却是 4 和 6。把一圈折成两排，就能看出差别。[切换灯号](https://tertiozhang.github.io/algebra-in-sk/#numbers/differences) · [最低次数与反向构造](研究日志.md#L7949)

[只试三个位置能找回所有括号吗](book/zh/natural-numbers.md#只试三个位置能找回所有括号吗) 同一棵 SK 树能写出括号，也能给多边形画对角线。给三个位置填数，其余留空，就能从答案找回隐藏的分组。[翻一条对角线](https://tertiozhang.github.io/algebra-in-sk/#numbers/catalan) · [八个位置怎样从 21 问省到 10 问](研究日志.md#L8019)

[三次提问怎样分开八个素因子](book/zh/natural-numbers.md#三次提问怎样分开八个素因子) 对这个卡迈克尔数，固定任一互素底数，沿一条整除链无法分开全部八个素因子。改用底数 2 单独问三个指数，八行答案恰好全不同。[切换指数](https://tertiozhang.github.io/algebra-in-sk/#numbers/carmichael) · [构造与证明](研究日志.md#L8096)

[给两套一样的配对加上同一个操作](book/zh/natural-numbers.md#给两套一样的配对加上同一个操作) 让配对操作本身充当数，用 SK 把它们相乘。模 15 的两组方框本来可以一一对应，同加取逆以后，一条三步路线就能分开它们。[试着走三步](https://tertiozhang.github.io/algebra-in-sk/#numbers/wilson) · [最短性和一般判据](研究日志.md#L8137)

[怎样把四个平方的和相乘](book/zh/natural-numbers.md#怎样把四个平方的和相乘) 从平方和的乘法律反推四元数。把表示 3 的两行调换顺序，三块正方形变成一块。再从 14 × 79 逐步降到 79。[交换两行](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-squares) · [构造与分类证明](研究日志.md#L8193)

[不通分能看出几个因子 2 吗](book/zh/natural-numbers.md#不通分能看出几个因子-2-吗) 对四个等距奇数，把中点从 4 挪到 8，再挪到 16。倒数和的最简分子依次含 4、5、6 个 2。换成平方倒数，三次都只有两个。[换一排试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/harmonic)

[同一个程序能替两排牌选位置吗？](book/zh/natural-numbers.md#同一个程序能替两排牌选位置吗) 要选四张时，有 80 种余数排列必须用上最后一张。两两配对，只需 40 个选位置的程序。[换最后一张](https://tertiozhang.github.io/algebra-in-sk/#numbers/shared-picks) · [推导](研究日志.md#shared-picks)

[最后一个数还没来能先学会怎么选吗](book/zh/natural-numbers.md#最后一个数还没来能先学会怎么选吗) 先给六张牌，留一张等你来填。一个 SK 项交回四个位置和它们的整数平均数。选六项时，把两个因子的顺序反过来，证据也会变。[填写最后一个数](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-mean)

[两个短循环怎样走遍所有非零余数](book/zh/natural-numbers.md#两个短循环怎样走遍所有非零余数) 模 31 时，乘 6 和乘 15 的周期分别是 6 和 10。直接复合只走 15 步，先乘两次 15 再乘 6 却能走遍 30 个余数。用三个幂读数证明周期。[更换动作](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-roots)

[同一张余数表下一步可以怎么变](book/zh/natural-numbers.md#同一张余数表下一步可以怎么变) 模 8 时处处为零的整系数多项式，升到模 16 只有 64 种函数表。改变前六个位置，最后两个随之确定。[选择中断的根并查看多项式](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-lifts)

[哪一堆筹码能代替这个游戏](book/zh/natural-numbers.md#哪一堆筹码能代替这个游戏) 一堆 1 配一堆 3 等价于一堆 2。允许先挑一堆，就能问一个数是否属于给定集合。[试选四种局面的开局](https://tertiozhang.github.io/algebra-in-sk/#numbers/heap-probes)

[只看距离能找回尺上的刻度吗](book/zh/natural-numbers.md#只看距离能找回尺上的刻度吗) 五道总能还原，六道就可能有完全相同的十五个距离。[试着从两端向内读](https://tertiozhang.github.io/algebra-in-sk/#numbers/rulers)

[一行进位能写出哪些加法](book/zh/natural-numbers.md#一行进位能写出哪些加法) 一圈进位数能还原加法，倒着读还能判断从零到最后一个缺口是否恰有一半的数能凑出。[换一组步长试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/semigroup-carries)

[禁掉两种钩长，还会自动禁掉哪些？](book/zh/natural-numbers.md#禁掉两种钩长还会自动禁掉哪些) 能写成和，就能证明这个长度也被禁。写不成和，SK 直接造出一张含有该长度的图。[查看每一格的钩长](https://tertiozhang.github.io/algebra-in-sk/#numbers/core-hooks)

[三个数能藏在同一个和与积后面吗？](book/zh/natural-numbers.md#三个数能藏在同一个和与积后面吗) 从 19 起，每个总和都有某个积对应两组答案。给每条边加一，两组就能分开。[比较两个盒子](https://tertiozhang.github.io/algebra-in-sk/#numbers/triple-products)

[这些路径能放进同一棵树吗？](book/zh/natural-numbers.md#这些路径能放进同一棵树吗) 同一 SK 算子可以边接收长度边分配路径。把跳过的空位留给后来者，或只许从左到右分配，两种规则会给出不同答案。[分配并运行三条路径](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefix-paths)

[公平硬币能在三个结果中等可能地选一个吗？](book/zh/natural-numbers.md#公平硬币能在三个结果中等可能地选一个吗) 允许继续投掷就能严格三等分。一次抽取数对，比两次分别抽取平均少投 2/3 次。[给三种方法输入同一串投掷](https://tertiozhang.github.io/algebra-in-sk/#numbers/fair-draws)

[只看亮着的灯能找回按过的按钮吗？](book/zh/natural-numbers.md#只看亮着的灯能找回按过的按钮吗) 交换两个 SK 操作的次序就能撤销点灯。总盏数固定后，最左边的亮灯就能决定整排的首次复原时间。[试试灯阵](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-lamps)

[帕斯卡三角一行所需的素因子从哪几项来？](book/zh/natural-numbers.md#帕斯卡三角一行所需的素因子从哪几项来) 把整行的最小公倍数写成可查询的函数，用借位直接选出某个素数的最高幂所在的列。[选素数和序号](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-lcm)

[恰好有八个约数的最小正整数是多少？](book/zh/natural-numbers.md#恰好有八个约数的最小正整数是多少) 用 SK 枚举可能的指数分配。约数个数是同一素数的幂时，一个可无限展开的算子便能逐次给出所需因子。[选择约数个数](https://tertiozhang.github.io/algebra-in-sk/#numbers/least-divisor-counts)

[同样的分拆数量，能来自不同的加数吗？](book/zh/natural-numbers.md#同样的分拆数量能来自不同的加数吗) 逐项反推加数，改变允许的重复次数，找出第一次不能保留原计数的总和。[切换次数](https://tertiozhang.github.io/algebra-in-sk/#numbers/partition-alphabets)

[最多要等多久才能碰到一个互素的数？](book/zh/natural-numbers.md#最多要等多久才能碰到一个互素的数) 合并相邻间距，算出最长区段的端点，并解释更长的区段为何不可能。[切换素数](https://tertiozhang.github.io/algebra-in-sk/#numbers/coprime-gaps)

[多选一张能救回来吗？](book/zh/natural-numbers.md#choice-depth) · [最少补选、三条 SK 真假测试与观察方式](research/choice_depth.md)

[三个位置的例子](book/zh/natural-numbers.md#choice-maps) · [斐波那契权重与任意有限偏变换](research/choice_maps.md)

[让两个 SK 式子决定哪些卡片能一起选](book/zh/natural-numbers.md#sk-choices) · [90 种规则与五种产生斐波那契权重的方法](research/sk_choices.md) · [动手选卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/sk-choices)

[读到一半，至少要记住什么？](book/zh/natural-numbers.md#gap-memory) [只读一次时精确判等需要多少记忆](research/gap_memory.md)

[一次只换几张卡，能到达每一种写法吗？](book/zh/natural-numbers.md#gap-limits) [S-LID 猜想 2.8 和 2.9 的证明稿](research/gap_recurrences.md) · [为什么三张卡可能要换入任意多张](research/gap_triples.md)

[两对卡片为何能互换？](book/zh/natural-numbers.md#gap-sums) 从间距规则反推数值，搜索两种写法背后的结合律。[平均写法数与多数整数的下界](research/gap_sums.md) · [换一对卡片](https://tertiozhang.github.io/algebra-in-sk/#numbers/gap-sums)

[七个总数能找回七堆石子吗？](book/zh/natural-numbers.md#七个总数能找回七堆石子吗) 用同一个 SK 算子数两次，就能找回每一堆。只报奇偶时，八种摆法给出同样的读数。仍然只问七次，换掉哪三个问题就够了？[动手摆石子](https://tertiozhang.github.io/algebra-in-sk/#numbers/line-sums) · [研究日志](研究日志.md#line-sums)

[同一个算子能画线又能找交点吗？](book/zh/natural-numbers.md#同一个算子能画线又能找交点吗) 七个刻度，三颗星，定出七条线。把两次作线的结果直接交回同一个 SK 算子，找回一个点，或者一整条线。[试试两圈刻度](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-plane) · [为什么有些刻度必须一起选](研究日志.md#cyclic-plane)

[一条边都不能放平的三角形，能摆上方格纸吗？](book/zh/natural-numbers.md#一条边都不能放平的三角形能摆上方格纸吗) 把四个商倒过来交给 SK，找回边长 5、29、30 的三个顶点。再看满足什么条件时，只查一条边就能判断整组点能否摆上方格纸。[动手试摆](https://tertiozhang.github.io/algebra-in-sk/#numbers/heron-grid) · [研究日志](研究日志.md#heron-grid)

[周长多一，三角形为什么反而变少了？](book/zh/natural-numbers.md#周长多一三角形为什么反而变少了) 交替延长最短边和最长边，就能看清哪些三角形加入，哪些退出。周长从 3 起，两个相邻的完整计数能确定起点。只保留余数，预测下一项恰好要看连续八项。[沿三角形走一走](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangle-paths) · [研究日志](研究日志.md#triangle-paths)

[哪些数恰好有八个数和它互素？](book/zh/natural-numbers.md#哪些数恰好有八个数和它互素) 同一张 SK 表能列出五个答案，也能直接计数和求和。再看为什么某些互素计数用一个素数永远做不到，两个素数相乘却能做到。[试试逆向搜索](https://tertiozhang.github.io/algebra-in-sk/#numbers/inverse-totients) · [研究日志](研究日志.md#inverse-totients)

[怎样选出最多的数又不让一个整除另一个？](book/zh/natural-numbers.md#怎样选出最多的数又不让一个整除另一个) 每次把一张卡换成它的一半，就能从上半区走到每种最大选法。26 张卡最坏要三轮，28 张却只要两轮。让三进制数字直接算出轮数。[试着换卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/primitive-moves) · [研究日志](研究日志.md#primitive-moves)

[两手小牌能拼成一手大牌吗？](book/zh/natural-numbers.md#两手小牌能拼成一手大牌吗) 八张牌的五种选法能拼出十六张牌里避开三张连续整除的全部 14 种最大选法。每个数给出一个插牌算子，交换插入顺序不改变结果。[交换再还原](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-layers) · [研究日志](研究日志.md#divisor-layers)

[哪些选法能乘出平方数？](book/zh/natural-numbers.md#哪些选法能乘出平方数) 三个开关给出六张卡片的全部七种非空选法。只改读卡顺序，判断同一个问题要记住的东西就会不同。[试着选卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/square-subsets) · [推导与边界](研究日志.md#square-subsets)

[怎样选卡，乘积才是立方数？](book/zh/natural-numbers.md#cube-products) 五张卡只需检查一项指数余数时，算上空选，可以有 8、10、11 种选法，却不会有 9 种。达到一般下界时，全部答案都能交给几组互不重叠的 SK 开关生成。[试选八组卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/cube-products) · [四分之一的间隔和证明](研究日志.md#cube-products)

[只用 2、3、5 能拼出哪些相邻的数？](book/zh/natural-numbers.md#只用-235-能拼出哪些相邻的数) 从 (8, 9) 和 (9, 10) 拼出 (80, 81)。固定取数的位置、只许相乘时，所有对任意起点都成立的新拼法都归结为这一种。[切换允许的素数](https://tertiozhang.github.io/algebra-in-sk/#numbers/smooth-pairs) · [搜索与证明](研究日志.md#smooth-pairs)

[只保留最小的公倍数会怎样？](book/zh/natural-numbers.md#只保留最小的公倍数会怎样) 要求商也符合素因子重数限制。4、8、16 每次只留数值最小的一项，换个括号，128 就变成 64。用 SK 合并允许的指数，所有极小公倍数都能保留。[试算两种括号](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-multiples) · [为什么以后还会用到这些信息](研究日志.md#full-multiples)

[平方乘立方，怎样直接相乘？](book/zh/natural-numbers.md#平方乘立方怎样直接相乘) 两份表示相乘，不必重新分解素因子。每种素因子至少出现五次时，逐格配对要查 16 次最大公因数。只许预先分组选格、再用乘法和整除，恰好 9 次就够。[操作分组](https://tertiozhang.github.io/algebra-in-sk/#numbers/full-products) · [为什么能转成多项式乘法](research/full_products.md)

[两堆三角形的点怎样相乘？](book/zh/natural-numbers.md#两堆三角形的点怎样相乘) 翻转一个输入，16 就从 1 + 15 变成 6 + 10。按大小整理会破坏结合律。每对翻面只保留一个代表并要求乘法封闭，即使只用素数 5 和 13，也需要无穷多个起点。[翻转点阵](https://tertiozhang.github.io/algebra-in-sk/#numbers/triangular-pairs) · [证明与边界](research/triangular_pairs.md)

[一次能撤销几层？](book/zh/natural-numbers.md#一次能撤销几层) 只允许按固定的非负整数份数扣掉前面的输出，三叉树算子最多能一次撤销五层。改到六层，头三个数就排除了所有这样的方案。分叉规则取 1、2、2 时，拆开重组可把七层的撤销从四次降到三次。[试算五层和六层](https://tertiozhang.github.io/algebra-in-sk/#numbers/forest-inverse) · [构造与最少次数](research/forest_inverse.md)

[三个连续的数相乘能得到 12 吗？](book/zh/natural-numbers.md#三个连续的数相乘能得到-12-吗) 检查 12 的任意次幂都能通过，换成模 5 就能排除。一个会反复调用自己的 SK 算子同时给出三叉树的计数和求余数解所需的系数。换成六个因子，可以让检验连续通过任意多轮，到下一轮才失败。[试算两种检验](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-windows) · [一般长度的证明](research/product_windows.md)

[为什么凑出 97 需要再加一张牌？](book/zh/natural-numbers.md#为什么凑出-97-需要再加一张牌) 把要拿的数和留下的数分别交给一个 SK 程序。仅凭各自交出的标记判定能否凑出，三种标记恰好够用。[试算平方牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-squares) · [证明与搜索](research/distinct_squares.md)

[交替取整会停在哪里？](book/zh/natural-numbers.md#交替取整会停在哪里) 把反复取倍数压缩成一次取最小公倍数的倍数。[最坏轮数](research/alternating_rounds.md)

[拆到底都剩一样多的盒子吗？](book/zh/natural-numbers.md#拆到底都剩一样多的盒子吗) 去掉三个和，同一集合能彻底拆成两盒或三盒。[从十二个输入到任意大的差距](research/box_lengths.md)

[只问两个总数，能还原整套拆法吗？](book/zh/natural-numbers.md#two-readings) 0 到 23 各有唯一拆法时，只读出 7 和 15 的左盒贡献，SK 算子就能给出任意总数的左盒贡献。区间长度不断翻倍也只需两问。[试一试](https://tertiozhang.github.io/algebra-in-sk/#numbers/two-readings) · [证明](research/two_readings.md)

[只听三次奇偶，能数出几块吗？](book/zh/natural-numbers.md#shuffle-probe) [洗两叠卡片](https://tertiozhang.github.io/algebra-in-sk/#numbers/shuffle-probe)，看一个计数算子怎样变成另一个算子的输入。[最优询问代价的证明](research/shuffle_probe.md)

[相邻两个总数能有四种和六种凑法吗？](book/zh/natural-numbers.md#coin-pairs) 复用分数树的两个算子，再加一个复制动作，把互素数对扩展成所有正整数对。[指定两次计数](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-pairs) · [求第一次出现的位置](research/coin_pairs.md)

[为什么三枚之后就跳到七枚？](book/zh/natural-numbers.md#coin-gaps) 面额为 6、9、20 时，两种交换就能连通同一总额的全部凑法。要从任一凑法一步走到下一个可行枚数，恰好需要五种。[试换 108](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-gaps) · [整族面额的证明](research/coin_gaps.md)

[怎样拆，乘起来最大？](book/zh/natural-numbers.md#distinct-product) SK 逐项生成互不重复的最优加数。从第一名反走一步，至多比较六种拆法就能找齐第二名。[试试 500](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-product) · [只有五个总数并列第二的证明](research/distinct_product.md)

[同一个问题，换种写法会需要更多记忆吗？](book/zh/natural-numbers.md#decimal-tail) 求阶乘末个非零十进制数字时，五进制输入只需 18 种状态，十进制输入却没有固定上限。[给两个数添上同样的后缀](https://tertiozhang.github.io/algebra-in-sk/#numbers/decimal-tail) · [上下界](research/decimal_tail.md)

[再长的数字串也能缩到三位吗？](book/zh/natural-numbers.md#factorial-unit) 让每位数字成为一个算子，求阶乘在五进制下的末个非零数字。[输入一串数字](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-unit) · [为什么需要 8 种状态和 16 种操作](research/factorial_unit.md)

[只数偶数为什么看不出奇偶？](book/zh/natural-numbers.md#hook-layers) 给洗牌加一道先后限制，让 SK 沿着图形边界数素因子。[点亮钩长](https://tertiozhang.github.io/algebra-in-sk/#numbers/hook-layers) · [从 5 格扩到 13 格的证明](research/hook_layers.md)

[一串字母也有唯一分解吗？](book/zh/natural-numbers.md#lyndon) 直接用 K 和 S 当字母。两个操作能否合成一个？[用一次输入判定](https://tertiozhang.github.io/algebra-in-sk/#numbers/lyndon) · [一般证明](research/lyndon.md)

[每一半都重复，合起来还会重复吗？](book/zh/natural-numbers.md#cyclic-boxes) 用 SK 从钟面上的终点倒推左盒的卡片。[平移试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclic-boxes) · [固定左盒，右盒有多少种选法](research/cyclic_boxes.md)

[哪两盒数能让每个和恰好出现一次？](book/zh/natural-numbers.md#哪两盒数能让每个和恰好出现一次) 把两套拆分算子交给另一个算子，找出第一个顺序有影响的数。四对中为什么只能有零对、一对或四对可交换？[换一组拆法](https://tertiozhang.github.io/algebra-in-sk/#numbers/sum-boxes)

[五个数能告诉我们全部 28 个和吗？](book/zh/natural-numbers.md#五个数能告诉我们全部-28-个和吗) 八个数对称时，从五个读数恢复整张和表。没有对称提示时，最坏要读六处才能判断原数是否唯一。[试着还原三组数](https://tertiozhang.github.io/algebra-in-sk/#numbers/pair-sums)

[第几个斐波那契数才是 6 的倍数？](book/zh/natural-numbers.md#第几个斐波那契数才是-6-的倍数) 用两处较早的位置证明第 12 项最早，再反推所有首次出现在这里的除数。[组合出第 105 项的除数](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci-entry)

[为什么多允许一个四就多出三种分法？](book/zh/natural-numbers.md#为什么多允许一个四就多出三种分法) 用差分算出所有分配的数量。只按最大公因数配对时，恰好允许平方数就能让每个规模的方案数都是奇数。[改变许可](https://tertiozhang.github.io/algebra-in-sk/#numbers/gcd-assignments)

[每个人都能选到不同的位置吗？](book/zh/natural-numbers.md#每个人都能选到不同的位置吗) 连续换两次座，让第三个人坐下。如果换座失败，SK 会列出哪几个人合起来少一个位置。[改一项选择](https://tertiozhang.github.io/algebra-in-sk/#numbers/representatives)

[从哪一头开始挑素数？](book/zh/natural-numbers.md#prime-run) 让连续合数各选一个不同的素因子。2184 拿走 13，2197 就无路可走。[试试从右边开始](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-run) · [长度不超过 30 的所有起点](research/prime_run.md)

[给每张牌一个不同的素数，最少要同乘几？](book/zh/natural-numbers.md#给每张牌一个不同的素数最少要同乘几) 把 2、4、8、15 都乘上 21 就能分配不同的素因子。只数两次，就能排除所有更小的乘数。[换一张牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-multiplier) · [研究日志](研究日志.md#prime-multiplier)

[只看两两的最大公因数，能找回卡片上的数吗？](book/zh/natural-numbers.md#gcd-recovery) 任意三张都说得通，四张可能矛盾。要求各张数值不同，原来的 SK 排座程序就能用来分配素数。[证明与核对](研究日志.md#gcd-recovery)

[四种素数够分给八张卡吗？](book/zh/natural-numbers.md#prime-pairs) 同对互素，跨对有共同素因子。去掉任何一张就够，八张一起却不够。[两种预算的证明](研究日志.md#prime-pairs)

[今天的表相同，明天还会相同吗？](book/zh/natural-numbers.md#gcd-windows) 连续七张卡只有 36 种最大公因数表，预报后续却需要 60 种状态。[恢复起点与证明](研究日志.md#gcd-windows)

[圈长都不同，还能等到最久吗？](book/zh/natural-numbers.md#distinct-cycles) 圈长互异总能达到最大阶。什么时候还能让每个人都动起来？

[循环节的两半加起来为什么有时全是 9？](book/zh/natural-numbers.md#midy) 用两半的和与差找回原分母的两组因子。

[三个 1 能同时通过三道整除测试吗？](book/zh/natural-numbers.md#sparse-digits) 只用零和恰好三个 1，7、29、43 中任选两个都能写出公倍数，三个一起却无解。

[把乘法变成加法，为什么得空一格？](book/zh/natural-numbers.md#schur-weights) 按素因子权重查颜色，填满表最多涂到 20，空出第 11 格可以涂到 21。[证明与搜索](research/schur_weights.md)

[为什么 42 必须空着，43 和 44 却能用？](book/zh/natural-numbers.md#multiplication-labels) 给 2 到 21 贴标签，把乘法变成加法。用表尾判断越界，最大标签至少要到 45。允许落入空格，44 就够。[证明与搜索](research/multiplication_labels.md)

[把数字擦掉，几条线索能找回整张加法表？](book/zh/natural-numbers.md#successor-clues) 给出 1 到 82 的乘法等式。八条相邻线索能排除所有单次素数交换，唯一恢复名字却需要九条。[证明与核对](research/successor_clues.md)

[只知道两张卡有整除关系，谁整除谁？](book/zh/natural-numbers.md#divisor-arrows) 从八张卡起，最多只有一条线的方向无法恢复。由此给出计数序列 A356831 的公式。[证明与核对](research/divisor_arrows.md)

[同一张卡拿三次，为什么比换一张更容易？](book/zh/natural-numbers.md#coprime-cards) 标出 1，保留互素关系，算一次最小乘积就能找出所有可能的结果卡。[证明与核对](research/coprime_cards.md)

[加进一个数，需要记的类别反而少了？](book/zh/natural-numbers.md#coprime-quotient) 保留互素测试和乘法越界信息，上限从 299 到 300，表内最少类别从 283 减到 282。这样的下降会无限次出现。[证明与核对](research/coprime_quotient.md)

[每一对数最终都能分开，为什么还能省下约 7.2%？](book/zh/natural-numbers.md#quotient-density) 18 和 24 只在两段上限内可以合并。保持互素测试与乘法越界信息，最少类别数占总数的比例趋于常数。[证明与上下界](research/quotient_density.md)

[最小值可以有多少种拼法？](book/zh/natural-numbers.md#最小值可以有多少种拼法) 61 个数相加与相乘都得 72，恰有三种最优拼法。不断添 2 并补足 1，最优拼法最终会稳定。换一组起始数字，并列最优的拼法可以任意多。[动手试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/product-sum) · [研究日志](研究日志.md#product-sum)

[为什么 31 能写成五个 1，也能写成三个 1？](book/zh/natural-numbers.md#为什么-31-能写成五个-1也能写成三个-1) 用同一个 SK 项反复添 1，或每次只保留余数。看循环怎样帮我们找到 8191 的两种写法。[换一对进制](https://tertiozhang.github.io/algebra-in-sk/#numbers/repunits)。

[只写 0 和 1，怎样找到 12 的最小正倍数？](book/zh/natural-numbers.md#suffix-tests) 用同一套 SK 选择器读取数字和回答问题。7 和 64 都有七种状态，允许根据上次回答选择下个问题，最坏却分别需要六问和三问。[试着区分七种状态](https://tertiozhang.github.io/algebra-in-sk/#numbers/suffix-tests) · [证明与边界](研究日志.md#suffix-tests)

[真因数加起来有 74，能留下恰好 70 吗？](book/zh/natural-numbers.md#weird-numbers) 用 SK 判断哪些数可以通过去掉多余的部分拼出来。把子集搜索化为余数第一次越界，还能得到一份关于 `2ᵏpq` 型奇异数的[上界证明草稿](research/weird_numbers.md#proof-draft-for-the-upper-bound)。[试算九个例子](https://tertiozhang.github.io/algebra-in-sk/#numbers/weird-numbers) · [中文推导](研究日志.md#weird-numbers)

[70 的全部因数为什么恰好能平分一次？](book/zh/natural-numbers.md#divisor-halves) 把 2 从右边移到左边，差距就缩小 4。对一类奇异数，余数本身充当开关，决定每个允许的选择都能配平，还是全部失败。[六个例子](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-halves) · [计数证明和连续减半](研究日志.md#divisor-halves)

[220 和 284 为什么能互相变回来？](book/zh/natural-numbers.md#220-和-284-为什么能互相变回来) 用同一个 SK 项连续求两次真因数和。再看[怎样从两个单位分数倒推亲和数](research/amicable.md#working-backwards-from-a-fraction)，以及为什么有些数只能走通一个方向。[换个起点](https://tertiozhang.github.io/algebra-in-sk/#numbers/amicable)。

[3 和 5 都能拆，15 呢？](book/zh/natural-numbers.md#3-和-5-都能拆15-呢) 把分母写成给出约数的 SK 项。用同一个程序判断能不能拆成两个单位分数，读出两个分母。[试试 15/16](https://tertiozhang.github.io/algebra-in-sk/#numbers/opposite-divisors) · [什么时候能逐个素数幂判断](research/opposite_divisors.md#when-local-tests-suffice)

[晚一点选标签，能省下几个程序？](book/zh/natural-numbers.md#晚一点选标签能省下几个程序) 两手不同的牌可以留下同一个等末牌的 SK 项。允许任选最优贴法，所需状态从 29 种减为 27 种。[换一张牌](https://tertiozhang.github.io/algebra-in-sk/#numbers/late-labels) · [为什么可以用森林计数](research/late_labels.md)

[为什么 36 会被跳过两次？](book/zh/natural-numbers.md#为什么-36-会被跳过两次) 把素因子指数写成可以接收动作的 SK 项，读出等比数列的前两项，再换一组动作数出整数公比的选法。为什么 288 和 800 的指数一样，前面的数对却不同？[换公比](https://tertiozhang.github.io/algebra-in-sk/#numbers/greedy-ratios) · [证明](research/greedy_ratios.md)

[把每个 1 都换成 2，答案还一样吗？](book/zh/natural-numbers.md#把每个-1-都换成-2答案还一样吗) 同样用十一个 1 写出 33，换成 2 却分别算出 240 和 258。为什么 11 乘 3 会生出新写法，从 33 起每次乘 3 都只保留六种多项式？[换个输入试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/integer-complexity) · [证明](research/integer_complexity.md)

[八个字母能装下所有三字母词吗？](book/zh/natural-numbers.md#八个字母能装下所有三字母词吗) 用一个 SK 项构造最短的环，改变每处最后一次选择，看它为什么会走完或提前停止。[试走一圈](https://tertiozhang.github.io/algebra-in-sk/#numbers/word-rings)

[每个人都能交到指定数量的朋友吗？](book/zh/natural-numbers.md#每个人都能交到指定数量的朋友吗) 从一串自然数构造带编号的关系图，再用两条边把两个三人圈连成一个六人环。[尝试换边](https://tertiozhang.github.io/algebra-in-sk/#numbers/degree-lists)

[数格点能知道面积吗？](book/zh/natural-numbers.md#数格点能知道面积吗) 给同一段 SK 边界不同的测量规则，比较带孔方框与实心五边形，用三次放缩的格点读数恢复面积。[切换图形](https://tertiozhang.github.io/algebra-in-sk/#numbers/lattice-area)

[从原点能看见哪些格点？](book/zh/natural-numbers.md#从原点能看见哪些格点) 用一个闭合 SK 项判断指定的可见与遮挡图案能否出现，并解释约六成的全局可见率为何容得下任意大的全遮挡方块。[选择图案](https://tertiozhang.github.io/algebra-in-sk/#numbers/visible-patches)

[一张余数表升一层后还能倒过来吗？](book/zh/natural-numbers.md#一张余数表升一层后还能倒过来吗) 让同一张模 3 表的三种实现作用在模 9 上，用每格两个读数判断哪些多项式在所有更高素数幂上仍是置换。[检查置换](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutation-lifts)

[什么数能整除一个多项式的所有取值？](book/zh/natural-numbers.md#什么数能整除一个多项式的所有取值) 从连续取值或系数清单计算固定除数，证明首一多项式在最坏情形下需要多少次查询。[切换多项式](https://tertiozhang.github.io/algebra-in-sk/#numbers/fixed-divisors)

[查多少个位置能断定每个数都恰好出现一次？](book/zh/natural-numbers.md#查多少个位置能断定每个数都恰好出现一次) 用有限次 SK 观察判定覆盖，构造最后一位才出错的例子，再把极大素数幂步长的行合并。[检查计数](https://tertiozhang.github.io/algebra-in-sk/#numbers/exact-covers)

[第一个绝对值大于一的系数从哪里来？](book/zh/natural-numbers.md#第一个绝对值大于一的系数从哪里来) 从素数逐步构造分圆多项式。三次移位解释第一个 −2，同样的方法可以构造任意整数系数。[选取系数](https://tertiozhang.github.io/algebra-in-sk/#numbers/cyclotomic)

[怎样用一条路线写出一组整数解？](book/zh/natural-numbers.md#怎样用一条路线写出一组整数解) 同一条 LR 路线既能更新马尔可夫方程的三个数，也能合成两个作用在数对上的 SK 函数。沿唯一的回程读回地址。[切换路线](https://tertiozhang.github.io/algebra-in-sk/#numbers/markov-routes)

[一样久到达，路上也一样吗？](book/zh/natural-numbers.md#power-meetings) 模 2048 时六次方和十次方让每个起点同时到达各自的终点，但两条路径合并的时间可以不同。[切换观察间隔](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-meetings) · [分类和提问下界](research/power_meetings.md)

[平方会错过哪个余数？](book/zh/natural-numbers.md#平方会错过哪个余数) 模 56 时，2 的三次方是幂等元 8，反复平方却永远错过它。对所有底数共同求指数时，只有模 8 和模 24 需要把单位群的指数提高。[换一种步子](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-arrivals)

[哪些余数能把因子分开？](book/zh/natural-numbers.md#哪些余数能把因子分开) 从一个平方后不变的余数读出两组互素因子，再看两个余数怎样分开四种素数幂。[更换余数](https://tertiozhang.github.io/algebra-in-sk/#numbers/idempotent-splits)

[哪些因数之和有两种凑法？](book/zh/natural-numbers.md#哪些因数之和有两种凑法) 从 7 造出完全数 28，再从 28 读回 7。它的真因数之间只有两条消去共有项后的代换等式。[试着凑数](https://tertiozhang.github.io/algebra-in-sk/#numbers/perfect-divisors)

[同时乘几，第一次看出 5 和 10 的差别？](book/zh/natural-numbers.md#factorial-fiber) 从同一个阶乘开始整除的两个数，第一次将它们分开的乘数必为素数幂。[逐个乘数比较](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-fiber) · [为什么下标 16 比 15 容易区分](research/factorial_fiber.md)

[阶乘的末尾能恰好有五个零吗？](book/zh/natural-numbers.md#阶乘的末尾能恰好有五个零吗) 两个端点给出全部答案。5、10 和 120 进制在每个阶乘上数出的零都一样，判断它们只需找第一次出现零的位置。[更换进制](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-zeros)

[哪些牌可以按递增顺序留下？](book/zh/natural-numbers.md#哪些牌可以按递增顺序留下) 每张牌只记一个堆号，就能找回一条最长选法，并证明它已经最长。同样的堆号，有时允许两种或四种选法，恰好三种却不可能。[发牌试试](https://tertiozhang.github.io/algebra-in-sk/#numbers/patience-ranks)

[几辆车能停下来？](book/zh/natural-numbers.md#几辆车能停下来) 任选两个 0 到 3 的数就能构造一份让三辆车都停下的偏好表。圆周上的空位给出解码方法。[改变偏好与编码](https://tertiozhang.github.io/algebra-in-sk/#numbers/parking-flow)

[这些三元组至少要用到多少种对子？](book/zh/natural-numbers.md#这些三元组至少要用到多少种对子) 三张卡至少用六种对子，第四张可以一个新对子也不添。反过来用同一组数位，可以算出给定对子预算时最多能放几张卡。[摆放三元卡](https://tertiozhang.github.io/algebra-in-sk/#numbers/colex-faces)

[什么时候能用一个数记住整排筹码？](book/zh/natural-numbers.md#什么时候能用一个数记住整排筹码) 由空格位置直接预测分配终局。在空棋盘上各试一次，就能判断两串投放是否对所有棋盘等效。[试两种分配次序](https://tertiozhang.github.io/algebra-in-sk/#numbers/chip-path)

[哪个幂次最先分得清两张清单？](book/zh/natural-numbers.md#哪个幂次最先分得清两张清单) 两组三个数的和、平方和都相同，立方和才分得开。照一次镜子，就能判断它们能否由同一套平移规则生成。[比较两组数](https://tertiozhang.github.io/algebra-in-sk/#numbers/power-twins)

[一圈数能从连续几项的和还原吗？](book/zh/natural-numbers.md#一圈数能从连续几项的和还原吗) 从读数算出全部非负整数解，还能预测再看一个窗口会留下多少解。[修改读数](https://tertiozhang.github.io/algebra-in-sk/#numbers/window-fibers)

[一条骨牌长条的两端能记住什么？](book/zh/natural-numbers.md#一条骨牌长条的两端能记住什么) 同一 SK 算子计算摊平、卷成圆筒、扭半圈三种铺法数。十六次普通测量足以预测任意左右拼接。[动手挖格子](https://tertiozhang.github.io/algebra-in-sk/#numbers/domino-strips)

[丢了一枚砝码还能称多重？](book/zh/natural-numbers.md#丢了一枚砝码还能称多重) 从天平的三种放法推得三的幂。任意丢一枚后，要求各自称满和要求共同称得最远，会选出不同的砝码。[试着称一个数](https://tertiozhang.github.io/algebra-in-sk/#numbers/balance-weights)

[第几次会划掉哪个号码？](book/zh/natural-numbers.md#第几次会划掉哪个号码) 圆周上隔一个划一个，同一个奇数给出次序和标号。若圈大小未知，纯 SK 程序交出空清单、唯一解或无限解列。[正反试算](https://tertiozhang.github.io/algebra-in-sk/#numbers/circle-order)

[三个号码能写下一整棵树吗？](book/zh/natural-numbers.md#三个号码能写下一整棵树吗) 用 SK 从号码串还原标号树，再从打乱的边读回原串。只数两个号码出现几次，就能算出有多少棵同度数的树含指定边。[试着改写三个号码](https://tertiozhang.github.io/algebra-in-sk/#numbers/prufer-trees)

[两种分解连因子个数也会不同吗？](book/zh/natural-numbers.md#两种分解连因子个数也会不同吗) 只许用除以 4 余 1 的数作因子，441 有两种等长分解。改成除以 5 余 1，1296 的两种分解就有不同长度。[运行同一个 SK 枚举算子](https://tertiozhang.github.io/algebra-in-sk/#numbers/hilbert-factors)

**[《从 S 和 K 开始的数学》第一册](book/zh/README.md)** · [English edition](book/en/README.md)

从[第一课](book/zh/01-reading.md)开始，先读短式，再代入和展开，用两条基本规则核对它为什么成立。借此认识有序对、结合律、群和无限序列。到[第八课](book/zh/08-counting.md)，同一个复合算子还能做乘法。八课共 24 道练习，附解答。

## 已验证的实验

[打开英文交互图谱](https://tertiozhang.github.io/algebra-in-sk/) · [矩形带](https://tertiozhang.github.io/algebra-in-sk/#splice) · [半加器](https://tertiozhang.github.io/algebra-in-sk/#half)

切换输入，查看运算表，或阅读闭合 SK 项。[生成程序](research/atlas.py)对矩形带等有限表的每一格用两个规约器逐步核对。部分专题会把 SK 项导出供浏览器执行，生成数据时只核对选定的算例。修改算子后运行 `python3 -B research/atlas.py --write` 更新数据。

**复现已有数学时，先写清要复现的结构和必需条件。** [正方形对称](https://tertiozhang.github.io/algebra-in-sk/#swap)的八个变换全部找到了。图谱中的四分之一转和反射一起生成整个 D₄。每组候选必须满足该目标的全部要求。额外性质的反例保存在 Archive。

在 `F a b →* c` 中，F、a、b、c 都可以是由 S、K 和应用构成的项。同一项能扮演不同角色。K 可以表示布尔真，也能充当左投影。运算本身也可以成为输入或输出，如 `G F →* H`。只靠这种统一的表达形式和两条规约规则，能在 SK 内部复现和探索多少数学？这里讨论可表示的对象和可计算的运算。有限项无法逐个表示所有实数，也无法实现不可计算函数。

**只写下群公理，程序能连同“群元素是什么”一起找出来吗？**

运行 `python3 -B research/joint_groups.py`。[联合搜索](research/joint_groups.py)从候选 SK 项生成封闭集合，寻找单位元、乘法和逆运算。没有输入目标运算表或指定元素编码。预算内得到 62 组实现、3 个不同载体，按同构合并后只剩一种群。

打开[英文图谱里的二阶循环群](https://tertiozhang.github.io/algebra-in-sk/#group)，从 A 切换到 B。同一对 SK 项交换了单位元和生成元的角色，生成元自乘从 9 步变为 12 步。C 用另一对项，只需 8 步。[研究日志](研究日志.md)还记录了如何把不同表示放在一起，搜索能使商集成为群的等价关系。

更有意思的是，`S K K` 在 A 和 B 中都负责求逆。作为群元素，它在 A 中是单位元，在 B 中却是生成元。

## 一个反例能排除多少候选？

[保留幂等律，撤去逆元要求](https://tertiozhang.github.io/algebra-in-sk/#idem)，沿用相同的两个元素。形如 `K u` 的乘法会忽略左输入，无法对两个不同元素都满足右单位律。所以不用填写 u 就能排除这一整族。

[部分项搜索](research/require_idempotence.py)在 SK 表达式还有空位时就检查冲突。以表示 A 为例，至多 8 叶的 11,418 个闭合正规形只需完整构造 1,048 个。对照穷举在相同规约预算下得到完全相同的 36 个解。这个数字衡量候选生成量，耗时需要另外测量。

## 固定程序，只换一个元素呢？

[同一算子，两套规律](https://tertiozhang.github.io/algebra-in-sk/#carrier)固定乘法和单位元。{e, a} 是群，{e, z} 是半格，二者分别满足结合律。放在一起仍然封闭，结合律却失效了。[搜索程序](research/carrier_change.py)先代入自由符号，判断哪些失败能安全地推广到其他表示。

[把 z 变成吸收零元](https://tertiozhang.github.io/algebra-in-sk/#zero)，只改一格就能恢复结合律。[双空位搜索](research/adjoin_zero.py)先利用不依赖第一个空位的那一行求出第二个空位。255,618 种搭配中只需编译 14 组，放宽规约预算后全部通过。

[空位顺序实验](research/hole_order.py)从含空位的规约结果推断三个未知量的求解次序。68 种填法编译成 56 个不同的 SK 项，实现同一张表。只看某一行测试会误合并候选。在双空位对照中，六个候选在这一行表现相同，却分别能搭配一至七种填法。

[两个空位互相依赖时](research/coupled_holes.py)，仍能按需逐个展开节点。其中一个解换上恒等算子后，从 50 叶缩到 43 叶，九格乘积的规约总步数却从 283 增到 284。再认出其中藏着的旧乘法，一起改写，才降到 29 叶、226 步。

[运算表之外](https://tertiozhang.github.io/algebra-in-sk/#reader)展示了三个乘法程序，九格结果和每格步数完全相同。同一个 SK 算子却能从三个程序中分别读出 e、a、z。这个[构造](research/rewrite_scope.py)允许读出任意放入的闭合 SK 项，关键是读取时使用了载体外的输入。

[允许元素彼此应用，会得到多少对象？](research/selector_quotient.py) 三个元素能生成无穷多个正规形，原来的乘法随之失去结合律。要求乘法恢复结合律，且相等的项在乘法和 SK 应用中都能互换，就只有一种非平凡的分法，恰好分成三类。

[只给乘法一个参数](https://tertiozhang.github.io/algebra-in-sk/#partial)，把得到的程序交还给乘法自己。[搜索](research/partial_reader.py)找到了 `H e (H a) →* w`，其中 H = C w。把两处 H 换成同一家族的不同实现，`Hₓ e (Hᵧ a) →* y`，得到的恰好是右投影。

[换一种实现 J](https://tertiozhang.github.io/algebra-in-sk/#reader)，九格乘积不变，同一个外部探针也能读回相同的项。可是只用 J、e、a、z 和应用，任意长的固定表达式都无法对三种选择一一读回。[七状态证明](research/internal_observation.py)给出了这两种读取方式的边界。

## 规律从哪里来

**两个程序都只会从输入中挑一个。把它们共同满足的等式全部留下，我们还能造出第三种行为吗？**

![红圆与蓝方拼出红方，颜色取自左边，形状取自右边。](docs/splice.svg)

可以。一个程序永远选左边，另一个永远选右边。新程序选左边的颜色、右边的形状。红圆和蓝方拼出红方，它与两个输入都不同，却符合前两个程序共同满足的每一条恒等式。

关键在那个“或”字。“结果等于左边**或**等于右边”允许在两条等式之间选择。仅仅保留共同成立的恒等式，就会失去这个限制。

## 我们想理解什么

数学家常从具体运算中提取规律，随后在完全不同的对象上认出同一组规律。我们也可以直接给定符号公理，把元素表示、常量、运算和适当的等价关系都作为未知量。以整数为例，可以先写出希望加法和乘法满足的关系，再问哪些载体和算子能实现它们。另一条可行路线是先搜索有限表，再构造 SK 实现。

第一阶段有意复现已有数学。研究者可以预先知道目标、选择起点和设计剪枝。每轮都在[研究日志](研究日志.md)区分给程序的条件、程序搜出的结果、人工证明和仍然未知的部分。项目使用 AI 辅助研究与编程。

## 第一次运行

建议用 Python 3.11 或更新版本，只用标准库。保留默认的断言检查，不要使用 `-O`。

需要加速时，可在仓库根目录运行 `make -C native`，让共用 `reduce_both` 的实验自动使用 [C11 双规约器](native/README.md)。用 `SK_ENGINE=python` 可切回原 Python 双规约。独立实验可以用 `python3 -B verify.py -j 6` 并行复核。Python 的 `boolean_tables`、`boolean_grid` 和命令行 `build/sk-search` 会自动选择 CPU 或 Metal。运行 `make -C native check-metal` 可在 Mac 上执行含 GPU 的完整测试。无 Metal 设备时用 `make -C native check`。

```sh
git clone https://github.com/tertiozhang/algebra-in-sk.git
cd algebra-in-sk
python3 -B research/first_last.py
```

第一行末尾的 `66 9 210` 表示，程序用 x、y、z 写出变量共出现一至三次的 66 个表达式。按两个算子的输出分成 9 组，得到 210 对共同相等的表达式。筛选后剩三条基本规则。

| 规则 | 直观含义 |
|---|---|
| x ⋆ x = x | 相同的东西拼起来不变 |
| (x ⋆ y) ⋆ z = x ⋆ z | 先拼左边，中间项消失 |
| x ⋆ (y ⋆ z) = x ⋆ z | 先拼右边，中间项也消失 |

**有限搜索怎么能回答任意长度的问题？** 左投影只读表达式的第一个变量，右投影只读最后一个。后两条规则可以逐层去掉中间的分支，最后只剩首尾变量。如果它们相同，再用第一条。这个推导对任意长度成立。

从空白运算表出发，程序在四个元素上第一次找到两边都会影响结果的模型。数学上称为**矩形带**。它的元素能按行列排列，拼接就是取左行、右列。日志里有从表中恢复行列坐标的一般证明。

## 为什么选 SK 演算

SK 程序只有两个原始符号和函数应用。函数应用向左结合，计算时反复使用两条改写规则。

```text
K x y    → x
S f g x  → f x (g x)
```

所以 K 取左边，S K 取右边，因为 `S K x y → K y (x y) → y`。再令有序对满足 `P a b u = u a b`。这样 `p K` 读出第一个属性，`p (S K)` 读出第二个。拼接操作就可以写为 `J p q = P (p K) (q (S K))`。程序把 J 编译为含 42 个 S、K 叶子的闭合项，逐项核对四个元素的 16 种输入组合，还验证了带四个自由符号的等式。

这里有一个容易忽略的前提。若输入是任意不可拆的自由符号，闭合项 F 能把 `F x x` 规约到 x，则把两个 x 分别标记后，同一条路径仍会留下其中一个。换成编码好的有序对，程序才能读出内部属性。**每次更换表示，都要说清什么可以代入、什么算相等。**

## 沿着同一个问题走下去

| 问题 | 可以复核的结果 | 实验 |
|---|---|---|
| 只看拼接表，能读出几何吗？ | 允许交换输入顺序，24 个排列中剩下正方形的 8 种对称。 | [square.py](research/square.py) |
| [程序本身能组成群吗？](https://tertiozhang.github.io/algebra-in-sk/square.html) | 在四个顶点上作用相同的程序视为同一元素。两个搜出的 SK 项负责八种对称的乘法与求逆。 | [program_group.py](research/program_group.py) |
| [程序能比完成同一任务的所有正规形都短吗？](https://tertiozhang.github.io/algebra-in-sk/square.html#iteration) | 通用三次迭代的闭合正规形至少 11 叶。允许内部规约时，10 叶的项可以展开成 16 叶。 | [cube_certificate.py](research/cube_certificate.py) |
| [同一个程序少给一个参数会怎样？](https://tertiozhang.github.io/algebra-in-sk/square.html#extensions) | 同一 SK 项在 139 个五元素集合上都实现右投影。按正规形判等，保留其部分应用后分出 4 个同构类。 | [partial_extensions.py](research/partial_extensions.py) |
| [同一个右投影能带有任意的有限状态转移吗？](https://tertiozhang.github.io/algebra-in-sk/square.html#states) | 状态携带转移规则，固定的 SK 读出器区分各个状态。三状态上的 27 种自映射共享同一张二元运算表。 | [observable_states.py](research/observable_states.py) |
| [换成模 3 加法，哪些转移还能实现？](https://tertiozhang.github.io/algebra-in-sk/square.html#addition) | 6 种置换都能实现。再要求元素直接应用也满足结合律，剩下 3 种平移。共用单位元 0 时只剩恒等转移。 | [row_factor.py](research/row_factor.py) |
| [同样的重置和拼接背后能有不同的群吗？](https://tertiozhang.github.io/algebra-in-sk/groups.html) | 直接应用能区分 C₄ 和 V₄。一次固定乘积无法保证辨认群类型，两次不同的非单位元自乘能恢复整张带编号的表。 | [hidden_groups.py](research/hidden_groups.py) |
| [第一次能分得最细，两次也最优吗？](https://tertiozhang.github.io/algebra-in-sk/groups.html#capacity) | 五种形状下，一次最优的编码始终只能分出四类颜色。另一种编码两次能分出九类。 | [color_capacity.py](research/color_capacity.py) |
| [状态能提供构造自身的程序吗？](https://tertiozhang.github.io/algebra-in-sk/groups.html#reuse) | 对这一族编码，17 叶的固定项取出构造程序。探针从 3,015 叶缩到 37 叶，六个输入各多规约 176 步。 | [recover_builder.py](research/recover_builder.py) |
| [换掉编码，还能保证恢复哪些状态？](https://tertiozhang.github.io/algebra-in-sk/groups.html#uniform) | 恰好是由已给状态通过重置和直接应用生成的闭包。六状态实例有 5 对生成元。 | [uniform_recovery.py](research/uniform_recovery.py) |
| [在环上标记一个位置能实现多少种运算？](https://tertiozhang.github.io/algebra-in-sk/cycle.html) | n 个位置上的标记最小周期为 d，恰好有 nᵈ 种跨编码的一元映射。八个位置中标记一个，就从 8 种增至 16,777,216 种。 | [marked_cycle.py](research/marked_cycle.py) |
| [哪一步应该先算？](https://tertiozhang.github.io/algebra-in-sk/cycle.html#order) | 倒过来读三个位置，归零程序从 551 叶缩至 491 叶，每个输入的规约步数都不变。240 种布局共 14,991,360 棵决策树，可合并成 19,216 个子问题。 | [cycle_order.py](research/cycle_order.py) |
| [递归方程有解，程序就一定能统一选出一个吗？](https://tertiozhang.github.io/algebra-in-sk/cycle.html#equation) | 68 叶的程序无需知道环长就能找到首个标记。在有限状态图上，停走方程有跨编码统一解，当且仅当每个长度大于 1 的环都有标记。 | [first_mark.py](research/first_mark.py) |
| [同一个动作能分清三个次数吗？](https://tertiozhang.github.io/algebra-in-sk/cycle.html#counts) | 做 2、7、11 次，任意一对最多用三个状态就能分清。同时区分却至少要六个。可逆和不可逆的动作都能达到最小值。 | [count_separation.py](research/count_separation.py) |
| [三个转盘一起走](https://tertiozhang.github.io/algebra-in-sk/cycle.html#parallel) | 3、4、5 格转盘合起来能读出 60 种组合。加一个只经过一次的起点，就能读出第 61 种。总共 13 格的独立可逆计数器无法做到这一点。 | [parallel_counts.py](research/parallel_counts.py) |
| [从一个动作得到加法](https://tertiozhang.github.io/algebra-in-sk/carry.html) | 同一个 SK 项把 27 个动作变成 9 张加法表，按同构只剩 2 种群。加入同一个额外输入诱导的动作后，27 种扩展两两不同构。 | [carry_groups.py](research/carry_groups.py) |
| [两条无限流何时相等？](https://tertiozhang.github.io/algebra-in-sk/streams.html) | 固定有序对构造后，k 步得到的正规形至多依赖前 ⌈k/2⌉ 项。若只要求取头和取尾的读数相同，单个 S 就能区分两条逐项相等的流。 | [stream_equality.py](research/stream_equality.py) |
| [从无限流上的两个运算得到整数环](https://tertiozhang.github.io/algebra-in-sk/integers.html) | 保留原有作用相等，要求拼接和换向尊重相等，最小的等价关系恰好按净位移分类。代入给出乘法，K 本身表示 +1。 | [stream_integers.py](research/stream_integers.py) |
| [同一个 SK 乘法程序，四个不同的环](https://tertiozhang.github.io/algebra-in-sk/quadratic.html) | 要求这套代入规则尊重相等，迫使 AB = BA。只改变代表 t² 的操作串，就能在同一加法群上得到不同的二次环。 | [quadratic_words.py](research/quadratic_words.py) |
| [加法还能保留次序吗？](https://tertiozhang.github.io/algebra-in-sk/quadratic.html#order) | 对这套自由群代入，只需测试 AA 和 AB 即可判定任意长度平方规则的结合律。恰好 A 和 B 的所有群幂成立。 | [free_products.py](research/free_products.py) |
| [能用结合律判定相等吗？](https://tertiozhang.github.io/algebra-in-sk/probe.html) | 纯 SK 栈判定平方规则。令 d = u⁻¹v，只问 ddA 是否给出结合乘法就能判定相等。允许提前停止的两次提问常常更快。 | [associativity_probe.py](research/associativity_probe.py) |
| [几个问题能辨认一个未知串？](https://tertiozhang.github.io/algebra-in-sk/grid.html) | 4×4 网格上固定前缀需要 15 问，按回答选前缀或允许固定前后缀都只需 6 问。两个 SK 读出器重新构造出矩形带。 | [probe_grid.py](research/probe_grid.py) |
| [一次提问能选出任意子集吗？](https://tertiozhang.github.io/algebra-in-sk/copy.html) | 允许复用未知串和它的逆元，任意给定的有限候选集上都能用一问选出指定子集。辨认十六个串只需四问，这套程序的规约成本却更高。 | [copy_grid.py](research/copy_grid.py) |
| [同向复制多少次才能选出对角线？](https://tertiozhang.github.io/algebra-in-sk/copy.html#direction) | 在自由群网格上，任意正次数的同向复制都不能扩充可选集合。正反各一次则能选出任意两个行列都不同的点。 | [directional_words.py](research/directional_words.py) |
| [多问一次能少用几次未知项？](https://tertiozhang.github.io/algebra-in-sk/budget.html) | 在 4×4 网格上限定四问，固定列表最少用 16 次未知项或其逆，按回答选择问题最坏只需 9 次。放宽到六问，两者都只需 6 次。 | [four_copies.py](research/four_copies.py) |
| [一次能选出无限对角线吗？](https://tertiozhang.github.io/algebra-in-sk/copy.html#infinite) | 只拼接常量、输入和群逆元，有统一问数上限就无法判定 i = j。让同一个输入程序换一套字母运行，一问就够。 | [infinite_grid.py](research/infinite_grid.py) |
| [从直线到抛物线](https://tertiozhang.github.io/algebra-in-sk/polynomial.html) | 用固定群字代入，一问恰能选出有限组直线和点的并或全平面。让输入自己生成下一次的字母，就能判定任意整数系数多项式关系 j = P(i + j)。 | [word_polynomials.py](research/word_polynomials.py) |
| [任意两条规律都有解，三条就一定有解吗？](https://tertiozhang.github.io/algebra-in-sk/compatibility.html) | 四点拼接有四组最小冲突，每组恰好三条。三个 SK 程序足以覆盖全部 23 组可满足的目标。 | [law_bundles.py](research/law_bundles.py) |
| 允许丢失信息会怎样？ | 旋转、反射、擦除能生成四点上的全部 28 种合法变换。 | [folds.py](research/folds.py) |
| 加入第三种颜色呢？ | 同样配合可逆操作，完全擦除只生成 153 种变换，合并两色却能生成全部 1,449 种。 | [merge_cost.py](research/merge_cost.py) |
| 复制能让一个输出同时读取两个输入吗？ | 四点上的变换从 28 种增至 36 种，每个输出属性仍至多依赖一个输入属性。 | [duplicate.py](research/duplicate.py) |
| 要让串行复合生成全部自映射，还差几个操作？ | 至少两个。局部交换和单点合并就足够。 | [local_gates.py](research/local_gates.py) |
| 两条串行分支最后仅拼接一次呢？ | 只需补一个操作。四点上有 48 种选法，半加器是其中一种。 | [final_join.py](research/final_join.py) |
| 一个是非问题需要多少状态？ | 判断两个属性的编号是否相同只需两种答案，若还要支持后续拼接，就必须保留全部 n² 个状态。 | [shared_state.py](research/shared_state.py) |
| 同样多的状态是否同样容易区分？ | 在 16×16 网格上，两种是非观察都要保留全部 256 个状态，一种需 15 个固定双向探针，另一种只需 4 个。 | [probes.py](research/probes.py) |
| 只规定结合律和交换律呢？ | 四元素上有 1,140 张表，消去重命名后剩 58 类。 | [semigroups.py](research/semigroups.py) |
| 自指计算能否充当时钟和记忆？ | 在指定的规约顺序下，两条互不相交的轨道各经过 81 步精确回返。 | [clock_bit.py](research/clock_bit.py) |

## 自己给出规律

```sh
python3 -B research/synthesize.py F 'F(x,x)=x' 'F(F(x,y),z)=F(x,F(y,z))' --trace
python3 -B research/synthesize.py F,G,H 'F(G(x,y))=x' 'H(G(x,y))=y' --all --trace
python3 -B verify.py
```

第一条命令会找到 K 和 S K，并打印规约过程。第二条同时寻找一种打包方式和两个解包算子。[求解器](research/synthesize.py)默认搜索至多三个叶子的函数体，每侧至多规约 64 步。找到公共规约结果可以作为证明，预算耗尽时结论仍然是未知。

[联立搜索](研究日志.md#adaptive-equation-holes)可以在算子尚未填完时规约。例如 F、H 都是 `S K □` 这种形状，就都会返回输入本身。于是同一个 `G x y` 必须既等于 x 又等于 y，整支都可以排除。求解器会根据中途结果改选下一条等式或下一个空位。**所有目标等式都有证明**才接纳一组解。

按[符号约定](EXPERIMENTS.zh-CN.md#equation-symbols)，**待求算子**是要找的答案，**自由变量**代表任意输入，**占位符**标记尚未确定的部分。整组等式决定占位符需要确定到什么程度。

试运行 `python3 -B research/synthesize.py k 'k=K' --body 1 --all`。待求算子 `k` 和基本组合子 `K` 分属不同类型，只有 `k = K` 通过。若没有声明 `k` 待求，它就是自由变量。

当前验证清单见 [verify.py](verify.py) 的 `EXPERIMENTS`。其中[教材重放](research/book_replay.py)读取中英文第一册八课各自的首个代码块，另有[自然数与素数两章的读数抽查](reviews/numeral_readings.py)可单独运行。想看合成搜索的组合爆炸、失败的复用尝试、完整 C++ 重放与数据来源，请读[实验方法](EXPERIMENTS.zh-CN.md)。[2018 年的 monadic 源码快照](code/project/monadic/)保留早期求解器，新实验集中在 [research](research/)。

欢迎在 [Issues](https://github.com/tertiozhang/algebra-in-sk/issues) 提交反例、更短的 SK 实现或值得复现的数学问题。

## 授权与引用

| 内容 | 适用条款 |
|---|---|
| 项目软件，包括历史源码、构建脚本和文档中的代码示例 | [MIT](LICENSE)。分发副本或实质性部分时，保留版权与许可声明。 |
| 中英文首页、入门教材、实验指南、研究日志的原创文字和原创图解 | [CC BY 4.0](LICENSES/CC-BY-4.0.txt)。分享时请署名、链接许可证并注明所做的修改。 |

文档建议署名为「[Algebra in SK](https://github.com/tertiozhang/algebra-in-sk)，tertiozhang 与项目贡献者，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)」。请保留各自的具体署名。第三方作品仍适用原有条款。对不受版权及相关权利保护的数学事实和原始结果，上述声明不增加任何限制。独立数据集未另行授权。

学术引用请参阅 [CITATION.cff](CITATION.cff)，或使用 GitHub 首页的 **Cite this repository**。建议注明实际运行的提交号，方便他人复现。
