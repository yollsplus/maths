# Optimal switching in Brownian search: convex envelopes, free boundaries and the limits of top-two policies

**Kezhuo Yang** · Shanghai Jiao Tong University

**Xiaobin Ma** · South China University of Technology

[PDF · 34 pages](paper.pdf) · [LaTeX](paper.tex) · [预印本目录](../README.md)

## 布朗搜索的最优切换与前两名策略的极限

给出三、四位置的精确策略，刻画合并条件与高维临界赔率。某些高维先验下，先看第三名可以改进所有仅看前两名的策略。五个及以上位置的一般精确达到性仍待解决。

[第 10 轮研究记录](../../10-brownian-switching/research.md) · [第 11 轮研究记录](../../11-brownian-attainment/research.md)

## 数值示例

安装 SciPy 后，可从本目录分别运行以下命令。

- `python anc/examples.py` 计算三位置文献算例。
- `python anc/policy.py` 计算定理 4 的四位置策略与均值。
- `python anc/corner.py` 复现第 9 节第三名方向的曲率计算。

## Abstract

A searcher observes one Brownian channel at a time until a posterior probability reaches a prescribed confidence. Exactly one channel has positive drift. We express the minimum mean time as a separately convex envelope and give a finite approximation with two-sided bounds and implementable policies. For three and four channels we derive exact switching rules for every prior and confidence level. We characterize when pooling preserves the value and give exact policies in high- and low-confidence ranges in arbitrary dimension. In growing dimension, a policy that starts on the strict third channel can beat every policy confined to the current top two. The supremum of the confidence odds for which some prior requires leaving the top two is $c_*(n+4\log n)+O(1)$, where $(2-c_*)^3=27c_*$ and $0<c_*<1$. The transition is controlled by the curvature of a moving switching boundary.

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
