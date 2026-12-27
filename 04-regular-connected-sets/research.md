# 第四轮研究记录 · 2026 年 12 月 27 日

[论文](paper.pdf) · [中文导读](README.md) · [返回索引](../README.md)

## 选题记录

本轮先筛选有明确文献出处的猜想，优先保留能覆盖原问题全部量词的解答。直接查 GitHub 代码比只看网页索引多找到了几份关键证明。

| 题目 | 决定 |
| --- | --- |
| [Arnosti、Simon 的动态匹配猜想](https://arxiv.org/pdf/2507.04551) | 想到移除仍在等待的对象，再用泊松过程的积分公式。查到[四位作者的后续稿](https://arxiv.org/pdf/2610.12991)已经使用这一性质，停止 |
| [Arnosti、Ma 的售罄概率猜想](https://arxiv.org/pdf/2108.12893) | [Evidence Press 的单阈值论文](https://evidencepress.org/releases/finite-market-single-threshold-prophet/)已宣布证明，停止 |
| [幂次完成成本的局部到全局猜想](https://arxiv.org/pdf/1304.6188) | 已推导解法并写成初稿。用原文编号在 GitHub 全站搜索，找到 [Yongxian Zhang 的证明](https://github.com/mxym/math/blob/3b62e5d6105efbe1318305912f68d3bb8d1fe9d7/research/local-global-power-scheduling/PROOF.md)等同题工作。撤出本轮成果 |
| [Vince 的连通集密度猜想](https://arxiv.org/abs/2612.30373) | 下界和相关上界已有解答，停止 |
| [正则图中的普通连通集计数](https://doi.org/10.37236/12625) | 发现已有连通支配集反例。分开核对三个断言，选取普通连通集，再研究精确最优图和节点可靠性 |

## 原题与已有工作

原论文为 Stijn Cambie、Jan Goedgebeur、Jorik Jooken 合著的 [The Maximum Number of Connected Sets in Regular Graphs](https://backoffice.biblio.ugent.be/download/01JX2G6ASWTTEB9GFGK6D20HRY/01JX2G88SZZ8SQGXB6DR6J7E85)。期刊版第 3 页为猜想 1，[arXiv 版](https://arxiv.org/pdf/2311.00075)为猜想 1.1。设置 $m=n-d$。作者预测最大化下列三个数量时，补图可由若干个 $K_m$ 和一个顶点数少于 $2m$ 的剩余图构成。三种数量允许各自有不同的剩余图。

| 对象 | 本轮如何处理 |
| --- | --- |
| 独立集 $i(G)$ | 未研究此断言 |
| 普通连通集 $N(G)$ | 第 9 页给出 18 个顶点的独立计数反例，定理 1 推广到两个无限族。反例也排除了“至少有一个最优图满足预测”的较弱版本 |
| 连通支配集 $N_{\rm dom}(G)$ | [Matt Gaiser 的 12 点构造及公开证明](https://github.com/lefttosolve2/open-math-agents/blob/85765e4530e873730bf19542dcf8a051899dca12/proofs/arxiv-2311.00075.lean)已否定这项，因此整个合取命题已有反驳。[证明档案](https://github.com/oneski/left-to-solve-dossiers/blob/de2ed6084d41cd1f4c9ffbef023472f196b83e83/dossiers/arxiv-2311.00075.md)也明确了所用的计数对象 |

奇数族的构造受已有 12 点图启发。该图的普通连通集数量为 $63^2+18=3987$，超过原猜想分组所能达到的 $31\cdot127+5+43=3985$。本稿把 18 点偶数例子作为主示例，使用不同的分块内部结构和一条缺失的跨块边。

同一篇论文的 Moore 图猜想已有[另一个 GitHub 反例](https://github.com/mxym/math/blob/cc258a4f876ac10a7714dcfbf5b8183433e0068c/research/regular-connected-sets-moore/README.md)。本稿不研究该猜想。

## 查重范围

- 在 arXiv、期刊主页和论文全文核对 $N(G)$ 的定义、参数范围、三个断言及作者的小规模实验范围。
- 以论文 DOI 查询 OpenAlex 和 Semantic Scholar，两套引文索引分别返回 9 条和 8 条引用记录。按题目及检索到的摘要筛选关联工作。
- 用 [Hexagon 公开接口](https://hexagonmath.org/api/v1)、[aiXiv 检索接口](https://aixiv.online/about/api)、网页搜索及 GitHub 全站代码索引交叉查找。关键词包括 “2311.00075”、 “10.37236/12625”、 “Cambie Goedgebeur Jooken”、 “connected vertex sets”、 “regular graph complement”、 “Gaiser”、 “node reliability” 和 “3987”。
- 查看 Left to Solve 公开题目陈述、证明文件和证明档案，核对公开解决声明针对哪一个分项。另查阅 [Brown、Mol 的节点可靠性模型](https://arxiv.org/abs/1703.10573)和[固定点边数的早期节点可靠性研究](https://www.mit.edu/~jaillet/general/networks-pj-94.pdf)，区分顶点失效和边失效。

截至本轮查阅，未找到针对普通连通集断言的同题反例稿，也未找到对 $n=q(n-d)+2$ 给出本文唯一性、定量差距或可靠性切换公式的先行证明。检索结果只能说明公开可查的范围。特别应当保留对 12 点构造的署名。

## 证明与审读

以下为同一助手对成稿所做的数学回读。

| 位置 | 关键问题与复核结果 |
| --- | --- |
| 引理 5、附录 | 偶数构造里跨两组却不连通的集合必须包含两个中心。两侧各自可选 $m-2$ 个点，中心对只能算一次，所以加权项是 $2z^2(1+z)^{m-2}-z^2$。18 点例子用两种计数都得到 261,024 |
| 引理 6 | 含多个孤立点的集合按中心数倒数分摊，避免重计。对闭邻域相同的大类，先指定外邻点，再按被选中的类内顶点数求期望，得到统一正差距。因此可先去掉任意多的完整分量，剩余规模和 $m$ 的比值有界 |
| 引理 7、8 | 先控制相距很远的闭邻域数量，再用类内中心重数给每个增长类计入至少 $(1-o(1))(1+z)^m$ 的权重。极限矩阵中任何非平凡分量至少需要四类，导致预算矛盾 |
| 引理 9、10 | 单个例外点在 $p=1/2$ 且 $m$ 为偶数时可能正好耗尽余量。利用其与第二个大类之间仍有邻接，补出另一族未计入的集合，排除等号 |
| 定理 3 | 若有第二条跨组补图边，取一个新端点。它的集合族即使与第一条边共享端点，仍能增加至少 $(p^2-p^3-o(1))(1+z)^m$ 的权重 |
| 定理 4 | 初步推广曾把所有正保留概率当作同一最优图。回读发现偶数情形必须保留一个大小为 $m+2$ 的分块作为竞争者。精确比较式（10）的主项为 $(1+z)^2-2$，由此得到切换点及其首个修正项。定理只覆盖固定 $p_0>0$ 至 $1/2$ |

**交付范围**　普通连通集断言的否定已经由有限反例完成。更强的唯一性与切换定理使用子列论证，未给出有效的最小起始规模。已生成和逐页审阅 9 页 PDF。尚无独立评审，未形式化。
