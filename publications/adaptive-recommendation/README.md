# Optimal adaptive sampling for a recommendation list

**Kezhuo Yang** · Shanghai Jiao Tong University

**Xiaobin Ma** · South China University of Technology

[PDF · 9 pages](paper.pdf) · [LaTeX](paper.tex) · [预印本目录](../README.md)

## 推荐列表的最优自适应采样

固定反馈预算下，追问第 $r$ 或第 $r+1$ 名就能同时优化不同命中门槛。连续观测部分要求在指定时刻交卷。

[第 8 轮研究记录](../../08-adaptive-recommendation/research.md)

## Abstract

A pool of $K$ items has an unknown relevant subset. Each query reveals one membership bit with an independent symmetric error. After $T$ queries the learner recommends $r$ items. Under an exchangeable prior a single rule simultaneously maximizes every upper tail of the hit count at every finite budget. Query either rank $r$ or rank $r+1$ by signed feedback count, and recommend the top $r$. The rule is also minimax after random relabeling. For a fixed number $m$ of relevant items we determine the exact optimal error exponent for every nontrivial hit threshold. The formula has three regimes. It includes the known three-message feedback exponent and gives a strict gain over every nonadaptive design for exact support recovery whenever $K>2$. We also derive an optimal policy and exponent for Brownian observations at a deterministic deadline, allowing heterogeneous prior weights for the policy theorem.

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
