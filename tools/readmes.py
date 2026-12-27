"""Render both GitHub landing pages and a provenance table from catalog.json."""
from catalog import empty, intro, invitation, links, platform_name, review_note, status, workflow

NOTICE = "<!-- Generated from catalog.json with tools/build.py. See CONTRIBUTING.md. -->"


def bullet_links(items):
    return " · ".join(f"[{name}]({url})" for name, url in items)


def row(items):
    return "| " + " | ".join(items) + " |"


def review_table(data, lang):
    zh = lang == "zh"
    models = data["models"]
    rows = [row(["研究成果" if zh else "Research project", *models]),
            row(["---"] + [":---:"] * len(models))]
    for p in data["projects"]:
        title = f"[{p['short'][lang]}]({links(p, lang)['repo']})"
        marks = []
        for model in models:
            label = status(p, model, lang)
            if label != "—":
                label = f"[{label}](REVIEWS.md#{p['id']})"
            marks.append(label)
        rows.append(row([title, *marks]))
    return "\n".join(rows)


def readme(data, lang):
    zh = lang == "zh"
    def tr(en, cn):
        return cn if zh else en

    repo = "https://github.com/" + data["repository"]
    site = data.get("website", "") + ("zh/" if zh else "")
    nav = [("English", "README.md") if zh else ("简体中文", "README.zh-CN.md")]
    if "website" in data:
        nav.append((platform_name(lang), site))
    nav += [(tr("Review records", "审议来源"), "REVIEWS.md"),
            (tr("Lean rechecks", "Lean 复核"), "verification/README.md"),
            (tr("Propose a problem", "提出问题"), f"{repo}/issues/new")]
    banner = f"![{data['name']}](docs/assets/banner.svg)"
    if "website" in data:
        banner = f"[{banner}]({site})"
    heading, stages = workflow(lang)
    process = "\n".join(f"{i}. **{title}**<br>\n   {body}"
                        for i, (title, body) in enumerate(stages, 1))
    parts = [NOTICE, banner, bullet_links(nav), intro(lang), f"**{invitation(lang)}**",
             "## " + heading, process,
             "## " + tr("AI model peer review", "大模型同行审议"),
             review_table(data, lang), review_note(lang)]
    for key, name in data["fields"].items():
        field = name[lang]
        parts.append("## " + field)
        projects = [p for p in data["projects"] if p["field"] == key]
        if not projects:
            parts.append(empty(field, lang))
        for p in projects:
            urls = links(p, lang)
            host = "Zenodo " if p["paper"]["doi"].startswith("10.5281/zenodo.") else ""
            parts += [f"### [{p['title'][lang]}]({urls['repo']})",
                      f"**{p['subject'][lang]}** · [{host}{tr('preprint', '预印本')}]({urls['paper']}) · {p['paper']['date']}",
                      f"*{p['question'][lang]}*", p["result"][lang]]
            if "equation" in p:
                equation = p["equation"]
                parts += ["$$\n" + equation["tex"] + "\n$$", equation["note"][lang]]
            parts.append(p["extension"][lang])
            if "proof" not in p:
                parts.append(f"[{tr('Source revision', '来源版本')} {p['commit'][:10]}]({urls['pin']})")
                continue
            proof = p["proof"]
            parts.append(f"**Lean {proof['version']}** · [`{proof['declaration']}`]({urls['main']})")
            parts.append(proof["checks"][lang] + tr(" ", "") + proof["scope"][lang])
            extra = [(proof["companion_title"][lang], urls["companion"]),
                     (proof["further_title"][lang], urls["further"]),
                     (tr("Reading guide", "数学导读"), urls["guide"]),
                     (tr("Reproduce", "复现方法"), urls["replication"]),
                     (tr("Project report", "项目验证报告"), urls["report"])]
            if "website" in data and p.get("demo"):
                extra.append((tr("Try the example", "交互算例"), f"{site}#demo-{p['id']}"))
            parts.append(bullet_links(extra))
    parts += ["## " + tr("Research with us", "参与研究"),
              tr("When reporting a discrepancy, include the theorem name and commit. For a new conjecture, share a precise statement and a primary source.",
                 "反馈证明或复现问题时，请附上定理名和提交号。推荐新猜想时，请提供精确题面与原始文献。"),
              bullet_links([(tr("Open an issue", "发起讨论"), f"{repo}/issues/new"),
                            (tr("Contributing", "维护指南"), "CONTRIBUTING.md"),
                            (tr("Project data", "项目数据"), "catalog.json")])]
    parts += ["## " + tr("License", "许可证"),
              tr("This research platform is licensed under", "本研究平台采用")
              + f" [{data['license']}](LICENSE)"
              + tr(". Linked papers and repositories retain their own terms.",
                   " 许可证。链接的论文和代码仓库沿用各自的许可条款。")]
    return "\n\n".join(parts) + "\n"


def reviews(data):
    parts = [NOTICE, "# Model review records · 模型审议记录",
             "[English home](README.md) · [中文首页](README.zh-CN.md) · [Lean checks](verification/README.md)",
             review_note("en"), review_note("zh"),
             ("The unit of review is the project. No public transcript, reviewed commit, date or model configuration "
              "has been supplied for the local reviews. The commits linked under Lean checks identify the code "
              "examined for this platform. A check mark conveys no endorsement from the model provider."),
             ("本地审议按项目记录。没有公开的逐份审议报告、审议版本、日期或模型配置。"
              "Lean 复核链接中的提交号只标识本平台核验的源码版本。勾选不代表模型提供方背书。")]
    for p in data["projects"]:
        parts += [f"## {p['id'].title()}",
                  f"[{p['title']['en']} · {p['title']['zh']}]({links(p, 'en')['repo']})"]
        rows = [row(["Model · 模型", "Result · 结论", "Source · 来源"]), row(["---", "---", "---"])]
        for name in data["models"]:
            r = p.get("reviews", {}).get(name, {})
            source = "—"
            if r.get("status", "unknown") != "unknown":
                source = r["reported_by"] + " · "
                if r["source"] == "local":
                    source += "Local review · 本地审议"
                else:
                    source += f"[Public report · 公开报告]({r['url']})"
            rows.append(row([name, status(p, name, "en"), source]))
        parts.append("\n".join(rows))
    parts += ["## Reading the table · 如何读取表格",
              ("A dash (—) means no outcome has been recorded. Only an explicit `passed` record earns a check. "
               "See the [catalog](catalog.json) for the individual entries and [contribution guide](CONTRIBUTING.md) to suggest a correction."),
              "横线表示尚无结论记录。只有显式记录为 `passed` 才会显示勾选。详见[项目数据](catalog.json)及[更正指引](CONTRIBUTING.md)。"]
    return "\n\n".join(parts) + "\n"
