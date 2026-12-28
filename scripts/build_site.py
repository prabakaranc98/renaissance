#!/usr/bin/env python3
"""Build the renaissance static site from markdown into docs/."""

from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
DOCS = ROOT / "docs"
SITE = ROOT / "site"

NAV = [
    ("Overview", "/"),
    ("Courses", "/courses/"),
    ("Mini", "/mini/"),
    ("Seminar", "/seminar/"),
    ("Reading", "/reading/"),
    ("Notes", "/notes/"),
    ("Showcase", "/showcase/"),
    ("Later", "/later/"),
]


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()
    return meta, text[end + 5 :]


def page_url(md_path: Path) -> str:
    rel = md_path.relative_to(CONTENT).as_posix()
    if rel == "index.md":
        return "/"
    if rel.endswith("/index.md"):
        return "/" + rel[: -len("index.md")]
    if rel.endswith(".md"):
        return "/" + rel[: -3] + "/"
    raise ValueError(rel)


def output_path(url: str) -> Path:
    if url == "/":
        return DOCS / "index.html"
    return DOCS / url.strip("/") / "index.html"


def depth_prefix(url: str) -> str:
    if url == "/":
        return ""
    return "../" * url.strip("/").count("/") + "../" if url.endswith("/") else "../" * (url.strip("/").count("/") + 1)


def rewrite_href(href: str, prefix: str) -> str:
    if href.startswith(("http://", "https://", "mailto:", "#")):
        return href
    if href.startswith("/"):
        target = href[1:]
        if target == "":
            return prefix if prefix else "./"
        return prefix + target
    return href


def render_markdown(body: str, prefix: str) -> str:
    rendered = markdown.markdown(
        body,
        extensions=["extra", "sane_lists", "toc"],
        output_format="html5",
    )

    def replace_href(match: re.Match[str]) -> str:
        return f'href="{html.escape(rewrite_href(match.group(1), prefix), quote=True)}"'

    def replace_src(match: re.Match[str]) -> str:
        return f'src="{html.escape(rewrite_href(match.group(1), prefix), quote=True)}"'

    rendered = re.sub(r'href="([^"]+)"', replace_href, rendered)
    rendered = re.sub(r'src="([^"]+)"', replace_src, rendered)
    return rendered


def nav_html(current: str, prefix: str) -> str:
    items = []
    for label, href in NAV:
        active = current == href or (href != "/" and current.startswith(href))
        cls = ' class="here"' if active else ""
        items.append(f'<a href="{rewrite_href(href, prefix)}"{cls}>{html.escape(label)}</a>')
    return "\n".join(items)


def layout(meta: dict[str, str], body_html: str, url: str) -> str:
    prefix = depth_prefix(url)
    title = meta.get("title", "Renaissance")
    dek = meta.get("dek", "")
    kicker = meta.get("kicker", "Renaissance")
    date = meta.get("date", "27 Dec 2026")
    kind = meta.get("kind", "page")
    page_title = "Renaissance" if url == "/" else f"{title} · Renaissance"
    dek_html = f'<p class="lede">{html.escape(dek)}</p>' if dek else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(page_title)}</title>
  <meta name="description" content="{html.escape(dek or title)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,400;6..72,600&family=Young+Serif&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="header wide">
    <a class="wordmark" href="{rewrite_href("/", prefix)}">Renaissance</a>
    <nav class="nav" aria-label="Primary">
      {nav_html(url, prefix)}
    </nav>
  </header>
  <main id="main" class="wide shell split">
    <aside class="split-s">
      <div class="facts">
        <p class="fx-s">{html.escape(kicker)}</p>
        <p>{html.escape(kind)}</p>
        <p><time>{html.escape(date)}</time></p>
      </div>
    </aside>
    <article class="split-m piece">
      <p class="kicker">{html.escape(kicker)} · {html.escape(kind)} · {html.escape(date)}</p>
      <header class="head">
        <h1>{html.escape(title)}</h1>
        {dek_html}
      </header>
      <div class="body">
        {body_html}
      </div>
    </article>
  </main>
  <footer class="footer">
    <div class="wide">
      <p>Renaissance is the hub for learning, studying, teaching, and showing AI work in 2027.</p>
      <p class="quiet">Courses, mini courses, seminar, reading, notes, showcase, and later problems, research, and experiments.</p>
    </div>
  </footer>
</body>
</html>
"""


def collect_pages() -> list[Path]:
    return sorted(CONTENT.rglob("*.md"))


def build() -> None:
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)
    assets = DOCS / "assets"
    assets.mkdir()
    shutil.copy2(SITE / "site.css", assets / "site.css")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")

    for md_path in collect_pages():
        meta, body = parse_front_matter(md_path.read_text(encoding="utf-8"))
        url = page_url(md_path)
        prefix = depth_prefix(url)
        body_html = render_markdown(body, prefix)
        out = output_path(url)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(layout(meta, body_html, url), encoding="utf-8")

    not_found = layout(
        {
            "title": "Page not found",
            "dek": "That address is not part of renaissance.",
            "kicker": "Renaissance",
            "kind": "page",
            "date": "27 Dec 2026",
        },
        '<p><a href="./">Return to the overview</a>.</p>',
        "/",
    )
    (DOCS / "404.html").write_text(not_found, encoding="utf-8")


if __name__ == "__main__":
    build()
