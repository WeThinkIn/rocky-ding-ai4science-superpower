"""Offline regression checks for model status, catalog links and static pages."""
import copy
from html.parser import HTMLParser
import json
import re
import unittest
from urllib.parse import urlsplit

from build import outputs
from catalog import LANGS, ROOT, intro, links, load, platform_name, status, validate, workflow
from pages import render
from readmes import readme


class Reader(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids = []
        self.destinations = []
        self.passes = 0
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if "href" in attrs or "src" in attrs:
            self.destinations.append(attrs.get("href", attrs.get("src")))
        if "pass" in attrs.get("class", "").split():
            self.passes += 1


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = load()
        self.first = self.data["projects"][0]

    def test_generated_files(self):
        for filename, content in outputs(self.data).items():
            self.assertEqual((ROOT / filename).read_bytes(), content.encode("utf-8"), filename)

    def test_platform_workflow(self):
        for lang in LANGS:
            home = readme(self.data, lang)
            site = render(self.data, lang)
            heading, steps = workflow(lang)
            self.assertEqual(len(steps), 4)
            self.assertIn(f'<p class="eyebrow">{platform_name(lang)}</p>', site)
            if "website" in self.data:
                self.assertIn(f"[{platform_name(lang)}]", home)
            for text in (intro(lang), heading, *(part for step in steps for part in step)):
                self.assertIn(text, home)
                self.assertIn(text, site)
            self.assertIn('id="workflow"', site)

    def test_license(self):
        self.assertEqual(self.data["license"], "Apache-2.0")
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Apache License", license_text)
        self.assertIn("Version 2.0, January 2004", license_text)
        self.assertIn("END OF TERMS AND CONDITIONS", license_text)
        url = "https://github.com/" + self.data["repository"] + "/blob/main/LICENSE"
        for lang in LANGS:
            self.assertIn("[Apache-2.0](LICENSE)", readme(self.data, lang))
            page = render(self.data, lang)
            self.assertIn(f'rel="license" href="{url}">Apache-2.0</a>', page)
            if "website" in self.data:
                self.assertIn(f'"license": "{url}"', page)

    def test_html(self):
        pages = [ROOT / "docs/index.html", ROOT / "docs/zh/index.html"]
        for lang, filename in zip(LANGS, pages):
            reader = Reader(filename.read_text(encoding="utf-8"))
            self.assertEqual(len(reader.ids), len(set(reader.ids)))
            expected = sum(
                r["status"] == "passed"
                for p in self.data["projects"] for r in p.get("reviews", {}).values()
            )
            self.assertEqual(reader.passes, expected)
            self.assertEqual(readme(self.data, lang).count("✅"), expected)
            for link in reader.destinations:
                target = urlsplit(link)
                if target.scheme:
                    self.assertEqual(target.scheme, "https")
                elif target.path:
                    path = (filename.parent / target.path).resolve()
                    self.assertTrue(path.is_relative_to(ROOT / "docs") and path.is_file(), link)
                else:
                    self.assertIn(target.fragment, reader.ids)
            for p in self.data["projects"]:
                for key, url in links(p, lang).items():
                    if key not in ("guide_en", "guide_zh"):
                        self.assertIn(url, reader.destinations, key)

    def test_absence_cannot_be_a_pass(self):
        label = "Additional model"
        self.data["models"].append(label)
        self.first.pop("reviews", None)
        validate(self.data)
        for lang in LANGS:
            for project in self.data["projects"]:
                self.assertEqual(status(project, label, lang), "—")
            for model in self.data["models"]:
                self.assertEqual(status(self.first, model, lang), "—")

    def test_public_report_needs_a_source(self):
        label = self.data["models"][0]
        record = {"status": "passed", "reported_by": "Reviewer", "source": "public"}
        self.first.setdefault("reviews", {})[label] = record
        with self.assertRaises((KeyError, ValueError)):
            validate(self.data)
        record["url"] = "file:///private-report"
        with self.assertRaises(ValueError):
            validate(self.data)
        record["url"] = "https://example.org/review"
        validate(self.data)
        for value in ("pending", "changes", "unknown"):
            record["status"] = value
            for lang in LANGS:
                self.assertNotIn("✅", status(self.first, label, lang))

    def test_non_lean_project(self):
        extra = copy.deepcopy(self.first)
        extra.update(id="new-entry", field="physics", commit="1" * 40)
        extra["paper"]["doi"] = "10.1234/example"
        for field in ("proof", "reviews", "demo"):
            extra.pop(field, None)
        self.data["projects"].append(extra)
        validate(self.data)
        for lang in LANGS:
            self.assertIn('id="new-entry"', render(self.data, lang))
            link = links(extra, lang)["pin"]
            self.assertIn(link, render(self.data, lang))
            self.assertIn(link, readme(self.data, lang))
            self.assertNotIn("Zenodo preprint](https://doi.org/10.1234/example)", readme(self.data, lang))
            self.assertEqual(status(extra, self.data["models"][0], lang), "—")

    def test_site_links_and_citations(self):
        for lang in LANGS:
            doc = render(self.data, lang)
            if "website" in self.data:
                payload = re.search('<script type="application/ld\\+json">(.+)</script>', doc)
                structured = json.loads(payload.group(1))
                site = self.data["website"] + ("zh/" if lang == "zh" else "")
                self.assertEqual(structured["url"], site)
                self.assertIn(site, readme(self.data, lang))
                items = structured["mainEntity"]["itemListElement"]
                self.assertEqual(len(items), len(self.data["projects"]))
                for item, p in zip(items, self.data["projects"]):
                    self.assertEqual(item["item"]["citation"]["url"], links(p, lang)["paper"])
                    self.assertEqual(item["item"]["url"], links(p, lang)["repo"])
        self.data.pop("website", None)
        self.assertNotIn("application/ld+json", render(self.data, "zh"))

    def test_missing_pins_and_duplicate_keys(self):
        self.first["commit"] = "main"
        with self.assertRaises(ValueError):
            validate(self.data)
        data = load()
        data["projects"].append(copy.deepcopy(data["projects"][0]))
        with self.assertRaises(ValueError):
            validate(data)


if __name__ == "__main__":
    unittest.main()
