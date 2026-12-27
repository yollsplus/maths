# 第八轮研究记录 · 2026 年 12 月 27 日

[中文导读](README.md) · [论文](paper.pdf) · [源码](paper.tex) · [回到总索引](../README.md)

## 选题与止损

从固定预算下“下一个反馈该花在哪个物品上”切入。L5 选题目标是处理整个自适应策略类，确定有限预算的最优动作和长期失败概率的精确指数。

| 线索 | 判断 |
| --- | --- |
| 最佳臂识别的 gap-entropy 猜想 | [已有肯定解答稿](https://arxiv.org/abs/2609.10529)，退出 |
| 高斯最佳臂识别与知道实例的静态分配相比损失多少 | 得到对数级思路后发现[公开仓库](https://github.com/andotheror/universal-best-arm-identification)和[相关新稿](https://arxiv.org/abs/2610.22051)，退出 |
| 一般主动多假设检验 | 不同动作的观测分布任意，最后一步最优动作会依赖整套分布。转向推荐列表的成员查询 |
| 多相关项、有限列表、多个命中门槛 | 单步只动一格，当前边界在交换询问顺序后仍可使用。保留，并进一步求出离散及连续模型的错误指数 |

## 交叉查重与贡献范围

1. [Nitinawarat、Atia 与 Veeravalli，第 V 节](https://arxiv.org/pdf/1205.0858#page=6)的三位置例子对应 $K=3,m=r=\ell=1$。式 (26) 的可达指数与本稿的 $c(1/3)$ 相同。该例的最优性在反馈编码文献已有结果，不能仅凭原文中的上下界间隙声称首次解决。
2. 单目标等价于带反馈的二元对称信道上每次单独询问一条消息。三个消息时，交换输出的名字后所有非平凡的二分都属于这种询问。[Mergen 的公开稿](https://www.gokhanmergen.com/agentic-information-theory/papers/bsc-feedback-singleton.html)及[预览第 3、6 页](https://www.gokhanmergen.com/agentic-information-theory/papers/bsc-feedback-singleton.pdf#page=3)明确包含单目标选一、删一、任意先验、交换论证与更精细的概率前因子。已将这两个端点列为先行结果。
3. [Vijayan](https://arxiv.org/abs/2504.19014)及 [Vijayan 与 Mandal](https://arxiv.org/abs/2610.36657)研究一般主动检验的微分博弈和偏微分方程界。本稿依赖对称信道、可重复观测与列表命中效用。
4. [Doerks、Ekström 与 Tolonen-Weckström，定理 8.2、注记 8.3](https://arxiv.org/pdf/2612.07553#page=27)已给出布朗观测固定截止时间、单目标选一的最优性。第 6 节用离散极限重新推出该特例，随后把对象扩展到有权子集、不同长度列表和全部命中门槛。
5. 查询 arXiv、报告、问题页及公开解答时使用 controlled sensing、causal exponent、active hypothesis testing、singleton queries、BSC feedback、list decoding、Brownian scanning、follow the runner-up 等组合。补查 [aiXiv](https://aixiv.online/about/api) 和 [Hexagon](https://hexagonmath.org/api/v1) 的 controlled sensing、active hypothesis testing、follow the leader，在 GitHub 代码索引检索 Nitinawarat、optimal exponent、controlled sensing 的组合。

本轮未查到把多项相关、任意列表长度、所有单调命中效用统一起来，并给出三种情形的精确错误指数的同题证明。此处最强的主张是定理 1、2、8 与推论 10 的一般情形。

## 数学审读

| 位置 | 最需要检查的地方 |
| --- | --- |
| 定理 1 | 得分严格不同时，一次更新可以追平，无法越过。得分相同时用置换对称性。归纳分别固定第 $r$ 与第 $r+1$ 名，推出两者都最优，允许历史依赖的切换 |
| 推论 3 | 任意初始权重破坏格点结构。单目标下每棵策略树对先验权重线性，可在有序多面体顶点上比较。多个目标的乘积权重只在连续极限里推广到任意正权重 |
| 式 (4) | 最坏风险等于均匀先验的贝叶斯风险要用随机重编号。失败集合中最重一项与总和相差至多 $\binom{K}{m}$ 倍，取极限时 $K$ 固定 |
| 引理 5、式 (6) | 不能把观测后选出的有利区间当成事先给定的区间。把上组得分按高度切段，再对全部不超过 $O(\sqrt T)$ 段的确定区间族求和，指数成本为 $o(T)$ |
| 式 (7) | 正漂移用第 $r+1$ 名，负漂移用第 $r$ 名，零漂移让每个标签的得分成为鞅。更换策略成立的依据是它们在每个有限预算下的风险相同 |
| 命题 7 | 非自适应计划也可随机。先固定计划，挑总次数最少的两个候选，再利用均匀先验把二元检验下界平均回去 |
| 定理 8 | 弱极限可能把时间分给并列的候选。两条得分之差的占用时间公式排除在并列集上分配时长。再用确定分段的动态规划和可预测过程逼近，比较所有可用策略 |
| 推论 10 | 连续时间不能直接沿用离散区间计数。先限制终值和每个单位区间的振幅，再把区间端点向下取整。补集概率在真实分布下单独控制 |

**内部判断**　这篇最适合继续研究不对称反馈和随候选数增长的错误指数。当前定理不覆盖这两种扩展。9 页英文稿由同一助手推导和回读，未独立审稿、形式化或对外发布。
