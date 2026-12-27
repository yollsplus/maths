# 研究记录 · 2026 年 12 月 27 日

[论文](paper.pdf) · [中文导读](README.md) · [返回索引](../README.md)

## 选题与停止点

第一轮选择固定 $k$ 时的低维间隔问题。它来自 [Bangachev、Bresler、Kogan 与 Polyanskiy 的论文](https://arxiv.org/abs/2605.23556)第 5 节。原文指出，在 $d=o(k\log(n/k))$ 区间，定理 1.5 的上界与定理 1.6 的构造没有对齐。该问题包含 $k$ 随 $n$ 增长的情形，本稿只在固定 $k$ 时对齐了对数阶。

| 阶段 | 数学目标 | 得到的结果 |
| --- | --- | --- |
| 首题 | 低维下给出随维度连续改善的保证 | 用多个三角矩曲线块和坐标距离乘积，得到定理 1 的下界。与已有上界合用就能确定固定 $k$ 的对数阶 |
| 加强 | 让下界中的常数对维度一致，并保留精确的构造指数 | 引理 7 使用全实数域。紧随其后的初等证明可以单独推出对数阶 |
| 反向估计 | 利用每张面内部的几何结构限制分差 | 引理 4 至 6 给出暴露、体积估计和重新缩放，推出定理 1 的上界 |
| 适用范围 | 确定构造在什么条件下达到最优 | 定理 8 要求查询在整个曲线乘积上取到最大值。命题 9 在单块情况下去掉了这个要求 |

首题获得结果后，后续工作集中在同一问题的加强和审读。没有转向第二个无关题目。

## 与已有结果的关系

设 $k\ge2$ 固定，$d\to\infty$ 且 $d=o(\log n)$。比较采用完全相同的零阈值正负间隔模型，目标集合遍历全部 $\binom nk$ 个 $k$ 元子集。

- [原论文定理 1.5 和 1.6](https://arxiv.org/pdf/2605.23556#page=6) 给出 $\exp(-\Omega_k(\log n/d))$ 型上界。其二次提升构造用到的原空间维度为 $r=\sqrt{2d}+O(1)$，代入全部子集数后，所给保证是 $\exp(-\Theta_k(\log n/\sqrt d))$ 量级。
- [本稿定理 1 和推论 2](paper.pdf) 给出 $\exp(-\Theta_k(\log n/d))$ 量级。这里相合的是指数中的数量级。固定 $d$ 时，不能由此推出 $n$ 的精确幂次。
- [Wang 等人](https://proceedings.mlr.press/v306/wang26jx.html) 已给出 $2k$ 维精确内积检索构造。[Weller 等人](https://arxiv.org/abs/2508.21038) 研究可返回集合的容量。[Zucchet 等人](https://arxiv.org/pdf/2608.15448#page=32) 讨论了目标集内得分一致时的几何间隔。以上工作分别提供问题背景和相关模型。

## 查重范围

检索覆盖 arXiv 摘要及正文、[aiXiv](https://aixiv.science/)、[aiXiv Online](https://aixiv.online/)、[Hexagon](https://hexagonmath.org/)、GitHub 代码搜索、公开问题页面、学术报告和公开讨论。预印本平台和问题页面以公开索引可检索的内容为限。

| 检索线索 | 核对内容 |
| --- | --- |
| restricted-dimension margin、top-k retrieval、2605.23556、dimension-margin tradeoff | 同一模型的原始界、后续引用、公开证明与复述 |
| quantitative neighborliness、facial distance、thickness、packing exposed simplices | 定量邻接性、凸包面分离、平行体上的体积估计 |
| trigonometric moment curve、Carathéodory orbitope、product distance | [Orbitopes 的推论 5.4](https://arxiv.org/pdf/0911.5436#page=24) 已有单块曲线的邻接性。构造中使用的这项性质属于已有结果 |
| admissible lattice、Frolov cubature、Martinet tower | [Frolov 型格点](https://arxiv.org/abs/1606.00492) 和 [Wengiel 引理 8.6(a)](https://arxiv.org/pdf/2612.14836#page=39) 所述的数域存在定理都是已有工具 |
| sunflower lemma、intersection theorems for systems of sets | [Erdős–Rado 向日葵引理](https://doi.org/10.1112/jlms/s1-35.1.85) 用于处理坐标重合，文中重述了所需的标准证明 |

在上述检索范围内，未找到已经给出本稿完整一般界或曲线乘积受限模型精确阶的论文。此处记录的是检索结果，首创性仍需同行判断。

## 证明审读

以下是撰稿模型对成稿的复核记录，没有独立审稿人参与。

1. **量词与维度。** 物品向量对所有目标共享，查询逐组选择。普通分差的维度用 $D$，零阈值间隔用 $D+1$。向上增加一维时用中点作阈值，回到低维时先取球冠再投影。
2. **从排序到面。** 引理 4 需要 $n\ge D+2k+1$ 来补足查询指标。小于该规模的上界由平凡界吸收。仿射组合里负系数对应的指标必须排除在查询之外。
3. **薄面与常数。** 引理 5 的体积权重不能直接删掉。引理 6 选取使密度最大的子集，证明有足够多的大面，并同时控制坐标变换后的法向量。第 4 节中尺度 $\rho$ 消去，剩下的 $2D/(D-k)\le4$ 保证最终常数与 $D$ 无关。
4. **下界。** 数域次数可以大于块数，先把所有点放入单位立方体，删坐标才不会减小距离乘积。各块的平均用几何平均控制，查询的归一化因子由 Parseval 等式控制。
5. **精确阶的边界。** 定理 8 的重根论证依赖整个乘积上的最大值条件。命题 9 使用交替符号差商，只适用于单条指定曲线。两个结果都没有确定任意点集的精确幂次。

