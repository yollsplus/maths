# 数学抽卡 · 预印本与研究记录

## 按论文阅读

第 07–14 轮整理为 [7 篇英文预印本](publications/README.md)，共 117 页。布朗搜索分为均匀先验与最优切换两篇，凸几何按秩约束、拓扑度和超临界值域分为三篇。引用时请以整理稿的章节和定理编号为准。

| 预印本 | 来源轮次 | 正文与源码 |
| --- | --- | --- |
| [有噪比较与多名次选择](publications/noisy-multiselection/) | 7 | [9 页 PDF](publications/noisy-multiselection/paper.pdf) · [LaTeX](publications/noisy-multiselection/paper.tex) |
| [推荐列表的最优自适应采样](publications/adaptive-recommendation/) | 8 | [9 页 PDF](publications/adaptive-recommendation/paper.pdf) · [LaTeX](publications/adaptive-recommendation/paper.tex) |
| [均匀先验下的布朗搜索](publications/brownian-uniform/) | 9 | [7 页 PDF](publications/brownian-uniform/paper.pdf) · [LaTeX](publications/brownian-uniform/paper.tex) |
| [布朗搜索的最优切换与前两名策略的极限](publications/brownian-switching/) | 10、11 | [34 页 PDF](publications/brownian-switching/paper.pdf) · [LaTeX](publications/brownian-switching/paper.tex) |
| [秩约束、加权积分与凸几何](publications/rank-constraints/) | 12、13 | [24 页 PDF](publications/rank-constraints/paper.pdf) · [LaTeX](publications/rank-constraints/paper.tex) |
| [离散对偶 Minkowski 问题与拓扑度](publications/minkowski-degree/) | 13、14 | [12 页 PDF](publications/minkowski-degree/paper.pdf) · [LaTeX](publications/minkowski-degree/paper.tex) |
| [超临界 Minkowski 问题的角向凹性与值域](publications/supercritical-minkowski/) | 13、14 | [22 页 PDF](publications/supercritical-minkowski/paper.pdf) · [LaTeX](publications/supercritical-minkowski/paper.tex) |

## 原始研究记录

这里收录十四篇 AI 数学研究稿，涵盖检索、推荐、在线决策、高维概率、凸几何和图论。每轮都有中文导读、英文论文、LaTeX 源码和查重审读记录。所有稿件均待独立同行评审和形式化验证。

[按问题查找](#按问题查找) · [十四轮成果](#十四轮成果) · [英文检索词](#英文检索词)

## 最新研究 · 同一份方向记录，为什么有六个解？

从原点向四周发出射线，把射线到达边界的距离取四次方，记在命中位置的外法向上。只看这份记录，能还原出哪些形状？

![三对法向的质量分别为 0.63、0.185 和 0.185 时的六个中心对称六边形](14-supercritical/six-solutions.svg)

图中的六个多边形给出完全相同的归一化记录。保持三对法向不变，把橙色边对应的质量从 0.63 提到 0.65，剩余质量仍由蓝色和绿色两组平分，中心对称解就从六个变成零个。

第十四轮从这个例子出发，研究超临界对偶与锥弦 Minkowski 问题。稿件给出了适用于任意维数和非零有限正测度的变分充要判据，一般情形需要取极限。

[第十四轮中文导读](14-supercritical/) · [英文论文 PDF，17 页](14-supercritical/paper.pdf) · [六解图](14-supercritical/six-solutions.svg) · [查重与审读](14-supercritical/research.md)

## 按问题查找

- **向量检索**　[01](01-retrieval-margins/) 低维向量能把目标集合和其他物品分开多远？[05](05-angular-retrieval/) 高斯投影后如何分桶，才能改善近邻查询指数？
- **在线决策**　[02](02-online-allocation/) 广告预算分配的竞争比上限在哪里？[06](06-multiple-choice-secretary/) 从随机到达的候选中选出多名优胜者，知道分数比只知道排名多值多少？
- **极值图论**　[03](03-mean-subtree-order/) 哪种树的随机子树平均最大？[04](04-regular-connected-sets/) 哪种正则图拥有最多连通集，节点失效时最优结构如何变化？
- **搜索排序**　[07](07-noisy-selection/) 两两比较会出错时，只找第 $k$ 名、选出前 $k$ 名和给它们排序各要花多少次比较？
- **推荐与主动观测**　[08](08-adaptive-recommendation/) 有固定反馈预算时，下一次该询问哪个候选？[09](09-brownian-search/) 若达到指定置信度就停，怎样观察才能最快找到目标？[10](10-brownian-switching/) 先验不同时，什么时候改观察第二名，什么时候可以合并其余候选？[11](11-brownian-attainment/) 四位置怎样精确决策，更多位置时只看前两名会付出什么代价？
- **高维概率与凸几何**　[12](12-convex-geometry/) 哪些方向数据来自一个凸体，什么时候能唯一还原？重尾分布下，哪些体积不等式仍然成立？[13](13-subspace-concentration/) 给定面朝向和质量，能拼出多少个多面体？ [14](14-supercritical/) 超临界时，任意方向记录能否还原成凸体？为什么同一组法向有时给出六个解，有时无解？

## 十四轮成果

| 轮次 | 方向 | 主要结果 | 稿件 |
| --- | --- | --- | --- |
| 01 | [向量检索的几何极限](01-retrieval-margins/README.md) | 固定 $k$ 时确定低维最优间隔的对数阶 | [PDF](01-retrieval-margins/paper.pdf) · [源码](01-retrieval-margins/paper.tex) · [记录](01-retrieval-margins/research.md) |
| 02 | [在线预算分配](02-online-allocation/README.md) | 竞争比上界低于 0.631373，求出所构造分布下的最优极限 | [PDF](02-online-allocation/paper.pdf) · [源码](02-online-allocation/paper.tex) · [记录](02-online-allocation/research.md) |
| 03 | [树的最大平均子树阶](03-mean-subtree-order/README.md) | Jamison 猜想的充分大规模情形，最大值的周期项和最优叶子位置 | [PDF](03-mean-subtree-order/paper.pdf) · [源码](03-mean-subtree-order/paper.tex) · [记录](03-mean-subtree-order/research.md) |
| 04 | [正则图的连通集与网络可靠性](04-regular-connected-sets/README.md) | 否定普通连通集极值断言，确定一族参数的唯一最优图和可靠性切换点 | [PDF](04-regular-connected-sets/paper.pdf) · [源码](04-regular-connected-sets/paper.tex) · [记录](04-regular-connected-sets/research.md) |
| 05 | [角度近邻检索与球面分区](05-angular-retrieval/README.md) | 给出 Laarhoven 猜想 5 的两条证明，确定固定维度最优查询指数的前两层修正与有效桶数 | [PDF](05-angular-retrieval/paper.pdf) · [源码](05-angular-retrieval/paper.tex) · [记录](05-angular-retrieval/research.md) |
| 06 | [多名额在线选择中的分数与名次](06-multiple-choice-secretary/README.md) | 刻画两种最优损失的首项常数，名次常数为贝塞尔零点除以 $\sqrt{2\pi}$，分数常数至少低 $1/200$ | [PDF](06-multiple-choice-secretary/paper.pdf) · [源码](06-multiple-choice-secretary/paper.tex) · [记录](06-multiple-choice-secretary/research.md) |
| 07 | [有噪比较与多名次检索](07-noisy-selection/README.md) | 确定等距名次选择、无序前缀和有序检索的期望比较次数首项 | [PDF](07-noisy-selection/paper.pdf) · [源码](07-noisy-selection/paper.tex) · [记录](07-noisy-selection/research.md) |
| 08 | [推荐列表的自适应反馈](08-adaptive-recommendation/README.md) | 证明追问列表边界同时优化所有命中门槛，给出离散与连续观测的最优错误指数 | [PDF](08-adaptive-recommendation/paper.pdf) · [源码](08-adaptive-recommendation/paper.tex) · [记录](08-adaptive-recommendation/research.md) |
| 09 | [布朗搜索与最优停止](09-brownian-search/README.md) | 给出均匀先验下追踪领先者的最优性证明，分析已有数值反例并求出时间与正确率的关系 | [PDF](09-brownian-search/paper.pdf) · [源码](09-brownian-search/paper.tex) · [记录](09-brownian-search/research.md) |
| 10 | [任意先验下的布朗搜索与最优切换](10-brownian-switching/README.md) | 给出三位置全解及任意维度高置信度精确策略，求出合并判据与切换门槛的指数尺度 | [PDF](10-brownian-switching/paper.pdf) · [源码](10-brownian-switching/paper.tex) · [记录](10-brownian-switching/research.md) · [切换图](10-brownian-switching/policy-map.svg) |
| 11 | [布朗搜索与第三名的价值](11-brownian-attainment/README.md) | 给出四位置全解与全维低置信度策略，构造观察第三名能严格改进的反例，求出临界赔率的首项和对数修正 | [PDF](11-brownian-attainment/paper.pdf) · [源码](11-brownian-attainment/paper.tex) · [记录](11-brownian-attainment/research.md) · [计算器](11-brownian-attainment/policy.py) |
| 12 | [加权 Minkowski 问题与高维概率](12-convex-geometry/README.md) | 给出对称加权锥体积的充要条件，刻画归一化法向数据的值域与唯一性，证明一类重尾测度的对数 Brunn–Minkowski 不等式，刻画遗传凸性与扭转幂凹性 | [PDF](12-convex-geometry/paper.pdf) · [源码](12-convex-geometry/paper.tex) · [记录](12-convex-geometry/research.md) |
| 13 | [对偶 Minkowski 问题的存在性与多解](13-subspace-concentration/README.md) | 给出非对称一般位置离散数据的全正指数存在证明，补齐子空间集中界，计算成对法向的拓扑度，构造有至少 $2^n-1$ 个解的光滑数据 | [PDF](13-subspace-concentration/paper.pdf) · [源码](13-subspace-concentration/paper.tex) · [记录](13-subspace-concentration/research.md) |
| 14 | [超临界对偶与锥弦 Minkowski 问题](14-supercritical/README.md) | 建立小锥上的对数凹性与重建稳定性，给出变分充要判据，证明二维拓扑度为零时可有六个解，且有解区域非凸 | [PDF](14-supercritical/paper.pdf) · [源码](14-supercritical/paper.tex) · [记录](14-supercritical/research.md) · [六解图](14-supercritical/six-solutions.svg) |

## 英文检索词

| 轮次 | Keywords |
| --- | --- |
| 01 | Top-k retrieval, inner product margins, exposed simplices |
| 02 | Online budgeted allocation, AdWords, competitive ratio |
| 03 | Mean subtree order, Jamison conjecture, extremal trees |
| 04 | Connected vertex sets, regular graphs, node reliability |
| 05 | Angular nearest neighbor search, locality-sensitive hashing (LSH), orthoplex, Laarhoven conjecture |
| 06 | Multiple-choice secretary problem, ordinal vs. cardinal information, Brownian bridge, Bessel zeros |
| 07 | Noisy multiselection, top-k retrieval, noisy sorting, comparison complexity |
| 08 | Adaptive recommendation, controlled sensing, list decoding, support recovery, error exponent |
| 09 | Brownian scanning, follow the leader, Zigangirov, uniform prior, sequential decisions |
| 10 | Brownian scanning, arbitrary prior, optimal switching, follow the runner-up, separate convexity, directional convex envelope |
| 11 | Brownian scanning, four hypotheses, fixed confidence, rank-constrained control, third-ranked observation, switching boundary |
| 12 | Weighted logarithmic Minkowski problem, cone-volume measure, subspace concentration, log-Brunn–Minkowski, weighted marginals, hereditary convexity, heavy tails, torsional rigidity |
| 13 | Discrete dual Minkowski problem, dual curvature measures, subspace concentration, cone chord measures, Brouwer degree, multiplicity, singular weights |
| 14 | Supercritical dual Minkowski problem, chord log-Minkowski problem, angular concavity, bifurcation, Brouwer degree, Euler characteristic, nonconvex range |
