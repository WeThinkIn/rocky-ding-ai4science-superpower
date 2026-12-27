<!-- Generated from catalog.json with tools/build.py. See CONTRIBUTING.md. -->

[![Rocky Ding’s AI4Science Superpower](docs/assets/banner.svg)](https://wethinkin.github.io/rocky-ding-ai4science-superpower/zh/)

[English](README.md) · [研究平台](https://wethinkin.github.io/rocky-ding-ai4science-superpower/zh/) · [审议来源](REVIEWS.md) · [Lean 复核](verification/README.md) · [提出问题](https://github.com/WeThinkIn/rocky-ding-ai4science-superpower/issues/new)

Rocky Ding 带领团队自主研发多个 AI Agent 集群，致力于拓展数学、物理与人工智能的研究边界。智能体根据每轮计算、数学审阅和形式化验证的结果，调整下一轮的研究计划、任务分工与推理策略。在一次次推导、检验与修正中，集群持续自我迭代与进化。

**欢迎复现证明、质疑假设、提出新问题，和我们一起走向通用人工智能（AGI）。**

## 从科学问题到可复现的研究成果

1. **任务规划与文献梳理**<br>
   研究类智能体梳理原始文献，厘清已有结论及其适用条件，再将待解问题拆分为子任务，安排研究顺序。
2. **数学计算与证明推导**<br>
   智能体从数值计算与符号推演中提炼规律，构造公式，推导关键引理，并据此完成证明。
3. **实例测试与数学审阅**<br>
   智能体用典型实例和边界情形检验公式，逐步审查论证。形式化智能体将证明写成 Lean 4 代码，交由内核检查。
4. **论文编写与成果交付**<br>
   研究类智能体撰写论文，并交付证明源码、复现说明和验证报告，方便读者独立复核。

## 大模型同行审议

| 研究成果 | GPT-6.3-Astra | Kimi K3 |
| --- | :---: | :---: |
| [Hoffman 矩阵切换](https://github.com/WeThinkIn/hoffman-switching-lean4) | [✅ 通过](REVIEWS.md#hoffman) | [✅ 通过](REVIEWS.md#hoffman) |
| [算术 Theta 级数](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar) | [✅ 通过](REVIEWS.md#theta) | [✅ 通过](REVIEWS.md#theta) |

勾选表示相应模型的审议已通过。Rocky Ding 确认了本地审议结果，详细记录保留在本地。模型审议、Lean 内核检查和期刊同行评审是三个独立环节。

## 数学

### [Hoffman 符号矩阵特征值猜想](https://github.com/WeThinkIn/hoffman-switching-lean4)

**谱图论与矩阵分析** · [Zenodo 预印本](https://doi.org/10.5281/zenodo.25594660) · 2026-12-24

*对称符号矩阵加上全一矩阵后，第 i 大特征值可能增大。能否在相加前同时翻转某些行及对应列的符号，控制这个特征值？*

对任意正整数 i，总能找到一种切换，使新的第 i 大特征值只受 i 和原第 i 大特征值控制。这个上界与矩阵阶数无关，允许对角元任取正负号，还可取为在非正半轴上恒为零的非减函数。

$$
\min_D \lambda_i(DRD+J_n) = \min_{s\in\lbrace -1,1\rbrace^n} \lambda_i(R+ss^{\mathsf T}) \le F_i(\lambda_i(R)).
$$

这里 R 是对称符号矩阵，D 是对角符号矩阵，Jₙ 为全一矩阵，s 是符号向量。特征值按重数从大到小排列。

一个确定性算法还能用同一次切换为所有指标同时给出显式上界。它无须在每个指标上都达到最小值，五环算例展示了两者的差别。

**Lean 4.33.1** · [`HoffmanReview.hoffman`](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/Review/Lean/ReviewStatement.lean#L136-L146)

78 个模块、60 项原始签名检查和 150 份定理公理报告。验证还在全新的 Lean 内核环境中重放声明。把 Lean 陈述中的阈值 t 取为原第 i 大特征值 x，即得到 Alan J. Hoffman 在 1974 年国际数学家大会上提出的第 6 个问题中的不等式。论文附录 C 的单独枚举不在 Lean 证明范围内。

[原始陈述](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/HoffmanRoots.lean#L38-L96) · [全部指标的同时控制](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/Review/Lean/ReviewUniform.lean#L80-L89) · [数学导读](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/Review/REVIEW_GUIDE.zh-CN.md) · [复现方法](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/REPRODUCE.md) · [项目验证报告](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/verification/ReleaseBuild.json) · [交互算例](https://wethinkin.github.io/rocky-ding-ai4science-superpower/zh/#demo-hoffman)

### [格的 Theta 级数之间的线性关系](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar)

**数论与算术几何** · [Zenodo 预印本](https://doi.org/10.5281/zenodo.23938214) · 2026-11-04

*只看有限个系数，能否判定无穷 Theta 级数之间的全部复线性关系？*

对同秩正定偶整格的任意非空有限族，证明给出了显式截断界。达到该界后，有限有理系数矩阵在复数域上的核恰好等于完整形式级数所定义的线性映射的核。

$$
\ker \Theta_A = \ker\bigl(M_B(A) \otimes_{\mathbb Q} \mathbb C\bigr) \qquad (B \ge B_0(A)).
$$

映射 Θ 把权向量映到相应的 Theta 级数线性组合。矩阵的每一列给出一个级数从 0 次至 B 次的系数。

构造还给出了复关系空间的一组由有理向量组成的基，并从输入级数中选出像空间的基。每个输入级数在这组基下都有唯一的有理坐标。

**Lean 4.33.1** · [`ArithmeticThetaSharpKernelR0195.sharp_matrix_kernel`](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Lean/SharpMatrixKernelR0195.lean#L15-L48)

原始形式化包含 1,199 个证明模块。103 项精确类型和公理检查覆盖原始的 13 项要求。原始 Lean 证明已完成。另一份 Palomar 适配版的整篇语义验收和注册仍在进行。

[基与重构](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Lean/ConservativeImageConsumerR0268.lean#L78-L110) · [几何构造](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Review/Lean/ReviewMainTheorems.lean#L78-L101) · [数学导读](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Review/REVIEW_GUIDE.zh-CN.md) · [复现方法](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/REPRODUCE.md) · [项目验证报告](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/verification/StatementReadabilityCompletionAudit.json) · [交互算例](https://wethinkin.github.io/rocky-ding-ai4science-superpower/zh/#demo-theta)

## 物理

目前还没有收录物理成果。

## 参与研究

反馈证明或复现问题时，请附上定理名和提交号。推荐新猜想时，请提供精确题面与原始文献。

[发起讨论](https://github.com/WeThinkIn/rocky-ding-ai4science-superpower/issues/new) · [维护指南](CONTRIBUTING.md) · [项目数据](catalog.json)

## 许可证

本研究平台采用 [Apache-2.0](LICENSE) 许可证。链接的论文和代码仓库沿用各自的许可条款。
