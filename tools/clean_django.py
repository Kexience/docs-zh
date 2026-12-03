#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Clean docs.djangoproject.com HTML into Markdown (no translation).

Outputs:
  .cache/docs.djangoproject.com/md/<path>.md   cleaned Markdown
  .cache/docs.djangoproject.com/clean.json     per-page size stats
"""
import json
import os
import re
import sys
import urllib.parse

from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = sys.argv[1] if len(sys.argv) > 1 else "6.1"
HOST = "docs.djangoproject.com"
CACHE = os.path.join(ROOT, ".cache", HOST)
BASE = f"https://{HOST}/en/{VER}/"

LANG = {
    "default": "python", "python": "python", "py": "python", "pycon": "pycon",
    "pytb": "pytb", "django": "django", "html": "html", "jinja": "jinja",
    "sql": "sql", "bash": "bash", "console": "console", "shell": "bash",
    "json": "json", "ini": "ini", "cfg": "ini", "yaml": "yaml", "js": "javascript",
    "javascript": "javascript", "toml": "toml", "xml": "xml", "http": "http",
    "text": "text", "none": "text", "bash-session": "console", "makefile": "makefile",
    "rst": "rst", "diff": "diff", "rss": "xml", "powershell": "powershell",
}

ADM = {
    "note": "注意", "warning": "警告", "seealso": "参见", "tip": "提示",
    "hint": "提示", "important": "重要", "caution": "小心", "danger": "危险",
    "error": "错误", "attention": "注意", "admonition": "说明",
}

SKIP_CLASS = {"headerlink", "link-target", "linenos"}


def inline(node, page_url):
    """Render children of node as inline Markdown."""
    parts, codes = [], []

    def sub(n):
        if isinstance(n, NavigableString):
            return re.sub(r"[ \t\r\n]+", " ", str(n))
        if not isinstance(n, Tag):
            return ""
        cls = n.get("class") or []
        tag = n.name
        if "headerlink" in cls:
            return ""
        if tag in ("label", "input", "select", "option", "textarea", "button"):
            return ""
        if tag in ("span", "abbr", "kbd", "samp", "var", "small", "cite", "dfn", "b", "i", "u"):
            if "versionmodified" in cls:
                pass
            return "".join(sub(c) for c in n.children)
        if tag in ("strong", "b"):
            t = "".join(sub(c) for c in n.children).strip()
            return f"**{t}**" if t else ""
        if tag in ("em", "i"):
            t = "".join(sub(c) for c in n.children).strip()
            return f"*{t}*" if t else ""
        if tag == "code":
            t = n.get_text()
            codes.append(t)
            return f"\x00{len(codes)-1}\x00"
        if tag == "a":
            t = "".join(sub(c) for c in n.children).strip()
            href = n.get("href", "")
            if not href or href.startswith("#"):
                frag = href
                return f"[{t}]({frag})" if t and frag and frag != "#" else t
            url = urllib.parse.urljoin(page_url, href)
            url = url.split("#")[0] if not url.split("#")[1:] else url
            return f"[{t}]({url})" if t else ""
        if tag == "img":
            src = n.get("src", "")
            src = urllib.parse.urljoin(page_url, src)
            return f"![{n.get('alt','')}]({src})"
        if tag == "br":
            return "  \n"
        if tag in ("sup", "sub"):
            return "".join(sub(c) for c in n.children)
        if tag == "pre":
            return ""
        return "".join(sub(c) for c in n.children)

    out = "".join(sub(c) for c in node.children)
    out = out.replace("¶", "")
    out = re.sub(r"[ \t]+", " ", out).strip()
    for i, c in enumerate(codes):
        out = out.replace(f"\x00{i}\x00", "`" + c + "`")
    return out


def code_block(div_or_pre, page_url):
    """Render a <pre> (optionally from div.highlight) as a fenced block."""
    lang = "text"
    node = div_or_pre
    if node.name == "pre":
        hl = None
        par = node.parent
        while par is not None and isinstance(par, Tag):
            for c in par.get("class") or []:
                if c.startswith("highlight-"):
                    hl = c
                    break
            if hl or par.name in ("article", "section", "body"):
                break
            par = par.parent
        if hl:
            lang = LANG.get(hl[len("highlight-"):], hl[len("highlight-"):])
    if node.name != "pre":
        for c in node.get("class") or []:
            if c.startswith("highlight-"):
                lang = LANG.get(c[len("highlight-"):], c[len("highlight-"):])
        pre = node.find("pre")
        if pre is None:
            pre = node
        node = pre
    text = node.get_text()
    text = text.replace("\u00a0", " ")
    if not text.endswith("\n"):
        text += "\n"
    fence = "```"
    while fence in text:
        fence += "`"
    return f"{fence}{lang}\n{text}{fence}"


def blocks(node, page_url, indent=0, depth=0):
    out = []
    for child in node.children:
        s = block(child, page_url, indent, depth)
        if s and s.strip():
            out.append(s.rstrip())
    return "\n\n".join(out)


def block(n, page_url, indent=0, depth=0):
    if isinstance(n, NavigableString):
        t = re.sub(r"[ \t\r\n]+", " ", str(n)).strip()
        return t
    if not isinstance(n, Tag):
        return ""
    tag = n.name
    cls = set(n.get("class") or [])

    if "headerlink" in cls:
        return ""
    if tag in ("script", "style", "nav", "input", "label", "select", "option", "textarea", "button"):
        return ""
    if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
        lvl = int(tag[1])
        t = inline(n, page_url).strip()
        return "#" * lvl + " " + t if t else ""
    if tag == "p":
        t = inline(n, page_url)
        return t
    if tag == "pre":
        return code_block(n, page_url)
    if tag == "div" and any(c.startswith("highlight-") for c in cls):
        return code_block(n, page_url)
    if tag == "div" and "console-block" in cls:
        titles = {}
        for lb in n.find_all("label"):
            fid = lb.get("for") or ""
            title = lb.get("title") or ""
            if fid and title:
                titles[fid] = title
        parts = []
        for sec in n.find_all("section"):
            keys = [c for c in (sec.get("class") or []) if c.startswith("c-content-")]
            blob = blocks(sec, page_url, depth=depth + 1)
            if not blob.strip():
                continue
            key = keys[0][len("c-content-"):] if keys else ""
            title = titles.get(f"c-tab-{key}") or {"unix": "Linux/macOS", "win": "Windows"}.get(key, "")
            parts.append((f"**{title}**\n\n" if title else "") + blob)
        return "\n\n".join(parts)
    if tag == "div" and "literal-block-wrapper" in cls:
        cap = n.find(class_="code-block-caption")
        body = n.find("pre")
        parts = []
        if cap:
            cap.find(class_="headerlink") and [x.decompose() for x in cap.find_all(class_="headerlink")]
            t = inline(cap, page_url).strip().strip("`")
            if t:
                parts.append(f"**{t}**")
        if body is not None:
            parts.append(code_block(body, page_url))
        return "\n\n".join(parts)
    if tag == "div" and "admonition" in cls:
        kinds = [c for c in cls if c in ADM]
        kind = kinds[0] if kinds else "admonition"
        title_el = n.find(class_="admonition-title")
        title = inline(title_el, page_url).strip() if title_el else ""
        if not title:
            title = ADM[kind]
        if title_el:
            title_el.extract()
        body = blocks(n, page_url, depth=depth + 1)
        lines = [f"> **{title}**", ">"]
        for ln in body.split("\n"):
            lines.append("> " + ln if ln.strip() else ">")
        return "\n".join(lines)
    if tag in ("div",) and (cls & {"versionadded", "versionchanged", "deprecated"}):
        return blocks(n, page_url, depth=depth + 1)
    if tag in ("ul", "ol"):
        items = []
        ordered = tag == "ol"
        start = int(n.get("start") or 1)
        for i, li in enumerate(n.find_all("li", recursive=False)):
            marker = f"{start + i}." if ordered else "-"
            inner = blocks(li, page_url, depth=depth + 1)
            inner_lines = inner.split("\n")
            pad = " " * (len(marker) + 1)
            first = f"{marker} {inner_lines[0]}" if inner_lines and inner_lines[0].strip() else marker
            rest = [pad + ln if ln.strip() else "" for ln in inner_lines[1:]]
            items.append("\n".join([first] + rest))
        return "\n".join(items)
    if tag == "dl":
        out = []
        for child in n.children:
            if not isinstance(child, Tag):
                continue
            if child.name == "dt":
                out.append(f"**{inline(child, page_url).strip()}**")
            elif child.name == "dd":
                out.append(blocks(child, page_url, depth=depth + 1))
        return "\n\n".join([o for o in out if o.strip()])
    if tag == "table":
        return table(n, page_url)
    if tag == "blockquote":
        body = blocks(n, page_url, depth=depth + 1)
        return "\n".join("> " + ln if ln.strip() else ">" for ln in body.split("\n"))
    if tag == "hr":
        return "---"
    if tag in ("section", "article", "main", "div", "span", "details", "summary", "figure", "header", "footer"):
        if "figure" == tag:
            img = n.find("img")
            cap = n.find("figcaption")
            parts = []
            if img is not None:
                parts.append(block(img, page_url))
            if cap is not None:
                parts.append(inline(cap, page_url))
            return "\n\n".join(p for p in parts if p.strip())
        return blocks(n, page_url, depth=depth + 1)
    if tag == "img":
        return f"![{n.get('alt','')}]({urllib.parse.urljoin(page_url, n.get('src',''))})"
    return inline(n, page_url)


def cell_text(el, page_url):
    t = inline(el, page_url).replace("\n", " ").replace("|", "\\|")
    return re.sub(r"\s+", " ", t).strip()


def table(n, page_url):
    rows = n.find_all("tr")
    if not rows:
        return ""
    grid = []
    for tr in rows:
        cells = tr.find_all(["th", "td"], recursive=False)
        if not cells:
            continue
        grid.append([cell_text(c, page_url) for c in cells])
    if not grid:
        return ""
    width = max(len(r) for r in grid)
    grid = [r + [""] * (width - len(r)) for r in grid]
    head = grid[0]
    body = grid[1:]
    lines = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] * width) + "|"]
    for r in body:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def clean(html, page_url):
    soup = BeautifulSoup(html, "html.parser")
    canon = soup.find("link", rel="canonical")
    if canon and canon.get("href", "").startswith(BASE):
        page_url = canon["href"]
    art = soup.find("article", id="docs-content") or soup.find("article") or soup.find("main")
    if art is None:
        raise RuntimeError("no content")
    for a in art.find_all("a", class_="headerlink"):
        a.decompose()
    for a in art.find_all("a", class_="link-target"):
        a.decompose()
    md = blocks(art, page_url)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    return md


def main():
    idx = json.load(open(os.path.join(CACHE, "index.json"), encoding="utf-8"))
    outdir = os.path.join(CACHE, "md")
    stats = []
    for p in idx["pages"]:
        html = open(os.path.join(ROOT, p["cache"]), encoding="utf-8").read()
        try:
            md = clean(html, p["url"])
        except Exception as e:  # noqa: BLE001
            print("FAIL", p["url"], e)
            stats.append({**p, "md_bytes": 0, "error": str(e)})
            continue
        dest = os.path.join(outdir, p["local_path"].replace("/", os.sep))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(md)
        stats.append({**p, "md_chars": len(md)})
    json.dump(stats, open(os.path.join(CACHE, "clean.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    nonrel = [s for s in stats if not s["local_path"].startswith("releases/")]
    print(f"cleaned {len(stats)} pages; core(non-release) {len(nonrel)} pages, "
          f"{sum(s.get('md_chars',0) for s in nonrel)} chars")
    print(f"all: {sum(s.get('md_chars',0) for s in stats)} chars")


if __name__ == "__main__":
    sys.exit(main())
