import importlib.util
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# site/ is not a package (and `site` is a standard-library module), so load the builder by path.
_spec = importlib.util.spec_from_file_location("site_build", ROOT / "site" / "build.py")
build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build)


def source_lines(readme):
    """Top-level bullet lines under ## Sources, read independently of the builder."""
    text = readme.split("\n## Sources", 1)[1]
    text = re.split(r"\n## ", text, maxsplit=1)[0]
    return [l for l in text.split("\n") if l.startswith("- ")]


def page_data(html):
    m = re.search(r'<script type="application/json" id="data">(.*?)</script>', html, re.S)
    return json.loads(m.group(1))


class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "_site"
        cls.data = build.build(cls.out)
        cls.html = (cls.out / "index.html").read_text(encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_receipt_has_a_page(self):
        names = {p.stem for p in (ROOT / "receipts").glob("*.md")} - {"TEMPLATE"}
        self.assertTrue(names)
        self.assertEqual({p.stem for p in (self.out / "receipts").glob("*.html")}, names)
        self.assertEqual(len(self.data["receipts"]), len(names))
        self.assertTrue((self.out / build.MARKER).exists())

    def test_every_readme_source_entry_is_in_the_page(self):
        lines = source_lines((ROOT / "README.md").read_text(encoding="utf-8"))
        entries = [e for g in page_data(self.html)["groups"] for e in g["entries"]]
        self.assertEqual(len(entries), len(lines))
        urls = {e["url"] for e in entries}
        for line in lines:
            first = re.search(r"\]\((https?://[^)\s]+)\)", line)
            if first:
                self.assertIn(first.group(1), urls, line[:80])
        counts = self.data["counts"]
        self.assertEqual(sum(counts[k] for k in build.KINDS), len(lines))

    def test_sources_json_lists_every_entry(self):
        index = json.loads((self.out / "sources.json").read_text(encoding="utf-8"))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        entries = [e for sec in index["sections"] for e in sec["entries"]]
        self.assertEqual(len(entries), len(source_lines(readme)))
        self.assertEqual([sec["id"] for sec in index["sections"]], [g["id"] for g in self.data["groups"]])
        self.assertEqual(len(index["receipts"]), self.data["counts"]["receipts"])
        for r in index["receipts"]:
            self.assertTrue(r["claim"] and r["result"] and r["open"], r["name"])
        for e in entries:
            self.assertTrue(e["summary"], e["title"])
            for url in [e["url"], e["receipt"]] + [l["url"] for l in e["links"]]:
                if url:
                    self.assertRegex(url, r"^https?://", e["title"])

    def test_rule_count_in_readmes_matches_agents_md(self):
        rules = len(re.findall(r"^### \d+\. ", (ROOT / "AGENTS.md").read_text(encoding="utf-8"), re.M))
        for name in build.LANGS.values():
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertRegex(text, rf"\b{rules} (rules|条规则|條規則)", name)

    def test_translations_line_up_with_english(self):
        readmes = {lang: build.parse_readme((ROOT / name).read_text(encoding="utf-8"))
                   for lang, name in build.LANGS.items()}
        ids = [g["id"] for g in readmes["en"]["groups"]]
        for lang, rd in readmes.items():
            self.assertEqual([g["id"] for g in rd["groups"]], ids, lang)
            for g, eg in zip(rd["groups"], readmes["en"]["groups"]):
                self.assertEqual([e["url"] for e in g["entries"]], [e["url"] for e in eg["entries"]], (lang, g["id"]))
        for g in self.data["groups"]:
            self.assertEqual(set(g["title"]), set(build.LANGS), g["id"])
            for e in g["entries"]:
                self.assertEqual(set(e["desc"]), set(build.LANGS), e["title"])

    def test_readme_counts_match_the_content(self):
        c = self.data["counts"]
        want = [c["receipts"], c["paper"], c["repo"], c["article"], c["post"]]
        for name in build.LANGS.values():
            text = (ROOT / name).read_text(encoding="utf-8")
            m = re.search(r"<!-- counts -->(.*?)<!-- /counts -->", text)
            self.assertIsNotNone(m, name)
            got = [int(x) for x in re.findall(r"\d+", m.group(1))]
            self.assertEqual(got, want, f"{name}: update the counts line to {want} "
                             "(receipts, papers, repositories, articles, posts)")

    def test_banner_grid_matches_the_readme_grid(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        grid = readme.split("<!-- grid -->")[1].split("<!-- /grid -->")[0]
        want = [c.strip() for line in grid.strip().split("\n")[2:] for c in line.strip("|").split("|")[1:]]
        want = [int(c) for c in want if c != "·"]
        banner = (ROOT / "assets" / "banner.svg").read_text(encoding="utf-8")
        got = [int(x) for x in re.findall(r'fill="#0f172a">(\d+)</text>', banner)]
        self.assertEqual(got, want, "update the mini grid in assets/banner.svg to match the README grid")

    def test_hero_has_logo_tagline_and_pitch(self):
        self.assertEqual(self.html.count('<svg class="logo"'), 1)
        for lang in ("en", "zh-CN", "zh-TW"):
            i = self.data["i18n"][lang]
            self.assertTrue(i["tagline"], lang)
            self.assertGreaterEqual(i["pitch"].count("<br>"), 1, lang)
            self.assertTrue(i["pitch"].startswith("<b>"), lang)

    def test_ids_are_unique(self):
        ids = re.findall(r'\sid="([^"]+)"', self.html)
        self.assertEqual(sorted(i for i in set(ids) if ids.count(i) > 1), [])

    def test_no_external_resources(self):
        for path in [self.out / "index.html", *(self.out / "receipts").glob("*.html")]:
            html = path.read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"<script[^>]*\bsrc\s*=", html, re.I), path.name)
            self.assertIsNone(re.search(r"<(?:link|img|iframe|image|use)[^>]*(?:href|src)\s*=\s*[\"']?(?:https?:)?//", html, re.I), path.name)
            self.assertIsNone(re.search(r"url\(\s*[\"']?(?:https?:)?//|@import", html, re.I), path.name)


class Parsing(unittest.TestCase):
    def test_entry_fields_and_kinds(self):
        link = build.linker("", "")
        e = build.parse_entry("Lab · [A Paper](https://arxiv.org/abs/2601.00001v1) ([code](https://github.com/o/r)) - "
                              "Does a thing. 🧾 [receipt](receipts/stop.md)", link)
        self.assertEqual((e["org"], e["title"], e["kind"], e["receipt"]), ("Lab", "A Paper", "paper", "stop"))
        self.assertEqual(e["links"], [{"text": "code", "url": "https://github.com/o/r", "in": "head"}])
        self.assertEqual(e["text"], "Does a thing.")
        self.assertEqual(build.parse_entry("[T](https://x.com/u/status/1)：说明", link)["kind"], "post")
        self.assertEqual(build.parse_entry("[T](https://twitter.com/u/status/1) - d", link)["kind"], "post")
        self.assertEqual(build.parse_entry("[T](https://github.com/o/r) - d", link)["kind"], "repo")
        self.assertEqual(build.parse_entry("[T](https://openreview.net/forum?id=abc) - d", link)["kind"], "paper")
        self.assertEqual(build.parse_entry("[T](https://example.com/a-b) - d - e", link)["text"], "d - e")

    def test_links_resolve_to_pages_or_github(self):
        link = build.linker("receipts/", "receipts/")
        self.assertEqual(link("stop.md"), "stop.html")
        self.assertEqual(link("../compare.py"), build.BLOB + "compare.py")
        self.assertEqual(build.linker("", "")("receipts/stop.md#claim"), "receipts/stop.html#claim")
        self.assertEqual(build.linker("", "")("docs/your-first-receipt.md"), build.BLOB + "docs/your-first-receipt.md")
        self.assertIsNone(link("javascript:alert(1)"))

    def test_html_is_escaped_everywhere(self):
        evil = "<script>alert(1)</script>"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in build.LANGS.values():
                shutil.copy(ROOT / name, root / name)
            shutil.copytree(ROOT / "receipts", root / "receipts")
            readme = (root / "README.md").read_text(encoding="utf-8")
            first = source_lines(readme)[0]
            injected = (f"- Org{evil} · [Title {evil}](https://example.com/\"onmouseover=x) - "
                        f"Says {evil} and **{evil}** `{evil}`.\n")
            readme = readme.replace(first, injected + first, 1)
            readme = readme.replace("## Sources", f"## What's new\n\n- Added {evil}\n\n## Sources", 1)
            (root / "README.md").write_text(readme, encoding="utf-8")
            (root / "receipts" / "stop.md").write_text(
                (ROOT / "receipts" / "stop.md").read_text(encoding="utf-8") + f"\n{evil}\n\n| a |\n| - |\n| {evil} |\n",
                encoding="utf-8")
            out = root / "_site"
            build.build(out, root)
            index = (out / "index.html").read_text(encoding="utf-8")
            stop = (out / "receipts" / "stop.html").read_text(encoding="utf-8")
        self.assertNotIn("alert(1)</script>", index)
        self.assertNotIn("<script>alert", index)
        self.assertNotIn("<script>alert", stop)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", stop)
        data = page_data(index)
        entry = data["groups"][0]["entries"][0]
        self.assertEqual(entry["title"], f"Title {evil}")  # data stays raw; the page escapes it when drawing
        self.assertNotIn("<script", entry["desc"]["en"])
        self.assertIn("&lt;script&gt;", entry["desc"]["en"])
        self.assertEqual(entry["url"], 'https://example.com/"onmouseover=x')
        self.assertIn("&lt;script&gt;", data["i18n"]["en"]["whats_new"][0])
        self.assertIn("Org&lt;script&gt;", index)  # the static no-script copy


if __name__ == "__main__":
    unittest.main()
