"""Turn each Trust Layer edition page into Markdown for dev.to, Hashnode and similar sites.

Reads src/editions/NN.astro, writes crosspost/tl-NN.md with dev.to front matter
(published: false, canonical_url pointing back at this blog). Standard library only.

Only editions that are live by their date in src/data/trust-layer.ts are written.
--all also writes scheduled ones (the copies stay unpublished; they are for reference).

  python3 scripts/crosspost.py [--all]
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://anupsahoo.github.io"
REPO = "https://github.com/anupsahoo/trust-layer"
NEWSLETTER = "https://www.linkedin.com/newsletters/the-trust-layer-7470785250013388800/"
TAGS = "ai, agents, testing, python"
# How readers run the edition's check on their own logs, where the default below is not true for an edition.
CHECK_LINE = {
    "25": "The same check runs on your own agent's logs with `trustlayer-evals giveup`, from `pip install \"trustlayer-evals>=0.7.0\"`.",
    "26": "The same check runs on your own agent's logs with `trustlayer-evals giveup --handoff-age 24`, from `pip install \"trustlayer-evals>=0.8.0\"`.",
    "27": "The same check runs on your own agent's logs with `trustlayer-evals approvals`, from `pip install \"trustlayer-evals>=0.8.0\"`.",
    "28": "The same check runs on your own records with `trustlayer-evals audit`, from `pip install \"trustlayer-evals>=0.8.0\"`.",
    "29": "Your own runs from the benchmark go through the same checks with `trustlayer-evals adapt tau2`, from `pip install \"trustlayer-evals>=0.8.0\"`.",
}


class ToMarkdown(HTMLParser):
    def __init__(self, page_url: str):
        super().__init__(convert_charrefs=True)
        self.page_url, self.out, self.buf = page_url, [], []
        self.in_pre = self.in_run = self.in_caption = False
        self.lang, self.href, self.images = "", "", []
        self.table, self.row = None, None

    def flush(self, wrap: str = "{}") -> None:
        text = "".join(self.buf).strip()
        self.buf = []
        if text:
            self.out.append(wrap.format(text))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div" and "tl-run" in (a.get("class") or ""):
            self.in_run, self.buf = True, []
        elif self.in_run:
            return
        elif tag == "pre":
            self.in_pre, self.lang, self.buf = True, "", []
        elif tag == "code" and self.in_pre:
            self.lang = (a.get("class") or "").replace("language-", "")
        elif tag == "img":
            src = a.get("src", "")
            src = SITE + src if src.startswith("/") else src
            self.images.append(src)
            self.out.append(f"![{a.get('alt', '')}]({src})")
        elif tag == "figcaption":
            self.in_caption, self.buf = True, []
        elif tag == "br":
            self.buf.append("  \n")
        elif tag == "a":
            self.href = a.get("href", "")
            self.buf.append("[")
        elif tag in ("p", "h2", "h3"):
            self.buf = []
        elif tag == "table":
            self.table = []
        elif tag == "tr":
            self.row = []
        elif tag in ("th", "td"):
            self.buf = []

    def handle_endtag(self, tag):
        if tag == "div" and self.in_run:
            cmd = re.search(r"python3 [^\n]+", "".join(self.buf))
            self.buf, self.in_run = [], False
            if cmd:
                self.out.append(f"**Run this step live in your browser:** [`{cmd.group(0).strip()}`]({self.page_url})")
        elif self.in_run:
            return
        elif tag == "pre":
            code = "".join(self.buf).rstrip("\n")
            self.buf, self.in_pre = [], False
            self.out.append(f"```{self.lang}\n{code}\n```")
        elif tag == "figcaption":
            self.in_caption = False
            self.flush("*{}*")
        elif tag == "a":
            self.buf.append(f"]({self.href})")
        elif tag == "p":
            self.flush()
        elif tag == "h2":
            self.flush("## {}")
        elif tag == "h3":
            self.flush("### {}")
        elif tag in ("th", "td") and self.row is not None:
            self.row.append("".join(self.buf).strip().replace("|", "\\|"))
            self.buf = []
        elif tag == "tr" and self.table is not None:
            self.table.append(self.row)
        elif tag == "table" and self.table:
            lines = ["| " + " | ".join(r) + " |" for r in self.table]
            lines.insert(1, "|" + "---|" * len(self.table[0]))
            self.out.append("\n".join(lines))
            self.table = None

    def handle_data(self, data):
        self.buf.append(data)


def build(page: Path) -> Path:
    n = page.stem
    src = page.read_text(encoding="utf-8")
    body = json.loads(next(l for l in src.split("\n") if l.startswith("const body = "))[len("const body = "):].rstrip(";"))
    title, description = (json.loads(x) for x in re.search(r'title=\{("(?:[^"\\]|\\.)*")\}\s+description=\{("(?:[^"\\]|\\.)*")\}', src).groups())
    url = f"{SITE}/trust-layer/{n}"
    md = ToMarkdown(url)
    md.feed(body)
    blocks = md.out
    cover = md.images[0] if md.images else ""
    if cover and blocks and blocks[0].endswith(f"({cover})"):
        blocks = blocks[1:]                      # the cover goes in the front matter
    folder = re.search(r"trust-layer/tree/main/editions/([a-z0-9-]+)", src)
    check_line = CHECK_LINE.get(n, "The same check runs on your own agent's logs with `check.py`.")
    foot = [
        "---",
        f"*This is edition {n} of The Trust Layer. It was first published at [{url.replace('https://', '')}]({url}), where every step runs live in your browser.*",
        f"*The code is in [anupsahoo/trust-layer]({REPO + ('/tree/main/editions/' + folder.group(1) if folder else '')}). {check_line}*",
        f"*I publish one edition every two weeks. [Subscribe to The Trust Layer]({NEWSLETTER}).*",
    ]
    front = ["---", f"title: {json.dumps(title, ensure_ascii=False)}", "published: false", f"description: {json.dumps(description, ensure_ascii=False)}",
             f"tags: {TAGS}", f"canonical_url: {url}"] + ([f"cover_image: {cover}"] if cover else []) + ["---", ""]
    out = ROOT / "crosspost" / f"tl-{n}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(front) + "\n\n".join(blocks + foot) + "\n", encoding="utf-8")
    return out


def live_issues() -> set[int]:
    """Issues whose date in src/data/trust-layer.ts has come (03:30 UTC on that day)."""
    data = (ROOT / "src" / "data" / "trust-layer.ts").read_text(encoding="utf-8")
    data = "\n".join(l for l in data.split("\n") if not l.lstrip().startswith("//"))
    now = datetime.now(timezone.utc)
    return {int(n) for n, d in re.findall(r'issue: (\d+),\s+date: "(\d{4}-\d\d-\d\d)"', data)
            if datetime.fromisoformat(d + "T03:30:00+00:00") <= now}


if __name__ == "__main__":
    live = live_issues()
    for page in sorted((ROOT / "src" / "editions").glob("[0-9]*.astro")):
        if "--all" in sys.argv or int(page.stem) in live:
            print(build(page).relative_to(ROOT))
