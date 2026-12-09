# Algebra in SK · 从算子归纳规律，再从规律寻找算子

[English](README.md) · [研究日志](研究日志.md) · [实验方法与原始数据](EXPERIMENTS.zh-CN.md)

[打开英文交互图谱](https://tertiozhang.github.io/algebra-in-sk/) · [矩形带](https://tertiozhang.github.io/algebra-in-sk/#splice) · [半加器](https://tertiozhang.github.io/algebra-in-sk/#half)

切换输入，查看运算表，展开规律查看反例，或阅读闭合 SK 项。网页数据由[生成程序](research/atlas.py)使用两个规约器逐步交叉核对。修改算子后运行 `python3 -B research/atlas.py --write` 更新数据。

**两个程序都只会从输入中挑一个。把它们共同满足的等式全部留下，我们还能造出第三种行为吗？**

![红圆与蓝方拼出红方，颜色取自左边，形状取自右边。](docs/splice.svg)

可以。一个程序永远选左边，另一个永远选右边。新程序选左边的颜色、右边的形状。红圆和蓝方拼出红方，它与两个输入都不同，却符合前两个程序共同满足的每一条恒等式。

关键在那个“或”字。“结果等于左边**或**等于右边”允许在两条等式之间选择。仅仅保留共同成立的恒等式，就会失去这个限制。

## 我们想理解什么

数学家常从具体运算中提取规律，随后在完全不同的对象上认出同一组规律。我们想把这个过程做成能运行、能检查、能重复的实验。以整数为例，可以先写出希望加法和乘法满足的关系，再问哪些载体和算子能实现它们。选用哪一种数字编码可以留到后面。

第一阶段有意复现已有数学。研究者可以预先知道目标、选择起点和设计剪枝。每轮都在[研究日志](研究日志.md)区分给程序的条件、程序搜出的结果、人工证明和仍然未知的部分。项目使用 AI 辅助研究与编程。

## 第一次运行

建议用 Python 3.11 或更新版本，只用标准库。保留默认的断言检查，不要使用 `-O`。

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
python3 -B research/synthesize.py F,G,H 'F(G(x,y))=x' 'H(G(x,y))=y'
python3 -B verify.py
```

第一条命令会找到 K 和 S K，并打印规约过程。第二条同时寻找一种打包方式和两个解包算子。[求解器](research/synthesize.py)默认搜索至多三个叶子的函数体，每侧至多规约 64 步。找到公共规约结果可以作为证明，预算耗尽时结论仍然是未知。

`verify.py` 依次运行 18 组 Python 实验，失败即停止。想看合成搜索的组合爆炸、失败的复用尝试、完整 C++ 重放与数据来源，请读[实验方法](EXPERIMENTS.zh-CN.md)。[2018 年的 monadic 源码快照](code/project/monadic/)保留早期求解器，新实验集中在 [research](research/)。

欢迎在 [Issues](https://github.com/tertiozhang/algebra-in-sk/issues) 提交反例、更短的 SK 实现或值得复现的数学问题。

## 授权与引用

| 内容 | 适用条款 |
|---|---|
| 项目软件，包括历史源码、构建脚本和文档中的代码示例 | [MIT](LICENSE)。分发副本或实质性部分时，保留版权与许可声明。 |
| 中英文首页、实验指南、研究日志的原创文字和原创图解 | [CC BY 4.0](LICENSES/CC-BY-4.0.txt)。分享时请署名、链接许可证并注明所做的修改。 |

文档建议署名为「[Algebra in SK](https://github.com/tertiozhang/algebra-in-sk)，tertiozhang 与项目贡献者，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)」。请保留各自的具体署名。第三方作品仍适用原有条款。对不受版权及相关权利保护的数学事实和原始结果，上述声明不增加任何限制。独立数据集未另行授权。

学术引用请参阅 [CITATION.cff](CITATION.cff)，或使用 GitHub 首页的 **Cite this repository**。建议注明实际运行的提交号，方便他人复现。
