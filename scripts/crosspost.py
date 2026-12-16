"""Turn each Trust Layer edition page into Markdown for dev.to, Hashnode and similar sites.

Reads src/pages/trust-layer/NN.astro, writes crosspost/tl-NN.md with dev.to front matter
(published: false, canonical_url pointing back at this blog). Standard library only.

  python3 scripts/crosspost.py
"""
from __future__ import annotations

import json
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://anupsahoo.github.io"
REPO = "https://github.com/anupsahoo/trust-layer"
NEWSLETTER = "https://www.linkedin.com/newsletters/the-trust-layer-7470785250013388800/"
TAGS = "ai, agents, testing, python"


class ToMarkdown(HTMLParser):
    def __init__(self, page_url: str):
        super().__init__(convert_charrefs=True)
        self.page_url, self.out, self.buf = page_url, [], []
        self.in_pre = self.in_run = self.in_caption = False
        self.lang, self.href, self.images = "", "", []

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
    foot = [
        "---",
        f"*This is edition {n} of The Trust Layer. It was first published at [{url.replace('https://', '')}]({url}), where every step runs live in your browser.*",
        f"*The code is in [anupsahoo/trust-layer]({REPO + ('/tree/main/editions/' + folder.group(1) if folder else '')}). The same check runs on your own agent's logs with `check.py`.*",
        f"*I publish one edition a week. [Subscribe to The Trust Layer]({NEWSLETTER}).*",
    ]
    front = ["---", f"title: {json.dumps(title)}", "published: false", f"description: {json.dumps(description)}",
             f"tags: {TAGS}", f"canonical_url: {url}"] + ([f"cover_image: {cover}"] if cover else []) + ["---", ""]
    out = ROOT / "crosspost" / f"tl-{n}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(front) + "\n\n".join(blocks + foot) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    for page in sorted((ROOT / "src" / "pages" / "trust-layer").glob("[0-9]*.astro")):
        print(build(page).relative_to(ROOT))
