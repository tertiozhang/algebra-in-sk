# 计算捷径速查 · Computational shortcuts

[跳过重复计算](#skip) · [少做观测](#observe) · [缩小搜索](#search) · [底层执行](#engine) · [复查易错替换](#limits) · [实验总索引](methods.md)

先问**最后要读出什么**。例如，洗牌实验里要读精确计数，就查 `Probe`。只问特定位置的奇偶，才查 `Fast`。同一份输入，这两种任务允许跳过的计算不同。

用 `try_reduce(term, shortcuts=True)` 可在规约前[自动查找和替换](shortcut_rules.md) A01、A03、A04、A05 中符合条件的表达式。`.rules` 列出命中编号。其余条目供查阅。默认保留原项和原始步数。

按模块名、算子名或问题查找，例如在仓库根目录运行：

```sh
rg -i '洗牌|Fast|shuffle_probe' research/{shortcuts,methods}.md
rg -i '占位符|空位|holes' research/{shortcuts,methods}.md
```

**怎样读证据。** “步”指普通树上 S 或 K 的一次收缩，未乘以核对器数量。除非另注，表中的步数是指定输入的结果。提问次数、候选数、表长、程序长度和实际耗时分别比较。只写了数学判据的行没有承诺更快。点每行的链接查推导、构造或复现程序。

<a id="skip"></a>
## 跳过重复计算

| 编号和任务 | 必须先确认 | 可以直接做什么 | 证据与边界 |
|---|---|---|---|
| A01 洗牌奇偶 `Fast` | L 是 Lyndon 词，m 是第一叠中 L 的整块重数。第二叠是串接 r 份 L 的**一叠**，r 为 2 的幂 | 不算完整的 C(m+r,r)。若 ⌊m/r⌋ 为偶数，最大词的抽法数就是奇数 | [原理](shuffle_probe.md) · [程序](shuffle_probe.py)。m=8 的三询问解码从 571,756 步到 43,456 步。m=1、r=3 会判错 |
| A02 洗牌最大词 `Win` | 各叠内部保序，按来源区分抽法，K 排在 S 前面 | 先分解，再按 Lyndon 块从大到小归并。每种块的总重数阶乘除以各叠该块重数阶乘之积，跨块相乘 | [洗牌证明](shuffle_probe.md#the-leading-term)。SK 合并两叠，宿主实现一般计数。直接对整叠排序会错 |
| A03 逐字入栈 `Act w` | w 非空，输出按字母和分隔线判等 | w 为 Lyndon 词时可改为整块 `Push w`，否则按唯一分解逐块处理 | [程序](lyndon.py) · [证明](lyndon.md)。同一后续 KSKS 上，KKSKS 为 4,866 → 2,343 步，K 却为 2,166 → 2,180 步 |
| A04 连续入栈 `Safe` | u、v 非空。先放 v 再放 u，uv 是拼接。所有输入均为规范分解时需 u < v，允许任意分块时需 uv < v | 条件成立就用一次 `Push (uv)`。分别只用空清单、单块清单 [uv] 即可判定这两条全称命题 | [两种判据](lyndon.md#two-different-universal-tests)。u=K、v=KK 能区分两个输入域 |
| A05 交替向下取整 | 1 ≤ a < b，R_d(x)=d⌊x/d⌋，每轮各用一次，轮数至少 a/gcd(a,b) | 两种顺序都可直接取一次 R_lcm(a,b) | [轮数证明](alternating_rounds.md#the-exact-number-of-rounds)。不能照搬到交替取余 |
| A06 互素商的连续除法 | 采用文中有限乘法相容商，代表除数已嵌入动作 D | 复合已构造的 D，再作用于上限，避免把尚未执行的商反复当除数 | [代价对照](coprime_quotient.md#an-alternative-encoding-and-a-cost-trap)。n=300、(1,1) 为 3,663,248 → 26,877 步，不含建表。前者来自迭代 Python 对照 |
| A07 取商和余数 `Div` | 本项目 Church 自然数，正除数，两个结果都需要 | 让一次除法把商和余数一起传给后续处理器 | [定义](number_division.py)。在普通树上复制未求值的除法项仍可能重算 |
| A08 只判整除 `TEST` | 采用指定后继表示和整除观察 | 消费足够的除数前缀就选分支 | [实现与输入测试](number_divisibility.py)。不能由此推出已得到完整商 |
| A09 比较后分支 `choose(V6, …)` | 用文中编码比较两个自然数 | 一次比较直接选小于、等于或大于的后续项 | [实现](number_choice.py)。不要先求三份布尔值 |
| A10 矩形带内的长乘积 | 运算满足幂等律和两种括号下的三项删中律 | 只取首项和末项做一次运算，相同则只留一项 | [首尾规律](first_last.py)。单有结合律或幂等律不够 |
| A11 两平方和目标除四 | x²+y²=4n，0 ≤ x ≤ y | 改求 n，再把两坐标同时翻倍，保留原排序 | [算子和代价](square_quarter.md)。若输入已保留四的幂，[先读因子](square_guard.md)可避免展开大数 |
| A12 两平方和目标减半 | 目标 2n，从小到大枚举第一坐标或坐标差 | 在 n 上交换两种顺序，取 (x,y) 后返回 (y−x,y+x) | [顺序证明](square_descent.md#why-two-works)。50 的最小首坐标解为 (1,7)，沿用原顺序会得到 (5,5) |
| A13 只判两平方和可表示性 | 正整数已给出素因子分解，允许零坐标 | 只取模四余三且指数为奇数的素数之积 R。R=1 即可表示，R 也是最小补乘数 | [判据](prime_readings.md)。不含分解成本，不输出坐标 |
| A14 倒数幂和的二因子次数 | 正等差分母、正整数指数 e。约去共同二因子 2ᵇ 后步长为奇数 | 取归一化分母中最大的二因子次数 t，答案为 −e(t+b)，无需通分 | [其他步长另有两支](harmonic.md#prediction)。二因子次数非负不保证整和 |
| A15 杨辉三角行前缀的公因数 | n ≥ 2，从第 1 列到第 j 列，j < n | 从 n 出发，每越过一个不大于 j 的 p 的正幂就除一次 p，至多除去 n 中 p 的全部次数 | [只访问必要列](pascal_gcd.md)。p 只取 n 的素因子 |
| A16 二项式系数的素因子次数 | p 为素数，要读 C(x+y,x) 中 p 的指数 | 数 x 与 y 在 p 进制相加的进位次数，连续区段可先合成进位动作 | [进位块](kummer_blocks.md)。合数底不能直接套用 |
| A17 阶乘尾零 | 已知底数 b ≥ 2 的分解 | 对各 pᵉ 计入 n! 中 p 的次数，除 e 向下取整，再取最小值 | [逆向查询](factorial_zeros.md)。无需生成 n! |
| A18 首次返回 | 确定性映射，各步的返回点数有限 | 从第 n 步全部返回点数中减去真因子对应的首次返回点数 | [因子反演](period_inversion.md)。点数除以 n 才是最小周期为 n 的轨道数 |
| A19 受限洗牌数的素因子次数 | 每个前缀各叠已取张数弱递减，总数 n，素数 p。只求指数 | 对每个 d=p,p²,…≤n，用 ⌊n/d⌋ 减去能被 d 整除的钩长个数，再求和。无需构造洗法数 | [推导](hook_layers.md) · [SK](hook_layers.py)。两叠各两张，只看 d=2 会误判奇偶 |
| A20 五进制阶乘末个非零位 | 读入 n 的五进制位，观察 n! 去掉所有 5 后的模 5 余数。任意前后文 | 按两槽上的作用查 16 项表，任意块可换成至多三位。连续四遍相同块可整段跳过 | [最短代表与证明](factorial_unit.md) · [搜索](factorial_unit.py)。块首的零不能随意去掉，不适用于十进制 |
| A21 批量比较十进制后缀 | 两个正前缀各接 k 位十进制数，比较阶乘末个非零十进制数字是否相同 | 把后缀每 5ᵏ 个连续数分一组，只测组首。共 2ᵏ 次比较 | [分组恒等式](decimal_tail.md) · [实验](decimal_tail.py)。比较结果相同不代表组内各数字给出同一个值 |
| A22 互异分拆的最大与次大乘积 | 正整数拆成不同的正整数，允许单项，不计顺序 | 用三角数定位缺口生成唯一最大者。反向应用四种改进规则，至多比较六个候选即可找齐第二名 | [证明](distinct_product.md) · [程序](distinct_product.py)。6、8、10、13、15 各有两个第二名，1、2 没有第二名 |
| A23 相邻凑法数的首次出现 | 面额为 b 的各次幂，每种至多 b 枚。目标是有序正整数对，不能约分 | 每次用较大项减去较小项确定后缀。最大公因数 d=1 从 1 开始。b≥3 且 d>1 时找 d 首次作为右项的前缀，再添 2 | [证明](coin_pairs.md) · [程序](coin_pairs.py)。b=2 时恰好只有互素数对可达 |
| A24 下一种硬币枚数 | 面额 2p、3p、q，p≥2，q>3p 且与 p 互素。不限枚数，每个长度只需一种凑法 | 先用两枚 3p 换三枚 2p。若不够，尝试换掉 p 枚 q，按最小可行增量选交换 | [一般证明](coin_gaps.md) · [程序](coin_gaps.py)。6、9、20 恰需五条直接交换，不能据此列出同一长度的所有凑法 |
| A25 杨辉三角自由选列 | 行号 n 有至少两个不同素因子，只要求最终公因数为 1 | 对每个素数列出能排除它的列号，当一个列号集合包含另一个时，只保留较小的集合。若只剩一个名额，直接求剩余各集合的交集 | [证明](pascal_cover.md) · [程序](pascal_cover.py)。不固定第 1 列时还须防止行号以外的素因子留下 |
| A26 使首次整除的阶乘下标不同 | 两个不同正整数首次整除同一 m!，各次试乘都从原数开始 | 只看次数不同的素因子，取刚超过任一侧剩余次数的最小素数幂。整层最大值由 m 是否为 2 的幂决定 | [证明](factorial_fiber.md) · [程序](factorial_fiber.py)。连续前缀可只问是否仍整除 m!，孤立试乘不能直接替换 |
| A27 连续合数选不同素因子 | 最多 30 个连续合数，按整除各数的最高素数幂的数值降序挑未用的素数 | 从左到右，失败就清空并从右到左。首选在别行从未出现的行可先取走 | [证明与有限检查](prime_run.md) · [程序](prime_run.py)。任意清单可能双向失败却有解 |
| A28 阶乘小数跳读 | (a+c(e−2))/q，整数 q≥1、0≤a<q、c 为 0 或 1，第 n 位的权重为 1/(n+1)! | 从 q 整除 (a−2c)n! 的第一位起，每跳 q 位，数字加上进入原位的余数 | [证明](factorial_fraction.md#jump) · [程序](factorial_fraction.py)。从 (e−2)/12 的第 2 位跳到第 14 位会错，须从第 3 位起用 |

<a id="observe"></a>
## 用有限次观察代替逐项询问

| 编号和任务 | 可查条件和读法 | 省去了什么 |
|---|---|---|
| B01 [洗牌重数](shuffle_probe.md#optimal-cost-even-with-adaptive-queries) | 沿用 A01 的包与因子定义，只能听到抽法数模素数 p 的余数。问 r=pʲ，回答减一再模 p | 每次恢复一位。h 次得到 m 模 pʰ，只有已知 0 ≤ m < pʰ 才可当成完整值。一般 p 是数学推导，SK 解码取 p=2 |
| B02 [两盒投影](two_readings.md) | 两非负整数集合恰好唯一加出 0 至 3·2ᵏ−1，无多余和。读 F(2ᵏ−1)、F(2ᵏ⁺¹−1) | `Recover` 可代替整张投影表。两个回答在一般区间上没有此保证 |
| B03 [圆环无周期](cyclic_boxes.md#a-test-using-four-evaluations) | 唯一覆盖 72 格，0 在 A，F 返回 A 的贡献。分别找 F(n+24) ≠ F(n) 和 F(m+36) ≠ F(m) | 两个反例排除 B 的所有非零周期。一般圆环需覆盖全部素数阶平移 |
| B04 [多项式的固定因子](fixed_divisors.md#reading-a-finite-window) | 整系数一元多项式次数 ≤ d，任选 d+1 个连续整数求值取最大公因数 | 无需检查其余整数。任意散点不能直接替代连续窗口 |
| B05 [周期覆盖](exact_covers.md#why-a-finite-prefix-suffices) | 比较由有限余数类构成的计数流。取全部周期和 1 对应分母 1−tᵐ 的多项式最小公倍数，次数为 W | 只比前 W 项。总密度相同不足以判等 |
| B06 [最小素因子](pascal.md) | n ≥ 2，杨辉三角第 n 行自第 1 列起，找首个不被 n 整除的系数，含末列 | 列号为最小素因子。只求该因子可提前停止，未比较与试除的耗时 |
| B07 [有符号幂和](signed_powers.md) | 正整数，每个二的幂至多用一次，允许正负。只要一种最短表示时，奇数按模四余数选符号，1 直接结束 | 求全部并列最短解要继续比较，固定低位不足以判定并列 |
| B08 [循环日程](clock_meet.md) | 两个正周期的相位之差若不被周期的最大公因数整除 | 立即排除相遇，无需逐时刻模拟 |
| B09 [两个定点投影](alternating_rounds.md) | 在同一有限自然数载体上交替应用不增加输入的两映射，连续两步都未变化 | 后续必不变。只看一步可能误停 |
| B10 [幂块前缀成本](number_prefix_blocks.md) | 指定正数语法、左最外树规约、两层乘方的成本剖面 | 直接求前缀差的最小值，跳过中间大行。只看最终总步数不足以判断提前读取 |

<a id="search"></a>
## 缩小搜索

| 编号和场景 | 可执行的筛选 | 防止误删 |
|---|---|---|
| C01 [部分项规约](require_idempotence.py) | 令尚未填完的算子先执行。`F = K □` 时，`F e e` 和 `F a e` 都剩 `□ e`。若右单位律要求分别返回可区分的 e、a，整支排除 | 两处必须是同一空位，且目标按当前判等方式确实不同 |
| C02 [联立方程](equation_holes.md#what-a-name-means) | 各式共享同一未知算子的部分树。保留同一原始候选允许的左右子树组合，S 复制后也共享填法 | 自由变量、未知算子、空位各有角色。未知头可能丢弃参数，不能从输出相等反推参数相等 |
| C03 [自适应选支](equation_holes.md#what-adapts) | `synthesize.py` 默认 `adaptive`。按单位工作排除量调整方程顺序，间歇预试两个空位 | 排序只决定先试谁。实际删支仍要证明冲突。Swap 例中部分规约降至 9,191 步，Pair 例反增至 6,748 步 |
| C04 [共享矛盾](equation_holes.md#a-contradiction-before-any-operator-is-complete) | 若 F、H 都形如 `S K □`，两条投影律要求同一个 `G x y` 同时规约成 x 和 y，可同时排除所有填法 | F 和 H 的空位可以不同，必须共享 G，x 与 y 是不同的自由输入 |
| C05 [保留原始候选](number_towers.md) | 先按使用场景选比较标准。若只需已知输入上的行为，可在该观察范围内复用结果 | 不可仅凭正规形相同保留一个代表来找最短源码。单层乘方更快也不能保证嵌套更快 |
| C06 [整数复杂度](integer_complexity.md#searching-all-optimal-last-steps) | 只用 1、加、乘。已有预算 M，若 E(t)+E(M−t)<n，舍弃这种子预算拆法，E 是该预算能写出的最大值 | 等号必须保留。到 2,048 的加法拆分检查由 1,048,576 降至 3,764，保留所有最优末步 |
| C07 [循环差集](cyclic_plane.md#a-proof-that-decides-which-marks-must-travel-together) | 满足文中乘子定理并已归一化时，整条乘法轨道一起选。大小放不下或产生重复非零差值就退回 | 要求每个非零差值恰出现一次。未证明封闭前不能绑定整条轨道 |
| C08 [平方子乘积](square_subsets.md) | 正整数列表，每个位置至多一次。只跟踪因子指数奇偶，按剩余位置可否修正来合并或淘汰状态 | 若要求非空，要保留是否选过的区别。峰值活跃状态与处理顺序有关 |
| C09 [圆环铺法](cyclic_boxes.md#all-complements-of-the-fixed-tile) | 精确覆盖时只枚举能盖住首个空位的平移，立即拒绝重叠。固定矩形族还可以按层分类 | 局部无公共周期不能排除跨层平移。360 格有 432 个误判反例 |
| C10 [洗牌动态规划](shuffle_probe.py) | 按剩余各叠缓存最大后缀及其抽法数。只试每叠的第一张，相同最优输出的计数相加 | 来源有标号，两个相同的下一步结果不能只计一次 |
| C11 [反演欧拉函数](inverse_totients.md) | 寻找 φ(n)=m 时，候选素数 p 必须满足 p−1 整除 m，继续按素数幂的贡献约束余下目标 | 条件只是必要的，单个素数通过不能说明整组可行 |
| C12 [图形钩长](core_hooks.md#which-absences-are-forced) | 判断一组钩长禁令能否推出另一条，先判目标是否可由禁用长度非负整数相加得到 | 限于文中分拆图的钩长。不可达时可构造反例 |
| C13 [给定排列的开头求停止位置](factoradic.md#address) | 目标为互不相同的正整数。逐项数还没取走的更小标签，所得跳数从低位写入 b 进制，直接定位第 b 段中对应的块尾 | b 至少为最大标签。只针对文中固定流，给出足够位置，未必最早，取前缀仍有成本 |

[联立方程重放和原始数据](equation_holes.md#reproducing-the-comparison)中的完整枚举和空位法均找出两个有序对解。前者还留下 48,773 个未决赋值。具体方程核验次数从 88,335 降到 50，但多了部分规约。两项不能相除后当作时间加速比。

<a id="engine"></a>
## 底层执行

| 任务 | 已有入口 | 返回的东西 |
|---|---|---|
| 执行一次完整规约 | [`reduce_both`](sk_engine.py)，用 `make -C native` 编译后默认自动选 C11 CPU，否则用 Python | 同一最左最外策略下，两个独立遍历核对完整正规形与步数。启用 `shortcuts=True` 后核对替换后的项 |
| 对一批候选读取布尔行为 | [`boolean_tables`、`boolean_grid`](../native/README.md)，编译扩展后按批选择 CPU 或 Metal，用 `return_info=True` 看实际选择 | 读取探针结果，不保证整个输入存在正规形。GPU 没有接管一般的 `reduce_both` |
| 并行复查独立实验 | [`python3 -B verify.py -j 6`](../verify.py) | 同时处理多个实验，不减少单条规约的步数 |
| 超限重试 | [`try_reduce`](sk_engine.py)，按需指定 `max_budget` | 首轮未知才从头再跑。`steps` 是末轮步数，`total_steps` 才包含重试代价。不能把未知缓存成失败 |

### 复测 A01

在仓库根目录执行。两种回答算子接收相同的隐藏词和探针词。`Recover` 只看奇偶，三次询问返回重数除以 8 的余数。这里 m=8，预期两边都读出 0。先检查答案，再看步数和耗时。

```sh
PYTHONPATH=research python3 -B - <<'PY'
from statistics import median
from time import perf_counter_ns

from natural_numbers import app, numeral
from shuffle_probe import FAST, ODD, PROBE, RECOVER, word
from sk_engine import native, reduce_both

assert native is not None, 'Run make -C native first'
args = word("KS"), word("S" + "KS"*8 + "K")
oracles = [(ODD, app(PROBE, *args)), app(FAST, *args)]
terms = [app(RECOVER, numeral(3), oracle, "f", "x") for oracle in oracles]
elapsed = [[], []]
for i in range(22):
    for j in (i % 2, 1 - i % 2):
        start = perf_counter_ns()
        got, steps = reduce_both(terms[j], 1_000_000)
        duration = perf_counter_ns() - start
        assert got == "x" and steps == [571756, 43456][j]
        if i:
            elapsed[j].append(duration / 1_000_000)
full, fast = map(median, elapsed)
print(f"full {full:.3f} ms, fast {fast:.3f} ms, ratio {full/fast:.1f}")
PY
```

2026-12-16 本机原生 CPU 双规约做了两次复测。第一次中位耗时为 **7.364 ms、0.521 ms**，约 14.1 倍。第二次为 **8.768 ms、0.531 ms**，约 16.5 倍。每次两条路径各预热一次，再交替执行 21 轮。计时从构造好输入项之后开始，包含双规约，未计公式推导和预先建项。直接给足 100 万步，没有把之前那次超限重试算进去。其他输入和设备的耗时会变化。

<a id="limits"></a>
## 哪些替换必须停下来复查

- **需要看规约路径、峰值或原始步数。** 即使两项返回同一个值，换项也会改变这些观测。[峰值下界](reduction_peak.md)和[步数区间](step_intervals.md)只对各自的原始问题成立。
- **输入范围扩大。** 对已验证载体的等式，换载体、新增运算或变更相等判据后要重新证明。取商时先检查相容性。参考[不同载体](carrier_change.py)和[观察范围](rewrite_scope.py)。
- **只有样例相符。** 将样例作为回归测试，只在有证明的范围内使用一般改写。若前提不明，保留原演算。必要规律出现反例就排除当前候选，预算不足则保留未知。
- **成本口径改变。** 查表前需要建表、分解输入或识别适用范围时，把这些代价单列。只算一次和反复复用可能有不同的选择。另见[数值等价但代价不同](number_towers.md)与[相同提问次序下的不同代价](square_ties.md)。

新增捷径时优先补到对应行，或在该组末尾追加稳定编号。写出原问题、替换、输入和观察前提、失效例或未覆盖范围、证明与复现入口。若只改善了某个测例，保留测例和原始口径。在[实验索引](methods.md)保留原方法，便于交叉验证。
