# Lean rechecks · Lean 复核记录

[English home](../README.md) · [中文首页](../README.zh-CN.md) · [Model review sources](../REVIEWS.md)

These records describe local Lean 4.33.1 checks on 27 December 2026. The inputs were taken from the two public revisions below and checked in separate working directories with network access disabled. The JSON files are the reports written by the projects' own reproduction tools. The separate model review outcomes come from Rocky Ding.

| Project and revision | Scope of this run | Result | Local output |
| --- | --- | --- | --- |
| [Hoffman · 170722534b](https://github.com/WeThinkIn/hoffman-switching-lean4/tree/170722534b4e796852ab0da09626d07a6e730e6d) | Recompiled all 78 project modules, compared the archived proof and replayed `ReviewRoot` in a fresh Lean kernel | Passed | [hoffman.json](2026-12-27/hoffman.json) |
| [Theta · 8a87b04878](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/tree/8a87b04878421f5aa98d939e8abc6d9afd499312) | Checked 1,199 source and object pairs and reran 103 exact-type and axiom checks against those existing objects | Passed | [theta.json](2026-12-27/theta.json) |

## Hoffman’s switching problem

Start with [`HoffmanReview.hoffman`](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/Review/Lean/ReviewStatement.lean#L136-L146). The successful run used previously built dependency files from an interrupted offline build and a new project build directory. It compiled all 78 project modules, checked 60 original signatures and produced 150 theorem axiom reports. Rebuilding the archived supplement and comparing 65 modules gave matches for 1,057 types, 269 definitions and 773 theorem bodies.

Two Lean implementations and a Python implementation agreed on 33,916 matrices. The run also checked all 32 sign choices for the five-cycle and replayed `ReviewRoot` and its imports in a fresh kernel. The separate Appendix C enumeration is outside this formalization.

The [earlier release report](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/verification/ReleaseBuild.json) differs in the root inventory digest and the pre-existing package build directory flag. The [documentation and report changes](https://github.com/WeThinkIn/hoffman-switching-lean4/compare/becdbf4d2371d45b6624652613d6d63666324ba7...170722534b4e796852ab0da09626d07a6e730e6d) explain the inventory change. The recorded mathematical checks agree.

## Arithmetic theta series

Start with [`sharp_matrix_kernel`](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/Lean/SharpMatrixKernelR0195.lean#L15-L48). The 1,199 source files and matching `.olean` files were checked against the [source and object digests](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/verification/StatementReadabilityBuildReport.json). This run used `--verify-only` with four jobs and one Lean thread per job. It checked the input manifest and ran all 103 probes. The theorem identifiers, declaration names and axiom sets agreed with the [project's endpoint report](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/verification/StatementReadabilityEndpointReport.json). The allowed axioms are `propext`, `Classical.choice` and `Quot.sound`.

This was a check of existing compiled files. The [original project's build records](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/verification/README.md) document source builds. The separate Palomar adaptation has its own verification process.

## Reproduce from public sources

Install Git, Python 3.10+ and the Lean 4.33.1 toolchain with Lake. Use an x86-64 Linux environment for the pinned theta dependencies. The [Hoffman guide](https://github.com/WeThinkIn/hoffman-switching-lean4/blob/170722534b4e796852ab0da09626d07a6e730e6d/Hoffman_Lean4/REPRODUCE.md) and [theta guide](https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar/blob/8a87b04878421f5aa98d939e8abc6d9afd499312/ArithmeticTheta_Lean4/REPRODUCE.md) cover disk space, memory and offline preparation.

Run these commands from the research platform repository. The two project checkouts are placed in a separate temporary directory.

~~~sh
work=$(mktemp -d)
git clone https://github.com/WeThinkIn/hoffman-switching-lean4.git "$work/hoffman"
git -C "$work/hoffman" checkout --detach 170722534b4e796852ab0da09626d07a6e730e6d
git clone https://github.com/WeThinkIn/arithmetic-theta-lean4-palomar.git "$work/theta"
git -C "$work/theta" checkout --detach 8a87b04878421f5aa98d939e8abc6d9afd499312

# Check the stored reports against the pinned source trees. This step runs no Lean.
python3 -B verification/2026-12-27/compare.py "$work/hoffman" "$work/theta"
~~~

To check the proofs yourself, keep the same shell. For theta, a new checkout needs a full proof build before it can recheck existing objects. The dependency downloader uses the upstream GitHub Release and verifies the downloaded files.

~~~sh
(
  cd "$work/hoffman" || exit 1
  python3 -B Hoffman_Lean4/scripts/reproduce.py --offline --fresh --report "$work/hoffman.json"
)
(
  cd "$work/theta/ArithmeticTheta_Lean4" || exit 1
  python3 -B scripts/fetch_dependencies.py &&
  python3 -B scripts/reproduce.py --jobs 2 --lean-threads 1 --build-dir build-fresh &&
  python3 -B scripts/reproduce.py --jobs 2 --lean-threads 1 --build-dir build-fresh --verify-only
)
~~~

Compare the checks and the declaration names. Elapsed time, job count and cache state depend on the machine. A successful run checks the encoded statements under the recorded assumptions. Readers still need to compare the mathematics with the papers and assess the historical context.

## 中文说明

这两份 JSON 来自 2026 年 12 月 27 日的 Lean 4.33.1 本地复核，分别固定了公开源码版本。两个验证过程均在隔离网络的工作目录内执行。

- **Hoffman** 的首次离线构建中断后保留了外部依赖的编译文件，重新编译全部 78 个项目模块。60 项原始签名、150 份定理公理报告与 65 个原始模块的比对均通过。两个 Lean 实现和 Python 实现在 33,916 个矩阵上结果一致，随后完成了全新内核重放。附录 C 的单独枚举不在形式化范围内。
- **算术 Theta** 逐一核对了 1,199 个源码与编译文件的哈希，再用已有编译文件重跑 103 项精确类型和公理检查，均与公开记录相符。本轮未重新编译这 1,199 个模块。新下载仓库时需先按上面的命令下载依赖、完成全量构建。整篇 Palomar 语义验收另行进行。

上方第一组命令核对平台仓库中保存的报告与公开源码，第二组命令在本地执行证明检查。模型审议、论文解读与优先权问题不在这些脚本的验证范围内。
