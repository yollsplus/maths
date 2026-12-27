# 数学抽卡 · 六轮研究索引

这里收录六篇围绕检索、在线决策和图论的 AI 数学研究稿。点击方向名称可读中文导读，每轮另附英文论文、LaTeX 源码和查重审读记录。所有结论均待独立同行评审和形式化验证。

## 按问题查找

- **向量检索**　[01](01-retrieval-margins/) 低维向量能把目标集合和其他物品分开多远？[05](05-angular-retrieval/) 高斯投影后如何分桶，才能改善近邻查询指数？
- **在线决策**　[02](02-online-allocation/) 广告预算分配的竞争比上限在哪里？[06](06-multiple-choice-secretary/) 从随机到达的候选中选出多名优胜者，知道分数比只知道排名多值多少？
- **极值图论**　[03](03-mean-subtree-order/) 哪种树的随机子树平均最大？[04](04-regular-connected-sets/) 哪种正则图拥有最多连通集，节点失效时最优结构如何变化？

## 六轮成果

| 轮次 | 方向 | 主要结果 | 稿件 |
| --- | --- | --- | --- |
| 01 | [向量检索的几何极限](01-retrieval-margins/README.md) | 固定 $k$ 时确定低维最优间隔的对数阶 | [PDF](01-retrieval-margins/paper.pdf) · [源码](01-retrieval-margins/paper.tex) · [记录](01-retrieval-margins/research.md) |
| 02 | [在线预算分配](02-online-allocation/README.md) | 竞争比上界低于 0.631373，求出所构造分布下的最优极限 | [PDF](02-online-allocation/paper.pdf) · [源码](02-online-allocation/paper.tex) · [记录](02-online-allocation/research.md) |
| 03 | [树的最大平均子树阶](03-mean-subtree-order/README.md) | Jamison 猜想的充分大规模情形，最大值的周期项和最优叶子位置 | [PDF](03-mean-subtree-order/paper.pdf) · [源码](03-mean-subtree-order/paper.tex) · [记录](03-mean-subtree-order/research.md) |
| 04 | [正则图的连通集与网络可靠性](04-regular-connected-sets/README.md) | 否定普通连通集极值断言，确定一族参数的唯一最优图和可靠性切换点 | [PDF](04-regular-connected-sets/paper.pdf) · [源码](04-regular-connected-sets/paper.tex) · [记录](04-regular-connected-sets/research.md) |
| 05 | [角度近邻检索与球面分区](05-angular-retrieval/README.md) | 给出 Laarhoven 猜想 5 的两条证明，确定固定维度最优查询指数的前两层修正与有效桶数 | [PDF](05-angular-retrieval/paper.pdf) · [源码](05-angular-retrieval/paper.tex) · [记录](05-angular-retrieval/research.md) |
| 06 | [多名额在线选择中的分数与名次](06-multiple-choice-secretary/README.md) | 刻画两种最优损失的首项常数，名次常数为贝塞尔零点除以 $\sqrt{2\pi}$，分数常数至少低 $1/200$ | [PDF](06-multiple-choice-secretary/paper.pdf) · [源码](06-multiple-choice-secretary/paper.tex) · [记录](06-multiple-choice-secretary/research.md) |

## 英文检索词

| 轮次 | Keywords |
| --- | --- |
| 01 | Top-k retrieval, inner product margins, exposed simplices |
| 02 | Online budgeted allocation, AdWords, competitive ratio |
| 03 | Mean subtree order, Jamison conjecture, extremal trees |
| 04 | Connected vertex sets, regular graphs, node reliability |
| 05 | Angular nearest neighbor search, locality-sensitive hashing (LSH), orthoplex, Laarhoven conjecture |
| 06 | Multiple-choice secretary problem, ordinal vs. cardinal information, Brownian bridge, Bessel zeros |
