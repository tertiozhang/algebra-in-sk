# 实验方法与复现记录

[回到项目首页](README.md) · [按时间阅读研究日志](研究日志.md) · [按问题阅读每日回顾](reviews/README.md)

[从自然数开始](book/zh/natural-numbers.md)给出符号定义与通式推导。[生成程序](research/natural_numbers.py)用两个规约器逐步核对后继、加法、乘法及 84 个具体读数，由 `research/atlas.py` 一同导出。另可运行 `node research/check_symbols.js`，用[网页规约器](docs/symbols.js)重放自然数例题和其他算子的全部输入与表示变体。

[判零、前驱与逻辑](research/number_steps.py)把数按 0、1、至少 2 分类，在含 m、n、0 和应用的语法上求出全部 40 种分类结果。用最短表达式重放 16 张表各 36 组输入，另核对 0 至 16 的判零和前驱。上面的 Node 命令同时检查网页的 204 个自然数例题、576 次逻辑演算和其他算子的 163 次演算。详见[证明和边界](研究日志.md#L2126)。

[截断减法和比较](research/number_order.py)在至多七叶的原始 SK 表达式中按需展开空位，核对 13 份排除证明。另测 42 个带任意尾部的比较，按同一标准重放 36 个减法算例和 72 个比较算例。见[演示](https://tertiozhang.github.io/algebra-in-sk/#numbers/compare)和[证明](研究日志.md#L2179)。

[三向比较与选择](research/number_choice.py)固定配对方式，按两条开放等式搜索至多七叶的判别式。另以三个必要输入和通式证明判零所需的最少叶子数。网页算法检查另外 360 个算例，包括选择任意项、相等、大小、最小值和最大值。见[交互页](https://tertiozhang.github.io/algebra-in-sk/#numbers/choose)和[证明](研究日志.md#L2249)。

[判奇、判偶与替换](research/number_observation.py)把两个判零项放进同一棵带标记的树，预测两边的正规形和成本。双规约器核对 957 棵至多四叶的带标记树及两组特别的上下文，另测一次标记被用到十六次的情况。[网页演示](https://tertiozhang.github.io/algebra-in-sk/#numbers/parity)逐步核对 0 到 12 的 52 次计算。任意上下文的单向替换证明和逆向反例见[研究日志](研究日志.md#L2320)。

[五叶翻转与规约顺序](research/number_flip.py)分别按读数和按指定正规形搜索，再独立复查全部 550 棵至多五叶的树。用一个两次翻转即失败的反例检查表示是否封闭。[网页](https://tertiozhang.github.io/algebra-in-sk/#numbers/flip)对同一项重放两种顺序，核对 52 条路径的读数、步数和峰值。见[一般成本推导](研究日志.md#L2394)。

[余数](research/number_remainder.py)从零一翻转推广到任意正周期。核对 97 叶闭合算子的开放等式、除数 1 至 12 的全部状态与读数，以及[网页](https://tertiozhang.github.io/algebra-in-sk/#numbers/remainder)中 65 次代入短定义的规约。见[构造和步数公式](研究日志.md#L2479)。

[商和余数](research/number_division.py)在循环内携带已完成的圈数。核对 144 叶闭合算子的开放定义、45 个带自由圈数的状态转移和选项，以及[网页](https://tertiozhang.github.io/algebra-in-sk/#numbers/division)中 65 组输入各三种读数。见[联合读数与单独读数的成本证明](研究日志.md#L2541)。

[整除测试](research/number_divisibility.py)核对 90 叶闭合算子、28 叶无穷展开项、25 个开放尾巴与 338 条[网页路径](https://tertiozhang.github.io/algebra-in-sk/#numbers/endless)。见[有限观察界与步数证明](研究日志.md#L2599)。

[分组展开](research/number_blocks.py)核对 63 叶的 V、前 1,024 层的逐层与累计步数，给上项增加 13 条[网页路径](https://tertiozhang.github.io/algebra-in-sk/#numbers/blocks)。[推导与边界](研究日志.md#L2673)解释为什么最终正规形无法区分 U、V，步数比却可以无界。

[自然数的表示和逐步成本](research/number_profiles.py)在指定算术语法中反推 1 至 256 的最短写法。用 854 棵树校验按各步成本剪枝的结果，完整重放两种 2 的 18 次方。[交互页](https://tertiozhang.github.io/algebra-in-sk/#numbers/sixes)展示两种 6 的 12 条路径。见[算法、证明与反例](研究日志.md#L2762)。

[从运算反推权重](research/number_weights.py)检验完整算术读数下的剪枝条件。对 1 至 266 的最短表示逐对核对，找到两项比较失效的首个数，并用[两个五](https://tertiozhang.github.io/algebra-in-sk/#numbers/fives)演示底数的作用。见[一般证明和有限边界](研究日志.md#L2831)。

[嵌套乘方](research/number_nested.py)按长度和逐项成本合并等价候选，寻找[两种三](https://tertiozhang.github.io/algebra-in-sk/#numbers/nested)。比较全部正整数底数仍会误删在第二层胜出的写法。见[一般证明、32 叶的有限最小性及复现边界](研究日志.md#L2906)。

[怎样判断替换是否安全](research/number_towers.py)把任意正整数算式的完整步数比较归结为有限个乘方算式。测试清单随候选变化。逐对核对 54,336 组成本向量，并重放到 6,561 个动作。见[中文证明与资源边界](研究日志.md#L2970)和[英文证明](research/number_towers.md)。

[允许提前停止](research/number_prefixes.py)时，直接计算最不利的停止位置。用 1,174,923 个逐项读数核对 1,878 次求最小值的结果。见[交互演示](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefixes)、[中文证明与边界](研究日志.md#L3056)和[英文证明](research/number_prefixes.md)。

[双层乘方的压缩比较](research/number_prefix_blocks.py)用重复块和符号界跳过中间向量。35,145 个小例子逐个对照，三个后继项各用两套规约器读完 65,536 个动作。见[中文推导](研究日志.md#L3144)和[英文证明](research/number_prefix_blocks.md)。

[两个平方的和](research/diophantine_squares.py)固定一个纯 SK 搜索项，换入三种坐标解码项。对 0 至 65 的 198 次搜索核对首解、无解和规约步数。候选由 SK 自己选择，Python 穷举仅供核对。见[中文推导](研究日志.md#L3235)、[英文证明](research/diophantine_squares.md)和[交互演示](https://tertiozhang.github.io/algebra-in-sk/#numbers/squares)。

[减半并交换搜索目标](research/square_descent.py)从整数线性变换的约束推导还原方法，核对 1,025 组完整解表的逆序关系，再用两个规约器比较 432 次纯 SK 搜索。见[中文推导](研究日志.md#L3289)、[英文证明](research/square_descent.md)和[交互演示](https://tertiozhang.github.io/algebra-in-sk/#numbers/descent)。

[两次减半合成一步](research/square_quarter.py)核对除四的四个分支、29 个目标的两类首解与 4 到 4,096 的六个以四为底的幂的精确成本。见[中文推导](研究日志.md#L3349)、[英文证明](research/square_quarter.md)和[交互演示](https://tertiozhang.github.io/algebra-in-sk/#numbers/quarters)。

[输入与输出的下界](research/square_guard.py)核对 34 次开放尾部测试、18 次数值解码、78 次存在性判定和 78 次完整求解。比较逐层后继与保留乘四次数的输入，区分取得答案标记和完整读出数对。见[中文推导](研究日志.md#L3442)、[英文证明](research/square_guard.md)和[交互演示](https://tertiozhang.github.io/algebra-in-sk/#numbers/factors)。

[哪些问题能跳过指数](research/square_questions.py)用等式合并约束，对模数 1 到 12 的全部余数子集独立核对分类，并将模 12 的问题编译为 SK 观察程序。见[中文推导](研究日志.md#L3503)和[英文证明](research/square_questions.md)。

[换序与余数对](research/square_orders.py)用整数算术找出 126 条独立约束，检查 18 个余数类。两套 SK 规约器读取全部 252 个端点，另对五个小输入各自完整运行两种搜索。见[中文推导](研究日志.md#L3571)和[英文证明](research/square_orders.md)。

[任意模数与 Pell 递推](research/square_moduli.py)独立核对模数 1 至 16 的高斯整数乘积、1 至 64 的方程证书与 10 次 SK 读数。见[中文推导](研究日志.md#L3630)和[英文证明](research/square_moduli.md)。

[两格同题判据](research/square_stars.py)用最大公约数判断两格能否同题，构造题数最少的比较集。核对模数 1 至 16 的所有有序格对、1 至 64 的 86,832 道构造题及一次纯 SK 递推读数。见[中文推导](研究日志.md#L3704)和[英文证明](research/square_stars.md)。

[反向选择起点](research/square_rewind.py)检验余数倒推、步数剪枝与 86,832 道题前后的目标数，双规约器重放四次 SK 倒推与正算。见[中文推导](研究日志.md#L3762)和[英文证明及计数脚本](research/square_rewind.md)。

[短证明的覆盖率](research/square_windows.py)用同一个逆变换枚举十亿以内能通过两侧单层检查的目标，与百万以内独立整点扫描对照。对 5 道题重放两种完整的 SK 搜索。见[中文推导](研究日志.md#L3836)和[英文证明](research/square_windows.md)。

[同余网格](research/square_grids.py)从坐标投影推断网格，核对模数 1 至 128、整数搜索 0 至 10,000 和两套规约器的 SK 对照。见[中文推导](研究日志.md#L3900)及[英文证明和额外对照](research/square_grids.md)。

[最少网格](research/square_covers.py)只细分与目标余数相符的网格。逐点核对模数 1 至 96，独立枚举模数 1 至 32 的合法网格，用两套规约器重放按下界选出的局部搜索。[中文推导](研究日志.md#L3979)和[英文证明及模数 1 至 160 的表示对照](research/square_covers.md)。

[搜索的括号](research/square_brackets.py)把按下界跳过整组搜索的判断编译成 SK。两种优先次序、两种括号各算 0 至 65。独立比较至多八个输入的全部括号、旋转可达性与单次命中测试。[中文推导](研究日志.md#L4057) · [英文证明与补充复核](research/square_brackets.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/brackets)。

[相同下界与读数成本](research/square_ties.py)核对 32,489 个括号与下界组合，用受限文法搜索两个长度和读数成本相同的 1，并用两套规约器从头解 325。[中文推导](研究日志.md#L4146) · [英文证明和无界差距](research/square_ties.md) · [切换表示](https://tertiozhang.github.io/algebra-in-sk/#numbers/ties)。

[分解的两种读法](research/prime_readings.py)用同一份素数分组读出原数和最小正乘数。两套规约器核对 1 至 64，另按坐标独立检查 10 万以内的可表示性。[中文推导](研究日志.md#L4231) · [英文证明](research/prime_readings.md) · [切换读法](https://tertiozhang.github.io/algebra-in-sk/#numbers/primes)。

[辗转相除与裴蜀等式](research/euclid.py)从自然数输入计算公因数和带正负的系数。两套规约器核对 256 份等式和 907 道整数方程。[中文推导](研究日志.md#L4279) · [英文证明](research/euclid.md) · [试走几步](https://tertiozhang.github.io/algebra-in-sk/#numbers/euclid)。

[只许前进的计数流](research/forward_steps.py)用两个规约器检查 157 个系数，另核对 156 对互素步长和 374,630 个反射位置。[中文推导](研究日志.md#L4332) · [英文证明](research/forward_steps.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/forward)。

[整数分拆](research/partitions.py)在 SK 中算分拆总数、合并和拆分。核对 0 至 10 的 139 份分拆及 556 次复合。[中文推导](研究日志.md#L4398) · [英文证明](research/partitions.md) · [切换分拆](https://tertiozhang.github.io/algebra-in-sk/#numbers/partitions)。

[排列与奇偶性](research/permutation_sign.py)核对四个位置的 24 种排列、576 对复合和 25 种块交换，另查重复标签反例。[中文推导](研究日志.md#L4449) · [英文证明](research/permutation_sign.md) · [交叉图](https://tertiozhang.github.io/algebra-in-sk/#numbers/permutations)。

[项链的旋转](research/necklaces.py)用 252 行颜色序列核对 52 个固定行数和 16 组商余，另查重复颜色与整圈旋转。[中文推导](研究日志.md#L4500) · [英文证明](research/necklaces.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/necklaces)。

[杨辉三角和最小素因子](research/pascal.py)核对 65 项及 8 对 SK 读数，独立检查短周期子集至第 16 行、组合数同余至第 500 行。[中文推导](研究日志.md#L4563) · [英文证明](research/pascal.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal)。

[时钟交集](research/clock_meet.py)核对 127 个时钟对和 6 组三只钟的两种合并方式，覆盖空集和周期不互素的情形。[中文推导](研究日志.md#L4615) · [英文证明](research/clock_meet.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/clocks)。

[正有理数的可执行路径](research/rational_paths.py)核对 36 个分数输入、31 条路径、9 次直接拼接回读、27 个结合律三元组和两个较长的拼接结果。[中文推导](研究日志.md#L4685) · [英文证明](research/rational_paths.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/rationals)。

[根号二的区间表示](research/root_two.py)倒推最短返回路径，用 8,191 个短词独立对照。核对 16 个分数动作、4 组 SK 区间、最小分母与 64 轮整数递推。[中文推导](研究日志.md#L4765) · [英文证明](research/root_two.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/root-two)。

[从区间迭代反推精确乘法](research/quadratic_actions.py)独立核对 625 个矩阵、16 个 SK 动作、81 个输入对、27 个复合三元组及 b ≤ 100,000 的佩尔方程解。[中文推导](研究日志.md#L4860) · [英文证明](research/quadratic_actions.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-actions)。

[非负系数下的素元](research/quadratic_primes.py)核对 25 个 SK 分类、9 次反例搜索、430 个素数的整数对照与 4,096 个混合数的平方反例。[中文推导](研究日志.md#L4962) · [英文证明](research/quadratic_primes.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-primes)。

[先取差还是先加入根号](research/signed_quadratics.py)核对 256 对整数输入、256 对四元输入、错误抵消的反例和五次区间动作往返。[中文推导](研究日志.md#L5070) · [英文证明](research/signed_quadratics.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/signed)

[装盒计数与二项反演](research/surjections.py)核对 41 组带符号差分与自然数递推、24 次序列往返和 2,646 组整数对照。[中文推导](研究日志.md#L5163) · [英文证明](research/surjections.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/boxes)

[最短周期与因数反演](research/period_inversion.py)核对 252 条词、四份回归记录及 52 条反链与 8,190 份前缀的对照。[中文推导](研究日志.md#L5248) · [英文证明](research/period_inversion.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/periods)

[置换平方根与换名](research/permutation_roots.py)核对 5,913 个置换、873 个 SK 平方根和 34,406 次相邻换名。[中文推导](研究日志.md#L5333) · [英文证明](research/permutation_roots.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/half-steps)

[从截断减法的迭代根读出整除](research/subtraction_roots.py)核对 23,215 组链与次数、6,039 个区间和四格混合算子。[中文推导](研究日志.md#L5408) · [英文证明](research/subtraction_roots.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/subtract-steps)

[一条恢复等式与阿贝尔堆](research/one_law.py)检查 19 次等式替换、三次运算符的下界、30 对复合词与载体和 112 种原点变换。[中文推导](研究日志.md#L5512) · [英文证明](research/one_law.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/one-law)

[中点、反射和平均数的素因子判据](research/midpoints.py)核对 100 个奇数指数、135 对钟面输入、72 次有理数中点观察和 8 组平均数互译。[中文推导](研究日志.md#L5590) · [英文证明](research/midpoints.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/midpoints)

[从因数层宽恢复重数](research/divisor_levels.py)核对 1,000 张整除图、2,714 个拆分和 39,179 类前缀。把反演所得的列表直接交给幂的因数计数算子。[中文推导](研究日志.md#L5671) · [英文证明](research/divisor_levels.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-levels)

[从整除关系恢复乘法](research/divisibility_product.py)编译可相乘的卡片，按两种可用问题搜索和核对判定树。含 900 的六问不可能证据。[中文推导](研究日志.md#L5740) · [英文证明](research/divisibility_product.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/order-product)

[阶乘标记与匿名素数求和](research/factorial_marks.py)比较先辨认两个素数再相加和直接求和，验证最后打平位置、有限标记下的对称性和 SK 读数。[中文推导](研究日志.md#L5813) · [英文证明](research/factorial_marks.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-marks)

[只用加乘更新对称式](research/symmetric_card.py)从平方和、立方和与四次幂和的系数约束中筛选额外多项式，核对三元组递推、SK 读数与复合。[中文推导](研究日志.md#L5885) · [英文证明](research/symmetric_card.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/symmetric-card)

[余数上的无序数对](research/residue_pairs.py)比较对称多项式、保同余运算和一般对称运算，核对局部选择、数对分类与相容全序的数目。[中文推导](研究日志.md#L5960) · [英文证明](research/residue_pairs.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/residue-pairs)

[奇因数与连续正整数求和](research/consecutive_runs.py)核对奇因数与连续段的双向对应，并用翻倍和三倍的最长项数反推原数。[中文推导](研究日志.md#L6031) · [英文证明](research/consecutive_runs.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/consecutive-runs)

[拼数的双向最短表示](research/coin_frontier.py)逐层生成已用量与空位的成对记录，用局部条件验证完整性，核对最短写法、递推和例外范围。[中文推导](研究日志.md#L6125) · [英文证明](research/coin_frontier.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-frontier)

[斐波那契加法与最短写法计数](research/zeckendorf.py)用 SK 直接相加位置表，按相邻间距数出所有最短表示。独立动态规划检查最少项数和并列数量。[中文推导](研究日志.md#L6208) · [英文证明](research/zeckendorf.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci)

[加法链与存储](research/addition_chains.py)用正向状态和反向系数独立核对两格加法，检查至 395 的最少次数、依赖图与可行次序。用 SK 复合动作重放 27 个程序。[中文推导](研究日志.md#L6330) · [英文证明](research/addition_chains.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/addition-chains)

[单位分数与精确组数](research/unit_fractions.py)用最简比构造分母，用指数表求组数，直接枚举核对至 n = 1000。反向按乘法分拆求最小分母，核对前 5000 个目标的剪枝结果。[中文推导](研究日志.md#L6454) · [英文证明](research/unit_fractions.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/unit-fractions)

[本原勾股树](research/pythagorean.py)从四个必达数对和五个探针筛出三套线性规则。枚举直角边核对斜边不超过 1000 的全部 158 组，另用两套 SK 规约器重放 69 条路径。[中文推导](研究日志.md#L6560) · [英文证明](research/pythagorean.md) · [逐步演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/pythagorean)

[逆向因数和](research/inverse_sigma.py)用素数幂记录反推全部原数，前 5000 个目标逐项对照独立筛法。在只含费马素因数的奇数上用 SK 直接判定，核对 729 个次数向量与 3 个额外样例。[中文推导](研究日志.md#L6697) · [英文证明](research/inverse_sigma.md) · [互动算例](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-sums)

[实用数与因数选取](research/practical_numbers.py) 用 SK 从素因数记录读出连续可达区间，按分层顺序给出拼法。越过缺口后按倍数分组搜索。独立核对 8192 个区间和 25297 次目标查询。[中文推导](研究日志.md#L6823) · [英文证明](research/practical_numbers.md) · [互动算例](https://tertiozhang.github.io/algebra-in-sk/#numbers/practical)

[杨辉三角的最大公因数](research/pascal_gcd.py) 用同一素因数记录计算逐列和整行答案。核对 130816 个前缀、2048 种固定选法，按当前最大公因数合并搜索状态，寻找单行最短选法。[中文推导](研究日志.md#L6915) · [英文证明](research/pascal_gcd.md) · [交互选列](https://tertiozhang.github.io/algebra-in-sk/#numbers/pascal-gcd)

[二阶递推的强整除性](research/strong_divisibility.py) 按反例淘汰成批的检验方案，核对 145152 个等距样本。用 SK 检查系数与初值，条件满足时直接对下标求最大公因数。[中文推导](研究日志.md#L7066) · [英文证明](research/strong_divisibility.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/strong)

[广义组合数的整数性](research/lucas_triangle.py) 核对 1 万组正整数参数，构造首次出现分数的行号为 2、4、…、20 的例子。用两个规约器重放 SK 分类、带变量的判断和 57 个格子。[中文推导](研究日志.md#L7220) · [英文证明](research/lucas_triangle.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/lucas-triangle)

[观察条件与完整周期](research/zero_returns.py) 从第三步必须见零推导系数，构造任意多个指定的三倍周期。用 4899 组系数独立检查，用两个规约器核对 77 个 SK 输入。[中文证明](研究日志.md#L7363) · [英文证明](research/zero_returns.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/zero-returns)

[对角钩长与转置](research/diagonal_hooks.py) 用每层的余数定位一张分拆图，再从图读回编号。独立核对 7338 张图，两个 SK 规约器重放 127 张图和四组直接复合。[中文证明](研究日志.md#L7443) · [英文证明](research/diagonal_hooks.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/diagonal-hooks)

[Franklin 对合与计分检验](research/franklin.py) 检查 31583 份互异分拆，用两个 SK 规约器直接重放 81 份输入的两次复合。独立核对分拆数到 400，并验证计分测试集的秩。[中文证明](研究日志.md#L7530) · [英文证明](research/franklin.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/franklin)

[矩形路径的奇偶配对](research/path_parity.py) 两个 SK 规约器重放 129 条路径，检查面积、配对、压缩和还原。另用全部短路径审计 42112 份固定比较表，逐份核对判据和反例。[中文证明](研究日志.md#L7637) · [英文证明](research/path_parity.md) · [切换规则](https://tertiozhang.github.io/algebra-in-sk/#numbers/path-parity)

[组合数与进位算子](research/kummer_blocks.py) 用整数核对 121806 个组合数与素数的搭配。检查十列内所有动作串、四十列内的代表与两次测量的下界。两个 SK 规约器重放 85 个加法片段。[中文证明](研究日志.md#L7699) · [英文证明](research/kummer_blocks.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/kummer)

[给定循环节长度求最小分母](research/repetends.py) 两个 SK 规约器重放 11 个循环节和 9 组周期计算。用分母 2 到 2000 的直接长除法审计搜索，再核对周期 19 和 360360 的不同证明。[中文证明](研究日志.md#L7794) · [英文证明](research/repetends.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/repetends)

[直接求 Wythoff 配对和识别移位的最少检查点](research/wythoff.py) 对照前 50000 对，重放 289 次 SK 观察。按未来的强制取值搜索合法前缀，另查 4096 种改动组合。[中文证明](研究日志.md#L7882) · [英文证明](research/wythoff.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/wythoff)

[整值多项式和循环灯号](research/difference_clocks.py) 用整圈差分核对 2760 个图样与模数组合，按目标最低次数直接构造 273 例。两个规约器检查 160 次 SK 观察，含模 6 的非零循环。[中文证明](研究日志.md#L7949) · [英文证明](research/difference_clocks.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/differences)

[卡特兰对象与三点测试](research/catalan.py) 两个规约器验证 65 种分组的往返和 1002 次三点测试。独立对照十个位置以内的翻边和重建，精确搜索八个位置以内的最优决策树深度。[中文证明](研究日志.md#L8019) · [英文证明](research/catalan.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/catalan)

[卡迈克尔数与指数检验](research/carmichael.py) 从周期约束搜索八个素因子的例子，比较 60 条细分链和两套三问方案。核对 1023 个匹配问题和 30 次 SK 读出。[中文证明](研究日志.md#L8096) · [英文证明](research/carmichael.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/carmichael)

[配对、乘法和同构扩展](research/wilson.py) 核对模 2 至 300 的单位群，从两套配对搜索最短区分等式。用两种 SK 表示核对 700 次观察。[中文证明](研究日志.md#L8137) · [英文证明](research/wilson.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/wilson)

[四平方乘法与下降](research/four_squares.py) 从平方和恒等式求符号表，核对十六维的九条矛盾条件，构造 0 至 10000 的四平方表示。两个规约器默认核对 54 个乘积，加 `--large` 核对 60 个。[中文证明](研究日志.md#L8193) · [英文证明](research/four_squares.md) · [交互演算](https://tertiozhang.github.io/algebra-in-sk/#numbers/four-squares)

[倒数和与因子 2](research/harmonic.py) 对照 18432 个最简分数，核对奇数列上普通幂与倒数幂的共同计数规则。两个规约器重放 328 次读数。[中文证明](研究日志.md#L8272) · [英文证明](research/harmonic.md)

[两排牌共用位置选择器](research/shared_picks.py) 对 n = 2 至 6 直接检查每对必须用最后一张的余数前缀。用等距离的位置集配对构造最小程序库，运行 `python3 -B research/shared_picks.py --full` 核对 9,868 次状态与余数组合。只计算所需状态数。[中文推导](研究日志.md#shared-picks) · [英文证明](research/shared_picks.md)

[整数平均数的位置证据](research/integer_mean.py) 编译迟到一项的选数组合子。对 3601 个已排序前缀核对 20881 次输入，另以两种因子顺序核对 99 个紧前缀，两个 SK 规约器重放 96 个完整答案。[中文证明](研究日志.md#L8326) · [英文证明](research/integer_mean.md)

[从两个短循环合成原根](research/primitive_roots.py) 对照 450 组阶的 12956 个指数分类和三个输入的 8262 个分类，两个 SK 规约器重放 222 次读数。[中文证明](研究日志.md#L8374) · [英文证明](research/primitive_roots.md)

[根提升与多项式函数的延伸](research/root_lifts.py) 在 6502 个根上对照直接代入，对 1081 个自由前缀构造多项式，核对模 8 到模 16 的全部 256 个候选模式。两个 SK 规约器重放 605 次读数。[中文证明](研究日志.md#L8427) · [英文证明](research/root_lifts.md)

[游戏的等价堆与开局选择](research/heap_probes.py) 从走法计算 1024 个两堆标签，核验六点上全部 32768 种拓扑有序游戏。比较固定陪局和有界开局清单的最优提问次数，两套 SK 规约器核对 88 次读数。[中文证明](研究日志.md#L8502) · [英文证明](research/heap_probes.md)

[整数刻度的距离与还原](research/ruler_distances.py) 对 3999 张距离表比对全部反向解，找出宽度 11 的六点歧义和宽度 17 的无重距反例。两套 SK 规约器复算 94 次观察。[中文证明](研究日志.md#L8535) · [英文证明](research/ruler_distances.md)

[数值半群的一行进位](research/semigroup_carries.py) 用结合律把四行进位表的 19683 个候选缩为 27 行，核对两种搜索的全部解。1968 组步长检验倒读进位与缺口对称性的等价，两个 SK 规约器复算 116 项。[中文推导](研究日志.md#L8575) · [英文证明](research/semigroup_carries.md)

[钩长禁令与反例图](research/core_hooks.py) 用加法封闭性直接判定禁令的全部推论，对 636 个不成立的蕴含造出反例。20 组互素禁令的图形枚举与经典计数一致。[中文推导](研究日志.md#L8613) · [英文证明](research/core_hooks.md)

[同和同积的三元组](research/triple_products.py) 系数轮换保留乘积，从总和 19 起构造每个总和的双解，独立因子检验核对 26487 个和积读数。SK 入口覆盖小数例外，返回可继续运算的三元组。[中文推导](研究日志.md#L8648) · [英文证明](research/triple_products.md)

[二叉树上的路径分配](research/prefix_paths.py) 只改变一项策略就能在 SK 内完成自由位置或指定左右顺序的分配，并返回可执行的路径。给出固定深度下最小失败容量及唯一的长度排列，用 682 组穷举对照和独立的最小代价搜索复核。[中文推导](研究日志.md#L8681) · [英文证明](research/prefix_paths.md)

[公平硬币的三等分与数对](research/fair_draws.py) 用逐层计数给出平均投掷次数的下界，检查两个达到下界的 SK 程序。枚举长度不超过六的全部记录，独立核对输出和未用的后缀。[中文推导](研究日志.md#L8710) · [英文证明](research/fair_draws.md)

[不匹配素数名称的整除判断](research/anonymous_powers.py) 联立搜索 35 个格子的分数，核对 98 次 SK 规约和 270,724 种重数结构。[配对与整除的三条精确界限](research/anonymous_powers.md)

[逐条匿名的连续乘积](research/anonymous_windows.py) 核对 216 次 SK 读数、9,360 个位置子集和 3,875 种四位置结构。[最小歧义的构造与分类](research/anonymous_windows.md)

[允许一次误答的因数运算辨认](research/divisor_noise.py) 重放 81 种行为的 1,573 条回答记录。[固定与自适应策略的最优界](research/divisor_noise.md)

[四种状态的连续编辑](research/four_states.py) 对奇偶行执行 469 个单步和 185 个嵌套测试。[最少标签和首次用满的总大小](research/four_states.md)

[重叠乘积](research/window_products.py) 从匿名素因子重数恢复各项。[独立路径纠错](research/window_repair.py) 用三条互不共用记录的路径推断同一项。[一般证明](research/window_products.md)

[两对相邻数与素数换名](research/successor_tags.py) 搜索小例子，检查重数增量和 29 次 SK 读数。[无方向相邻关系的一般证明](research/successor_tags.md)

[擦去平方关系](research/missing_squares.py) 检查 255 张截断表和 25 份 SK 证书。[独立搜索](research/square_triples.py) 将所有短证明与 SK 生成的记录集合对照。[证明与边界](research/missing_squares.md)

[素数筛选与共用表示](research/prime_cutoffs.py) 对 330 组长度与模数检查变换周期，重放 484 次 SK 演算。[共同换元与周期证明](research/prime_cutoffs.md)

[因数求和与倍增链](research/divisor_chains.py) 用相同的 SK 项切换和还原表示，重放 154 个输入的 770 项读数。另从后半排的分时观察恢复整行。[一般证明、成本与限制](research/divisor_chains.md)

[倍数灯阵正演和反演](research/divisor_lamps.py) 以操作顺序控制同一 SK 扫描，比较约数和与平方自由商的逆公式。证明最左亮灯决定最小周期，在全部 2047 个不超过十盏的灯阵上核对轨道。[中文推导](研究日志.md#L8738) · [英文证明](research/divisor_lamps.md)

[帕斯卡行最小公倍数与全部极值列](research/pascal_lcm.py) 从 n+1 的素数进制展开读指数，按序号选列，并将同一指数函数转为因子清单或一个自然数。[证明](research/pascal_lcm.md) · [研究日志](研究日志.md#L9220)

[给定约数个数的最小正整数](research/least_divisor_counts.py) 枚举乘法分拆，按同一素数的幂逐层选最小代价，再用可复查的一次交换定位失败。[证明与 SK 定义](research/least_divisor_counts.md) · [本轮记录](研究日志.md#least-divisor-counts)

[从分拆计数恢复允许加数](research/partition_alphabets.py) 比较欧拉对的重复次数限制，用乘幂链的首次相遇预告最早错误，构造指定的有限排除集合。[证明与 SK 定义](research/partition_alphabets.md) · [研究日志](研究日志.md#partition-alphabets)

[互素整数之间的最长间距](research/coprime_gaps.py) 由旧周期计算加上一个素因子后的间距分布和极值见证，给出所有素数 p 对应的 J(70p)。[证明与 SK 定义](research/coprime_gaps.md) · [研究日志](研究日志.md#coprime-gaps)

[用线上的总数恢复每个点](research/line_sums.py)。由点线关联推导两次求和的公式，找齐 756 种对所有模数都有效的三点四线读法。独立检查 3,432 组读法、模 2 至 6 的全部摆法和 630 个 SK 数值。[证明](research/line_sums.md) · [研究日志](研究日志.md#line-sums)

[从有向距离构造有限射影平面](research/cyclic_plane.py)。先用乘子定理确定必须一起选取的刻度，再搜索 2 至 16 阶的循环完美差集。对 7 格和 13 格分别用一个闭合 SK 项作线和求交，核对全部 218 对输入、6 个嵌套式和 2 个淘汰样例的读数。[证明和计数](research/cyclic_plane.md) · [研究日志](研究日志.md#cyclic-plane)

[用高斯整数恢复全部格点摆法](research/heron_grid.py) 根据平方距离表构造归一化格点，按最大公因数的平方和表示分类。核对 54,838 个带标号三角形、2,156 张四点距离表和 720 个 SK 计数。[证明](research/heron_grid.md) · [研究日志](研究日志.md#heron-grid)

[整数边三角形与连续余数预测](research/triangle_paths.py) 同一 SK 迭代列出三边、计数和读出路径端点。核对 191,250 个三角形和 496 次双规约器读数。证明一般加权分拆在模 m 下预测下一项所需的最短连续窗口。[证明](research/triangle_paths.md) · [研究日志](研究日志.md#triangle-paths)

[反求欧拉函数的全部原像](research/inverse_totients.py) 用因数表编译 SK 项，核对目标 1 到 400。让同一个 24 格的循环项为一族无穷序列报出真因数，证明 p = 271129 时，2ᵃp⁵ 首次成为欧拉函数值恰在 a = 58。[证明](research/inverse_totients.md) · [研究日志](研究日志.md#inverse-totients)

[最大整除反链的换卡规则](research/primitive_moves.py) 按奇数部分分组，生成全部最大选法。证明独立并行替换的确切轮数和逐次减半的次数。对照 250,952 个候选、两种换卡方式的最短路和 3,480 次双规约器读数。[证明](research/primitive_moves.md) · [研究日志](研究日志.md#primitive-moves)

[限制整除链长度的全部最大选法](research/divisor_layers.py) 由较小范围内的最大整除反链逐列拼成。对照 2,097,150 个子集，验证 SK 插入算子在任意有限自然数列表上交换的实例。用 264 手小牌计算 20,480 张牌的例子。[证明与计数](research/divisor_layers.md) · [研究日志](研究日志.md#divisor-layers)

[选出乘积为平方的数](research/square_subsets.py) 用最大公因数拆出互素块，消元得到无重复的选法。证明去掉空集怎样改变最少状态数，对比判断和求根。核对 105,601 个子集、2,904 种顺序与条件组合、989 次双规约器读数。[一般证明](research/square_subsets.md) · [研究日志](研究日志.md#square-subsets)

[相邻的光滑数](research/smooth_pairs.py) 用整数根的距离和次数上界合成唯一的新乘积拼法。对最多三个素数证明有限搜索范围。核对 66,351 对公式、232 个素数集合和 268 次双规约器观测，八种开关组合都由同一条 SK 表达式输出清单。[证明与范围](research/smooth_pairs.md)

[限定商的公倍数](research/full_multiples.py) 按素数合并允许的指数，给出所有极小公倍数，构造等效的两个新输入。核对 43,643 组指数、49,600 次结合律、920 对整数、850 次双规约器读取和网页中的 12 组指数。[一般证明与信息下界](research/full_multiples.md)

[按素数最低重数分组相乘](research/full_products.py) 合成固定子集的最大公因数查询和整数重组公式。用多项式乘法证明 k 从 2 到 5 的最少查询数为 1、3、5、9。核对 37,707 对输入、584 次双规约器读取及图谱中的 54 种位置组合和一次直接乘法。[模型和证明](research/full_products.md) · [研究日志](研究日志.md#full-products)

[三角数对的乘法](research/triangular_pairs.py) 从素因子生成 0 到 10,000 的全部 15,704 个有序表示，核对最少项数。找出按大小排序的结合律反例，检验两种按素数选择代表的方法。两个 SK 规约器核对 883 次读数，网页测试 128 次乘法。[生成元为什么会从有限变成无限](research/triangular_pairs.md#the-cost-of-a-closed-choice) · [研究日志](研究日志.md#triangular-pairs)

[树算子的逆](research/forest_inverse.py) 由二次项剪掉不可能的非负扣除规则，用平衡分叉数和幂配对构造其余规则。检查 329 组分叉数、240 个分段复原样例、七层的三步分解及 176 次双规约器读数。浏览器核对一到六层的两种撤销过程。[一般证明](research/forest_inverse.md) · [研究日志](研究日志.md#forest-inverse)

[连续乘积与三叉树](research/product_windows.py) 用阶乘和素数幂筛选长度，区分余数有解和正整数有解。两个 SK 规约器直接读出森林计数和有限截断。浏览器核对全部 36 组展示输入。[符号、证明与边界](research/product_windows.md) · [研究日志](研究日志.md#product-windows)

[互异平方和与三个可执行的标记](research/distinct_squares.py) 求出永久缺口与唯一例外数对，搜索区分三种标记所需的反例，再按九格选择规则联合搜索 SK 项。浏览器核对前 12 个平方数以内每种上限和目标。[证明与复现](research/distinct_squares.md) · [研究日志](研究日志.md#distinct-squares)

[交替投影的稳定结果](research/alternating_rounds.md) 在 `research/` 中运行两段校验，区分整项规约与逐轮重新编码。[研究日志](研究日志.md#alternating-rounds)

[不可再分的盒子数与相容算子族](research/box_lengths.md) 在 `research/` 下依次运行文中两段 Python，检查最小例子的全部分解与五个 SK 投影。另证多份组合时所有极大族的大小。[研究日志](研究日志.md#box-lengths)

[两盒唯一和与可交换的拆分算子](research/sum_boxes.py) 从整除搜索生成全部拆法。在区间上用前缀乘积判断能否共同细分，在有缺口的集合上用四个交集复核。[证明与符号定义](research/sum_boxes.md) · [研究日志](研究日志.md#sum-boxes)

[两两相加的和表能还原哪些数？](research/pair_sums.py) 用三个间距找齐对称八元集合，给出三解的最小跨度和计数。任意八个互异自然数的和表，判断原集合是否唯一最坏需要六个读数。[六次读取与可运行的下界证明](research/pair_sums.md#exactly-six-readings-decide-uniqueness-without-a-symmetry-promise) · [研究日志](研究日志.md#pair-sums)

[斐波那契首次整除位置和反向搜索](research/fibonacci_entry.py) 逐个去除多余的素因子，按整除关系剪枝，并用第 105 项的素因子实现集合覆盖。[证明与 SK 定义](research/fibonacci_entry.md) · [研究日志](研究日志.md#fibonacci-entry)

[差分计数与最大公因数许可](research/gcd_assignments.py) 用同一差分算子逐个要求位置必须被使用。对算术许可表，从约数反演和无限平方数流读取奇偶与首个永久偶数的规模。[证明](research/gcd_assignments.md) · [研究日志](研究日志.md#L9206)

[不同代表元与首个短缺组](research/distinct_representatives.py) 用 SK 沿占用关系改派，返回分配或最小短缺组，判定去掉谁能恢复首个失败前缀。[证明](research/distinct_representatives.md) · [研究日志](研究日志.md#L9192)

[分配不同素因子的最小乘数](research/prime_multiplier.py) 按素数从大到小改派，用同一 SK 项给出标签和最小乘数。另用最大公因数核对下界。加 `--full` 复算所有四张牌与四个素数的关联表。[证明](research/prime_multiplier.md) · [研究日志](研究日志.md#prime-multiplier)

[和与积相等时的全部最小拼法](research/product_sum.py) 按因子减一后的总数剪枝，用素因子与二次幂界排除更小值。SK 生成不同的最优清单并计算共同值和项数。证明并列最优解数无统一上界。[证明](research/product_sum.md) · [研究日志](研究日志.md#product-sum)

[不同进制里的全 1 表示](research/repunit_orbits.py) 用 SK 算完整数值和逐步取余。证明两个进制有公因数时，若两串 1 同值，短串的长度恰为余数循环的起点。用进制之差生成候选，按进制与按数值分别核对。[证明与搜索边界](research/repunit_orbits.md)。

[亲和数与单位分数](research/amicable.py) 直接规约 0 至 300 的真因数和及其二次迭代。另在宿主端复现欧拉的构造，枚举公因子至 100,000 的指定类型，得到 22 对，解释 50 个只走通单向的反例。核对按余数压缩何时会漏解。[证明与范围](research/amicable.md)。

[把最简分数拆成两个单位分数](research/opposite_divisors.py) 同一闭合 SK 项接受完整约数生成程序或压缩后的余数代表表，交出真假或一对分母。用直接消元核对 71,555 组互素输入，另做 1,222 组双读法 SK 测试。证明压缩界和逐个素数幂判断的适用条件。[证明](research/opposite_divisors.md) · [研究日志](研究日志.md#opposite-divisors)

[最优素数标签要记住多少种开局](research/late_labels.py) 用逐位最大公因数判断多组开局能否共用一个程序。证明一种逐张读牌的算法能在每个阶段达到最少状态数。末牌未定时用森林计数，逐一核对两套 SK 程序的 512 种输入。[证明](research/late_labels.md) · [研究日志](研究日志.md#late-labels)

[贪心避开三项等比数列](research/greedy_ratios.py) 复现 Rankin 的指数判据，SK 项读出一个整数公比的见证，并用两个或三个数分别统计全部候选、整数公比下的有效数对。证明允许分数公比时换素数可以让见证数相差任意大。[推导](research/greedy_ratios.md) · [研究日志](研究日志.md#greedy-ratios)

[最少用多少个 1，换输入后有几种结果](research/integer_complexity.py) 用给定长度能写出的最大值剪枝，保留所有并列最优拆分，把算式编译成可换输入、可计数的 SK 算子。用三进制数位和证明连续乘 3 时整组最优多项式最终稳定地乘以 3X。[证明](research/integer_complexity.md) · [研究日志](研究日志.md#integer-complexity)

[包含所有定长词的最短环](research/word_rings.py) 用 SK 从字母数和词长生成环，由最后出口判断遍历是否完整并计算旋转等价类数。[证明](research/word_rings.md) · [研究日志](研究日志.md#L9176)

[从度数构造关系图](research/degree_lists.py) 由最大的剩余度数逐轮构造边，用换边证明所有带相同编号度数的实现彼此可达。[证明](research/degree_lists.md) · [研究日志](研究日志.md#L9162)

[格点多边形的面积与放缩](research/lattice_area.py) 将测量规则作用于同一个闭合边界，比较带孔与不带孔的图形，检验三次读数恢复面积的公式。[证明](research/lattice_area.md) · [研究日志](研究日志.md#L9148)

[可见格点与有限图案](research/visible_patches.py) 用 SK 检测剩余类阻碍，以中国剩余定理实现每个可行图案，并按相同的整除商合并格点计数。[证明](research/visible_patches.md) · [研究日志](研究日志.md#L9132)

[多项式置换与素数幂](research/permutation_lifts.py) 用 SK 判定余数表的可逆性，证明查询下界，并构造给定低位、平移和斜率的整系数多项式。[证明](research/permutation_lifts.md) · [研究日志](研究日志.md#L9116)

[整系数多项式的固定除数](research/fixed_divisors.py) 给定次数界，从连续取值或下降阶乘系数计算全体值的最大公因数，用不可区分的询问记录证明所需次数。[证明](research/fixed_divisors.md) · [研究日志](研究日志.md#L9100)

[等差数列的精确覆盖](research/exact_covers.py) 从两个计数串返回首个差异，按周期证明有限检查界，构造达到界的反例，用分圆多项式核对极大模数的相位。[证明](research/exact_covers.md) · [研究日志](研究日志.md#L9084)

[分圆多项式的系数](research/cyclotomic_streams.py) 分别从素因数和按次数剪枝的因子构造两条 SK 数串，以整式长除独立核对，解释第一个 −2 与任意整数系数的构造。[一般证明](research/cyclotomic_streams.md) · [研究日志](研究日志.md#L9068)

[马尔可夫三元组的下降与生成](research/markov_routes.py) 用唯一父节点读出路线，分别以坐标代换和函数合成执行，并用判别式核对有界解集。[研究日志](研究日志.md#L9054) · [一般证明](research/markov_routes.md)

[乘方何时到达幂等元](research/power_arrivals.py) 用同一组公因数除法恢复目标、指数门槛与迭代轨道的精确周期，解释所有底数的公共指数何时超过单位群指数。[研究日志](研究日志.md#L9038) · [证明和边界](research/power_arrivals.md)

[幂等余数与互素分解](research/idempotent_splits.py) 双向构造余数和因子，按共同余数分组，确定分开所有素数幂所需的最少余数个数及能够生成的幂等元数。[研究日志](研究日志.md#L9024) · [证明与边界](research/idempotent_splits.md)

[偶完全数及其真因数的等和代换](research/perfect_divisors.py) 双向读写梅森素数与偶完全数，从一次带余除法得到全部凑法，抵消共有因数后给出每条必要的固定代换及其使用次数。[研究日志](研究日志.md#L9010) · [证明和边界](research/perfect_divisors.md)

[阶乘末尾零的逆像与等效进制](research/factorial_zeros.py) 用素数位权解码阈值，用算子的逐点最大值合成进制；以等大分组证明首次出现零的素数下标决定全部读数。[研究日志](研究日志.md#L8994) · [证明与出处](research/factorial_zeros.md)

[只保留堆号的最长递增子序列](research/patience_ranks.py) 由牌堆给出上下界证书，构造同时实现全部必然选法和全部可能选法的两副牌，找出单张中间牌造成的计数缺口。[研究日志](研究日志.md#L8978) · [一般证明](research/patience_ranks.md)

[停车偏好、路段的复合与可逆圆周编码](research/parking_flow.py) 从偏好表的后缀给出失败数。用圆周位置差直接构造全部成功表，复用树的度数算子读取同选人数。[研究日志](研究日志.md#L8962) · [一般证明](research/parking_flow.md)

[组合编号、最小影集与反向预算](research/colex_faces.py) 分块解码组合编号，下降和上升二项式列号分别算最小影集与容量，从第一个缺失标签算一次增长量，并核对分截面压缩的例外。[研究日志](研究日志.md#L8946) · [一般证明](research/colex_faces.md)

[有限路径上的筹码分配与算子相等](research/chip_path.py) 从局部反射直接稳定一枚投放，计算进入循环的准确时间，再以空棋盘区分任意两种投放操作。[研究记录](研究日志.md#L8930) · [一般证明](research/chip_path.md)

[两张清单的幂和相等到哪一阶](research/power_twins.py) 用平移和交换消去低次幂，从抵消后的差恢复全部平移量，证明三项情形的反射判据，并搜索其适用边界。[研究记录](研究日志.md#L8914) · [完整证明](research/power_twins.md)

[从圆周窗口和恢复所有自然数列](research/window_fibers.py) 从移窗差构造组内高度，按组分配剩余份额，重放所有原读数，再预测一次测量的条件计数。[研究记录](研究日志.md#L8894) · [完整证明](research/window_fibers.md)

[两行骨牌长条的拼接与测量](research/domino_strips.py) 推导双缺格铺法数和两种接缝的差异，再从普通铺法数还原全部边界计数。[研究记录](研究日志.md#L8876) · [一般证明](research/domino_strips.md)

[丢失砝码后的覆盖条件与放法](research/balance_weights.py) 用前缀和判断能否称满，用 SK 搜索交出可执行的放法，再独立枚举带符号的放置核对。[研究记录](研究日志.md#L8858) · [一般证明](research/balance_weights.md)

[约瑟夫删号次序与所有可能的圈大小](research/circle_order.py) 用翻倍和取奇数部分互查标号、次序，再按后来还有几个标号求全部圈大小。通过独立队列核对排列和反向问题。[研究记录](研究日志.md#L8830) · [英文证明](research/circle_order.md)

[标号树的 Prüfer 编码](research/prufer_trees.py) 用闭 SK 项从号码串恢复边，并从无序边集读回号码。按边收缩计数，复核每个度数家族中含指定边的树数。[中文推导](研究日志.md#L8804) · [英文证明](research/prufer_trees.md)

[希尔伯特幺半群中的分解](research/hilbert_factors.py) 由剩余类的阶导出两素数情形的全部分解，并把每种分解写成可接受不同读者的 SK 项。独立按因子拆分复核 441、1296 的最小性和两种整体长度规律。[中文推导](研究日志.md#L8770) · [英文证明](research/hilbert_factors.md)

2018 年的 [monadic C++ 源码快照](code/project/monadic/) 取自原仓库提交 `63af2cf`。保留重放需要的轨迹和两份 Scheme 算术示例。新实验在 [research](research/) 中。

[研究日志](研究日志.md) 按轮记录问题、尝试、反例、证明和下一步。首轮从 K 和 S K 共同满足的恒等式出发，找到了最小的四元素拼接模型，并给出了任意规模的分类和纯 SK 实现。

[正方形对称群实验](research/square.py) 从四元素拼接表恢复八种对称，说明为什么逐对允许交换输入顺序，最终只能全局保序或全局反序。

[程序组成的群](research/program_group.py) 搜索满足 `B f g x →* f (g x)`、`C f x →* f (f (f x))` 的算子。f、g、x 为自由符号，两个搜索分别限 4 叶、11 叶闭合正规形，48 步。独立遍历核对完整解集与未决集。再用八个程序逐点检验乘法和求逆，每次至多 500 步。可在[英文乘法表](https://tertiozhang.github.io/algebra-in-sk/square.html)交换两个因子的顺序或配上逆元。

[规约封闭的树文法](research/cube_certificate.py)为上一步 110 个未决正规形分别生成并验证排除证书。两项实验合起来证明，要求对自由变量实现三次迭代时，最小闭合 SK 正规形有 11 个叶子。另搜所有至多 10 叶的原始树，找到了 10 叶实现。原始树仍有未决项。[三种写法的成本](https://tertiozhang.github.io/algebra-in-sk/square.html#iteration)按固定的八个程序、四个顶点和最左最外规约统计。

[部分应用与同构](research/partial_extensions.py) 取上一步的十个 11 叶解，按 `x ↦ x I` 封闭，得到十四个不同的正规形。由闭包约束生成五元素子集，再用全部 2,002 个子集核对。对每个封闭子集检查 120 种重命名。[英文演示](https://tertiozhang.github.io/algebra-in-sk/square.html#extensions)可切换一个参数和两个参数。

[可读状态与部分应用](research/observable_states.py) 固定上一步的 E 和一个读出器 R，按给定的自映射构造状态。先用自由变量验证通式，再逐个检查一至三个状态上的全部 32 种映射。用两套规约器比较步数和最终正规形，并把读出的标签用作选择器，核对它能区分每一对状态。[英文演示](https://tertiozhang.github.io/algebra-in-sk/square.html#states)可选择任意三状态转移规则。

[从部分应用反推整行](research/row_factor.py) 确定第一步能合并哪些输入。两元素上对照所有直接应用表，四点矩形带中验证一个合并实例。把模 3 加法的六种可行转移都编译成纯 SK 项。三元素幺半群和六元素置换群另用有限表核对结合律筛选。可在[英文演示](https://tertiozhang.github.io/algebra-in-sk/square.html#addition)逐条加入条件。

[重置和拼接背后的群](research/hidden_groups.py) 用结合律从一个颜色内部的乘法恢复所有颜色的乘法。四形状时比较行排列剪枝与独立枚举，分别以纯 SK 重放两类代表。逐项计算一次观察对带编号的表和同构类的信息增益，先验是四张表等可能。[英文演示](https://tertiozhang.github.io/algebra-in-sk/groups.html)可选择全部 16 对形状。

[结合律与颜色辨认](research/color_capacity.py) 撤去局部群条件。按右输入的颜色把直接应用拆成形状表，独立枚举一至三种形状的所有相容表对。用两个 SK 规约器检验两色三形的闭合探针，再用有限表核对五形状的[英文演示](https://tertiozhang.github.io/algebra-in-sk/groups.html#capacity)。

[取回状态构造程序](research/recover_builder.py) 固定带自由变量的状态模板，联合合成一串总计至多八叶的闭合 SK 参数。空位按需展开，候选允许内部有可规约项。两套规约器重放命中的取回方式，并比较完整嵌入、运行时复制和从输入复用三种[探针](https://tertiozhang.github.io/algebra-in-sk/groups.html#reuse)的大小和步数。

[跨编码恢复](research/uniform_recovery.py) 让两套 SK 表示只在给定闭包内共用相同状态。固定公开读出器，用另一个选择器验证其余状态确实不同。两套规约器检查九个正规形和 81 个直接乘积。[英文演示](https://tertiozhang.github.io/algebra-in-sk/groups.html#uniform)给出六个状态的全部 64 种起始选择及其生成步骤。

[标记环](research/marked_cycle.py)把公开编号换成“当前位置是否有标记”。对 1 至 4 个位置的每种标记和每个一元映射，比对保留标记的旋转与编译器的结果。两个规约器复核三位置单标记环的全部 27 个函数和八位置两种布局的归零程序。[英文演示](https://tertiozhang.github.io/algebra-in-sk/cycle.html)包含八位置全部 256 种标记，可改变连续读取次数，查看仍然无法区分的起点。

[读取顺序](research/cycle_order.py)保留标记和两个分支为空位，用 64 次带空位的规约计算测试开销，再按剩余起点集合做动态规划。给定八位置编码和归零决策树语法，先最小化八个输入的规约总步数，再最小化程序叶数。对 240 种布局逐一比对原编译器，并在两种布局上完整规约原程序和优化程序。[英文演示](https://tertiozhang.github.io/algebra-in-sk/cycle.html#order)可切换同三个测试的六种排列。

[首次遇到标记](research/first_mark.py)对含自由符号的规约路径做代入，再逐步核对具体的读出和后继。程序用同一个闭合 SK 正规形处理不同环长。对至多四个状态的 4,330 组后继和标记，枚举抽象函数，核对解数与两份编码给出的必要条件。另用四个实际 SK 状态构造两个三点编码，检验三种抽象解要求同一输入返回不同正规形的冲突。[英文演示](https://tertiozhang.github.io/algebra-in-sk/cycle.html#scan)可切换起点和标记，比较两种规约顺序并查看换编码的反例。

[无限流的相等](research/stream_equality.py)对比两种按相同有序对展开的程序和两种另带隐藏值的程序，核对前 17 个位置与含自由尾项的测试。部分项搜索与 46,426 个闭合正规形的对照搜索找到相同的两个 9 叶选择器，11 个超限项另由规约封闭的树文法排除。任意上下文的有限前缀上界由[研究日志](研究日志.md)中的平行规约论证给出。[英文演示](https://tertiozhang.github.io/algebra-in-sk/streams.html)可比较读取位置、规约步数和直接应用 S 的结果。

[流上的整数环](research/stream_integers.py)把操作串编译成以两个操作和一个输入为参数的 SK 项。用自由符号核对长度至多三的 15 个串及全部 225 对串的加法和乘法。另对长度至多十的 2,047 个串，用逐项观测和消去 DP 两条路径识别 66 种作用，再合并换向要求相等的作用，得到 21 类。66 个代表还在同一条闭合 SK 流上实测位置 10。[英文计算器](https://tertiozhang.github.io/algebra-in-sk/integers.html#calculator)可逐个检查 465 个结果。

[二次环](research/quadratic_words.py)在同一条无限流上实现两对操作。对长度至多六的 5,461 个串，分别用局部等式合并和独立计算核对三个阶段的分类。程序寻找大小写互换与代入组合后在自由群中失效的最短例子。对长度至多二的 21 个串，另用同一 SK 乘法程序核对四种平方规则下的 1,764 个乘积。[英文演示](https://tertiozhang.github.io/algebra-in-sk/quadratic.html)可以并排比较四个结果。

[自由群代入](research/free_products.py)把反序求逆与同时代入编译为闭合 SK 项，按自由约化判等。结合律只需在两个三元组上检验。对长度至多八的 13,121 个约化规则逐一复核，对长度至多二的规则与三元组另做 83,521 次直接核对。[英文演示](https://tertiozhang.github.io/algebra-in-sk/quadratic.html#order)把符合要求的规则和有反例的存档分开。

[用结合律判定相等](research/associativity_probe.py)让 SK 程序自己消去相邻逆对。验证 32 种栈操作和 341 个输入串，按反例淘汰只提问一次的候选模板。在 25 个串的 625 个有序对上比较一次提问、最多两次提问、直接检查空栈的规约步数。[英文演示](https://tertiozhang.github.io/algebra-in-sk/probe.html)可切换每一对输入。

[按回答选择前缀](research/probe_grid.py)证明自由群网格上任意长的前后缀只会选出整行、整列、单点或空集。逐一检查两侧长度各至多四的 25,921 种问法，并在每边至多三的网格上独立搜索最优固定集和自适应树。4×4 的 384 个布尔读数和 256 个拼接都由纯 SK 复核。[英文演示](https://tertiozhang.github.io/algebra-in-sk/grid.html)可逐步重放辨认过程。

[复制与求逆](research/copy_grid.py)将有限集合上的析取合成为一个串。检查两组各六个候选的 128 个子集及换位子误判的修复。两个规约器逐步复核 2×2 网格所有选法与 4×4 两套辨认方案。[英文演示](https://tertiozhang.github.io/algebra-in-sk/copy.html)可以点选任意子集，比较提问次数和实际规约成本。

[同向与反向复制](research/directional_words.py)用分层净计数剪枝，对长度至多七的 8,927 个预筛模板逐格与直接规约比较。再用两个 SK 规约器检查 4×4 网格上全部 72 对不同行且不同列的目标。[英文演示](https://tertiozhang.github.io/algebra-in-sk/copy.html#direction)可以选择两个目标并查看各输入的步数。

[提问数和未知项出现次数](research/four_copies.py)先构造 22 个问题，逐一核对 16 个输入的自由约化与两套 SK 规约。再按候选子集和剩余问数缓存自适应搜索，用二叉树的叶数上界剪枝。固定列表按组合枚举，费用为全部问题内 x 与 X 的出现次数之和。完整问题语言的下界另见[研究日志](研究日志.md#L1729)。[英文演示](https://tertiozhang.github.io/algebra-in-sk/budget.html)可以切换问数和输入，比较最坏成本、实际用量和规约步数。

[无限网格判定](research/infinite_grid.py)中的 `solve` 用仿射整数式记录 B 的净计数，按可能第一次消去的相邻异号字母分支。`union` 反向构造一个选择指定有限组行、列、点的问题。以全部长度至多五的 9,331 个原串做 457,219 次直接核对。另以两套 SK 规约器检查移位前后的问题以及两种取逆操作。[英文演示](https://tertiozhang.github.io/algebra-in-sk/copy.html#infinite)可以在 −3 到 3 的窗口内切换坐标。[证明](研究日志.md#L1775)覆盖所有整数坐标。

[由输入生成下一套字母](research/word_polynomials.py)按降幂系数构造闭合 SK 项，判定 j = P(i + j)。[英文演示](https://tertiozhang.github.io/algebra-in-sk/polynomial.html)的 45 个格点分别计算直线和抛物线。另用五组系数、九个含逆对的输入核对代表元变化。每次判定限 12,000 步，解码中间群字另限 4,000 步。固定群字代入的分类见[证明](研究日志.md#L1825)。

[教材演算核对](research/book_replay.py)读取中英文各八课的首组算式，按书中约定的简称展开，用两个规约器逐步核对 32 个箭头。每段限 3,000 步。另以至多五个状态的全部自映射和起点核对 136 对次数的最小区分状态数。见[第八课](book/zh/08-counting.md)和[证明](研究日志.md#L1887)。

[同时区分重复次数](research/count_separation.py)按每个圈长的首个余数冲突求最短前段。用实际走出的轨道复查 0 到 11 的全部 4,095 个非空子集，并对两两预算从 2 到 8 的 26 组参数构造达到最坏界的例子。四组选定的循环程序用两个 SK 规约器逐步核对，每次上限 3,000 步。[英文演示](https://tertiozhang.github.io/algebra-in-sk/cycle.html#counts)可在三对次数和整组三个次数之间切换。见[一般证明和第二种最优实现](研究日志.md#L1911)。

[独立计数器](research/parallel_counts.py)把同时区分多个次数化为选择素数幂的问题，按尚未区分的差值复用搜索。用总格数至多 13 的 5,946 种组件组合核对容量，用 0 至 9 的 1,023 个非空子集核对最小代价。两个闭合 SK 动作逐步核对了 60 和 61 个可达三元组的全部后继。每段规约限 3,000 步。[英文演示](https://tertiozhang.github.io/algebra-in-sk/cycle.html#parallel)可对照第 0、60、61 步。见[证明和压缩代价](研究日志.md#L1982)。

[从转动恢复加法](research/carry_groups.py)从交换条件把 19,683 种第二坐标规则缩成 27 种。固定闭合 SK 项接收一个动作，输出加法程序。核对 2,187 个乘积、19,683 个结合律实例和 243 个扩展读数。固定同一个载体外的输入，按两个生成元的可能像穷尽同构。[英文演示](https://tertiozhang.github.io/algebra-in-sk/carry.html)可对照表内行为相同、扩展后不同的程序。见[构造与证明](研究日志.md#L2046)。

单独的[五条规律兼容性实验](research/law_bundles.py)临时组合五种性质，独立于正方形对称群的复现。它直接计算任意非空有限矩形上 32 组要求各自的解数。实验在六个小网格上用全部映射独立对照，再用三个闭合 SK 程序覆盖四点正方形上的全部可行目标。[交互核对](https://tertiozhang.github.io/algebra-in-sk/compatibility.html)中可以逐条勾选要求。程序以 1、2、4、8、16 分别代表幂等、对合、可逆、同态、反同态，输出中 19 表示 1 + 2 + 16。空集也计为一组要求。

[允许不可逆变换](research/folds.py) 后，四点上的合法变换扩展为 28 个。旋转、反射和一个擦除操作能生成全部变换。研究日志给出任意矩形网格上的分类证明。

[合并代价实验](research/merge_cost.py) 将每种属性扩展到 n 个值。两种可逆操作和一次只合并两个值的操作足以生成全部合法变换，并能由输出的行列数求出最少合并次数。

## 从符号等式寻找 SK 实现

<a id="equation-symbols"></a>
### 求解器的符号约定

以 `F(x)=x` 为例，声明求解 F，就是要找到同一个 F，让它对任意 x 都成立。`S`、`K` 始终是基本组合子。[其余符号按作用区分](research/equation_terms.py)。

| 名称 | 写法 | 作用 |
|---|---|---|
| 待求算子（未知算子） | `F` | 题目指定要找的闭合 SK 项。在所有等式中共用同一个解。 |
| 自由变量 | `x` | 代表任意输入。求解器不能挑一个有利的值让等式成立。 |
| 占位符（空位） | `□` | 搜索中代表候选表达式尚未确定的部分。是否需要继续求解、需要确定到什么程度，由整组等式决定。同一占位符的所有副本共享填法。 |

例如 `F = S K □` 时，`F x → K x (□ x) → x`。只确定这部分结构就够了。若目标只有 `F(x)=x`，占位符可任填。

**暂时留空**表示尚未确定填法。**可任填**需要证明每种允许的填法都满足全部目标。例如 `F = K □` 时，`F(x)=F(y)` 两边都规约到同一个 □。再加上 `F(x)=K`，就要求 □ 与 K 可转换，填 K 成立，填 S 失败。预算耗尽只记为未知。[回归测试](research/check_equation_holes.py)核对了这个例子。

### 运行示例

[求解器](research/synthesize.py)把列出的名字当作待求算子，其余名字（S、K 除外）保留为自由变量。默认枚举最多三叶的应用树作为函数体，参数数目从零到该符号最大显式元数再加一。消去参数后只保留闭合 SK 项。等式只要两侧在各自 64 步的最左最外规约内相遇，就有一份对任意代入成立的等式证书。可用 `--trace` 查看路径。搜索没有命中不意味着不可实现。

```sh
python3 -B research/synthesize.py F 'F(x,x)=x' 'F(F(x,y),z)=F(x,F(y,z))' --trace
python3 -B research/synthesize.py F,G,H 'F(G(x,y))=x' 'H(G(x,y))=y' --all --trace
python3 -B research/synthesize.py k 'k=K' --body 1 --all
python3 -B research/check_synthesis.py
python3 -B research/check_equation_holes.py
```

第一组给出左右投影 K 和 S K。若 F x x 可规约到自由符号 x，把两个输入分别改为 x 和 y，原路径中的每条 S 或 K 规则仍适用，因为规则从不检查两个参数是否相等。最终幸存的符号来自两个输入之一。因此在这个开放项语义下，满足幂等律的二元算子在给足两个参数后只能表现为投影。若把载体限制到 K 和 S K，S S K 就给出另一个模型，它同时满足幂等、结合、交换。抽象时需要明确哪些对象可以代入、什么算相等。

第二组把 [F、G、H 同时留空](研究日志.md#shared-equation-holes)。设 `F = S K □₁`，`H = S K □₂`。因为 `S K □ t → K t (□ t) → t`，两条等式分别要求 `G x y = x` 和 `G x y = y`。同一项不能规约到两个不同的自由符号。通用求解器在 `--strategy holes --all --trace` 下能据此排除 10,750 个三元组。它仍预生成各算子的闭合候选，按共同的树形分组，在联立搜索时按需展开。

默认的 `--strategy adaptive` 根据已观察到的排除次数和代价调整等式顺序，偶尔试探两个不同空位各向前走一步，比较能提前排除多少组合。`--strategy holes` 只按需求选空位，`--strategy enumerate` 逐个选完整算子。三者都要求所有目标等式通过。`--all` 取消默认的两解限制。`tested` 统计去重后、涉及的算子都已确定的等式检查，`symbolic_steps` 单列部分表达式的规约步数。`unresolved` 是暂时无法判定的组合数，`unvisited` 是提前停止时尚未处理的组合数。

按默认表达式范围和规约预算，第二组共有 16,350,750 个三元组。两种占位符策略都留下两组解、零未决。用[独立规约和穷尽核对](research/check_equation_holes.py)确认解集。[研究日志](研究日志.md#adaptive-equation-holes)记录了各策略的计时和局限。

第三组用来检查名字。解析器保留符号的原始拼写，把基本组合子、待求算子、自由变量和占位符分成四种类型。`k=K` 只给左边的 `k` 代入。默认额外允许一个参数，函数体限一叶时，五个候选中只有 `K` 成立。

## 从运算规律推出算子

给定一个交换群 (A,+,0) 和指定元素 e，问它能配上哪些以 e 为单位元的交换环乘法。对每个 a 选一个群自同态 Lₐ，使 Lₐ(e) = a，并让所有 Lₐ 两两可交换。令 a·b = Lₐ(b)。

- 保持加法立即给出一侧分配律。LₐLᵦ(e) = LᵦLₐ(e) 给出交换律，继而得到另一侧分配律和双侧单位元。
- (a·b)·c = L꜀Lₐ(b) = LₐL꜀(b) = a·(b·c)，所以结合律也成立。
- 反过来，每个这样的环都给出满足条件的一族左乘映射。因而这一步严格保留解集。群自同态允许不可逆，特别是乘零。

如果 e 生成整个加法群，Lₐ(ne) = na 已确定它在全部元素上的作用。若 e 还是无限阶，就得到普通整数。引入新的加法生成元，才会给同一加法上的乘法选择留下空间。生成元的像必须保持所有群关系。

[四元素实验](research/laws.py) 从四个无内部结构的名字出发，用直接检查乘法公理和搜索可交换自同态族两条路线逐表比较。得到 4 张有标号加法群表、6 对有标号环运算表，固定两个单位元并消除重命名后剩 4 类。若再要求 e 生成整个加法群，只剩模 4 整数。有限实验用于校验两条路线，前面的推导不依赖集合大小。

## 从时钟到 2 进整数

[原始加法器](monadic/monadic/natural.scm) 从低位向高位进位，[整数表示](monadic/monadic/integer.scm) 则在有限表末尾放符号位。新实验采用另一种表示。第 n 个低位前缀给出模 2ⁿ 的余数，后续各位只能扩展它，不能更改旧位。所有这样相容的余数序列构成 2 进整数环。

[实验](research/adic_clock.py) 从下面的两条闭合轨道取样。只在状态恰好等于两个标定边界之一时读取相位，先到的位权重较低。规约选择不依赖读数。两种记忆值都分别核对了前 64 个低位前缀。

| 起始相位 | 低位在先 | 8 位通常写法 | 周期方程 | 2 进整数 |
|---|---|---|---|---|
| 0 | 0,1,0,1… | 10101010 | x = 2 + 4x | −2/3 |
| 1 | 1,0,1,0… | 01010101 | x = 1 + 4x | −1/3 |

数值取决于取样约定。无限结论由轨道精确回返和周期方程给出。二进制逐位取反是 −1−x；在最低位补一个 0 再接上取反后的整串就是 x = 2(−1−x)。直接要求 x = −1−x 在 2 进整数中无解，因为 2x 不可能是奇数。参见 [Keith Conrad 关于周期展开的证明](https://kconrad.math.uconn.edu/blurbs/gradnumthy/rationalsinQp.pdf)。

## 纯 SK 的周期与一位记忆

[clock_bit.py](research/clock_bit.py) 构造了两条互不相交的周期轨道。每条轨道对应一个数据位 b，轨道上有两个标定的相位 p。以下定义用左结合的函数应用表示。脚本在运行前把变量全部消去，只留下 S、K 和应用。

```text
C p b u  = u p b u
R p b u  = u (NOT p) b u
读 p b u = b
写 v p b u = C p v
```

取 C(p,b) 为 C p b 的正规形。把 R 作为最后一个参数，得到闭合项 C(p,b) R。每次选最右最内的可规约子式，严格使用两条 SK 规则。启动后无须逐拍补入 R。每一步也用独立的合法后继枚举器核验。

```text
C(0,b) R  ──41 步──▶  C(1,b) R  ──40 步──▶  C(0,b) R
```

两条轨道都在第 81 步第一次精确返回，完整展开时最多有 148 个 S、K 叶子。固定规约顺序和精确回返保证后续周期可重复。执行器只按统一规则改写表达式，历史表用于验证，不参与选步。周期以规约次数计，没有物理时长的假设。

读写作用于尚未接上 R 的 C(p,b)。在四种边界状态上分别验证了读相位和读数据。对每个状态写入 0 和 1，既验证读回，也把「写入后启动」作为一个闭合项测试，确认进入相应轨道。运行中的整个闭合项没有异步中断接口。若要在运行中交流，还需定义如何交付输入、取出输出。状态位与相位是构造时设计的，实验说明它们能由纯 SK 表达，未证明会自发出现。

## 悖论何时会成为状态机

将有限个互相指涉的二值命题写成一组方程，每个状态是所有命题的一次赋值。给定一个确定的、在所有状态上有定义的同步更新函数 F，静态问题是求 x = F(x)，动态问题是从 x₀ 开始迭代。两者可以由同一条规则联系起来。

**如果状态空间有限非空，且方程没有解，任何初态最终都会进入周期至少为 2 的环。** 有限性保证状态重复，确定性保证重复之后轨迹相同，无固定点排除了周期 1。反向推断需要小心。只看到一条轨迹在振荡，无法排除别处还有固定点。

[实验脚本](research/paradox.py) 枚举了两个布尔寄存器的全部 4⁴ = 256 种确定更新。81 种没有固定点，50 种同时有固定点和非平凡环，其余 125 种从每个初态都能到达某个固定点。这里仅枚举有限函数，没有把所有逻辑悖论归入同一种形式。

| 规则 | 初值 | 更新方法 | 轨迹 |
|---|---|---|---|
| p = ¬p | 0 | 每拍取上一拍的反值 | 0 → 1 → 0 → 1 |
| p = ¬q，q = ¬p | 00 | 同步 | 00 → 11 → 00 |
| 同上 | 00 | 先更新 p，再用新 p 更新 q | 00 → 10 → 10 |
| 同上 | 00 | 先更新 q，再用新 q 更新 p | 00 → 01 → 01 |

两个互相否定的命题有两个一致赋值。同步振荡体现了更新策略。对单个说谎者，时间下标允许相邻两拍不同，原来要求同一时刻既等于自身又等于自身反值的约束依旧无解。

### 直接自指与延迟反馈

取 T = K，F = S K，I = S K K。应用向左结合。否定 b 可以写成 b F T。将 D x = x x F T 编译成纯 SK，得到 D = S (S (S I I) (K F)) (K T)。脚本逐步检查了下面的一条合法规约路径。

```text
D D →* (D D) F T →* (D D) F T F T →* …
```

每轮 9 次普通 SK 规约。把同样的 9 步重复施加到最左边的 D D，就得到一条持续增长的路径。它没有在每轮交出一个真假值。改成给定初值、每拍取反，立即得到可读的二周期。后一种模型引入了初值、时钟和寄存上一拍的机制。这些由实验驱动程序提供。

### 两个「或」算子的自应用

下文的搜索分别合成了 B = S (S (S K)) (K K) 和 W = S I I。两者在 T、F 输入上都给出 OR 的四行结果。对任意 x，W x 可规约为 x x。按 [2018 年的规约策略](code/project/monadic/CMdCalculator.cpp)，W W 用 3 步回到原式，B B 用 8 步停在 K K。这里会把 S K y z → z 算作一步。真值表上的一致性无法保证在自应用下可互换。

相关研究包括 [Kripke 的部分真值与不动点语义](https://files.commons.gc.cuny.edu/wp-content/blogs.dir/1358/files/2019/04/Outline-of-a-Theory-of-Truth.pdf) 和 [Grim 等人对互指命题的迭代实验](https://www.sciencedirect.com/science/article/pii/009784939390013Y)。两项工作使用的语义不同。

## 学到的算子何时值得复用

[枚举器](research/reuse/search.cpp) 用 S、K 搜索，随后把全部 16 个三叶 SK 树分别作为一个可复用符号 M 加入搜索。基础组第 16 个候选是 AND，即 S S K。按符号数、左子树大小和子树枚举顺序搜索。每组上限 862,118 个语法候选，宏展开后可能出现重复。对比另外 15 种二元布尔函数，不计 AND，不计学习宏的前期成本。

固定输入顺序 FF、FT、TF、TT，用两个新符号 L 和 R 读出布尔选择结果。对每行最多做 64 次普通 SK 头部规约，超限视为未知。遇到第一行无效或超限即跳过该候选。这里测的是有限输入上的行为，未证明一般等价或不可解。

| 可用符号 | 另外 15 项中解出 | 首个 OR 的候选序号 | 找到 OR 的累计规约步数 |
|---|---:|---:|---:|
| S、K | 10 | 2,030 | 21,424 |
| 另加 S S K | 9 | 2,195 | 44,207 |
| 另加 S K K | 10 | 48 | 528 |
| 另加 S S S | 11 | 2,195 | 55,723 |

增加一个算子同时增加每层的分支。S K K 在求 OR 时帮助很大，整体覆盖率仍与基础组相同。三叶算子的比较属于事后对照，不能当作已经学会选择算子的证据。不同枚举顺序、算力预算和任务集可能改变排名。

[完整记录](research/reuse/results.txt) 的 hit 行依次为组名、真值表按二进制读出的编号、首次命中序号、累计规约步数、带宏表达式、展开式。budget 行依次为组名、候选数、累计规约步数、超限数、无效数。[独立验证器](research/reuse/check.py) 用另一套树规约逐一核验 168 个命中项。

## 样例相同的程序如何保留

[查询工具](research/transfer/lookup.py) 从 [1,309 个代表式](research/transfer/library.jsonl) 中按真值表和附加要求筛选。例子中 F = SK，T = K。按 FF、FT、TF、TT 四行观察，函数 y 和 x y y 的结果都是 0101。换成 x = K S，y = K，前者给 K，后者给 S K。四行样例无法区分它们。

[基准实验](research/transfer/bench.py) 枚举不超过 9 个叶子的 46,426 个封闭 SK 正规形，其中 6,038 个通过全部四行布尔测试，分布于 11 张真值表。用新符号 x、y 对 f x y 做最左最外规约，在同一表内按正规形分组，每组优先留下最短式。只要两项的开放正规形相同，代入相同实参后就有公共规约结果。这一论证针对给足两参的外延行为，不保证部分应用、步数或自应用轨迹相同。

选库完成后，取不超过 3 个叶子的所有封闭正规形两两配对，排除四组训练输入，得到 320 组探针。每个任务由原真值表、一个新输入对、一个可实现的输出位组成。对 f a b L R 做最多 64 次头部规约，只有单独的 L 或 R 计为有效。超限的 68,535 次观察记为未知。共有 2,594 项可解任务，其中 513 个「表与输入对」允许两种答案。保留全部代表式时这些任务均可解。

| 每张表最多 16 个候选 | 总项数 | 总 SK 叶数 | 覆盖任务 |
|---|---:|---:|---:|
| 最短优先 | 138 | 864 | 1,311 |
| 均匀随机无放回，覆盖取期望 | 138 | 随选择变化 | 1,530.75 |
| 按开放正规形选取 | 138 | 978 | 1,753 |
| 每张表再限制为最短组的总叶数 | 113 | 776 | 1,690 |

同长度内沿用固定枚举顺序。最后一组新增 379 项，未丢失基线已覆盖的任务。每表上限为 2 时，加总叶数限制后两者打平。[详细结果](research/transfer/report.json) 和 [不同规模、步数与输入范围](research/transfer/sensitivity.json) 只衡量这个有限库对追加要求的覆盖。未测工业程序、端到端用时或真实用户任务。相关工作包括 [LambdaBeam](https://arxiv.org/abs/2306.02049) 和 [COGS](https://www.research.ed.ac.uk/en/publications/synthesis-with-counterexample-guided-observational-equivalence-gr/)，此处没有和它们直接跑分。

## 复现

在本目录运行。Python 仅使用标准库。`python3 verify.py` 运行主要验证。下面列出单项命令和可选的完整复现步骤。重新编译宏搜索器需要 C++17。历史代码重放脚本使用 C++11，跳过 x86 专用计时器和引用它的非必需模块。历史快照的 CMdSolve.cpp 含有一条非 void 函数并非所有路径都返回值的编译警告。原样保留源码，重放只使用本仓库的固定输入。

```sh
python3 -B research/first_last.py
python3 -B research/square.py
python3 -B research/program_group.py
python3 -B research/cube_certificate.py
python3 -B research/partial_extensions.py
python3 -B research/observable_states.py
python3 -B research/row_factor.py
python3 -B research/hidden_groups.py
python3 -B research/color_capacity.py
python3 -B research/recover_builder.py
python3 -B research/uniform_recovery.py
python3 -B research/marked_cycle.py
python3 -B research/cycle_order.py
python3 -B research/first_mark.py
python3 -B research/stream_equality.py
python3 -B research/stream_integers.py
python3 -B research/quadratic_words.py
python3 -B research/free_products.py
python3 -B research/associativity_probe.py
python3 -B research/probe_grid.py
python3 -B research/copy_grid.py
python3 -B research/directional_words.py
python3 -B research/four_copies.py
python3 -B research/infinite_grid.py
python3 -B research/word_polynomials.py
python3 -B research/book_replay.py
python3 -B research/count_separation.py
python3 -B research/parallel_counts.py
python3 -B research/carry_groups.py
python3 -B research/law_bundles.py
python3 -B research/folds.py
python3 -B research/merge_cost.py
python3 -B research/duplicate.py
python3 -B research/local_gates.py
python3 -B research/final_join.py
python3 -B research/shared_state.py
python3 -B research/probes.py
python3 -B research/joint_groups.py
python3 -B research/require_idempotence.py
python3 -B research/carrier_change.py
python3 -B research/adjoin_zero.py
python3 -B research/hole_order.py
python3 -B research/coupled_holes.py
python3 -B research/rewrite_scope.py
python3 -B research/selector_quotient.py
python3 -B research/partial_reader.py
python3 -B research/internal_observation.py
python3 -B research/natural_numbers.py
python3 -B research/number_steps.py
python3 -B research/number_order.py
python3 -B research/number_choice.py
python3 -B research/number_observation.py
python3 -B research/number_flip.py
python3 -B research/number_remainder.py
python3 -B research/number_division.py
python3 -B research/number_divisibility.py
python3 -B research/number_blocks.py
python3 -B research/number_profiles.py
python3 -B research/number_weights.py
python3 -B research/number_nested.py
python3 -B research/number_towers.py
python3 -B research/number_prefixes.py
python3 -B research/number_prefix_blocks.py
python3 -B research/diophantine_squares.py
python3 -B research/square_descent.py
python3 -B research/square_quarter.py
python3 -B research/square_guard.py
python3 -B research/square_questions.py
python3 -B research/square_orders.py
python3 -B research/square_moduli.py
python3 -B research/square_stars.py
python3 -B research/square_rewind.py
python3 -B research/square_windows.py
python3 -B research/square_grids.py
python3 -B research/square_covers.py
python3 -B research/square_brackets.py
python3 -B research/square_ties.py
python3 -B research/prime_readings.py
python3 -B research/euclid.py
python3 -B research/forward_steps.py
python3 -B research/partitions.py
python3 -B research/permutation_sign.py
python3 -B research/necklaces.py
python3 -B research/pascal.py
python3 -B research/clock_meet.py
python3 -B research/rational_paths.py
python3 -B research/root_two.py
python3 -B research/quadratic_actions.py
python3 -B research/quadratic_primes.py
python3 -B research/signed_quadratics.py
python3 -B research/surjections.py
python3 -B research/period_inversion.py
python3 -B research/permutation_roots.py
python3 -B research/subtraction_roots.py
python3 -B research/one_law.py
python3 -B research/midpoints.py
python3 -B research/divisor_levels.py
python3 -B research/divisibility_product.py
python3 -B research/factorial_marks.py
python3 -B research/symmetric_card.py
python3 -B research/residue_pairs.py
python3 -B research/consecutive_runs.py
python3 -B research/coin_frontier.py
python3 -B research/zeckendorf.py
python3 -B research/addition_chains.py
python3 -B research/unit_fractions.py
python3 -B research/pythagorean.py
python3 -B research/inverse_sigma.py
python3 -B research/practical_numbers.py
python3 -B research/pascal_gcd.py
python3 -B research/strong_divisibility.py
python3 -B research/lucas_triangle.py
python3 -B research/zero_returns.py
python3 -B research/diagonal_hooks.py
python3 -B research/franklin.py
python3 -B research/atlas.py
python3 -B research/semigroups.py
python3 -B research/check_synthesis.py
python3 -B research/laws.py
python3 -B research/adic_clock.py
python3 -B research/transfer/lookup.py 0101 --check '(KS)' K 0 --limit 1
python3 -B research/transfer/verify.py
python3 -B research/transfer/bench.py
python3 -B research/clock_bit.py
python3 -B research/paradox.py
python3 -B research/reuse/check.py
work="$(mktemp -d)"
clang++ -std=c++17 -O3 research/reuse/search.cpp -o "$work/search"
"$work/search" > "$work/results.txt"
cmp "$work/results.txt" research/reuse/results.txt
bash research/run.sh
```

[旧轨迹](code/project/monadic/circle.md) 中 1,029 组有 1,027 组回到原式。按后期代码的检测策略，其中 959 个起始式在 20 步内返回。[较大的清单](code/circle1.md) 中 218,774 个起始式均通过后期检测。合并相位并去掉不变外层后，得到 [3,901 类轨迹](research/cycles.txt)。轨迹分类只比较结构，不判定程序的语义等价。
