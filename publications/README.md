# 预印本 · Preprints

[Kezhuo Yang](https://orcid.org/0009-0008-8261-0596) · Shanghai Jiao Tong University

[Xiaobin Ma](https://orcid.org/0009-0009-4551-1916) · South China University of Technology

本目录按论文主题整理第 07–14 轮的研究稿。英文稿按篇独立编号，引用时请以本目录的标题和定理编号为准。[原始轮次](../README.md)保留选题、查重与研究过程。

| 预印本 | 来源轮次 | 正文与源码 |
| --- | --- | --- |
| [有噪比较与多名次选择](noisy-multiselection/) | 7 | [9 页 PDF](noisy-multiselection/paper.pdf) · [LaTeX](noisy-multiselection/paper.tex) |
| [推荐列表的最优自适应采样](adaptive-recommendation/) | 8 | [9 页 PDF](adaptive-recommendation/paper.pdf) · [LaTeX](adaptive-recommendation/paper.tex) |
| [均匀先验下的布朗搜索](brownian-uniform/) | 9 | [7 页 PDF](brownian-uniform/paper.pdf) · [LaTeX](brownian-uniform/paper.tex) |
| [布朗搜索的最优切换与前两名策略的极限](brownian-switching/) | 10、11 | [34 页 PDF](brownian-switching/paper.pdf) · [LaTeX](brownian-switching/paper.tex) |
| [秩约束、加权积分与凸几何](rank-constraints/) | 12、13 | [24 页 PDF](rank-constraints/paper.pdf) · [LaTeX](rank-constraints/paper.tex) |
| [离散对偶 Minkowski 问题与拓扑度](minkowski-degree/) | 13、14 | [12 页 PDF](minkowski-degree/paper.pdf) · [LaTeX](minkowski-degree/paper.tex) |
| [超临界 Minkowski 问题的角向凹性与值域](supercritical-minkowski/) | 13、14 | [22 页 PDF](supercritical-minkowski/paper.pdf) · [LaTeX](supercritical-minkowski/paper.tex) |

## 阅读顺序

- **搜索与推荐**　有噪比较论文研究达到给定误差需要多少次比较。推荐论文研究预算固定时如何分配询问，两篇可独立阅读。
- **布朗搜索**　先读均匀先验下的最优性证明，再读任意先验下的切换规则和高维反例。第二篇的 [三个数值示例脚本](brownian-switching/anc/) 可用 Python 和 SciPy 运行。
- **凸几何**　秩约束篇研究加权积分和奇异权重。拓扑度篇计算方向配置的度。超临界篇用[六解例子](../14-supercritical/six-solutions.svg)说明度为零时的分岔，并研究怎样用小锥上的凹性恢复形状。

## 版本与使用

各目录中的 `paper.tex` 均可由 pdfLaTeX 独立编译。在对应目录运行 `pdflatex paper.tex`，重复编译以解析交叉引用。

这七篇稿件使用 OpenAI Codex 辅助研究和写作，数学论证和文本主要由 AI 生成，部分内容经人工核对和理解，尚未经过独立同行评审或形式化验证。本目录的七篇预印本及随附文件采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。
