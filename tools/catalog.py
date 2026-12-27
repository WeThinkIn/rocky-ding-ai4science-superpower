"""Read the bilingual index. A missing review always remains unmarked."""
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "zh")
SLUG = r"[a-z][a-z0-9-]*"
REPO = r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+"
SOURCE = r"[\w.-]+(?:/[\w.-]+)*(?:#L[1-9]\d*(?:-L[1-9]\d*)?)?"
STATUS = {
    "passed": ("✅ Passed", "✅ 通过"),
    "pending": ("In review", "审议中"),
    "changes": ("Changes requested", "需修改"),
    "unknown": ("—", "—"),
}


def require(test, message):
    if not test:
        raise ValueError(message)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key {key}")
        result[key] = value
    return result


def url_is_public_link(url):
    parsed = urlsplit(url)
    return (parsed.scheme == "https" and parsed.hostname and not parsed.username
            and not parsed.password and not re.search(r"[\s<>()]", url))


def text(value):
    require(isinstance(value, str) and value.strip() == value and value,
            f"Expected nonempty text, got {value!r}")
    require(not any(c in value for c in "\n\r<>|[]`"), f"Use plain text in {value!r}")


def bilingual(value):
    require(set(value) == set(LANGS), f"Expected both languages in {value!r}")
    for item in value.values():
        text(item)


def validate(data):
    text(data["name"])
    require(data["license"] == "Apache-2.0", "Unexpected catalog license")
    require(re.fullmatch(REPO, data["repository"]), "Invalid GitHub repository")
    if "website" in data:
        require(url_is_public_link(data["website"]) and data["website"].endswith("/"),
                "Expected a public HTTPS site with a trailing slash")
    for slug, name in data["fields"].items():
        require(re.fullmatch(SLUG, slug), "Invalid field ID")
        bilingual(name)
    models = data["models"]
    require(models and len(set(models)) == len(models), "Missing or duplicate models")
    for model in models:
        text(model)
    require(not (set(data["fields"]) & {"top", "reviews", "research", "examples", "disclosure"}),
            "A field name conflicts with a page section")
    seen = set(data["fields"]) | {"top", "reviews", "research", "examples", "disclosure"}
    demos = set()
    for p in data["projects"]:
        key = p["id"]
        require(re.fullmatch(SLUG, key) and key not in seen, f"Invalid or duplicate ID {key}")
        require(not key.startswith("demo-"), "Project IDs starting with demo- are reserved")
        seen.add(key)
        require(p["field"] in data["fields"], f"Unknown field for {key}")
        require(re.fullmatch(REPO, p["repo"]), f"Bad repository for {key}")
        require(re.fullmatch("[a-f0-9]{40}", p["commit"]), f"Pin a full commit for {key}")
        for field in ("subject", "short", "title", "question", "result", "extension"):
            bilingual(p[field])
        paper = p["paper"]
        text(paper["title"])
        date.fromisoformat(paper["date"])
        require(re.fullmatch(r"10\.\d{4,9}/[-_.:a-zA-Z0-9/]+", paper["doi"]), "Invalid DOI")
        if "equation" in p:
            bilingual(p["equation"]["note"])
            text(p["equation"]["plain"])
            text(p["equation"]["tex"])
        if "proof" in p:
            proof = p["proof"]
            for field in ("version", "declaration"):
                text(proof[field])
            for field in ("companion_title", "further_title", "checks", "scope"):
                bilingual(proof[field])
            for path in proof_paths(p).values():
                require(re.fullmatch(SOURCE, path) and
                        not any(seg in (".", "..") for seg in path.split("/")), f"Bad path {path}")
        if "demo" in p:
            require(p["demo"] in ("cycle", "lattice") and "proof" in p, "Unknown worked example")
            require(p["demo"] not in demos, "A worked example may appear only once")
            demos.add(p["demo"])
        for name, review in p.get("reviews", {}).items():
            require(name in models and review["status"] in STATUS, f"Unknown model or status for {key}")
            if review["status"] == "unknown":
                continue
            text(review["reported_by"])
            require(review["source"] in ("local", "public"), f"Missing review source for {key}")
            if review["source"] == "public":
                require(url_is_public_link(review["url"]), "Public review needs a report URL")
            else:
                require("url" not in review, "Local reviews cannot link to private records")
    return data


def load():
    data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"),
                      object_pairs_hook=unique_pairs)
    return validate(data)


def proof_paths(p):
    proof = p["proof"]
    paths = {k: proof[k] for k in ("main", "companion", "further", "replication", "report")}
    if "demo" in p:
        paths["example"] = proof["example"]
    paths.update({f"guide_{lang}": proof["guide"][lang] for lang in LANGS})
    return {k: proof["base"] + "/" + v for k, v in paths.items()}


def links(p, lang):
    repo = "https://github.com/" + p["repo"]
    urls = {"repo": repo, "pin": repo + "/tree/" + p["commit"],
            "paper": "https://doi.org/" + p["paper"]["doi"]}
    if "proof" in p:
        for key, path in proof_paths(p).items():
            urls[key] = f"{repo}/blob/{p['commit']}/{path}"
        urls["guide"] = urls[f"guide_{lang}"]
    return urls


def status(p, model, lang):
    record = p.get("reviews", {}).get(model, {})
    return STATUS[record.get("status", "unknown")][LANGS.index(lang)]


def intro(lang):
    if lang == "zh":
        return ("Rocky Ding 带领团队自主研发多个 AI Agent 集群，协同攻关数学与物理中的难题。"
                "研究智能体追踪文献、检验算例、寻找反例并推导证明。形式化智能体把论证写成 Lean 4 代码，交由内核检查。")
    return ("Rocky Ding leads a team that builds and runs clusters of AI agents to tackle open problems in mathematics and physics. "
            "Research agents trace the literature, test examples, search for counterexamples and develop proofs. "
            "Formalization agents translate the arguments into Lean 4 for the kernel to check.")


def invitation(lang):
    if lang == "zh":
        return "欢迎复现证明、质疑假设、提出新问题，和我们一起走向通用人工智能（AGI）。"
    return ("Reproduce a proof, challenge an assumption or propose a problem. "
            "Join us as we work toward artificial general intelligence (AGI).")


def review_note(lang):
    if lang == "zh":
        return ("勾选表示相应模型的审议已通过。Rocky Ding 确认了本地审议结果，详细记录保留在本地。"
                "模型审议、Lean 内核检查和期刊同行评审是三个独立环节。")
    return ("A check mark means the project passed review by that model. Rocky Ding confirms the local results. Detailed records remain private. "
            "Model review, Lean kernel checking and journal peer review are separate processes.")


def empty(field, lang):
    if lang == "zh":
        return f"目前还没有收录{field}成果。"
    return f"No {field.lower()} results have been listed yet."
