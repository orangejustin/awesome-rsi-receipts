#!/usr/bin/env python3
"""Build the GitHub Pages site in _site/ from the READMEs and receipts/*.md.

    python3 site/build.py             # writes _site/
    python3 site/build.py --out DIR   # writes DIR/

Standard library only. The index is one HTML file with its data inlined as JSON; each
receipt gets its own static page; sources.json is the list as data for agents. The output
makes no network requests.
"""

import argparse
import datetime as dt
import html
import json
import posixpath
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import receipts  # noqa: E402  (the repository's own linter: parse and the label maps)

REPO = "https://github.com/orangejustin/awesome-rsi-receipts"
BLOB = REPO + "/blob/main/"
LANGS = {"en": "README.md", "zh-CN": "README.zh-CN.md", "zh-TW": "README.zh-TW.md"}
KINDS = ("paper", "repo", "article", "post")

LINK = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)")
INLINE = re.compile(
    r"`([^`]+)`"                                        # 1 code
    r"|\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)"      # 2 text, 3 url
    r"|\*\*(.+?)\*\*"                                   # 4 bold
    r"|(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])"       # 5 italic
)
ANCHOR = re.compile(r'<a name="([^"]+)"></a>')
HEADING = re.compile(r"(#{1,6}) +(.*?) *#*$")
SEPARATOR = re.compile(r" +[-–—] +|：")
RECEIPT_LINK = re.compile(r"\s*🧾\s*\[[^\]]*\]\(([^)\s]+)\)")


MARKER = ".rsi-site"


def esc(text):
    return html.escape(str(text), quote=True)


# ---------------------------------------------------------------- links and inline Markdown

def linker(base, here):
    """A function mapping a Markdown link target to an href.

    base: directory of the Markdown file, relative to the repo root ("" or "receipts/").
    here: directory of the HTML page being written, relative to the site root.
    Receipts become their site pages; other repository files point at GitHub.
    """
    def resolve(url):
        parts = urlsplit(url)
        if parts.scheme in ("http", "https", "mailto"):
            return url
        if parts.scheme or url.startswith("//"):
            return None  # javascript:, data: and the like are dropped
        if not parts.path:
            return url  # a same-page anchor
        path = posixpath.normpath(posixpath.join(base, parts.path))
        frag = "#" + parts.fragment if parts.fragment else ""
        m = re.fullmatch(r"receipts/([\w.-]+)\.md", path)
        if m and m.group(1) != "TEMPLATE":
            return posixpath.relpath(f"receipts/{m.group(1)}.html", here or ".") + frag
        if path.startswith("../"):
            return REPO
        return BLOB + path + frag
    return resolve


def inline(text, link):
    out, pos = [], 0
    for m in INLINE.finditer(text):
        out.append(esc(text[pos:m.start()]))
        code, label, url, bold, italic = m.groups()
        if code is not None:
            out.append(f"<code>{esc(code)}</code>")
        elif label is not None:
            href, inner = link(url), inline(label, link)
            out.append(f'<a href="{esc(href)}">{inner}</a>' if href else inner)
        elif bold is not None:
            out.append(f"<strong>{inline(bold, link)}</strong>")
        else:
            out.append(f"<em>{inline(italic, link)}</em>")
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out)


def plain(text):
    """Markdown inline text without the markup, for search and summaries."""
    text = LINK.sub(lambda m: m.group(1), text)
    return re.sub(r"\*\*|(?<![\w*])\*|\*(?![\w*])|`", "", text).strip()


# ---------------------------------------------------------------- block Markdown (the subset the repo uses)

def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def markdown(text, link, shift=1):
    """Paragraphs, headings, bullet and numbered lists, pipe tables, quotes and code fences.
    Raw HTML is escaped; HTML comments are dropped."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines, out, i = text.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + esc("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
        elif HEADING.match(line):
            m = HEADING.match(line)
            n = min(len(m.group(1)) + shift, 6)
            out.append(f"<h{n}>{inline(m.group(2), link)}</h{n}>")
            i += 1
        elif line.lstrip().startswith("|") and i + 1 < len(lines) and re.fullmatch(r"\s*\|?[\s:|-]+\|?\s*", lines[i + 1]):
            head, aligns = _cells(line), []
            for c in _cells(lines[i + 1]):
                aligns.append("right" if c.endswith(":") and not c.startswith(":") else
                              "center" if c.startswith(":") and c.endswith(":") else "")
            def row(cells, tag):
                styled = [f' style="text-align:{a}"' if a else "" for a in aligns + [""] * len(cells)]
                return "<tr>" + "".join(f"<{tag}{s}>{inline(c, link)}</{tag}>"
                                        for c, s in zip(cells, styled)) + "</tr>"
            body, i = [], i + 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                body.append(row(_cells(lines[i]), "td"))
                i += 1
            out.append('<div class="table"><table><thead>' + row(head, "th") + "</thead><tbody>"
                       + "".join(body) + "</tbody></table></div>")
        elif re.match(r"\s*([-*]|\d+\.) ", line):
            ordered = bool(re.match(r"\s*\d+\. ", line))
            items = []
            while i < len(lines) and lines[i].strip():
                m = re.match(r"\s*(?:[-*]|\d+\.) +(.*)", lines[i])
                if m and not lines[i].startswith("   "):
                    items.append(m.group(1))
                elif items:
                    items[-1] += " " + lines[i].strip()
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(t, link)}</li>" for t in items) + f"</{tag}>")
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i][1:].strip())
                i += 1
            out.append("<blockquote>" + markdown("\n".join(quote), link, shift) + "</blockquote>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not (
                    lines[i].startswith(("```", ">", "|")) or HEADING.match(lines[i])
                    or re.match(r"\s*([-*]|\d+\.) ", lines[i])):
                para.append(lines[i].strip())
                i += 1
            joined = " ".join(para)
            label = re.match(r"\*\*([^*:]+):\*\*", joined)
            attr = f' id="{esc(label.group(1).lower().replace(" ", "-"))}"' if label else ""
            out.append(f"<p{attr}>{inline(joined, link)}</p>")
    return "\n".join(out)


# ---------------------------------------------------------------- README structure

def slug(text):
    """GitHub's heading anchor."""
    text = re.sub(r"[^\w\- ]", "", plain(text).lower())
    return text.replace(" ", "-")


def sections(lines, level):
    """[(anchor, heading, body lines)] for headings of exactly `level`. An `<a name>` line
    directly before a heading (blank lines allowed) gives its anchor."""
    out, cur, pending, fence = [], None, None, False
    for line in lines:
        if line.startswith("```"):
            fence = not fence
        m = None if fence else HEADING.match(line)
        if m and len(m.group(1)) <= level:
            if cur:
                out.append(cur)
            cur = (pending or slug(m.group(2)), m.group(2).strip(), []) if len(m.group(1)) == level else None
            pending = None
            continue
        a = None if fence else ANCHOR.fullmatch(line.strip())
        if a:
            pending = a.group(1)
            if cur:
                cur[2].append(line)
            continue
        if line.strip():
            pending = None
        if cur:
            cur[2].append(line)
    if cur:
        out.append(cur)
    return out


def paragraphs(lines):
    """Plain paragraphs (no lists, tables, code, HTML or headings), as Markdown strings."""
    out, para, fence = [], [], False
    for line in lines + [""]:
        if line.startswith("```"):
            fence = not fence
        s = line.strip()
        if fence or not s or s.startswith(("<", "|", "#", "- ", "* ", ">", "```", "[![")):
            if para:
                out.append(" ".join(para))
            para = []
        else:
            para.append(s)
    return out


def bullets(lines):
    items, fence = [], False
    for line in lines:
        if line.startswith("```"):
            fence = not fence
        elif fence:
            continue
        elif line.startswith(("- ", "* ")):
            items.append(line[2:].strip())
        elif items and line.startswith((" ", "\t")) and line.strip() and not re.match(r"\s+([-*]|\d+\.) ", line):
            items[-1] += " " + line.strip()
    return items


def kind_of(url):
    host = (urlsplit(url).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if host in ("arxiv.org", "openreview.net") or host.endswith(".arxiv.org"):
        return "paper"
    if host == "github.com":
        return "repo"
    if host in ("x.com", "twitter.com", "mobile.twitter.com"):
        return "post"
    return "article"


def parse_entry(text, link):
    """One source line: optional `Org · `, links, separator, description, optional 🧾 receipt."""
    org = ""
    m = re.match(r"([^\[\]]+?) · ", text)
    if m:
        org, text = m.group(1).strip(), text[m.end():]
    spans = [(m.start(), m.end()) for m in LINK.finditer(text)]
    head, desc = text, ""
    if spans:
        for s in SEPARATOR.finditer(text):
            if s.start() >= spans[0][1] and not any(a <= s.start() < b for a, b in spans):
                head, desc = text[:s.start()], text[s.end():]
                break
    receipt = None
    r = RECEIPT_LINK.search(desc)
    if r:
        name = re.fullmatch(r"(?:\./)?receipts/([\w.-]+)\.md", r.group(1))
        receipt = name.group(1) if name else None
        desc = (desc[:r.start()] + desc[r.end():]).strip()
    head_links = [(m.group(1), m.group(2)) for m in LINK.finditer(head)]
    if head_links:
        title, url = head_links[0]
    else:
        title, url = plain(head), ""
    links = [{"text": plain(t), "url": link(u), "in": "head"} for t, u in head_links[1:] if link(u)]
    links += [{"text": plain(t), "url": link(u), "in": "desc"} for t, u in LINK.findall(desc) if link(u)]
    return {
        "title": plain(title), "url": link(url) if url else "", "org": org,
        "kind": kind_of(url) if url else "article", "links": links, "receipt": receipt,
        "desc": inline(desc, link), "text": plain(desc),
    }


def parse_readme(text, here=""):
    """Everything the site takes from one README."""
    link = linker("", here)
    lines = text.split("\n")
    top = sections(lines, 2)
    by_id = {a: (title, body) for a, title, body in top}
    out = {"tagline": "", "pitch": "", "lead": [], "sources_intro": [], "groups": [], "whats_new": [],
           "receipts_text": {}, "ledger": {}, "grid": {}}
    # Hero: the quote and the paragraphs before the first code block or heading.
    pre = []
    for line in lines[1:]:
        if line.startswith(("```", "## ")):
            break
        pre.append(line)
    block = "\n".join(pre)
    m = re.search(r"<!-- tagline -->(.*?)<!-- /tagline -->", block, re.S)
    quote = m.group(1).strip() if m else next((l[1:].strip() for l in pre if l.startswith(">")), "")
    out["tagline"] = inline(quote, link)
    # The pitch is a few centered lines of HTML in the README; the site keeps their
    # text only (escaped) and bolds the first line, as the README does.
    m = re.search(r"<!-- pitch -->(.*?)<!-- /pitch -->", block, re.S)
    if m:
        rows = [re.sub(r"<[^>]+>", "", r).strip() for r in re.split(r"<br\s*/?>", m.group(1))]
        rows = [html.unescape(r) for r in rows if r]
        out["pitch"] = "<br>".join(f"<b>{esc(r)}</b>" if i == 0 else esc(r) for i, r in enumerate(rows))
        pre = (block[:m.start()] + block[m.end():]).split("\n")
    paras = paragraphs(pre)
    if paras and paras[-1].rstrip().endswith((":", "：")):
        paras = paras[:-1]
    out["lead"] = [inline(p, link) for p in paras]
    if "sources" in by_id:
        body = by_id["sources"][1]
        intro = []
        for line in body:
            if HEADING.match(line) or ANCHOR.fullmatch(line.strip()):
                break
            intro.append(line)
        out["sources_intro"] = [inline(p, link) for p in paragraphs(intro)]
        for anchor, title, group_body in sections(body, 3):
            out["groups"].append({"id": anchor, "title": plain(title),
                                  "entries": [parse_entry(b, link) for b in bullets(group_body)]})
    if "whats-new" in by_id:
        out["whats_new"] = [inline(b, link) for b in bullets(by_id["whats-new"][1])]
    if "receipts" in by_id:
        body = "\n".join(by_id["receipts"][1])
        parts = re.split(r"<!-- /?(?:grid|ledger) -->", body)
        if len(parts) == 5:  # before grid, grid, between, ledger, after
            for key, part in (("intro", parts[0]), ("between", parts[2]), ("after", parts[4])):
                out["receipts_text"][key] = [inline(p, link) for p in paragraphs(part.split("\n"))]
            grid = [_cells(l) for l in parts[1].strip().split("\n") if l.strip()]
            if len(grid) > 2:
                out["grid"] = {"verified": grid[0][1:], "changed": [plain(r[0]) for r in grid[2:]]}
            ledger = [_cells(l) for l in parts[3].strip().split("\n") if l.strip()]
            if len(ledger) > 2:
                out["ledger"]["columns"] = [plain(c) for c in ledger[0]]
                rows = {}
                for r in ledger[2:]:
                    m = LINK.search(r[0])
                    name = m and re.fullmatch(r"receipts/([\w.-]+)\.md", m.group(2))
                    if name and len(r) >= 5:
                        rows[name.group(1)] = {"title": plain(m.group(1)), "question": plain(r[1]),
                                               "labels": [plain(c) for c in r[2:5]]}
                out["ledger"]["rows"] = rows
    return out


# ---------------------------------------------------------------- receipts

def load_receipts(root):
    rows = []
    for path in sorted((root / "receipts").glob("*.md")):
        if path.name == "TEMPLATE.md":
            continue
        fields, body = receipts.parse(path)
        def para(label):
            m = re.search(rf"^\*\*{label}:\*\*\s*(.*?)(?=\n\s*\n|\Z)", body, re.M | re.S)
            return plain(" ".join(m.group(1).split())) if m else ""
        rows.append({"name": path.stem, "title": fields["title"], "question": fields["question"],
                     "system": fields["system"], "year": fields["year"], "changed": fields["changed"],
                     "verified": fields["verified"], "transfer": fields["transfer"],
                     "claim": para("Claim"), "result": para("Result"), "open": para("Open"),
                     "body": body})
    order = list(receipts.CHANGED)
    return sorted(rows, key=lambda r: (order.index(r["changed"]), r["year"], r["title"]))


def localized_labels(rows, readme):
    """Translated changed/verified/transfer labels, read from a translated README's grid and ledger."""
    labels = {"changed": {}, "verified": {}, "transfer": {}}
    grid = readme.get("grid") or {}
    for key, values in (("changed", grid.get("changed", [])), ("verified", grid.get("verified", []))):
        source = receipts.CHANGED if key == "changed" else receipts.VERIFIED
        if len(values) == len(source):
            labels[key] = dict(zip(source, values))
    for r in rows:
        tr = readme.get("ledger", {}).get("rows", {}).get(r["name"])
        if tr:
            for key, value in zip(("changed", "verified", "transfer"), tr["labels"]):
                labels[key].setdefault(r[key], value)
    return labels


# ---------------------------------------------------------------- data

def collect(root=ROOT):
    readmes = {lang: parse_readme((root / name).read_text(encoding="utf-8"))
               for lang, name in LANGS.items() if (root / name).exists()}
    en = readmes["en"]
    rows = load_receipts(root)
    groups = []
    for gi, g in enumerate(en["groups"]):
        group = {"id": g["id"], "title": {"en": g["title"]}, "entries": []}
        for lang, rd in readmes.items():
            if lang == "en":
                continue
            tg = next((x for x in rd["groups"] if x["id"] == g["id"]), None)
            if tg is None and gi < len(rd["groups"]):
                tg = rd["groups"][gi]
            if tg:
                group["title"][lang] = tg["title"]
                g[lang] = tg
        for ei, e in enumerate(g["entries"]):
            entry = {k: e[k] for k in ("title", "url", "org", "kind", "links", "receipt")}
            entry["desc"], entry["text"] = {"en": e["desc"]}, {"en": e["text"]}
            for lang in readmes:
                tg = g.get(lang)
                if not tg:
                    continue
                te = next((x for x in tg["entries"] if x["url"] and x["url"] == e["url"]), None)
                if te is None and ei < len(tg["entries"]):
                    te = tg["entries"][ei]
                if te:
                    entry["desc"][lang], entry["text"][lang] = te["desc"], te["text"]
            group["entries"].append(entry)
        groups.append(group)

    i18n = {}
    for lang, rd in readmes.items():
        i18n[lang] = {"tagline": rd["tagline"], "pitch": rd["pitch"], "lead": rd["lead"], "sources_intro": rd["sources_intro"],
                      "whats_new": rd["whats_new"], "receipts_text": rd["receipts_text"],
                      "columns": rd["ledger"].get("columns", [])}
        if lang == "en":
            i18n[lang]["labels"] = {"changed": receipts.CHANGED, "verified": receipts.VERIFIED,
                                    "transfer": receipts.TRANSFER}
        else:
            i18n[lang]["labels"] = localized_labels(rows, rd)
            i18n[lang]["receipts"] = {n: {"title": r["title"], "question": r["question"]}
                                      for n, r in rd["ledger"].get("rows", {}).items()}
    entries = [e for g in groups for e in g["entries"]]
    counts = {"receipts": len(rows), **{k: sum(e["kind"] == k for e in entries) for k in KINDS}}
    return {
        "built": dt.date.today().isoformat(), "repo": REPO, "counts": counts,
        "axes": {"changed": list(receipts.CHANGED), "verified": list(receipts.VERIFIED),
                 "transfer": list(receipts.TRANSFER)},
        "receipts": [{k: v for k, v in r.items() if k != "body"} for r in rows],
        "groups": groups, "i18n": i18n,
    }, rows


def script_json(data):
    """JSON that is safe inside a <script> element: no <, > or & survives as itself."""
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return (text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
            .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


# ---------------------------------------------------------------- pages

def noscript(data):
    """A static English reading of the list for visitors without JavaScript."""
    out = ['<h2>Receipts</h2><ul>']
    for r in data["receipts"]:
        out.append(f'<li><a href="receipts/{esc(r["name"])}.html">{esc(r["title"])}</a> · {esc(r["year"])}: '
                   f'{esc(r["question"])}</li>')
    out.append("</ul><h2>Sources</h2>")
    for g in data["groups"]:
        out.append(f'<h3>{esc(g["title"]["en"])}</h3><ul>')
        for e in g["entries"]:
            title = f'<a href="{esc(e["url"])}">{esc(e["title"])}</a>' if e["url"] else esc(e["title"])
            org = f'{esc(e["org"])} · ' if e["org"] else ""
            out.append(f'<li>{org}{title}: {e["desc"]["en"]}</li>')
        out.append("</ul>")
    return "\n".join(out)


RECEIPT_PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>{title} · Awesome RSI Receipts</title>
<meta name="description" content="{question}">
<link rel="icon" href="{icon}">
<style>{css}</style>
<script>try{{var t=localStorage.getItem("rsi-theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="../index.html"><i aria-hidden="true"></i>RSI Receipts</a>
  <nav class="links" aria-label="Site"><a href="../index.html#grid">Grid</a><a href="../index.html#receipts">Receipts</a><a href="../index.html#sources">Sources</a></nav>
  <span class="sp"></span>
  <button class="btn" id="theme" type="button" aria-label="Switch light or dark theme">◐</button>
  <a class="btn primary" href="{repo}">GitHub</a>
</div></header>
<main id="main" class="wrap receipt">
  <p class="crumb"><a href="../index.html#receipts">← All receipts</a></p>
  <h1>{title}</h1>
  <p class="meta">{system} · {year}</p>
  <div class="badges">{badges}</div>
  <div class="ask"><span>Before you rely on it, ask</span><p>{question}</p></div>
  <article class="prose">
{body}
  </article>
  <nav class="pager" aria-label="Other receipts">{pager}</nav>
  <p class="src"><a href="{source}">View this receipt's source on GitHub</a> · <a href="{edit}">Suggest a correction</a></p>
</main>
<footer><div class="wrap"><p><a href="{repo}">orangejustin/awesome-rsi-receipts</a> · <a href="{repo}/blob/main/CONTRIBUTING.md">Contributing</a> · MIT</p></div></footer>
<script>document.getElementById("theme").onclick=function(){{var d=document.documentElement,n=(d.dataset.theme||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"))=="dark"?"light":"dark";d.dataset.theme=n;try{{localStorage.setItem("rsi-theme",n)}}catch(e){{}}}}</script>
</body>
</html>
"""


def badges(r):
    return (f'<span class="badge c-{esc(r["changed"])}" title="What changed">{esc(receipts.CHANGED[r["changed"]])}</span>'
            f'<span class="badge v-{esc(r["verified"])}" title="Who checked">{esc(receipts.VERIFIED[r["verified"]])}</span>'
            f'<span class="badge t-{esc(r["transfer"])}" title="Elsewhere">Elsewhere: {esc(receipts.TRANSFER[r["transfer"]])}</span>')


def receipt_page(r, prev, nxt, css, icon):
    link = linker("receipts/", "receipts/")
    pager = ""
    if prev:
        pager += f'<a href="{esc(prev["name"])}.html" rel="prev">← {esc(prev["title"])}</a>'
    if nxt:
        pager += f'<a class="next" href="{esc(nxt["name"])}.html" rel="next">{esc(nxt["title"])} →</a>'
    return RECEIPT_PAGE.format(
        title=esc(r["title"]), question=esc(r["question"]), system=esc(r["system"]), year=esc(r["year"]),
        badges=badges(r), body=markdown(r["body"], link), pager=pager, css=css, icon=icon, repo=REPO,
        source=f"{BLOB}receipts/{esc(r['name'])}.md", edit=f"{REPO}/edit/main/receipts/{esc(r['name'])}.md")


def logo(root):
    """assets/logo.svg inlined, so the page still loads nothing from elsewhere."""
    path = root / "assets" / "logo.svg"
    if not path.exists():
        return ""
    svg = path.read_text(encoding="utf-8")
    m = re.search(r"<svg\b[^>]*>", svg)
    if not m:
        return ""
    head = re.sub(r"""\s(?:width|height|role|aria-label|class)\s*=\s*(?:"[^"]*"|'[^']*')""", "", m.group(0))
    svg = head + svg[m.end():].strip()
    return svg.replace("<svg", '<svg class="logo" aria-hidden="true" focusable="false"', 1)


def sources_index(data):
    """A machine-readable copy of the list, in English, for agents that read it as data.
    Sections keep the README's order; an entry's section is its tag."""
    def absolute(url):
        if not url or urlsplit(url).scheme:
            return url
        m = re.fullmatch(r"receipts/([\w.-]+)\.html(#.*)?", url)
        return BLOB + f"receipts/{m.group(1)}.md" + (m.group(2) or "") if m else url
    return {
        "about": "Evidence behind claims that AI agents improve themselves. Each summary says what the "
                 "source found and where its evidence stops. Guidance for agents: " + BLOB + "AGENTS.md",
        "built": data["built"], "repo": REPO, "counts": data["counts"],
        "receipts": [{"name": r["name"], "title": r["title"], "question": r["question"], "claim": r["claim"],
                      "result": r["result"], "open": r["open"], "changed": r["changed"], "verified": r["verified"], "transfer": r["transfer"],
                      "url": BLOB + f"receipts/{r['name']}.md"} for r in data["receipts"]],
        "sections": [{"id": g["id"], "title": g["title"]["en"], "readme": REPO + "#" + g["id"],
                      "entries": [{"title": e["title"], "url": absolute(e["url"]), "org": e["org"], "kind": e["kind"],
                                   "summary": e["text"]["en"],
                                   "receipt": BLOB + f"receipts/{e['receipt']}.md" if e["receipt"] else None,
                                   "links": [{"text": l["text"], "url": absolute(l["url"])} for l in e["links"]]}
                                  for e in g["entries"]]}
                     for g in data["groups"]],
    }


def build(out=ROOT / "_site", root=ROOT):
    template = (Path(__file__).resolve().parent / "template.html").read_text(encoding="utf-8")
    data, rows = collect(root)
    css = re.search(r"<style>(.*?)</style>", template, re.S).group(1)
    icon = re.search(r'<link rel="icon" href="([^"]+)">', template).group(1)
    en = data["i18n"]["en"]
    fills = {"__DATA__": script_json(data), "<!--__NOSCRIPT__-->": noscript(data), "__BUILT__": esc(data["built"]),
             "__TAGLINE__": en["tagline"], "__PITCH__": en["pitch"], "__LOGO__": logo(root),
             "__LEAD__": "".join(f'<p class="lead">{p}</p>' for p in en["lead"])}
    page = re.sub("|".join(map(re.escape, fills)), lambda m: fills[m.group(0)], template)
    out = Path(out).resolve()
    if out.exists():
        # Only ever wipe a folder this script made, or an empty one, so a mistyped
        # --out can never delete the checkout or the receipts.
        if out in (root.resolve(), *root.resolve().parents) or not (out / MARKER).exists() and any(out.iterdir()):
            raise SystemExit(f"refusing to replace {out}: not empty and not a folder this script built")
        shutil.rmtree(out)
    (out / "receipts").mkdir(parents=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    (out / MARKER).write_text("built by site/build.py\n", encoding="utf-8")
    (out / "sources.json").write_text(json.dumps(sources_index(data), ensure_ascii=False, indent=1) + "\n",
                                      encoding="utf-8")
    for i, r in enumerate(rows):
        prev = rows[i - 1] if i else None
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        (out / "receipts" / f"{r['name']}.html").write_text(receipt_page(r, prev, nxt, css, icon), encoding="utf-8")
    return data


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "_site"), help="output directory (default: _site/)")
    a = ap.parse_args(argv)
    data = build(Path(a.out))
    c = data["counts"]
    print(f"built {a.out}: {c['receipts']} receipts, {c['paper']} papers, {c['repo']} repos, "
          f"{c['article']} articles, {c['post']} posts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
