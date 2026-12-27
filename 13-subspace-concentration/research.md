# 第十三轮研究记录 · 2026 年 12 月 27 日

[中文导读](README.md) · [英文论文](paper.pdf) · [LaTeX 源码](paper.tex) · [总索引](../README.md)

## 研究判断

这一轮最值得优先送审的是第 5 节的非对称离散存在定理、第 2 至 3 节的正幂子空间上界和第 6 节的拓扑度公式。三条证明可独立于对数 Brunn–Minkowski 预印本审查。第 7 节直接继承[第十二轮](../12-convex-geometry/)的基与秩方法，给出多重奇异权重的逆定理。

按仓库的分级，本轮是 L6 候选。理由是同一个关于退化时维数与质量的计算，在非对称存在、对称计数和无解构造中分别起作用。衡量这个判断的关键是独立审稿能否确认原题、证明、前人覆盖范围和方法的可迁移性。

## 从已知结果到本稿

| 原始材料 | 本轮处理 |
| --- | --- |
| [Huang、Lutwak、Yang 与 Zhang，2016](https://arxiv.org/pdf/2502.05436#page=35) | 对偶曲率测度及逆问题的定义来源。本文使用 $\mathcal C_w=n\widetilde C_q$。普通非对称测度始终用原始原点，无指数倾斜 |
| [Böröczky、Hegedűs 与 Zhu](https://arxiv.org/abs/1409.7907) | 对数问题已有本质子空间集中条件。定理 6 在 $p=0,q=n$ 处只恢复严格情形 |
| [Monahan，2026，定理 1.2 和 1.3](https://arxiv.org/pdf/2611.13375#page=6) | 已用拓扑度证明特殊排列和一部分平面配置的非对称离散存在性。本文使用平衡面积向量和内部点作为坐标，去掉一般位置内的排列条件，并覆盖满足式 (13) 的部分相关方向配置 |
| [Henk 与 Pollehn，2017，定理 1.7、命题 1.8 和定理 1.11](https://arxiv.org/pdf/1703.10528#page=6) | 已证明 $q\ge n+1$、平面全部 $q>2$ 和一般维数的尖锐性。第 2 至 3 节针对 $n\ge3$ 时留下的 $n<q<n+1$ 区间。还对照了 [Eller 与 Henk，2023](https://arxiv.org/abs/2302.09917) |
| [Lutwak、Xi、Yang 与 Zhang，锥弦测度](https://arxiv.org/pdf/2502.08082#page=6) | 式 (1.19)、(1.20) 确定归一化。本文对 $s>n+1$ 用 $K\times K$ 和 $\lvert x-y\rvert^{s-n-1}$ 证明上界，并给出不充分性与多解结果 |
| [Guo、Xi 与 Zhao，定理 1.2](https://arxiv.org/pdf/2301.07603#page=5) | 一般位置下锥弦问题已有解。第 5.4 节的额外结论针对 $s>n+1$ 时允许线性相关的法向 |
| [Xiong 与 Yang，定理 1.2 和备注 4.2](https://arxiv.org/abs/2608.01912) | 已有 $q>n$ 时两个不同解的结果。本稿用一份光滑数据同时产生至少 $2^n-1$ 个解。$0<p<1$ 的三解构造还使用了 [Tao 的平面反例](https://arxiv.org/abs/2610.09636)中的退化平行四边形机制 |
| [腾讯混元 HYM071](https://github.com/Tencent-Hunyuan/Hyra-results/blob/de9520d7265709935645a509cae7ebba929c6a7d/AI4Science/Results%20of%20benchmark%20HYM140/52%20open%20mathematical%20problems%20solved%20by%20Hy4/HYM071/Solution.md) | 已将 Xiong 与 Yang 的引理 3.3 同 [Liu、Sun 与 Xiong 的等号结果](https://arxiv.org/abs/2610.10152v2)结合，讨论普通偶对偶问题全指数的唯一性。第 8 节末尾只给欧氏权重的另一条严格性证明。它用到了体积不等式，不需要其等号分类 |
| [对称凸体的对偶 Minkowski 问题](https://arxiv.org/abs/1703.06259)与[广义问题的存在性](https://arxiv.org/abs/2404.01962) | 单个满维因子已有存在性结果。定理 8 考虑多个可能交叠的低秩映射、任意像空间范数和等号分解 |
| [OpenAI 对数 Brunn–Minkowski 稿](https://github.com/openai/math/tree/main/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026)与 [Liu、Sun、Xiong 定理 1.1](https://arxiv.org/pdf/2610.10152v2#page=1) | 第 7 节的插值和等号分类以此为外部输入。第 8 节正向范围只使用体积不等式。第 1 至 6 节均不依赖这两个新结果 |

初筛还考察了热核、扭转刚度、第一特征值与弦积分。相关方向已见 [Liu、Lu、Sun 的统一方法](https://arxiv.org/abs/2611.33043)、[Li、Wan、Zhang](https://arxiv.org/abs/2611.34385)、[弦积分与分数周长](https://arxiv.org/abs/2611.36482) 和 [Hu 的方向矩不等式](https://arxiv.org/abs/2612.14125)。这些正向不等式从候选主问题中移出。

检索使用 arXiv、论文正文、[赵一鸣的报告目录](https://github.com/yimingzhaomath/yimingzhaomath.github.io/blob/95e07e0e45c44ef85e1b3a3b046f13aceec360ef/_pages/talks.md)、[Henk 的研究目录](https://page.math.tu-berlin.de/~henk/publications.html)、GitHub、[aiXiv](https://aixiv.online/about/api) 和 [Hexagon](https://hexagonmath.org/api/v1)。关键词包括 discrete dual Minkowski problem、Monahan diamond configuration、general position、Henk Pollehn、subspace concentration、dual curvature measures、dual quermassintegrals、cone chord measure、multiplicity 和 degree。GitHub 补查了 1703.10528、2611.13375 和英文题名，找到 HYM071。aiXiv 的相关匹配主要是平面对偶拟均体积不等式，Hexagon 对本轮组合词未返回直接匹配。没有找到与定理 6、7 同范围的公开证明，优先权仍待同行核对。

## 证明复核路线

1. **先读引理 3。** 这是避开 $0<q-n<1$ 时幂函数缺少凸性的关键。平面证明中，若水平截线为 $[a,b]$ 且 $a+b>0$，在 $y<H$ 时用 $-a\in(0,b)$ 得到 $f(-a)>y$，从而 $f(a)=y$。高维时按通过中心端点的支撑平面选投影方向，分层后的中心半弦长才不会超过原值。高维端点计数用截面的最大厚度控制。
2. **再读引理 5 和定理 7。** 先固定法向再令宽度趋零。按每个消失方向自己的宽度伸缩，极限积分不依赖这些坐标，因此每个消失方向对贡献一份变化率，双积分则贡献两份。度公式中使用第 $n$ 小宽度固定为 1，边界处允许冗余约束。局部导数的方向一致才能从原像数得到度。排除临界质量，度给出的数量下界针对几乎处处目标。
3. **单独复查定理 6。** 第一次连续变形以普通面面积向量 $a$ 和一个内部点为参数，起始映射的逆来自严格凹极大化。面积固定也可能发生有界压扁，证明中保留这一情形。第二次连续变形同时改变 $p,q$。压扁到余维 $d$ 时，若极限 $q_*>d$，边界和体积分有相同的低维积分因子。$q_*\le d$ 时用 Fatou 得到发散。原点移到边界而凸体仍满维时，消失面的估计需要 $1-p>0$ 和 $q-p>0$。
4. **核实多解是同一份数据。** 先选有限多个比较盒，再以同一份光滑正密度逼近坐标轴数据。宽窄两组相等时有一致上界，由此各极大点处的次序约束都不活跃。对称群平均把变分方程恢复到任意偶测试函数，再用缩放统一总质量。
5. **定理 8 的存在性与等号分开。** 逐个子空间检查所有完全落在其中的行空间，紧性用最小成本基的累计秩公式。支撑张成必须单列。等号时多个层变量的分布只能整体平移，普通体积等号给出直和分解，独立对称因子的期望范数迫使同一映射涉及的各块按相同倍数伸缩。

## 尚未结清的部分

- 非对称定理的方向集合固定且有限。任意非离散数据的逼近还须控制方向同时退化。
- 超临界区间内，完整的必要充分条件仍开放。度为零的区域不能整体判定无解。
- $2^n-1$ 是按固定坐标统计的下界。把全等凸体合并后还剩多少种形状，需要另行分析。

稿件由 AI 生成，完成内部数学审读、LaTeX 编译和逐页版面检查。未做独立同行评审、形式化或公开上传。
