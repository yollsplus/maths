# 第十二轮研究记录 · 2026 年 12 月 27 日

[中文导读](README.md) · [英文论文](paper.pdf) · [源码](paper.tex) · [总索引](../README.md)

## 研究判断

这一轮集中在高维概率与凸几何。按本仓库对 L6 的设想，核心目标是提出能跨问题使用的方法，并从公开问题中检验它。最值得独立复核的是定理 1、5、6、10、11 组成的推导，以及定理 12 的薄圆柱论证。本轮按 **L6 候选** 收录。能否成为公认的新方法，取决于独立复核、相关工作的优先权和其他问题上的应用。

这里有两类不同的权重。定理 1 给每个法向上的锥体积乘一个支撑距离函数。定理 10 和 11 先在空间中固定一个概率密度，再考察边界的变化。两者共同使用的量是方向落入子空间后能承担的总变化率。

## 选题与转向

| 查到的方向 | 判断和处理 |
| --- | --- |
| [KLS 猜想](https://arxiv.org/abs/2610.05474)与 [Dar 猜想](https://arxiv.org/abs/2612.29265) | 已有公开证明稿，移出候选 |
| [对数 Brunn–Minkowski 猜想](https://github.com/openai/math/tree/main/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026)与[质心版](https://arxiv.org/abs/2610.10152v2) | 已有公开证明稿。将其作为输入，转向哪些加权性质能传递，以及从测度反推几何对象的问题 |
| [Lily Liu 的式 (8)](https://arxiv.org/pdf/2612.35315v1#page=4) | 原文给出两组充分条件。三维轴向数据表明每个子空间各自的已知必要界可以全部满足，同时没有解。改为比较一对嵌套子空间，进而处理等号与平台 |
| [Cordero-Erausquin 与 Eskenazis 的问题 19](https://arxiv.org/pdf/2506.16941v1#page=27) | 负幂边际可由维数 Brunn–Minkowski 推出，也能反推。单独看它是已有几何不等式的推论。更进一步的问题是能把背景测度放宽到哪里，由此发展出定理 5 和 6 |
| [同文问题 15](https://arxiv.org/pdf/2506.16941v1#page=24) | 固定欧氏度量后，薄圆柱能直接读出势函数梯度的横向分量。这个反向推导给出旋转不变性的完整刻画 |
| [同文问题 18](https://arxiv.org/pdf/2506.16941v1#page=26) | [Marín Sola 与 Salerno](https://arxiv.org/pdf/2603.19164#page=3)已否定原问题。[Nguyen 与 Stancu](https://arxiv.org/abs/2608.29941)研究另一方向的不等式。改为分类所有光滑正偶对数凹密度及可行幂次 |

## 文献边界与检索

- [Böröczky、Lutwak、Yang 与 Zhang](https://arxiv.org/abs/2502.05430) 给出经典偶锥体积测度的子空间集中判据。正文定理 1 在常权重时回到这个结果。引理 3 对非对称凸体使用指数倾斜使质心归零。
- [Liu、Sun 与 Xiong 的第 3 节](https://arxiv.org/pdf/2610.10152v2#page=20) 给出在指数倾斜参数上先取极小后的对数凹性。正文定理 2 和定理 5 的单边版本依赖这一结论。一般非对称问题若仍用普通体积，倾斜就改变了要解的方程。
- [Lily Liu 的定理 1.1 和 1.2](https://arxiv.org/pdf/2612.35315v1#page=5)分别使用改进的加权充分界和经典严格界。该文[文献 39](https://arxiv.org/pdf/2612.35315v1#page=25)列出 Liu 与 Narayanan 准备中的手稿 *Subspace concentration conditions of geometric measures on convex bodies*。原文把逐个子空间的必要界归于这份手稿。未找到可逐页对照的公开全文，双子空间判据的优先权仍需留意。
- [Langharst、Jiaqian Liu 与 Tang，定理 1.4](https://arxiv.org/pdf/2407.20064v4#page=5)处理旋转不变权重下的定质量存在问题，零次情形带严格子空间条件。本稿在第 8 节所列背景下放宽到任意张成全空间的偶概率数据，用严格插值给出唯一性，并以一元函数描述未归一化方程的全部解。
- [Cordero-Erausquin 与 Eskenazis，定义 8 和命题 9](https://arxiv.org/pdf/2506.16941v1#page=15) 提供遗传凸性的定义和径向情形的充分性。问题编号统一依 arXiv v1。[Kolesnikov 与 Ulivelli，第 3.2 节](https://arxiv.org/pdf/2610.21669#page=11)的各向异性高斯现象涉及另一条方差不等式。本稿在任意偶对数凹限制测度上检验积分不等式。另对照了[维数 Brunn–Minkowski 与 B 性质的联系](https://arxiv.org/abs/2602.23350)及[泛函周长和维数不等式](https://arxiv.org/abs/2605.02747)。
- [Borell 的经典扭转结果及原问题背景](https://arxiv.org/pdf/2506.16941v1#page=26)给出常密度方向。定理 14 先对扭转刚度用变分下界，再通过定理 9 把函数的联合凹性转回积分凹性。原问题的高斯反例不计为本轮新发现。

检索覆盖 arXiv、论文正文、作者公开稿、公开问题和报告资料、GitHub 代码索引、[aiXiv](https://aixiv.online/about/api) 和 [Hexagon](https://hexagonmath.org/api/v1)。重点组合词包括 weighted logarithmic Minkowski problem、weighted cone-volume measure、subspace concentration、optimized exponential tilt、hereditary convexity、negative power marginal、Gaussian Minkowski problem multiplicity、Gaussian torsional rigidity 和 Brunn–Minkowski convex measures。GitHub 补查了论文编号 2506.16941、2612.35315 和相关词，见到论文目录、预印本镜像及其他几何问题。aiXiv 和 Hexagon 未定位到与核心命题相同的证明。检索结果不能确定全球首证。

## 证明审读

| 需要核对之处 | 审读结论 |
| --- | --- |
| 定理 1 的归一化 | 先解单位体积下的乘子方程。最后恢复总量时，线性缩放取 $n$ 次根。若 $A=B$ 且权重非常数，则两个极值空间必须嵌套，端点必须在有限位置取到。中间因子单独解固定乘子问题 |
| 定理 2 的紧性 | 普通内接椭球无法直接控制任意远的单侧尖端。改用对称核的 John 椭球和极体选出的单侧半空间控制优化积分，再用法向正张成排除逃逸 |
| 定理 5 的必要方向 | 允许每条约束各自乘任意正常数，这样才能单独放松非基约束。若只观察某一组固定宽度，论文没有声称逐基条件必要 |
| 定理 6 和命题 7 | 二阶导数对所有仿射截距取上界，一组基中同一个因子最多出现 $d$ 次。逆向障碍只针对统一的标量换元。区间 $d<\beta<\beta_d$ 的一般积分不等式仍有空间 |
| 定理 9 的负幂 | 一维分层后，凹性参数的倒数从 $-(\beta+1-n)$ 变为 $-(\beta-n)$。逆命题取只依赖插值变量的仿射函数，端点值分别为两端质量的 $1/n$ 次方 |
| 定理 10 的存在与唯一性 | 值域用混合表示、投影密度界和紧性得到。由唯一性反推插值时，只有中间体的正则边界法向需要取到支撑上界。正文补了这一点，并给出连续密度情形的直接变分证明。相隔多个尺度的 $k$ 个高斯混合给出至少 $2k-1$ 个立方体原像 |
| 定理 11 的严格性 | 对严格凸势作正负两个方向的连续紧支撑扰动，再取下凸包络。支撑超平面在接触点之外有严格间隙，故一阶变化保留。由此去掉了最初要求的正定 Hessian 假设。小于临界值时只证明至少两解，未假定剖面单峰 |
| 定理 12 与命题 13 | 固定长度先令圆柱变细，再令长度趋于无穷。混合二阶导数在能量里出现两次。对一阶微扰取正负号迫使所有横向梯度消失。与维数相关的常数也无法修复任意坐标下的弱化版本 |
| 定理 14 | 将势函数不变的方向分出来，在剩余方向上利用指数尾。两个比较域使用相同的第二半径，待比较完成再让它随第一半径增大，因此无限总质量的情形也适用 |

论文由 AI 生成并完成内部推导复查，未做独立同行评审或形式化。公开预印本中的主要输入按其明示结论使用。
