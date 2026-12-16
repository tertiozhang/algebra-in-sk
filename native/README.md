# Native SK engine · 原生 SK 规约器

The standard Python checkout still works. Run `make -C native` from the project root to enable two independent C11 traversals for full reduction. Both use leftmost outermost order and count every S or K contraction. Set `SK_ENGINE=python` to replay with the Python pair. The Python batch API and the search command automatically select CPU threads or Apple Metal. Use `boolean_grid(templates, definitions)` to test one substitution for M per row. Request `return_info=True` to inspect the actual backend. It never substitutes a head observation for a full normal form.

## 使用

在仓库根目录执行。需要 CPython 3.11 或更新版本及其头文件、Make、C11 编译器和 pthread。Mac 上使用系统的 Clang、Foundation 和 Metal。运行旧版基准还需 C++ 编译器。编译产物放在被 Git 忽略的 `build/` 中。

```sh
make -C native
SK_ENGINE=native python3 -B verify.py -j 6
SK_ENGINE=python python3 -B research/partitions.py
```

默认 `SK_ENGINE=auto`。若当前 Python 的扩展文件已生成，调用 `partitions.reduce_both` 的实验自动使用 C 双规约。未编译时沿用 Python。指定 `native` 时缺少扩展会报错。更换 Python 解释器后，用对应的 `make -C native PYTHON=python3` 重新编译。源码变化后也要重新运行 Make。导入模块不会触发编译。

纯 Python 的 `reference` 先用两套原有的递归实现。若转换、规约或比较结果时触及递归上限，就用同样的预算从原项重新开始，分别用显式参数栈和树遍历核对正规形与步数。未安装扩展或指定 `SK_ENGINE=python` 时，`reduce_both` 和 `try_reduce` 也走这条路径。它不会调整进程的递归上限。切换实现可能重复一部分工作，计数只反映逻辑规约和显式追加预算的轮次。单独调用旧的单步函数仍受 Python 递归深度限制。

`verify.py` 默认顺序执行。`-j 6` 让六个独立实验进程并行，按实验清单顺序输出。依赖逐步路径、峰值项大小、环检测和遍历其他规约顺序的实验仍使用原有代码。

```sh
PYTHONPATH=research python3 -B - <<'PY'
from sk_engine import reduce_both, boolean_tables, boolean_grid
I = (("s", "k"), "k")
print(reduce_both((I, "x"), 2))                    # ('x', 2)
terms = ["k", ("s", "k"), (("s", "s"), "k")]
print(boolean_tables(terms))                       # first, second, AND

rows, info = boolean_grid(["M", ("M", "M")], ["k", ("s", "k")], return_info=True)
print(rows)     # [[('0011', 10), ('-', 2)], [('0101', 14), ('-', 4)]]
print(info["backend"], info["reason"])             # cpu small
PY
```

## 自动查找和替换

`try_reduce(term, shortcuts=True)` 和 `reduce_both(term, shortcuts=True)` 在进入 C 或 Python 规约器前执行一次[有条件的替换](../research/shortcut_rules.md)。前者的 `.rules` 给出命中的规则编号。预算和步数均针对替换后的项。研究原始规约路径时保留默认设置。用 `python3 -B research/check_shortcuts.py --bench` 对比包含查找开销的耗时。

## 超限后怎样取回结果

`try_reduce` 返回结构化结果。得到正规形时为 `ok`，步数用尽时为 `unknown`，且 `value` 为 `None`。参数错误、工作空间耗尽和两套规约器不一致仍会抛出异常。严格接口 `reduce_both` 继续返回二元组，超限时抛出可单独捕获的 `BudgetExhausted`，它继承自 `RuntimeError`。

```sh
PYTHONPATH=research python3 -B - <<'PY'
from sk_engine import try_reduce
a = ("s", ("s", "s"))
t = (((a, "s"), (a, "k")), "k")
first = try_reduce(t, 64)
assert (first.status, first.reason, first.value) == ("unknown", "budget", None)
r = try_reduce(t, 64, max_budget=256)
assert (r.status, r.value) == ("ok", ("k", ("k", "k")))
assert (r.steps, r.attempts, r.total_steps) == (248, 2, 312)
PY
```

两个接口默认保持原预算。指定更高的 `max_budget` 后，只有首次超限才从原项重算一次。上例最后一轮用了 248 步，两轮合计 64 + 248 步。计数按一条 SK 规约路径计算，未重复计入交叉核对。更高的上限仍可能得到未知。这个例子也展示了[改变规约顺序怎样影响中间表达式的大小](../research/reduction_peak.md)。

* `boolean_tables` 和 `boolean_grid` 的首轮保持每对输入 64 步。可选的 `max_budget` 范围为 64 到 4,194,303。指定更高上限后，CPU 只重算标签为 `?` 的单元，保留其所在行对 M 的替换。遇到栈上限仍可能返回 `?`。标签 `-` 表示头部已停滞，无法按指定方式读出布尔值。
* `return_info=True` 时，`budget_replays` 记录追加预算的单元数，`budget_decided` 记录其中已得到完整表或确定停滞的单元数。单元步数取最后一轮。将这些步数求和再加上 `prior_steps`，可计入被重算单元首轮的开销。GPU 栈溢出回退另记为 `retries`。

**第 64 步恰好停下时。** 检查头部不消耗规约步。Python 批量接口在 CPU 和 Metal 上都先识别裸选择符或已停滞的头部。只有仍需收缩或工作栈不足时才返回 `?`。例如 `a = ("s", ("s", "s"))`，`t = ("s", ((a, "s"), a))`，则 `boolean_tables([t])` 得到 `[("-", 64)]`。把上限调到 65 也不会重算它。

为复现 [历史存档](../research/reuse/results.txt)，`build/sk-search` 保留旧 C++ 的判定顺序。最后一步读出裸选择符仍计成功，但最后一步才停滞会记为 `?`。直接调用 C 的程序需用新版 [table.h](table.h) 重新编译。新增的 `sk_batch.boundary` 字段设为 `SK_TERMINAL_FIRST`（零）使用通用规则，`SK_ARCHIVE_64` 仅用于固定 64 步的历史重放，不能再追加预算。

[等式合成](../research/synthesize.py) 用 `check_law` 区分共同规约结果（`proved`）、不同正规形（`refuted`）和证据不足（`unknown`）。这里检验开放项的可转换性。某个受限载体上的等式需另行验证。搜索仅接纳全部目标都已证实的候选，统计按去重的等式检查计数。[算子库查询](../research/transfer/lookup.py) 也单独报告附加测试未决的候选。两个命令都能用 `--max-steps` 追加一次预算，原有语法、大小和库的范围不变。

## 两类计算

**完整正规形**由 [sk.c](sk.c) 实现。[Python 入口](../research/sk_engine.py) 用小写 `s`、`k` 和嵌套二元组表示项，其他字符串包括大写 `S`、`K` 都是自由符号。两个算法从相同输入开始，分别求完整正规形，核对状态、步数和树结构。

* `sk_stack` 沿左支收集实参，头部不能继续时，从左到右规约其参数。
* `sk_zipper` 直接匹配树形。一次收缩后只须回看至多三层连续的左父节点，因为一条新规则最多需要三个参数。右子树变化不会改变父节点原有的头部。
* 节点用整数索引。S 复制的是指向不可变子树的索引。若两处都要规约，各自计步。即使 `S K y z` 可以直接预知结果为 `z`，也照常计两步。
* 预算内最后一次收缩恰好得到正规形算成功。步数用完仍可规约则返回未知。每个池或栈至多有 2²⁴ 个槽位，遍历也有计数上限。内存或工作空间不足单独报错。超限不能据以断言发散，也不能当作数学反例。
* [CPython 适配器](python.c) 迭代读写树，纯 C 计算阶段释放 GIL。C 调用者可使用 [sk.h](sk.h) 的接口，消费结果后将池的节点数恢复到调用前的值。

**批量布尔观察**只求选择结果。按 [已有 C++ 搜索](../research/reuse/search.cpp) 的次序对每个闭项测试四对输入，假为 `S K`，真为 `K`。首轮每对输入最多 64 步，按 00、01、10、11 排列，遇到第一次停滞 `-` 或未知 `?` 就停。返回标签及已执行的总步数。这个接口的标签和步数不能代替完整正规形。

```sh
build/sk-search                  # auto
build/sk-search -j 1
build/sk-search -j 10
build/sk-search --metal
build/sk-search --metal-rows
```

CPU 支持单线程或按在线逻辑核数调度，至多 64 个工作线程，每次领取 512 个候选。CPU 和 Metal 使用同一份 [观察算法](probe.h)。Mac 版用一小段 [Objective-C](metal.m) 建立 Metal 管线、管理共享缓冲区并等待完成。GPU 私有栈溢出时，CPU 从原始候选重新计算，结果按原序填回。CPU 的 1024 格栈也溢出则记为未知。自动模式下若设备、管线或执行失败，则整批改用 CPU。显式指定 Metal 时遇到这种情况会报错。

### Python 接口与自动选择

[Python 入口](../research/sk_engine.py) 使用字符串和二元组。`reduce_both` 在 CPU 上求完整正规形。两个批量接口需要已编译的扩展，与命令行共用 [C 调度器](dispatch.c)。每次 Python 调用独立管理设备和缓冲区，命令行的一次搜索可复用同一条 Metal 管线。

| Python 调用 | 返回值 |
|---|---|
| `reduce_both(term, budget=500000)` | 完整正规形与规约步数 |
| `boolean_tables(terms)` | 按输入顺序给出每个候选的标签与步数 |
| `boolean_grid(templates, definitions)` | 每行对应一个定义，每列对应一个模板。模板中的所有 `"M"` 在同一行取相同的值 |

网格支持 1 到 256 个闭合定义，包括单独的 `"s"` 或 `"k"`。批量接口一次最多返回 2²⁴ 个单元，Python 对象的内存开销随单元数增长。只有网格模板允许出现 `M`，在完整规约中它仍是自由符号。

两个批量函数默认 `backend="auto"`，也可用 `"cpu"`、`"metal"` 强制选择。指定正数 `workers` 会选 CPU。原有 `boolean_tables(..., metal=True/False)` 调用仍有效。加 `return_info=True` 时返回结果和字典，包含实际后端、选择原因、工作线程上限、抽样数、估计步数、抽样溢出数与实际重试数。未抽样时估计值为 0。

**调度依据**来自这台 M5 的有限测速。以 524,288 个候选为例，在预热后的同一进程内重新开启 Metal，简单的 K 重复项用十线程 CPU 约 1.21 ms、Metal 约 3.85 ms。每项都走满 64 步的自应用样本分别约 9.98 ms 和 4.07 ms。这里计量原生批处理，不含 Python 打包与生成结果列表。

* 不足 1,024 个单元直接用单线程。其余按行分层抽样，通常不超过 128 个单元，行数超过 128 时每行取一个。抽样模拟 GPU 栈容量，实际运行从原项开始，抽样不计入结果的步数。
* 样本中至少 1/32 溢出时优先 CPU。预计少于 80,000 步且无溢出时使用单线程，其他 CPU 批次可并行。
* 至少 262,144 个单元才考虑 Metal。平均每项至少 40 步时，总量阈值从 3,200 万步开始，其他情况从 7,200 万步开始。每个输入池节点再增加两步等价的传输成本。这些是经验阈值，抽样和设备负载会影响选择，不能保证每批都选到最快的后端。

### 同一棵树，一次试多种定义

搜索器先算一批只含 S、K 的表达式。其余 16 批都有相同形状的候选，含有第三个符号 M。每一批把 M 定义成一个三叶 SK 项。如同一棵 `M (K S)`，一行把 M 换成 `S (S K)`，另一行把 M 换成 `(S S) K`。实际计算只用 S 和 K。替换本身不计规约步。

* **共享树**只需构造一次含 M 的候选集合。树中每个 M 都引用同一个占位节点。各行只传入对应定义的节点编号，CPU 和 GPU 都可并行读取同一棵树。
* **二维网格**模式 `--metal` 将这 16 行和 862,118 列组成一个网格，提交一次。每个线程处理一个候选和一个定义。读到 M 时就跳到本行指定的子树。各线程独立运行，无需相互等待以确定别的候选是否成功。CPU 按原顺序读取结果，保留首个命中、步数、预算检查点。
* **逐行对照**模式 `--metal-rows` 复用同一棵树和同一条 Metal 管线，按定义分别传入候选，执行 16 次并逐次等待。两种模式都还要单算第一批纯 SK 候选。网格把总提交数从 17 减到 2。代价是要一次保留约 52.6 MiB 的网格输出。
* 底层 [sk_gpu_grid](table.h) 支持替换一个应用节点的多种定义。替换项须已在池中且位于占位节点之前，防止引用成环。用 Python 的 `boolean_grid` 可以直接指定这些替换项。

## 验证与速度复现

```sh
make -C native check-metal JOBS=6   # Mac with Metal
# make -C native check JOBS=6       # Portable suite
make -C native legacy
SK_ENGINE=native python3 -B native/bench.py --metal
```

[统一测试入口](Makefile) 的 `check-metal` 运行硬件测试、无 GPU 编译测试、内存检查、自动调度和 `verify.py` 清单中的全部回归。无 Metal 设备时改用 `check`，并去掉测速命令的 `--metal`。快速复查可单独用 `test`、`test-metal` 或 `sanitize`。测试和测速都要开启断言。

* [调用层测试](test_dispatch.py) 覆盖接口兼容性、参数边界、纯 Python 两万层深树、最后一步的布尔判定、并发调用、调度阈值和 CPU 重试。独立 Python 改写器直接展开 471 个模板和 22 个定义，逐项核对 10,362 个网格单元。

* [C 单元测试](test.c) 覆盖 10 万层树、丢弃参数、无效索引、超限与并发结果。构建目标 `sanitize` 为 CPU 核心启用 AddressSanitizer 和 UndefinedBehaviorSanitizer。
* [差分测试](test_engine.py) 与 Python 双实现对照全部不超过八叶的闭项和不超过六叶、允许自由符号 x 的项，共 164,449 个。64 步内有 76 个闭项未知。另有 4,000 个种子固定的随机样本、共享子树、自由头、深树和预算边界。两条三轮交替投影在 500,000 步仍未知，放宽预算后分别在 916,586 和 1,002,421 步规约到表示零的观察结果 `x`。
* 129,959 个布尔候选另用独立的 Python 单步树改写器核对标签及步数，包括所有不超过八叶的闭项和一个强制触发 GPU 栈溢出的深项。搜索命令加 `--check` 会让单线程 C 为各行单独构建展开后的树，逐一对照 14,656,006 个标签与步数。Metal 还测试跨行替换、拒绝循环引用和深项退回 CPU 时保留本行定义。测试还要求标准输出与 [原始记录](../research/reuse/results.txt) 逐字节一致。CPU 和 GPU 的批量观察逻辑有共享代码，独立的小规模核对很重要。

### 自动调度的复核记录

2026-12-13 在 Apple M5 上执行 `make -C native check-metal JOBS=6`。16 项 Python 接口与调度测试、C 单元测试、CPU 内存检查、真实 Metal 测试和项目回归均通过。自动、十核 CPU、Metal 逐行和 Metal 网格四种模式都通过 14,656,006 个候选的逐项核对，236 行标准输出分别与原始存档逐字节一致。

下面是 [bench.py](bench.py) 的 `search(True, 10)` 在同一台机器上交替启动各版本的结果。先预热一次，取随后七轮的中位数。每轮验证输出，耗时包含启动、建树、抽样、设备初始化、规约和汇总，不包含额外的 `--check`。命令行基准不构造 Python 元组或结果列表。

| 搜索模式 | 总耗时 | 其中批量观察 |
|---|---:|---:|
| 原 C++ 搜索器 | 1,518.97 ms | 未分项 |
| C 单线程 | 758.25 ms | 735.95 ms |
| C 十线程 | 145.55 ms | 123.03 ms |
| 自动调度 | 94.22 ms | 55.48 ms |
| 强制 Metal 逐行 | 94.79 ms | 56.59 ms |
| 强制 Metal 二维网格 | 82.64 ms | 42.85 ms |

自动模式估计第一批 862,118 个纯 SK 候选约需 1,300 万步，交给十线程 CPU。其余 16 行估计共约 2.43 亿步，交给 Metal 网格，未发生栈溢出重试。该策略逐批决策，不预知下一批的负载。这里后续网格也要启动 Metal，强制两批复用同一条 Metal 管线更快。两种模式产生相同标签和步数。

### Apple M5 上的一次实测（自动调度接入前的固定后端基准）

2026-12-13，MacBook Pro，Apple M5，10 核 CPU 和 10 核 GPU，24 GB 内存，macOS 26.5，CPython 3.14.3，Apple Clang 21，优化选项 `-O3`。用 [bench.py](bench.py) 预热一次，再取七次的中位数。测试结果只描述这些输入和本机环境。

**单个表达式的完整规约**包含 Python 调用、数据转换、两种规约、结果核对和返回。原版使用改动前的 `partitions.reduce_both`，两边的最终树和步数必须完全一致。极短项每轮重复 4,000 次，表内为单次耗时。

| 输入 | S/K 步数 | Python 双规约 | C 双规约 | 加速比 |
|---|---:|---:|---:|---:|
| I x | 2 | 0.970 µs | 0.324 µs | 3.00× |
| Cross13 嵌套应用 | 117,042 | 368.11 ms | 1.651 ms | 222.93× |
| Down 4,3 交替三轮 | 1,002,421 | 10,365.06 ms | 13.261 ms | 781.62× |

**2018 年原始引擎**用 [对照程序](bench_2018.cpp) 直接链接 [monadic 源码](../code/project/monadic/)。它有自己的规约顺序，也可把某些两步演算合并为一步。在八叶以内的闭项中，只计入至少发生一步、每次选择和标准顺序相同、未走合并路径且在 64 步内通过树结构和步数核对的样本。共 79,237 项，122,139 步。输入树和初始内存池在计时外准备。旧版使用各自可变的树，新版可共享不可变节点。

| 原始 C++ | 新 C 单规约 | 新 C 双规约 |
|---:|---:|---:|
| 12.190 ms | 4.020 ms（3.03×） | 8.255 ms（1.48×） |

**完整布尔搜索**有 17 种符号库，每种按相同顺序生成 862,118 个候选。轮换各版本的运行顺序。每次都启动新进程并逐字节核对输出，计时不含额外的 `--check` 复跑。

| 实现 | 端到端 | 其中批量观察 | 相对旧搜索器 |
|---|---:|---:|---:|
| [原 C++ 搜索器](../research/reuse/search.cpp) | 1488.31 ms | 未分项 | 1.00× |
| 新 C，1 线程 | 684.46 ms | 665.38 ms | 2.17× |
| 新 C，10 线程 | 126.02 ms | 106.81 ms | 11.81× |
| Metal 逐行 | 100.76 ms | 61.92 ms | 14.77× |
| Metal 二维网格 | 83.38 ms | 43.64 ms | 17.85× |

端到端时间包括进程启动、候选生成、初始化、计算、汇总和输出。批量观察包括传入数据、提交、等待、读取或复制结果与重试检查。逐行和网格的 Metal 初始化中位数分别为 15.10 和 14.60 ms，均计入端到端时间。预热后的新进程可能受系统着色器缓存影响，首次编译可能更慢。各列分别取中位数。

两种 Metal 实现和十线程 C 都复用候选树。网格相对逐行版耗时减少 17.3%，相对十线程 C 减少 33.8%。仅比较批量观察阶段，网格的吞吐量是十线程 C 的 2.45 倍。实际执行中这一批 GPU 无须回退 CPU。

长表达式的加速来自减少 Python 逐步构树和从根重复寻找规约位置的开销。原生实现之间的收益小得多。完整批处理还能利用多核和 GPU。各表基线和任务不同，不能将单项加速比套用到整个研究项目。

### 试过的其他 GPU 排法

以下是选型时的单独对照。每组内部轮换顺序、先核对每个结果再取七次中位数，不能跨组混算加速比。

* 第一组保持同一搜索任务。此前逐批重建候选的 Metal 版用时 116.88 ms。共享树的十线程 CPU 用时 120.77 ms，二维网格 79.82 ms。给网格加上按前六个前序符号分桶、再恢复原次序的步骤，用时 86.07 ms。此次分组没有抵消重排成本。
* 同组将四对布尔输入拆给四个相邻线程，最后只累计到第一个失败为止，用时 101.60 ms。结果和计费步数相同，实际执行中会提前计算一部分本可跳过的输入。14,656,006 项里有 11,585,411 项停滞，676,604 项未知，保留按需停止很有用。
* 第二组调整线程内的算法。常规网格 77.96 ms，拆平内循环并将 `S K y z` 合并执行但仍计两步时为 76.38 ms。在此基础上，32、64、128、256 线程一组的中位数都在 75.8–76.4 ms 之间。计时范围相互重叠。最终保留普通 S/K 规则和 64 线程一组的网格。
* 选择依据是本次任务的总耗时和可核对性。这些有限对照没有给出 GPU 算法的普遍最优性证明。源码保留最终网格和可复跑的逐行对照。
