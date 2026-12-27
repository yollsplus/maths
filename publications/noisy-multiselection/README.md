# Sharp comparison costs for noisy multiselection

**Kezhuo Yang** · Shanghai Jiao Tong University

**Xiaobin Ma** · South China University of Technology

[PDF · 9 pages](paper.pdf) · [LaTeX](paper.tex) · [预印本目录](../README.md)

## 有噪比较与多名次选择

在每次比较可能独立出错时，同时找出多个指定名次要付出多少代价？本文把代价分为确认局部次序与确定整体分组两部分。

[第 7 轮研究记录](../../07-noisy-selection/research.md)

## Abstract

A comparison of two distinct items is independently reversed with probability $p<1/2$. We determine the leading expected cost of finding $r$ equally spaced ranks up to rank $k$ among $n$ items, with worst-case error $\delta\to0$. For $k\le n/2$ or $r\ge2$ the answer is $n\log(k/\delta)/D+k\log r/C$ to relative error $o(1)$, where $D$ is the divergence between opposite comparisons and $C$ the information capacity of a comparison. The same cost suffices to return every induced rank class. The result includes single selection, unordered and ordered retrieval, and sorting at small error. A conditional independence argument forces local comparisons even when the output consists of a single label. A separate entropy argument charges comparisons crossing rank blocks without charging the local ones again.

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
