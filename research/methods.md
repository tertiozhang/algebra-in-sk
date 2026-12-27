# 实验方法速查 · Experiment finder

[计算捷径和适用条件](shortcuts.md) · [验证入口](../verify.py) · [研究日志](../研究日志.md)

按问题查找实验、基线、反例和校验程序。同一入口可以出现在多个主题下。当前运行清单见 [verify.py](../verify.py) 的 `EXPERIMENTS`，各入口实际调用了哪些方法见[项目回顾](../reviews/2026-12-27-audit.md)。比较时请先读对应文档中的表示、相等判据、适用范围和成本口径。

在浏览器里查中文关键词或模块名。本地可在仓库根目录运行 `rg -i '进位|carry|kummer' research/{shortcuts,methods}.md`。特殊入口另见[通用合成](synthesize.py)、[联立方程](equation_holes.md)、[峰值项大小](reduction_peak.md)、[交替取整](alternating_rounds.md)、[盒子的分解长度](box_lengths.md)和[原生后端](../native/README.md)。

## 自然数表示与规约成本

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 双语教材开篇演算重放 | [book_replay](book_replay.py) | — |
| 后继、前驱与零测试合成 | [number_steps](number_steps.py) | — |
| 同一个丘奇数在任意 SK 上下文中何时可互换 | [number_contexts](number_contexts.py) | [首次露出自由符号与两种一](number_contexts.md) |
| 给定自由参数下的作用，求联立方程的全部可行等待方式 | [action_laws](action_laws.py) · [核对](check_action_laws.py) | [精确求解及循环判据](action_laws.md) |
| 把等候的参数个数读成自然数，所有可实现的运算 | [waiting_numbers](waiting_numbers.py) · [核对](check_waiting_numbers.py) | [给定程序推出公式，给定公式构造程序](waiting_numbers.md) |
| 永远不露出输入的最短程序，自身吸收任意参数的唯一最短项 | [waiting_infinity](waiting_infinity.py) | [七叶与十叶最短性的证书](waiting_infinity.md) |
| 有限输入上一致的数值运算，加入 ∞ 后有几种不同延伸 | [waiting_extensions](waiting_extensions.py) · [核对](check_waiting_extensions.py) · [枚举](unary_census.py) | [一般证明与最短例子](waiting_extensions.md) · [头部覆盖](head_cover.py) · [循环复核](head_prefix.py) |
| 两个数直接放在一起，能否推出全部恒等式，最短要几条公理 | [判定](waiting_identities.py) · [搜索](waiting_basis.py) · [生成证明](waiting_proofs.py) · [核验](check_waiting_identities.py) | [四组最短公理与下界](waiting_identities.md) |
| 让 SK 表达式检查等式证明，测量复用引理的总成本 | [检查器](sk_equations.py) · [核验](check_sk_equations.py) · [引理选择](sk_lemma_library.py) | [证明指令与计量](sk_equations.md) |
| 附加任意等式，能否判断所有后果并找到最小反例 | [分类与最短附加律](waiting_theories.py) · [运算表核对](check_waiting_theories.py) | [两种小结构决定全部恒等式](waiting_theories.md) |
| 让一个闭合 SK 表达式判断蕴含，生成反例并直接代回 | [程序](sk_consequence.py) · [核验](check_sk_consequence.py) | [两种搜索与正确性](sk_consequence.md) |
| 只用 SK 挑出最少的前提，或给出最小反例，另一个 SK 程序能核对吗 | [选择](sk_premises.py) · [检查](sk_certificate.py) · [核验](check_sk_premises.py) | [至多两个前提](sk_premises.md) |
| 能否写一条等价的最短规律，核对它，并证明提前求值能少算多少 | [生成和检查](sk_law_compression.py) · [步数证明](parametric_steps.py) · [复核](check_sk_law_compression.py) | [从二次到一次](sk_law_compression.md) |
| 成对抵消迭代步，比较两个自然数 | [number_order](number_order.py) | — |
| 一次遍历直接选择小于、等于、大于三支 | [number_choice](number_choice.py) | — |
| 等价零测试在不同调用位置的代价 | [number_observation](number_observation.py) | — |
| 零与一互换，比较规约顺序 | [number_flip](number_flip.py) | — |
| 用同一算子求任意正模数的余数 | [number_remainder](number_remainder.py) | — |
| 一次遍历同时交出商与余数 | [number_division](number_division.py) | — |
| 只读足够长的除数前缀判整除 | [number_divisibility](number_divisibility.py) | — |
| 按倍增块输出后继层 | [number_blocks](number_blocks.py) | — |
| 最短算式与逐层暴露的成本 | [number_profiles](number_profiles.py) | — |
| 等值正数在不同算术上下文的成本 | [number_weights](number_weights.py) | — |
| 单层乘方的快慢会在嵌套中反转 | [number_nested](number_nested.py) | — |
| 用依赖候选的幂塔测试比较全程成本 | [number_towers](number_towers.py) | [说明](number_towers.md) |
| 比较所有提前停止位置的成本 | [number_prefixes](number_prefixes.py) | [说明](number_prefixes.md) |
| 不展开整个幂块就比较前缀差 | [number_prefix_blocks](number_prefix_blocks.py) | [说明](number_prefix_blocks.md) |

## 丢番图方程与两平方和

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 同一方程换坐标，比较首解 | [diophantine_squares](diophantine_squares.py) | [说明](diophantine_squares.md) |
| 目标减半时交换首解的排序要求 | [square_descent](square_descent.py) | [说明](square_descent.md) |
| 目标除四，解的坐标同时减半 | [square_quarter](square_quarter.py) | [说明](square_quarter.md) |
| 保留四的幂因子，避开一元前缀读取下界 | [square_guard](square_guard.py) | [说明](square_guard.md) |
| 只问坐标性质时，先编译余数问题 | [square_questions](square_questions.py) | [说明](square_questions.md) |
| 有限判据检查首解是否因顺序改变 | [square_orders](square_orders.py) | [说明](square_orders.md) |
| 用 Pell 变换生成解对，测试遍历顺序 | [square_moduli](square_moduli.py) | [说明](square_moduli.md) |
| 在余数格之间构造小型判别证据 | [square_stars](square_stars.py) | [说明](square_stars.md) |
| 反向运行 Pell 步，指定末端格子 | [square_rewind](square_rewind.py) | [说明](square_rewind.md) |
| 只枚举靠近上界平方的窗口 | [square_windows](square_windows.py) | [说明](square_windows.md) |
| 按模四格子包装已有搜索器 | [square_grids](square_grids.py) | [说明](square_grids.md) |
| 用等差数列覆盖候选，比较最小网格 | [square_covers](square_covers.py) | [说明](square_covers.md) |
| 短路组合搜索，同一顺序下改变括号 | [square_brackets](square_brackets.py) | [说明](square_brackets.md) |
| 相同上界收缩成一节点，比较提问次数与 SK 步数 | [square_ties](square_ties.py) | [说明](square_ties.md) |
| 按素因子指数奇偶读最小乘数 | [prime_readings](prime_readings.py) | [说明](prime_readings.md) |

## 整除、循环与可逆表示

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 欧几里得余数迭代与 Bézout 系数 | [euclid](euclid.py) | [说明](euclid.md) |
| 用生成函数流计数非负表示 | [forward_steps](forward_steps.py) | [说明](forward_steps.md) |
| 整数分拆，等份合并与拆开 | [partitions](partitions.py) | [说明](partitions.md) |
| 阶乘进制取牌、还原与指定输出开头 | [factoradic](factoradic.py) | [说明](factoradic.md) |
| 阶乘小数长除法与余数跳读 | [factorial_fraction](factorial_fraction.py) | [说明](factorial_fraction.md) |
| 通过逆序对读置换奇偶 | [permutation_sign](permutation_sign.py) | [说明](permutation_sign.md) |
| 按旋转轨道计项链 | [necklaces](necklaces.py) | [说明](necklaces.md) |
| 用杨辉三角首个非零余数定位因子 | [pascal](pascal.py) | [说明](pascal.md) |
| 合并两套周期日程 | [clock_meet](clock_meet.py) | [说明](clock_meet.md) |
| 有理数编码成两种动作的路径 | [rational_paths](rational_paths.py) | [说明](rational_paths.md) |
| 合成使根号二返回的非空路径 | [root_two](root_two.py) | [说明](root_two.md) |
| 恢复与区间步进可交换的加法映射 | [quadratic_actions](quadratic_actions.py) | [说明](quadratic_actions.md) |
| 判断自然素数在二次扩张中能否分解 | [quadratic_primes](quadratic_primes.py) | [说明](quadratic_primes.md) |
| 先取差或先加入根号二，比较四种路径 | [signed_quadratics](signed_quadratics.py) | [说明](signed_quadratics.md) |
| 用差分或递推计满射 | [surjections](surjections.py) | [说明](surjections.md) |
| 从全部返回次数剥离真因子贡献 | [period_inversion](period_inversion.py) | [说明](period_inversion.md) |
| 按循环类型构造置换平方根 | [permutation_roots](permutation_roots.py) | [说明](permutation_roots.md) |
| 截断减法的迭代根 | [subtraction_roots](subtraction_roots.py) | [说明](subtraction_roots.md) |
| 从二、三次迭代共同恢复一步 | [missing_step](missing_step.py) | [强制箭头与配对](missing_step.md) |
| 保留相互依赖的选项，计数并按编号取解 | [step_counts](step_counts.py) | [条件计数与最大歧义](step_counts.md) |
| 先问每组一个点，让答案选择后续询问 | [step_questions](step_questions.py) | [SK 询问策略](step_probes.md) |
| 任意相容表对的最少固定与自适应询问 | [step_probes](step_probes.py) | [一般公式与下界](step_probes.md) |
| 用二、三次迭代相同的动作表示自然数 | [step_numerals](step_numerals.py) | [无限族、编号和加法](step_numerals.md) |
| 同时给两张表改名，按连通结构计数 | [step_shapes](step_shapes.py) | [按对称性还原标签](step_series.md) |
| 仅凭二、三步能唯一恢复动作的概率 | [step_series](step_series.py) | [生成函数与指数率](step_series.md) |
| 两条开放等式的最短空值与取值接口 | [minimal_option](minimal_option.py) | [下界和唯一性](minimal_option.md) |
| 对称清空动作的最小空间与取值范围 | [eraser_space](eraser_space.py) | [像集上的搜索](eraser_space.md) |
| 把程序放入两个槽，镜像和双写 | [eraser_slots](eraser_slots.py) | [固定 SK 动作](eraser_space.md#fixed-sk-terms) |
| 借一个半步位置能净省多少 | [eraser_saving](eraser_saving.py) | [紧界与第一个例子](eraser_saving.md) |
| 有限乘法表何时能在任意原始输入上保留单位元 | [action_monoids](action_monoids.py) | [开放等式和表示](action_monoids.md) |
| 操作串还原输入的等式是否推出另一条等式 | [identity_words](identity_words.py) | [判定与 SK 反例生成](identity_words.md) |
| 联立方程的单位元推理与头部循环检查 | [check_equation_units](check_equation_units.py) | [剪枝和计时](equation_holes.md#identity-actions) |
| 同零同前驱，能否定义加法与判零 | [tower_numbers](tower_numbers.py) | [任意有限元数的分类与反例](tower_numbers.md) |
| 给 K 层附上什么提示能恢复加法 | [tower_hints](tower_hints.py) | [可计算上界与欧拉函数](tower_hints.md) |
| 把相邻两数的素因子混合，每种只报一位能否判素 | [prime_colors](prime_colors.py) | [1089 的分界与十二对最小反例集](prime_colors.md) |
| 给定所有素因子，下一步该问谁的奇偶 | [prime_questions](prime_questions.py) | [从全部相邻数到最优提问树](prime_questions.md) |
| 同一族相邻数对，固定追问哪些素数的奇偶 | [prime_branches](prime_branches.py) | [五个问题、无穷分叉与最短翻转](prime_branches.md) |
| 素数当作乘法动作，同一个问题需要多少记忆 | [prime_memory](prime_memory.py) | [乘法恰好 32 态和任意进位制的渐近紧界](prime_memory.md) |
| 保留素因子信息，加一要记多少种状态 | [prime_successor](prime_successor.py) | [从乘法的 3 态到加一的 36 态和一般判据](prime_successor.md) |
| 指定两个素数的门槛，乘法最低要几态 | [prime_staircase](prime_staircase.py) | [数边界中的片段，得到精确最小值](prime_staircase.md) |
| 最短翻转和最快重复翻转是否相同 | [prime_flip_cost](prime_flip_cost.py) | [七叶到九叶，指数步数降到线性](prime_flip_cost.md) |
| 哪些素数与合数共用素因子名单 | [prime_partners](prime_partners.py) | [百万以内的素数和不限大小的合数](prime_partners.md) |
| 换一条路线复核素数的全部同伴 | [prime_crosscheck](prime_crosscheck.py) | [从另一条连分数和幂次扩展复算](prime_partners.md) |
| 能否提前排除整组不合要求的相邻数 | [prime_screen](prime_screen.py) | [连分数分母的精确排除条件与 C 加速](prime_screen.md) |
| 如何只用四种状态区分素数和合数同伴 | [prime_checksum](prime_checksum.py) | [四态最优性、两个压缩方法与大数反例](prime_checksum.md) |
| 一个证明怎样成为可复用的 SK 表达式 | [prime_proof](prime_proof.py) | [检查素数整除正次幂的两个方向](prime_proof.md) |
| 选 k 个素数，让每项都只有一种两数表示的等差数列最长能有几项 | [unique_sums](unique_sums.py) | [从实数搬到素数与八个数的上界](unique_sums.md) |
| 最长唯一和数列什么时候必须用到区间外的位置 | [inside_sums](inside_sums.py) | [首个空位、15 种完整摆法与长度损失下界](inside_sums.md) |
| 素数各用一次，避开一张、同时凑两套和提前分组的门槛相同吗 | [two_palettes](two_palettes.py) | [13、28、37 和所有最优分组的必选部分](two_palettes.md) |
| 两个互不相交的素数集合各自凑出从 37 开始的所有数，需要多少张牌 | [thin_palettes](thin_palettes.py) | [同时达到两个最优计数常数](thin_palettes.md) |
| 表示次数的平均值有界，纪录却能无限增长吗 | [seam_counts](seam_counts.py) | [镜像恒等式、充要条件与增长界](seam_counts.md) |
| 把每个因数换成配对因数后，整套对称链还能保持不变吗 | [mirror_chains](mirror_chains.py) | [重数限制、三素数分类和链标签](mirror_chains.md) |
| 三个素因子时，怎样用一份排列列出所有符合翻转要求的对称链分解 | [chain_tickets](chain_tickets.py) | [阶乘计数、双射和逐点查询](chain_tickets.md) |
| 五素因子最小情形的每种中央配对都能接完吗 | [middle_pairs](middle_pairs.py) | [全配对验证、对称性与共享占位符剪枝](middle_pairs.md) |
| 素数轮换后对称链的哪些步仍能保持原样 | [prime_symmetry](prime_symmetry.py) | [不动点障碍的通式与九素数构造](prime_symmetry.md) |
| 逐个乘入素数，每步都能保留最少的轮换结果吗 | [rotation_paths](rotation_paths.py) | [素数幂判据、顺序与答案集合的计数](rotation_paths.md) |
| 拿走一张因数卡再统计一步邻居数，何时会混淆三种素数的重数 | [lost_grid](lost_grid.py) | [完整分类、无限族和一个问题](lost_grid.md) |
| 知道被删点的度数后，哪一维仍可能混淆 | [known_degree](known_degree.py) | [素数区间证明、四维例外与五次询问](known_degree.md) |
| 从幂和恢复倍数个数的余数 | [moment_gate](moment_gate.py) | [精确阶数、统一精度与四格旋转算子](moment_gate.md) |
| 幂和余数最省空间时需要多高的次数 | [mixed_moments](mixed_moments.py) | [素数平方、任意解码下界与四格读取](mixed_moments.md) |
| 多份倍数名单去重后，交集要调整多少份 | [overlap_weight](overlap_weight.py) | [全部系数、极值的素数需求与 SK 生成符号](overlap_weight.md) |
| 规则都是两个素数的乘积时，容斥系数能有多大 | [edge_bound](edge_bound.py) | [三角形极值、四分之三界与 SK 整数](edge_bound.md) |
| 一棵素数树能否安全替换另一棵 | [tree_states](tree_states.py) | [七种最小状态、25 种连接效果与 SK 接枝](tree_states.md) |
| 同一个未知分枝可以复制时，哪些运算能实现 | [tree_copies](tree_copies.py) | [301 种效果、四次上限与自适应测试](tree_copies.md) |
| 两个独立分枝能用接枝识别哪些关系 | [tree_pairs](tree_pairs.py) | [427 张表、十字约束和最短接枝式](tree_pairs.md) |
| 接枝判定后能否保留原状态 | [tree_guards](tree_guards.py) | [340 种过滤器、42 个基本表与串联次数](tree_guards.md) |
| 素数对围成一个环，切开后要记住什么 | [branch_ring](branch_ring.py) | [两次探测、25 种作用与非零系数计数](branch_ring.md) |
| 要预测以后加入除数的影响，能省掉哪些测试 | [peak_probe](peak_probe.py) | [可逆变换、最高次幂与最少测试数](peak_probe.md) |
| 何时先听回答再选题能减少最坏次数 | [adaptive_probe](adaptive_probe.py) | [七次与十次、一般分界和 SK 选题](adaptive_probe.md) |
| 只看奇偶能否恢复变化中的最小公倍数和系数 | [response_period](response_period.py) | [最小周期、完整恢复与撤回下界](response_period.md) |
| 只给每个数一盏后继灯能否认出所有素数 | [successor_lamps](successor_lamps.py) | [最小冲突、素数命名与有限见证](successor_lamps.md) |
| 只用整除和后继灯能否统一定义加法和乘法 | [lamp_matching](lamp_matching.py) | [配对、有限误标与一阶定义](lamp_matching.md) |
| 知道答案唯一，能否保证有限次询问后停机 | [finite_views](finite_views.py) | [有限反例、完整约数与稳定猜测](finite_views.md) |
| 只有互素分拆和后继灯时能否定义完整乘法 | [unitary_lamps](unitary_lamps.py) | [从余数比较到互素替换](unitary_lamps.md) |
| 多少阶重叠足以还原互素分拆 | [split_overlaps](split_overlaps.py) | [精确阶数、固定提问与自适应上下界](split_overlaps.md) |
| 四份分拆哪些整数重叠表只能用分数实现 | [four_splits](four_splits.py) | [唯一例外、整数构造与局部限制](four_splits.md) |
| 哪些互素分拆足以确定全部和的最大公约数 | [split_sums](split_sums.py) | [最少分拆数、判据与有限状态](split_sums.md) |
| 用完全幂和立方标记识别单位元 | [原有解码器](step_origins.py) | [判据、最小例与重放](power_roots.md) |
| 多种编号共同有效的等积替换 | [距离核对](step_relations.py) | [借牌、宽度界与重放](common_paths.md) |
| 等积清单两两替换需要多少张 1 | [复用距离核对](step_relations.py) | [空间下界与重放](product_space.md) |
| 一次误答后如何继续辨认因数运算 | [divisor_noise](divisor_noise.py) | [重问策略与批量纠错](divisor_noise.md) |
| 把多个门槛问题合到一次因数运算 | [文内重放](divisor_batches.md) | [提问策略与最优界](divisor_batches.md) |
| 因数图擦去方向后还剩哪些运算 | [文内搜索与重放](divisor_median.md) | [中位运算和自适应提问](divisor_median.md) |
| 从一方计数恢复多方互素分拆 | [复用移位和逐项加法](split_residues.py) | [一般判据、首个反例与重放](split_views.md) |
| 只保留余数还能执行哪些指令 | [复用原有 SK 项](split_switch.py) | [直接计算与最少附加状态](split_memory.md) |
| 同一条指令增减素数幂块 | [split_switch](split_switch.py) | [可逆性、交换条件和步长分类](split_switch.md) |
| 互素分拆的计数只保留余数 | [split_residues](split_residues.py) | [一般判据与两个精确门槛](split_residues.md) |
| 有多少个分拆和能被整除 | [split_counts](split_counts.py) | [比例缺口与线性计数下界](split_counts.md) |
| 模 24 乘积余 1，怎样分出最多的短组 | [short_packs](short_packs.py) | [拆对规则与保证组数的精确门槛](short_packs.md) |
| 因数和的最大缺口怎样用最少的牌填平 | [divisor_gaps](divisor_gaps.py) | [同时最小化张数与面值](divisor_gaps.md) |
| 因数和的不同表示之间最少要进退位几次 | [divisor_moves](divisor_moves.py) | [整副换牌、最短路与中位点](divisor_moves.md) |
| 最少补选 | [choice_repairs](choice_repairs.py) | [有限上界与无界的证明](choice_depth.md) |
| 从 SK 行为判断合并 | [choice_observer](choice_observer.py) | [三个探针、六对例外与第 8 条规则](choice_depth.md) |
| 选卡与状态变换 | [choice_maps](choice_maps.py) | [固定斐波那契权重，容纳任意有限偏变换](choice_maps.md) |
| 从 SK 搜索选择规则 | [sk_choices](sk_choices.py) | [正规形合并、间距分类与相同的斐波那契权重](sk_choices.md) |
| 合法表示的单遍判等 | [gap_memory](gap_memory.py) | [高位编码、交叉补全与线性记忆界](gap_memory.md) |
| 间距递推与换卡限制 | [gap_obstructions](gap_obstructions.py) | [递推的归纳证明](gap_recurrences.md) · [替换张数的下界](gap_triples.md) |
| 从间距反推权重 | [gap_sums](gap_sums.py) | [按系数找等值对、平均写法数与多数整数的下界](gap_sums.md) |
| 两种进制填出最小共同解 | [prefix_meet](prefix_meet.py) | [重叠判据、下一个解与排除区间](prefix_meet.md) |
| 交换数位后余数相同吗 | [digit_weights](digit_weights.py) | [倒序对称与非零余数分布](digit_weights.md) |
| 相邻数位直接做整除检查 | [digit_neighbors](digit_neighbors.py) | [两种读法的状态下界与可逆编码](digit_neighbors.md) |
| 平衡阶乘比要查几次 | [factorial_tests](factorial_tests.py) | [进位集合、最少素数检查与最小通用输入](factorial_tests.md) |
| 两个等和段可以隔多近 | [prime_spacing](prime_spacing.py) | [中间切口、等差数列判据与局部隔离](prime_spacing.md) |
| 连续素数和的平均写法能否决定覆盖率 | [prime_blocks](prime_blocks.py) · [独立复核](prime_blocks_check.c) | [边界项、奇偶偏差和零密度对照](prime_blocks.md) |
| 连续数的部分共因子约束何时能同时满足 | [pair_clues](pair_clues.py) | [两种与三种选择的分界](pair_clues.md) |
| 连续区间禁用一个素数后需要改派几处 | [prime_reserve](prime_reserve.py) | [两处改派的有界证明](prime_reserve.md) |
| 还没选完，能否用单调性剪枝并证明最少需要几次失败测试 | [prime_prune](prime_prune.py) | [最短证据与成对检查的局限](prime_prune.md) |
| 保留素数面额的最后缺口，至少要几种硬币 | [prime_coins](prime_coins.py) | [最少面额与单独删除的区别](prime_coins.md) |
| 把 4/p 写成三个单位分数，最大分母最小能到哪里 | [three_reciprocals](three_reciprocals.py) | [靠近下界的完整分类](three_reciprocals.md) |
| 每个素数上的空位数都相同，能否一个可判定、一个不可判定 | [sieve_cutoff](sieve_cutoff.py) | [逐行、逐题和统一上界](sieve_cutoff.md) |
| 每轮有限提问均可回答，能否由同一整数回答到底 | [sieve_limit](sieve_limit.py) | [余数、完备化与减半反例](sieve_limit.md) |
| 对两种排法作相同扩展，最少添加多少点才能区分 | [tuple_extensions](tuple_extensions.py) | [最短证据与等价类计数](tuple_extensions.md) |
| 素数候选位置逐点增加时，怎样控制中途多出的跨度 | [nested_tuples](nested_tuples.py) | [从单点到五十点](nested_tuples.md) |
| 给筛法增加一项条件，为何反而需要更少的状态 | [sieve_states](sieve_states.py) | [两种读入方向和素性判定的边界](sieve_states.md) |
| 一个移动区间能保证多少个素数，比较端点至少需要多少状态 | [prime_links](prime_links.py) | [广义拉马努金素数与状态下界](prime_links.md) |
| 如何叠加不同尺度的筛选函数，证明 (7n, 8n) 中有素数 | [prime_layers](prime_layers.py) | [逐层计数和实数起点](prime_layers.md) |
| 给定独立的线性前提，如何自动给出证明或反例 | [dual_goals](dual_goals.py) | [对偶基与最少探针](dual_goals.md) |
| 如何在 SK 内核对线性不等式的消去步骤 | [linear_check](linear_check.py) | [由证明倍数恢复归纳系数](linear_check.md) |
| 证明中应跳过哪些空档 | [prime_cover](prime_cover.py) | [最优选择与 (6n, 7n) 素数区间](prime_cover.md) |
| 旧估计失效后，如何改变素数幂的分组 | [prime_filter](prime_filter.py) | [切比雪夫的周期与三个分界点](prime_filter.md) |
| 如何把无穷多素数区间的证明化为有限进位检查 | [interval_carries](interval_carries.py) | [四组区间和缩放法的局限](interval_carries.md) |
| 整条链能合并，任何连续局部都不能，哪些周期可行 | [clock_chains](clock_chains.py) | [刻画素数周期与两个小例外](clock_chains.md) |
| 连续两次取整什么时候能精确合并 | [prime_clocks](prime_clocks.py) | [时钟的相位、秩与算子选择](prime_clocks.md) |
| 上一次进位的回答能否直接选择下一问 | [adaptive_carries](adaptive_carries.py) | [决策树搜索和已知最高位时的最少次数](adaptive_carries.md) |
| 任意一套提问太少时，怎样直接找出两个分不开的数 | [carry_bound](carry_bound.py) | [三位数精确最优值与前缀权重证明](carry_bound.md) |
| 三位数怎样共享提问，最少次数能确定到什么程度 | [three_carries](three_carries.py) | [上下界只差一与小进制的排除证明](three_carries.md) |
| 用几次连续乘积的素因子重数确定两位数 | [carry_queries](carry_queries.py) | [最少提问数与全部最优方案](carry_queries.md) |
| 只看筛选结果，读多少项能确定起点 | [phase_windows](phase_windows.py) | [最长间距的重叠与最短观察长度](phase_windows.md) |
| 等距位置能否表达任意真值表，合适步长多常见 | [prime_steps](prime_steps.py) | [密度证明和三输入 SK 运算](prime_steps.md) |
| 固定加数，只换起点能否获得任意真值表 | [prime_tables](prime_tables.py) | [素数平移的表达能力和最小范围](prime_tables.md) |
| 固定一个步长，哪些位置可以单独出现指定的素数加数 | [shared_step](shared_step.py) | [共同步长的存在性与有限覆盖搜索](shared_step.md) |
| 等差数列上的最小哥德巴赫加数能排成什么序列 | [goldbach_words](goldbach_words.py) | [SK 局部判定、实际分解和任意长度的证明](goldbach_words.md) |
| 只问一个素数能除和几次，几批能读回完整余数 | [sum_probes](sum_probes.py) | [分批提问的精确代价和 SK 跳步](sum_probes.md) |
| 一次分情况可能需要同时比较多少个因子 | [wide_splits](wide_splits.py) | [任意整系数比较的变量数下界与 SK 求和](wide_splits.md) |
| 怎样自动找到该比较的量，什么时候一定要比较两个和 | [split_search](split_search.py) | [分数点消去整系数未知量，五个重数的完整分类](split_search.md) |
| 一次分情况可以省掉多少轮取整证明 | [deep_cuts](deep_cuts.py) | [二元平均条件中精确的取整深度与 SK 证明迭代](deep_cuts.md) |
| 哪些循环允许反例，证明中何时需要取整 | [strict_means](strict_means.py) | [严格平均、极值分类与取整位置](strict_means.md) |
| 证明中的条件用几次，为什么恰是最低重数 | [proof_words](proof_words.py) | [依赖环、最小反例及两类证据的 SK 检查](proof_words.md) |
| 怎样同时求出最小反例的公式和下界证明 | [hidden_proof](hidden_proof.py) | [九个待求系数、消项证据和条件归纳](hidden_proof.md) · [存档](hidden_proof.json) |
| 单项式的逐点整除与多项式组合相差几次方 | [prime_monomials](prime_monomials.py) | [指数判据、双指数大小的反例和 SK 开方](prime_monomials.md) |
| 多元一次式的共同素因子能传给哪个目标 | [prime_affine](prime_affine.py) | [坐标探针、最小幂次和乘数次数的上界](prime_affine.md) |
| 两个一元多项式的共同素因子一定整除第三个式子吗 | [prime_bridge](prime_bridge.py) | [最小幂次、整值多项式证据与 SK 求商](prime_bridge.md) |
| 给多道整除题找共用证明，用更大的题组衡量引理价值 | [transfer_library](transfer_library.py) | [冲突最多要看几道题，存档、展开和规约的成本](transfer_library.md) |
| 将素数整除的证明从一个乘积搬到另一个 | [prime_transport](prime_transport.py) | [按符号合成证明，检查重复使用引理的成本](prime_transport.md) |
| 按乘数寻找素数同伴，何时只可能有三对 | [prime_reverse](prime_reverse.py) | [单素因子分类与五千万个乘数以内的反向筛选](prime_reverse.md) |
| 把欧几里得引理本身代入正次幂的证明 | [prime_euclid](prime_euclid.py) | [从公因数与素数定义到乘积引理](prime_euclid.md) |
| 交出一个整除的因子和商，最少需要知道哪些数 | [prime_witness](prime_witness.py) | [两列信息的充要条件，三份 SK 程序](prime_witness.md) |
| 多少个备选结论才能区分两个整除关系 | [prime_clauses](prime_clauses.py) | [任意乘积条件的精确匹配判据](prime_clauses.md) |
| 证明三个两两乘积中至少有一个能被 6 整除，需要什么前提 | [prime_three](prime_three.py) | [三选一的带类型 SK 证明](prime_three.md) |
| 整除和染色有什么关系，四个变量能看出几个素因子 | [prime_graph](prime_graph.py) | [图的着色和变量数的精确界](prime_graph.md) |
| 七问同时看不见的参数能产生素数同伴吗 | [prime_blind](prime_blind.py) | [构造内的确定性单底数判据及至 34,500 的检验](prime_blind.md) |
| 不给指数也能运行幂次证明吗 | [prime_iterator](prime_iterator.py) | [把同一个证明项接到有限和无限迭代器上](prime_iterator.md) |
| 一千万以内哪些素数有合数同伴 | [prime_census](prime_census.py) | [不限制同伴大小的区间普查与进度核对](prime_census.md) |
| 只保留 bⁿ−1 的素因子名单，还能读出指数整除吗 | [power_support](power_support.py) | [包含判据与同底幂构造的完整分类](power_support.md) |
| 哪些关于乘数的公式能无穷多次产生同伴 | [prime_polynomials](prime_polynomials.py) | [只出现于一侧的根、SK 整除证明与有理函数分类](prime_polynomials.md) |
| 两条多项式公式的素因子名单能无穷多次相同吗 | [prime_orbits](prime_orbits.py) | [单边根与有限状态判定](prime_orbits.md) |
| 如何从数百万个公式里筛出可能无穷多次成立的配对 | [prime_formula_search](prime_formula_search.py) | [根索引、素数障碍与低次分类](prime_formula_search.md) |
| 怎样让 SK 直接判断两列相邻数是否有相同素因子 | [prime_rotations](prime_rotations.py) | [周期分解与两种规约代价](prime_rotations.md) |
| 能否让 SK 判断符号恒等式，而不抽样代数值 | [sk_polynomial](sk_polynomial.py) | [用带符号的单项式计算整系数多项式](sk_polynomial.md) |
| 允许任意次数，固定公式还能反复产生哪些素数同伴 | [prime_rigidity](prime_rigidity.py) | [素数位置分类、根的平方和与 SK 消元](prime_rigidity.md) |
| 如何独立检查单边根的分类有没有漏项 | [prime_root_audit](prime_root_audit.py) | [有限域排除与特征零核查](prime_root_audit.md) |
| 只给方程和要消去的符号，能否找回证明里的等式 | [prime_elimination](prime_elimination.py) | [有理数消元、一次因子的唯一性和 SK 逐项证书](prime_elimination.md) |
| 能否把一行恒等式的证明交给另一个 SK 算子检查 | [sk_matching](sk_matching.py) | [配对证明、自动生成和三种成本](sk_matching.md) |
| 不成立时，SK 能指出哪一项不相等吗 | [sk_verdict](sk_verdict.py) | [正反两面的证据和错误证书](sk_verdict.md) |
| 同一等式有多种证明，哪一种最短、哪一种核验最快 | [sk_proof_cost](sk_proof_cost.py) | [零的两种实现与所有最优配对](sk_proof_cost.md) |
| 压缩后最好的证明还是原来那一份吗 | [sk_proof_compile](sk_proof_compile.py) | [可直接送入检查器的压缩证明](sk_proof_compile.md) |
| 逐项核验最省步的配对，是否可能很难压缩 | [sk_proof_rotation](sk_proof_rotation.py) | [轮换、通用证明与无界的长度比](sk_proof_rotation.md) |
| 能否由少数等式唯一确定一份通用证明 | [sk_shared_proof](sk_shared_proof.py) | [联合求解配对与最少探针](sk_shared_proof.md) |
| 只问有几张卡是 d 的倍数，哪些 d 不能省 | [multiple_questions](multiple_questions.py) | [最少固定提问、歧义分布和三种素数的 SK 恢复](multiple_questions.md) |
| 指定各项与总和的最大公因数，怎样数正整数有序分拆 | [gcd_sums](gcd_sums.py) | [两种统计量能恢复到五项，六项起每个长度都有反例](gcd_sums.md) |
| 和与最大公因数给定后，乘积差有多大的公因数，几个乘积就能证明 | [product_stride](product_stride.py) | [最短见证与两种系数下的贝祖恒等式](product_stride.md) |
| 同一个整值多项式，只许非负整数线性更新，允许回路能省多少格 | [counting_cells](counting_cells.py) | [二次式的精确下界和回路能省任意多格的构造](counting_cells.md) |
| 固定十颗黑珠，怎样指定项链条数中 5 的重数 | [necklace_roots](necklace_roots.py) | [三排参考数字、逐位求根与可复用的位数](necklace_roots.md) |
| 固定黑珠数，满周期项链数含多少个给定的素因子 | [necklace_layers](necklace_layers.py) | [旋转、倒数平方和与 16,843 的额外一层](necklace_layers.md) |
| 素数只报缺席、奇数次、正偶数次，能恢复哪些间距的起点 | [prime_decode](prime_decode.py) | [三态最优与间距分类](prime_decode.md) |
| 不还原邻数，直接用三态记录判素 | [prime_streams](prime_streams.py) | [两个 SK 读取器](prime_decode.md) |
| 两个单独清空的动作能否交替计算 | [alternating_zeros](alternating_zeros.py) | [联立合成与开放等式](alternating_zeros.md) |
| 从没有编号的点里找支路序号 | [step_forks](step_forks.py) | [刚性、可计算性和分叉证据](step_forks.md) |
| 用一条恢复律推导并核对四位置证据 | [one_law](one_law.py) | [说明](one_law.md) |
| 不指定原点的中点运算 | [midpoints](midpoints.py) | [说明](midpoints.md) |
| 只看真因子各自有多少因数 | [divisor_labels](divisor_labels.py) | [恢复重数和最小歧义](divisor_labels.md) |
| 从因数层大小恢复素因子重数 | [divisor_levels](divisor_levels.py) | [说明](divisor_levels.md) |
| 从无标号整除区间重建乘法 | [divisibility_product](divisibility_product.py) | [说明](divisibility_product.md) |
| 固定乘法，只给两条和式 | [forced_sums](forced_sums.py) | [精确分类、拆分合并与有限样例](forced_sums.md) |
| 固定乘法，用移动算子实现带逆元的加法 | [prime_addition](prime_addition.py) | [说明](prime_addition.md) |
| 用乘法和加 1 恢复隐藏加法 | [recover_sum](recover_sum.py) | [说明](recover_sum.md) |
| 反复加 1 的平均回落能否确定加法 | [one_sided_sums](one_sided_sums.py) | [单侧估计与排除高次幂](one_sided_sums.md) |
| 保序运算的一次询问判别 | [ordered_sum](ordered_sum.py) | [说明](ordered_sum.md) |
| 两次约数计数读出共同素因子种数 | [shared_primes](shared_primes.py) | [说明](shared_primes.md) |
| 多个无平方因子数共有多少种素因子 | [common_primes](common_primes.py) | [说明](common_primes.md) |
| 一问恢复无平方因子分组，按回答选第二问恢复任意重数 | [prime_scan](prime_scan.py) | [说明](prime_scan.md) |
| 恢复七组素数的最小幂次，提问次数与中间项峰值 | [prime_split](prime_split.py) | [固定清单的下界与四种 SK 解码器](prime_split.md) |
| 两次约数观察恢复原数和一般幂和的最大值 | [divisor_moments](divisor_moments.py) | [说明及清单实验](divisor_moments.md) |
| 擦去素因子步的方向和名字，哪些点能作单位元 | [step_origins](step_origins.py) | [定根识别、初段与约数盒](step_origins.md) |
| 把距离卡相加，判断卡外乘积相等并补出第四张卡 | [step_balance](step_balance.py) | [两种前提和判据](step_balance.md) |
| 按步数合成，允许源项任意长 | [step_lift](step_lift.py) | [下界证明](step_balance.md) · [不共享副本的复核](step_bound.c) |
| 少读一个角时，最多能比较几个因子的乘积 | [corner_probes](corner_probes.py) | [证书](corner_probes.md) · [消元](corner_circuits.c) · [独立枚举](corner_audit.c) |
| 所有短乘积等式都一致，第一次分歧还能推迟多久 | [step_relations](step_relations.py) | [任意阶分离和六张卡反例](step_relations.md) |
| 保证短等式一致时，首次分歧所需的最小牌数 | [step_threshold](step_threshold.py) | [方向间的约束、偶环和整数关系的生成](step_threshold.md) |
| 只凭互素伙伴数还原素因子重数，允许任意丢一张约数卡 | [divisor_degrees](divisor_degrees.py) | [成对读取计数、星形歧义和丢失的素因子](divisor_degrees.md) |
| 用最少的素数实现一张图 | [prime_edges](prime_edges.py) | [说明](prime_edges.md) |
| 最少素数分组是否唯一 | [prime_uniqueness](prime_uniqueness.py) | [说明](prime_uniqueness.md) |
| 由两点和三点的回答恢复不可删分组 | [prime_recovery](prime_recovery.py) | [说明](prime_recovery.md) |
| 环加多个中心的最优表示计数 | [prime_families](prime_families.py) | [说明](prime_families.md) |
| 重复素因子能否代替更多种类 | [power_marks](power_marks.py) | [三种的反例与四种的渐近证明](power_marks.md) |
| 用因数和标记比较素数 | [abundant_marks](abundant_marks.py) | [有限误标与因子数限制](abundant_marks.md) |
| 用阶乘标记辨认素数方向 | [factorial_marks](factorial_marks.py) | [说明](factorial_marks.md) |
| 用对称量做无减法乘方 | [symmetric_card](symmetric_card.py) | [说明](symmetric_card.md) |
| 用对称读数区分无序余数对 | [residue_pairs](residue_pairs.py) | [说明](residue_pairs.md) |
| 由奇因数构造连续正整数和 | [consecutive_runs](consecutive_runs.py) | [说明](consecutive_runs.md) |
| 只保留不可互相支配的硬币候选 | [coin_frontier](coin_frontier.py) | [说明](coin_frontier.md) |
| 斐波那契表示直接按下标相加 | [zeckendorf](zeckendorf.py) | [说明](zeckendorf.md) |
| 加法链和额外寄存器的作用 | [addition_chains](addition_chains.py) | [说明](addition_chains.md) |
| 正规化路径步数插值，未给最短路算法 | [step_intervals](step_intervals.py) | [说明](step_intervals.md) |

## 乘法、表示与数论判据

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 无和着色，保留可独立填写的位置 | [schur_boxes](schur_boxes.py) | [说明](schur_boxes.md) |
| 按素因子权重压缩着色表 | [schur_weights](schur_weights.py) | [说明](schur_weights.md) |
| 权重相加查乘积，越界值共用拒绝位 | [multiplication_labels](multiplication_labels.py) | [说明](multiplication_labels.md) |
| 用乘积与少量后继关系恢复匿名数字 | [successor_clues](successor_clues.py) | [说明](successor_clues.md) |
| 从无向可比关系恢复整除方向 | [divisor_arrows](divisor_arrows.py) | [说明](divisor_arrows.md) |
| 从互素信息限制乘积可能值 | [coprime_cards](coprime_cards.py) | [说明](coprime_cards.md) |
| 相容商与预先构造的除法动作 | [coprime_quotient](coprime_quotient.py) | [说明](coprime_quotient.md) |
| 互素商规模的极限界 | [quotient_density](quotient_density.py) | [说明](quotient_density.md) |
| 带符号幂和的最短表示与并列判据 | [signed_powers](signed_powers.py) | [说明](signed_powers.md) |
| 用素因子出现模式筛选整除格生成元 | [divisor_generators](divisor_generators.py) | [说明](divisor_generators.md) |
| 把分数拆成两个单位分数 | [unit_fractions](unit_fractions.py) | [说明](unit_fractions.md) |
| 合成勾股数的线性生成树 | [pythagorean](pythagorean.py) | [说明](pythagorean.md) |
| 按素数幂贡献反求因数和的原像 | [inverse_sigma](inverse_sigma.py) | [说明](inverse_sigma.md) |
| 从素因子读实用数的覆盖范围 | [practical_numbers](practical_numbers.py) | [说明](practical_numbers.md) |
| 自由选列保持整行公因数和固定首列的代价 | [pascal_cover](pascal_cover.py) | [说明](pascal_cover.md) |
| 杨辉三角行前缀公因数及必要列 | [pascal_gcd](pascal_gcd.py) | [说明](pascal_gcd.md) |
| 用少量测试辨认递推的强整除性 | [strong_divisibility](strong_divisibility.py) | [说明](strong_divisibility.md) |
| 二阶递推的 Lucas 型与几何型分类 | [lucas_triangle](lucas_triangle.py) | [说明](lucas_triangle.md) |
| 由零出现位置限制可能周期 | [zero_returns](zero_returns.py) | [说明](zero_returns.md) |
| 对角钩型分拆图的排名 | [diagonal_hooks](diagonal_hooks.py) | [说明](diagonal_hooks.md) |
| Franklin 对合抵消与欧拉递推 | [franklin](franklin.py) | [说明](franklin.md) |
| 首个交换决定格路径面积奇偶的配对 | [path_parity](path_parity.py) | [说明](path_parity.md) |
| 进位块复合，用两次读数重建动作 | [kummer_blocks](kummer_blocks.py) | [说明](kummer_blocks.md) |
| 小数循环节和稀疏逆向搜索 | [repetends](repetends.py) | [说明](repetends.md) |
| 斐波那契移位与 Wythoff 数对 | [wythoff](wythoff.py) | [说明](wythoff.md) |
| 周期信号的差分与最低次数 | [difference_clocks](difference_clocks.py) | [说明](difference_clocks.md) |
| 用三个活动叶子恢复括号树 | [catalan](catalan.py) | [说明](catalan.md) |
| 用指数测试分开 Carmichael 数的素因子 | [carmichael](carmichael.py) | [说明](carmichael.md) |
| 模乘法配对及不动点 | [wilson](wilson.py) | [说明](wilson.md) |
| 四平方和复合与下降 | [four_squares](four_squares.py) | [说明](four_squares.md) |
| 不通分就求倒数幂和的二因子次数 | [harmonic](harmonic.py) | [说明](harmonic.md) |
| 把前缀编译成只等最后输入的选取操作 | [integer_mean](integer_mean.py) | [说明](integer_mean.md) |
| 共用位置选择器，减少所需算子 | [shared_picks](shared_picks.py) | [说明](shared_picks.md) |
| 用短循环合成最大阶乘子 | [primitive_roots](primitive_roots.py) | [说明](primitive_roots.md) |
| 逐位提升多项式根 | [root_lifts](root_lifts.py) | [说明](root_lifts.md) |
| 用相消堆测量有限博弈 | [heap_probes](heap_probes.py) | [说明](heap_probes.md) |
| 从无序距离恢复整数刻度尺 | [ruler_distances](ruler_distances.py) | [说明](ruler_distances.md) |
| 用各余数类首次到达点恢复加法半群 | [semigroup_carries](semigroup_carries.py) | [说明](semigroup_carries.md) |
| 把钩长禁令的蕴含化为加法可达性 | [core_hooks](core_hooks.py) | [说明](core_hooks.md) |
| 同和同积的三元组歧义 | [triple_products](triple_products.py) | [说明](triple_products.md) |

## 结构计数与有限判定

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 前缀树上分配可执行路径 | [prefix_paths](prefix_paths.py) | [说明](prefix_paths.md) |
| 公平随机输入下的精确抽取 | [fair_draws](fair_draws.py) | [说明](fair_draws.md) |
| 奇偶行如何直接执行可逆编辑与单块插入 | [four_states](four_states.py) | [方向标记与最小见证](four_states.md) |
| 允许素因子重复，用多项式刻画歧义，联立搜索加分和扣分 | [anonymous_powers](anonymous_powers.py) | [整除判断的界限和最小峰值](anonymous_powers.md) |
| 各条乘积独立擦去素数名称，按区间端点消去无关项 | [anonymous_windows](anonymous_windows.py) | [恢复界限与最小碰撞](anonymous_windows.md) |
| 从连续块的乘积恢复每个位置，允许错误和缺失 | [路径](window_products.py) · [纠错](window_repair.py) | [最少读数与纠错上限](window_products.md) |
| 保乘法的换名，如何用两对相邻数固定任意有限批素数 | [successor_tags](successor_tags.py) | [重数增量与无方向证明](successor_tags.md) |
| 擦去乘法表对角线，由最大乘积消元分类最短证明 | [证书](missing_squares.py) · [搜索](square_triples.py) | [最小记录集与证明](missing_squares.md) |
| 多种筛选共用一套坐标，从素数位置读出周期下界 | [prime_cutoffs](prime_cutoffs.py) | [换元与精确周期](prime_cutoffs.md) |
| 因数求和换成倍增链，只看后半排恢复输入 | [divisor_chains](divisor_chains.py) | [自逆变换与最少读数](divisor_chains.md) |
| 反演整除开关，读取周期 | [divisor_lamps](divisor_lamps.py) | [说明](divisor_lamps.md) |
| Hilbert 乘法幺半群中的分解 | [hilbert_factors](hilbert_factors.py) | [说明](hilbert_factors.md) |
| 用 Prüfer 串恢复树边与受限计数 | [prufer_trees](prufer_trees.py) | [说明](prufer_trees.md) |
| 隔一个出列的圆环与反向大小 | [circle_order](circle_order.py) | [说明](circle_order.md) |
| 双盘称重的区间覆盖证书 | [balance_weights](balance_weights.py) | [说明](balance_weights.md) |
| 只传递四个边界计数来拼接铺法 | [domino_strips](domino_strips.py) | [说明](domino_strips.md) |
| 从循环窗口和恢复圆环标号 | [window_fibers](window_fibers.py) | [说明](window_fibers.md) |
| 平移与交换构造等幂和 | [power_twins](power_twins.py) | [说明](power_twins.md) |
| 用有序空位表示稳定的筹码棋盘 | [chip_path](chip_path.py) | [说明](chip_path.md) |
| 组合数排名和最小阴影反演 | [colex_faces](colex_faces.py) | [说明](colex_faces.md) |
| 停车函数的队列动作与圆环编码 | [parking_flow](parking_flow.py) | [说明](parking_flow.md) |
| 耐心排序分堆及长度证据 | [patience_ranks](patience_ranks.py) | [说明](patience_ranks.md) |
| 首次整除同一阶乘的两个数需要多大的乘数才能分开 | [factorial_fiber](factorial_fiber.py) | [说明](factorial_fiber.md) |
| 从各素因子次数读任意进制的阶乘尾零 | [factorial_zeros](factorial_zeros.py) | [说明](factorial_zeros.md) |
| 偶完全数的真因数子集等式 | [perfect_divisors](perfect_divisors.py) | [说明](perfect_divisors.md) |
| 用幂等余数拆互素因子块 | [idempotent_splits](idempotent_splits.py) | [说明](idempotent_splits.md) |
| 首个幂等幂与后续乘方轨道 | [power_arrivals](power_arrivals.py) | [说明](power_arrivals.md) |
| 各起点到达时间相同，如何辨认不同的路径汇合方式 | [power_meetings](power_meetings.py) | [偶次方、二步同构和最少询问次数](power_meetings.md) |
| 把 Markov 解的路径用作数字或列操作 | [markov_routes](markov_routes.py) | [说明](markov_routes.md) |
| 用带符号因子流读分圆多项式系数 | [cyclotomic_streams](cyclotomic_streams.py) | [说明](cyclotomic_streams.md) |
| 用有限前缀判定无限周期流相等 | [exact_covers](exact_covers.py) | [说明](exact_covers.md) |
| 由有限窗口求整系数多项式固定因子 | [fixed_divisors](fixed_divisors.py) | [说明](fixed_divisors.md) |
| 多项式在各素数幂上的置换判据 | [permutation_lifts](permutation_lifts.py) | [说明](permutation_lifts.md) |
| 按本原方向计可见格点 | [visible_patches](visible_patches.py) | [说明](visible_patches.md) |
| 由边界步行读面积与格点 | [lattice_area](lattice_area.py) | [说明](lattice_area.md) |
| 从度数清单构造简单图 | [degree_lists](degree_lists.py) | [说明](degree_lists.md) |
| 用剩余出口组织循环通用词 | [word_rings](word_rings.py) | [说明](word_rings.md) |
| 连续合数按素数幂排序，双向选不同素因子 | [prime_run](prime_run.py) | [说明](prime_run.md) |
| 增广匹配或给出短缺证据 | [distinct_representatives](distinct_representatives.py) | [说明](distinct_representatives.md) |
| 允许不同素数代表的最小公共乘数 | [prime_multiplier](prime_multiplier.py) | [说明](prime_multiplier.md) |
| 从两两最大公因数恢复不同标号 | [gcd_recovery](gcd_recovery.py) | [说明](gcd_recovery.md) |
| 给定互素模式寻找素数支持 | [prime_pairs](prime_pairs.py) | [说明](prime_pairs.md) |
| 从连续最大公因数表重建起点 | [gcd_windows](gcd_windows.py) | [说明](gcd_windows.md) |
| 最大置换阶问题中的不同循环长度 | [distinct_cycles](distinct_cycles.py) | [说明](distinct_cycles.md) |
| 由两段小数恢复分母的素数幂划分 | [midy](midy.py) | [说明](midy.md) |
| 合并局部指数约束寻找稀疏十进制倍数 | [sparse_digits](sparse_digits.py) | [说明](sparse_digits.md) |
| 等和积表示的最少项数 | [product_sum](product_sum.py) | [说明](product_sum.md) |
| 用预算的最大可达值剪去加法拆分 | [integer_complexity](integer_complexity.py) | [说明](integer_complexity.md) |
| 贪心排除三项等比数列 | [greedy_ratios](greedy_ratios.py) | [说明](greedy_ratios.md) |
| 延迟辨认素数标签所需的最少记忆 | [late_labels](late_labels.py) | [说明](late_labels.md) |
| 由相对因子拆两个单位分数 | [opposite_divisors](opposite_divisors.py) | [说明](opposite_divisors.md) |
| 用真因数和迭代检验友爱数 | [amicable](amicable.py) | [说明](amicable.md) |
| 两种进制全一数的轨道 | [repunit_orbits](repunit_orbits.py) | [说明](repunit_orbits.md) |
| 零一倍数的末尾约束 | [suffix_tests](suffix_tests.py) | [说明](suffix_tests.md) |
| 特定奇异数族的首次越界测试 | [weird_numbers](weird_numbers.py) | [说明](weird_numbers.md) |
| 折半计数因数等和分拆 | [divisor_halves](divisor_halves.py) | [说明](divisor_halves.md) |
| 差分计数匹配并单独求奇偶性 | [gcd_assignments](gcd_assignments.py) | [说明](gcd_assignments.md) |
| 按素数求杨辉三角行最小公倍数 | [pascal_lcm](pascal_lcm.py) | [说明](pascal_lcm.md) |
| 从因数个数反推最小整数 | [least_divisor_counts](least_divisor_counts.py) | [说明](least_divisor_counts.md) |
| 从生成函数系数恢复允许的部件 | [partition_alphabets](partition_alphabets.py) | [说明](partition_alphabets.md) |
| 按素数幂阈值反求斐波那契首次整除位置 | [fibonacci_entry](fibonacci_entry.py) | [说明](fibonacci_entry.md) |
| 由两两和及其重数恢复原集合 | [pair_sums](pair_sums.py) | [说明](pair_sums.md) |

## 表示、乘积、几何与探针

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 按有序因数分解生成唯一和的两盒 | [sum_boxes](sum_boxes.py) | [说明](sum_boxes.md) |
| 同一总额的下一个硬币枚数及最少直接交换规则 | [coin_gaps](coin_gaps.py) | [说明](coin_gaps.md) |
| 相邻总数的硬币凑法和指定计数首次出现的位置 | [coin_pairs](coin_pairs.py) | [说明](coin_pairs.md) |
| 互异加数的最大乘积与第二名 | [distinct_product](distinct_product.py) | [说明](distinct_product.md) |
| 十进制阶乘读数与输入进制的记忆下界 | [decimal_tail](decimal_tail.py) | [说明](decimal_tail.md) |
| 阶乘末个非零位、状态与最短等效数字串 | [factorial_unit](factorial_unit.py) | [说明](factorial_unit.md) |
| 前缀受限洗牌与钩长中的素因子 | [hook_layers](hook_layers.py) | [说明](hook_layers.md) |
| 洗牌最大词、重数探针及奇偶捷径 | [shuffle_probe](shuffle_probe.py) | [说明](shuffle_probe.md) |
| Lyndon 分解与两次入栈合并判据 | [lyndon](lyndon.py) | [说明](lyndon.md) |
| 按行列错位分类圆环的唯一和 | [cyclic_boxes](cyclic_boxes.py) | [说明](cyclic_boxes.md) |
| 用两次读数重建整条投影 | [two_readings](two_readings.py) | [说明](two_readings.md) |
| 不同平方数的子集和 | [distinct_squares](distinct_squares.py) | [说明](distinct_squares.md) |
| 用局部窗口反演连续三项乘积 | [product_windows](product_windows.py) | [说明](product_windows.md) |
| 反演树动作，构造修正或给出次数障碍 | [forest_inverse](forest_inverse.py) | [说明](forest_inverse.md) |
| 两三角数表示的乘法与提升 | [triangular_pairs](triangular_pairs.py) | [说明](triangular_pairs.md) |
| 按子集公因数合成幂满数的乘法 | [full_products](full_products.py) | [说明](full_products.md) |
| 逐素数处理幂满数内部的公倍数 | [full_multiples](full_multiples.py) | [说明](full_multiples.md) |
| 先约简指数族再找相邻光滑数 | [smooth_pairs](smooth_pairs.py) | [说明](smooth_pairs.md) |
| 用互素块追踪平方子乘积 | [square_subsets](square_subsets.py) | [说明](square_subsets.md) |
| 用剩余类状态计立方子乘积 | [cube_products](cube_products.py) | [说明](cube_products.md) |
| 受条件限制的折半与整除反链 | [primitive_moves](primitive_moves.py) | [说明](primitive_moves.md) |
| 整除链长度受限的最大子集 | [divisor_layers](divisor_layers.py) | [说明](divisor_layers.md) |
| 按素数幂块反演欧拉函数 | [inverse_totients](inverse_totients.py) | [说明](inverse_totients.md) |
| 一次迭代和两个相邻读数生成整数边三角形 | [triangle_paths](triangle_paths.py) | [说明](triangle_paths.md) |
| 从平方距离检验整数网格嵌入 | [heron_grid](heron_grid.py) | [说明](heron_grid.md) |
| 用乘子轨道剪枝循环差集 | [cyclic_plane](cyclic_plane.py) | [说明](cyclic_plane.md) |
| 从直线和恢复点权 | [line_sums](line_sums.py) | [说明](line_sums.md) |
| 用新素数提升互素余数间隔 | [coprime_gaps](coprime_gaps.py) | [说明](coprime_gaps.md) |
| 单一状态机区分迭代次数 | [count_separation](count_separation.py) | — |
| 组合独立时钟的读数 | [parallel_counts](parallel_counts.py) | — |
| 由耦合移位恢复带进位加法 | [carry_groups](carry_groups.py) | — |

## 代数结构、状态与有限观察

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 用首尾变量压缩矩形带表达式 | [first_last](first_last.py) | — |
| 从原来的矩形带项反求一个能认出它们的 SK 运算 | [rectangle_tests](rectangle_tests.py) | [多数检验和单个检验的精确分类](rectangle_tests.md) |
| 把已知属于拼接语言的程序交给 SK，返回规范的可执行程序 | [splice_compiler](splice_compiler.py) | [无限方格、两种改写及回本次数](splice_compiler.md) |
| 标出每步由谁引入，证明一种改写在指定文法中不会变慢 | [splice_costs](splice_costs.py) | [任意元数的长度与规约下界](splice_costs.md) |
| 从无标号矩形带恢复正方形对称 | [square](square.py) | — |
| 对八个正方形程序合成复合与逆 | [program_group](program_group.py) | — |
| 三重迭代器的有限重写封闭证书 | [cube_certificate](cube_certificate.py) | — |
| 同一项的二元投影和一元用途 | [partial_extensions](partial_extensions.py) | — |
| 用部分应用实现有限后继 | [observable_states](observable_states.py) | — |
| 判断一元映射能否来自二元运算的部分应用 | [row_factor](row_factor.py) | — |
| 从直接 SK 应用辨认隐藏群 | [hidden_groups](hidden_groups.py) | — |
| 保留重置与拼接时可区分的颜色 | [color_capacity](color_capacity.py) | — |
| 从状态恢复构造器再复用 | [recover_builder](recover_builder.py) | — |
| 不同可读编码上的一致恢复 | [uniform_recovery](uniform_recovery.py) | — |
| 带布尔观察的循环映射 | [marked_cycle](marked_cycle.py) | — |
| 重置决策树的成本证书 | [cycle_order](cycle_order.py) | — |
| 不知道周期长度时寻找首个标记 | [first_mark](first_mark.py) | — |
| 无限流在不同读法下的相等 | [stream_equality](stream_equality.py) | — |
| 由单向流的操作表示整数环 | [stream_integers](stream_integers.py) | — |
| 从局部抵消到二次整数环 | [quadratic_words](quadratic_words.py) | — |
| 用自由群字测试平方规则的结合律 | [free_products](free_products.py) | — |
| 用栈辨认结合律并恢复字 | [associativity_probe](associativity_probe.py) | — |
| 利用结合律询问恢复自由群字 | [probe_grid](probe_grid.py) | — |
| 一次结合律测试辨认指定子集 | [copy_grid](copy_grid.py) | — |
| 有方向的复制与单次询问 | [directional_words](directional_words.py) | — |
| 询问次数与未知量出现次数的权衡 | [four_copies](four_copies.py) | — |
| 判定无限网格上的一次询问 | [infinite_grid](infinite_grid.py) | — |
| 让字为下一步供给字母来编译多项式 | [word_polynomials](word_polynomials.py) | — |
| 按规律组合计数矩形带上的映射 | [law_bundles](law_bundles.py) | — |
| 无需可逆假设检验无序乘积律 | [folds](folds.py) | — |
| 合并门最少需要几个 | [merge_cost](merge_cost.py) | — |
| 允许复制坐标时可实现的变换 | [duplicate](duplicate.py) | — |
| 串联局部门生成自映射 | [local_gates](local_gates.py) | — |
| 两个串联分支末尾拼接 | [final_join](final_join.py) | — |
| 按未来可区分性最小化共享表示 | [shared_state](shared_state.py) | — |
| 用固定的双侧探针恢复拼接商 | [probes](probes.py) | — |

## 搜索、校验与历史对照

| 问题或方法 | 源码 | 说明 |
|---|---|---|
| 按闭包生成载体再联立群律 | [joint_groups](joint_groups.py) | — |
| 将乘法项作为输入，能同时指定多少种运算？ | [group_capacity](group_capacity.py) | [三种接口的计数与证明](group_capacity.md) |
| 从有限闭包规则构造两套 SK 表示，确定全部共同运算 | [closure_presentations](closure_presentations.py) | [表示定理和三点重构](closure_presentations.md) |
| 幂等约束与未完成项剪枝 | [require_idempotence](require_idempotence.py) | — |
| 同一算子换载体实现群与半格 | [carrier_change](carrier_change.py) | — |
| 按依赖顺序求解各行 | [adjoin_zero](adjoin_zero.py) | — |
| 为开放空位选择次序，按已知行为共享 | [hole_order](hole_order.py) | — |
| 多个部分项按需求联合补空 | [coupled_holes](coupled_holes.py) | — |
| 限定观察器能读出的乘法行为 | [rewrite_scope](rewrite_scope.py) | — |
| 从无限正规形族构造结合商 | [selector_quotient](selector_quotient.py) | — |
| 开放读出项搜索 | [partial_reader](partial_reader.py) | — |
| 公共外部读数与内部读出的区别 | [internal_observation](internal_observation.py) | — |
| 生成英文图谱并复核有限动作 | [atlas](atlas.py) | — |
| 交换半群按重命名归类 | [semigroups](semigroups.py) | — |
| 四元素上的公理模型搜索 | [laws](laws.py) | — |
| 独立重放合成证书 | [check_synthesis](check_synthesis.py) | — |
| 占位符联立求解与小域对照 | [check_equation_holes](check_equation_holes.py) | — |
| 自动匹配捷径、回退和计时 | [check_shortcuts](check_shortcuts.py) | [说明](shortcut_rules.md) |
| 区分方程有解、成环和可读取 | [paradox](paradox.py) | — |
| 闭合时钟与状态单元 | [clock_bit](clock_bit.py) | — |
| 按相位读取低位 | [adic_clock](adic_clock.py) | — |
| 历史复用搜索见证的独立核验 | [reuse/check](reuse/check.py) | — |
| 历史迁移实验的独立头部重放 | [transfer/verify](transfer/verify.py) | — |
