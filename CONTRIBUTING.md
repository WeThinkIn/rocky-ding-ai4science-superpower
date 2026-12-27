# Contributing to the research platform

[English home](README.md) · [中文首页](README.zh-CN.md) · [Model review records](REVIEWS.md)

## Suggest a problem or report a discrepancy

[Open an issue](https://github.com/WeThinkIn/rocky-ding-ai4science-superpower/issues/new) in English or Chinese. For a new conjecture, include the statement, its source, the assumptions and the strongest result you can document. A small example is particularly useful when two formulations differ.

For a mathematical correction, identify the preprint, the relevant page and a permalink to the corresponding theorem. For a reproduction problem, include the repository, full commit, toolchain, command and the smallest useful excerpt of the error. Remove credentials, personal paths and unpublished material. For changes to a proof itself, use the original project repository.

This research platform is licensed under [Apache-2.0](LICENSE). Please submit only material you have the right to contribute under these terms.

## Update the catalog

[`catalog.json`](catalog.json) is the source of the project entries, fields, preprints, source pins and review outcomes. The catalog links to each project's code and preprint. Their own authorship and license terms apply.

1. Add a project with a unique lowercase `id` and a `field` such as `mathematics` or `physics`. Supply the subject, title, short name, question, result and extension in `en` and `zh`. Specify the repository, full 40-character commit and preprint metadata. Check the DOI against the deposit record.
2. For a Lean project, provide the `proof` block with the toolchain, source paths, declaration, reports and scope. Anchor the primary link to the full theorem statement. Use the original project's evidence for claims about verification. Omit `proof` when no Lean formalization is listed. Optional `equation` entries contain display TeX, a text version with single-character subscripts or superscripts, and a bilingual explanation.
3. Leave the optional `demo` field out unless there is a worked example and a link to its proof. The templates and scripts in `src/` and `docs/assets/` hold the current examples.
4. Add only review outcomes the reviewer or project maintainer has confirmed. Adding a model to `models` makes a new column without changing any project’s results. To leave a cell unmarked, omit that model from the project's `reviews` object.
5. Regenerate the English and Chinese landing pages and review table. Include the generated outputs in the same change. Update the [dated Lean records](verification/README.md) separately when you perform new checks. Keep the previous evidence tied to the exact commit it examined.

## Record an AI model review

Each record has a `status`, a `source` and a `reported_by` name. Use `local` for a maintainer's account of a private review. Use `public` with a public HTTPS `url` when a report is available. A local review does not supply a public report link. Never commit a private transcript or infer a model review from a Lean run.

| Value | Display | Meaning |
| --- | --- | --- |
| `passed` | ✅ Passed | The named model’s review was reported as passed |
| `pending` | In review | A review is underway |
| `changes` | Changes requested | A review identified points to revise |
| `unknown` or absent | — | No outcome recorded |

A project-level result does not imply review of every revision. Record any new assessment separately from previously released evidence.

## Build and inspect

With Python 3.10 or newer, run these commands at the repository root. They use the standard library and require no network access.

~~~sh
python3 -B tools/build.py
python3 -B tools/build.py --check
python3 -B tools/test_catalog.py -v
~~~

Open [`docs/index.html`](docs/index.html) in a browser from a local checkout. The two worked examples use plain JavaScript. The catalog, links and model review table remain readable without scripts. To test locally over HTTP, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` and open `http://127.0.0.1:8000/`.

## 中文维护说明

欢迎通过 [Issues](https://github.com/WeThinkIn/rocky-ding-ai4science-superpower/issues/new) 提交猜想、补充文献或指出陈述与证明的差异。请尽量附上原始题面、来源、假设和一个可检验的例子。复现问题请附项目名、提交号、工具链、命令和必要的报错片段，去除账号信息、本地路径和未公开材料。

本研究平台采用 [Apache-2.0](LICENSE) 许可证。请确认自己有权按该许可提交相关内容。

新增项目时编辑 `catalog.json`，填写数学或物理分类、中英文说明、预印本与固定提交号。附有 Lean 证明时再填写 `proof`。增加模型只需在 `models` 中加入模型名，既有项目不会自动获勾。只有相应审议结果得到确认，才将该项目下的该模型记为 `passed`。公开报告可以链接，本地记录只注明来源。运行上方三个命令再提交更改。
