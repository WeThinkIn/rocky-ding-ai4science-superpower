"""Bilingual static pages. The mathematical illustrations run entirely in the browser."""
from html import escape
import json
import re
from string import Template

from catalog import ROOT, empty, intro, invitation, links, platform_name, review_note, status, workflow


def template(filename, **values):
    source = (ROOT / "src" / (filename + ".html")).read_text(encoding="utf-8")
    return Template(source).substitute(values).rstrip()


def anchor(url, title, cls=""):
    return f'<a class="{cls}" href="{escape(url)}">{escape(title)}</a>'


def experiment(p, lang):
    def tr(en, zh):
        return zh if lang == "zh" else en

    args = dict(slug=p["id"], label=escape(p["short"][lang]),
                source=escape(links(p, lang)["example"]), proof=tr("See the Lean example", "查看算例的 Lean 证明"))
    if p["demo"] == "cycle":
        vertices = "".join(f'<button type="button" data-vertex="{i}"></button>' for i in range(5))
        return template("cycle", **args, vertices=vertices,
                        heading=tr("Switch a five-cycle", "切换五环顶点的符号"),
                        caption=tr("For R = J₅ − 2A(C₅), the third eigenvalue starts at 1. Flip the signs of s at the vertices to see how the rank-one update changes it.",
                                   "取 R = J₅ − 2A(C₅)，原第 3 大特征值为 1。点击顶点改变 s 的符号，观察秩一扰动后的特征值。"),
                        toggle=tr("Change any sign", "切换各顶点的符号"),
                        presets=tr("Sign choices", "符号选择"),
                        equal=tr("All positive", "全为正"), rule=tr("Algorithm", "算法输出"),
                        optimal=tr("Minimum", "最优选择"),
                        explanation=tr("The algorithm reads 15 entries and chooses signs giving a third eigenvalue of 2. Among all 32 sign choices, the minimum is the unique root of x³ − 8x² + 8 = 0 in (1, 2).",
                                       "算法读取 15 个条目，所选符号对应的值为 2。在全部 32 种符号选择中，最小值是方程 x³ − 8x² + 8 = 0 在 (1, 2) 中的唯一根。"))
    return template("lattice", **args,
                    heading=tr("Count lattice points", "数一数格点"),
                    caption=tr("Choose a degree m. For each quadratic form Q, the coefficient of qᵐ counts the integer pairs (x, y) satisfying Q(x, y) = m.",
                               "选择次数 m。对每个二次型 Q，qᵐ 的系数就是满足 Q(x, y) = m 的整数对 (x, y) 的个数。"),
                    count=tr("Count", "个数"), points=tr("Solutions", "整数解"),
                    select=tr("Coefficient degree", "系数的次数"),
                    explanation=tr("For m = 0, 1, 3 the rows of counts are (1, 1, 1), (2, 0, 0) and (0, 2, 0). Their determinant is 4, so these three theta series are linearly independent.",
                                   "依次把 m = 0、1、3 的计数写成三行，得到 (1, 1, 1)、(2, 0, 0) 和 (0, 2, 0)。行列式为 4，所以这三个 Theta 级数线性无关。"))


def research_card(p, lang):
    def tr(en, zh):
        return zh if lang == "zh" else en

    def local(key):
        return escape(p[key][lang])

    urls = links(p, lang)
    proof = p.get("proof")
    main, extra, explanation = "", [], ""
    # Every card includes the primary publication and code. The Lean section is optional.
    actions = [anchor(urls["repo"], tr("Repository ↗", "项目仓库 ↗")),
               anchor(urls["paper"], tr("Preprint ↗", "预印本 ↗"))]
    if proof:
        main = f'''<a class="declaration" href="{urls['main']}">
              <span>Lean {escape(proof['version'])} <span aria-hidden="true">↗</span></span>
              <code>{escape(proof['declaration'])}</code>
            </a>'''
        for key in ("companion", "further"):
            extra.append(anchor(urls[key], proof[key + "_title"][lang]))
        extra += [anchor(urls["guide"], tr("Reading guide", "数学导读")),
                  anchor(urls["report"], tr("Project report", "项目验证报告")),
                  anchor(urls["pin"], p["commit"][:10])]
        formula = ""
        if "equation" in p:
            # Compact, escaped display notation with one-character indices.
            equation = p["equation"]
            expr = re.sub(r"_(.)", r"<sub>\1</sub>", escape(equation["plain"]))
            expr = re.sub(r"\^(.)", r"<sup>\1</sup>", expr)
            formula = f'<p class="formula">{expr}</p><p>{escape(equation["note"][lang])}</p>'
        explanation = f'''<details>
            <summary>{tr("What the formalization covers", "形式化证明的范围")}</summary>
            {formula}
            <p>{escape(proof['checks'][lang])}</p>
            <p>{escape(proof['scope'][lang])}</p>
            <div class="inlinks">{' '.join(extra)}</div>
          </details>'''
        actions.append(anchor(urls["replication"], tr("Reproduce ↗", "复现方法 ↗")))
    else:
        actions.append(anchor(urls["pin"], p["commit"][:10]))
    if p.get("demo"):
        actions.append(anchor("#demo-" + p["id"], tr("Example ↓", "交互算例 ↓")))
    return f'''<article class="card" id="{p['id']}">
          <p class="label">{local('subject')}</p>
          <h3>{anchor(urls['repo'], p['title'][lang])}</h3>
          <p class="question">{local('question')}</p>
          <p>{local('result')}</p>
          <p>{local('extension')}</p>
          <div class="proof">
            {main}
            {explanation}
          </div>
          <div class="inlinks">{' '.join(actions)}</div>
        </article>'''


def web_metadata(data, lang):
    """Describe the published page and the linked preprints."""
    if "website" not in data:
        return ""
    base = data["website"]
    url = base + ("zh/" if lang == "zh" else "")
    preview = base + "assets/share.png?v=3"
    projects = []
    for i, p in enumerate(data["projects"], 1):
        dest = links(p, lang)
        projects.append({
            "@type": "ListItem", "position": i,
            "item": {
                "@type": "CreativeWork", "name": p["title"][lang],
                "url": dest["repo"], "about": p["subject"][lang],
                "citation": {"@type": "ScholarlyArticle", "name": p["paper"]["title"],
                             "url": dest["paper"], "datePublished": p["paper"]["date"]}
            },
        })
    page = {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": data["name"], "url": url, "image": preview,
        "license": "https://github.com/" + data["repository"] + "/blob/main/LICENSE",
        "inLanguage": "zh-CN" if lang == "zh" else "en",
        "mainEntity": {"@type": "ItemList", "itemListElement": projects},
    }
    payload = json.dumps(page, ensure_ascii=False).replace("<", r"\u003c")
    return f'''  <link rel="canonical" href="{escape(url)}">
  <meta property="og:url" content="{escape(url)}">
  <meta property="og:image" content="{escape(preview)}">
  <meta property="og:image:alt" content="{escape(data['name'])}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{payload}</script>'''


def render(data, lang):
    zh = lang == "zh"
    def tr(en, cn):
        return cn if zh else en

    git = "https://github.com/" + data["repository"]
    header = "".join(f'<th scope="col">{escape(model)}</th>'
                     for model in [tr("Research project", "研究课题"), *data["models"]])
    rows = []
    for p in data["projects"]:
        project = anchor("#" + p["id"], p["title"][lang], "row-link")
        cells = [f'<th scope="row">{project}</th>']
        for model in data["models"]:
            label = status(p, model, lang)
            if label.startswith("✅ "):
                label = '<span class="pass"><span aria-hidden="true">✓</span>' + label[2:] + '</span>'
            if label != "—":
                label = f'<a class="review" href="{git}/blob/main/REVIEWS.md#{p["id"]}">{label}</a>'
            cells.append(f'<td>{label}</td>')
        rows.append("<tr>" + "".join(cells) + "</tr>")
    result_sections = []
    for key, field in data["fields"].items():
        items = [p for p in data["projects"] if p["field"] == key]
        title = escape(field[lang])
        heading = f'<h3 class="field">{title} <span>{len(items)}</span></h3>'
        if items:
            cards = "\n".join(research_card(p, lang) for p in items)
            result_sections.append(f'<section id="{key}">{heading}<div class="grid">{cards}</div></section>')
        else:
            note = escape(empty(field[lang], lang))
            result_sections.append(f'<section id="{key}" class="empty">{heading}<p>{note}</p></section>')
    examples = "\n".join(experiment(p, lang) for p in data["projects"] if "demo" in p)
    canonical = web_metadata(data, lang)
    workflow_title, stages = workflow(lang)
    workflow_items = "\n".join(
        f'<li><h3>{escape(title)}</h3><p>{escape(detail)}</p></li>'
        for title, detail in stages
    )
    return template("page", page_title=escape(data["name"] + " · " + platform_name(lang)),
                    name=escape(data["name"]), license_id=data["license"], locale=tr("en", "zh-CN"),
                    description=tr("Explore Rocky Ding’s AI4Science research platform. Follow AI agents from literature review and mathematical discovery to papers and reproducible Lean 4 proofs.",
                                   "探索 Rocky Ding 的 AI4Science 研究平台，了解自研 AI Agent 集群如何规划研究、推导证明、审阅数学论证并交付可复现成果。"),
                    base=tr(".", ".."), alt_lang=tr("zh-CN", "en"),
                    alternate=tr("./zh/index.html", "../index.html"), canonical=canonical,
                    skip=tr("Skip to results", "跳至成果"), nav_title=tr("Sections", "页面导航"),
                    reviews_link=tr("Model reviews", "模型审议"), research_link=tr("Research", "研究成果"),
                    example_link=tr("Examples", "交互算例"), switch=tr("中文", "English"), git=git,
                    tagline=platform_name(lang), mission=escape(intro(lang)),
                    workflow_title=escape(workflow_title), workflow_items=workflow_items,
                    art_alt=tr("Five signed vertices above a lattice", "格点曲面上方的五个带符号顶点"),
                    review_title=tr("AI model peer review", "大模型同行审议"),
                    review_link=tr("Review records", "审议来源"), table_head=header,
                    table_body="\n".join(rows), disclosure=escape(review_note(lang)),
                    results_title=tr("Research results", "研究成果"),
                    audit_link=tr("Lean rechecks", "Lean 复核记录"),
                    research="\n".join(result_sections), labs_title=tr("Worked examples", "交互算例"),
                    labs_note=tr("Try a small case, then compare your calculation with its formal proof.",
                                 "先动手算一个小例子，再与对应的形式化证明核对。"),
                    script_note=tr("Enable JavaScript to use the interactive controls.", "开启 JavaScript 即可操作算例。"),
                    examples=examples, invite_title=tr("Research with us", "一起探索新的难题"),
                    invitation=escape(invitation(lang)), suggest=tr("Propose a problem", "提出新问题"),
                    top=tr("Back to top", "返回顶部"))
