#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch orca.dev/docs pages and convert the article body to Markdown.

Outputs:
  .cache/orca.dev/raw/<slug>.html     raw page HTML (cache)
  .cache/orca.dev/pages/<slug>.md     cleaned Markdown (pre-translation)
  .cache/orca.dev/pages/_index.json   url -> slug / local path / sha256 map
"""
import hashlib
import html
import json
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "orca.dev")
RAW = os.path.join(CACHE, "raw")
PAGES = os.path.join(CACHE, "pages")
HOST = "orca.dev"

DROP_TAGS = {"nav", "form", "script", "style", "svg", "button", "input", "template"}
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "col", "area", "base", "wbr"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs=None, parent=None):
        self.tag = tag
        self.attrs = dict(attrs or [])
        self.children = []
        self.parent = parent

    def cls(self):
        return self.attrs.get("class", "") or ""

    def text(self):
        out = []
        for c in self.children:
            out.append(c if isinstance(c, str) else c.text())
        return "".join(out)


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs, self.stack[-1]))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def parse(page):
    b = TreeBuilder()
    b.feed(page)
    return b.root


def find(node, tag, cls_kw=None):
    for c in node.children:
        if isinstance(c, str):
            continue
        if c.tag == tag and (cls_kw is None or cls_kw in c.cls()):
            return c
        r = find(c, tag, cls_kw)
        if r is not None:
            return r
    return None


def all_with(node, tag, pred=None, out=None):
    out = [] if out is None else out
    for c in node.children:
        if isinstance(c, str):
            continue
        if c.tag == tag and (pred is None or pred(c)):
            out.append(c)
        all_with(c, tag, pred, out)
    return out


def walk(node, fn):
    for c in list(node.children):
        if isinstance(c, str):
            continue
        fn(c)


# ---------------------------------------------------------------- inline

def esc_inline(t):
    return t


def render_inline(node):
    parts = []
    for c in node.children:
        if isinstance(c, str):
            parts.append(re.sub(r"\s+", " ", c.replace("\u00a0", " ")))
            continue
        t = c.tag
        if t in DROP_TAGS:
            continue
        if t == "br":
            parts.append("  \n")
        elif t == "code":
            txt = c.text()
            fence = "`"
            while fence in txt:
                fence += "`"
            pad = " " if (txt.startswith("`") or txt.endswith("`")) else ""
            parts.append(f"{fence}{pad}{txt}{pad}{fence}")
        elif t == "strong" or t == "b":
            inner = render_inline(c).strip()
            parts.append(f"**{inner}**" if inner else "")
        elif t == "em" or t == "i":
            inner = render_inline(c).strip()
            parts.append(f"*{inner}*" if inner else "")
        elif t == "a":
            inner = render_inline(c).strip()
            href = c.attrs.get("href", "")
            if not inner:
                continue
            parts.append(f"[{inner}]({href})" if href else inner)
        elif t == "img":
            src = c.attrs.get("src", "")
            alt = (c.attrs.get("alt") or "").strip()
            parts.append(f"![{alt}]({src})")
        else:
            parts.append(render_inline(c))
    out = "".join(parts)
    out = re.sub(r"[ \t]+", " ", out)
    out = re.sub(r" *\n *", "\n", out)
    return out.strip()


# ---------------------------------------------------------------- blocks

def indent_block(text, prefix):
    return "\n".join((prefix + ln) if ln.strip() else prefix.rstrip() for ln in text.split("\n"))


def is_block(node):
    return node.tag in {"p", "div", "ul", "ol", "pre", "table", "blockquote", "aside",
                        "figure", "h1", "h2", "h3", "h4", "hr", "header", "article", "section"}


def render_blocks(node):
    blocks = []
    buf = []

    def flush():
        if buf:
            txt = render_inline_parts(buf)
            if txt.strip():
                blocks.append(txt.strip())
            del buf[:]

    for c in node.children:
        if isinstance(c, str):
            if c.strip():
                buf.append(c)
            continue
        if c.tag in DROP_TAGS:
            continue
        if c.tag == "div" and "md:hidden" in c.cls():
            continue
        if is_block(c):
            flush()
            r = render_block(c)
            if r.strip():
                blocks.append(r.strip())
        else:
            buf.append(c)
    flush()
    return "\n\n".join(blocks)


class InlineWrap:
    def __init__(self, node):
        self.children = [node]


def render_inline_parts(parts):
    w = InlineWrap(None)
    w.children = parts
    return render_inline(w)


def render_block(n):
    t = n.tag
    if t in ("h1", "h2", "h3", "h4"):
        level = {"h1": 1, "h2": 2, "h3": 3, "h4": 4}[t]
        return "#" * level + " " + render_inline(n).replace("\n", " ").strip()
    if t == "hr":
        return "---"
    if t == "pre":
        code = n.text()
        code = code.replace("\r\n", "\n").replace("\u00a0", " ")
        if code.endswith("\n"):
            code = code[:-1]
        lang = n.attrs.get("data-language") or n.attrs.get("lang") or ""
        return "```" + lang + "\n" + code + "\n```"
    if t == "ul" or t == "ol":
        return render_list(n, 0)
    if t == "table":
        return render_table(n)
    if t == "blockquote":
        return indent_block(render_blocks(n), "> ")
    if t == "aside":
        return render_aside(n)
    if t == "figure":
        return render_figure(n)
    if t in ("article", "header", "section", "div", "p"):
        txt = render_blocks(n)
        return txt
    return render_inline(n)


def render_list(node, depth):
    ordered = node.tag == "ol"
    lines = []
    idx = 1
    for li in [c for c in node.children if not isinstance(c, str) and c.tag == "li"]:
        inline_parts = []
        nested = []
        for c in li.children:
            if isinstance(c, str):
                inline_parts.append(c)
            elif c.tag in ("ul", "ol"):
                nested.append(c)
            else:
                inline_parts.append(c)
        body = render_inline_parts(inline_parts).strip()
        body = body.replace("\n", " ")
        mark = f"{idx}. " if ordered else "- "
        lines.append("  " * depth + mark + body)
        for sub in nested:
            lines.append(render_list(sub, depth + 1))
        idx += 1
    return "\n".join(lines)


def render_aside(n):
    title = None
    body_nodes = []
    for c in n.children:
        if isinstance(c, str):
            if c.strip():
                body_nodes.append(c)
            continue
        if c.tag == "div" and "font-semibold" in c.cls() and title is None:
            title = render_inline(c).strip()
            continue
        body_nodes.append(c)
    w = InlineWrap(None)
    w.children = body_nodes
    body = render_blocks(w).strip()
    out = []
    if title:
        out.append(f"**{title}**")
    if body:
        out.append(body)
    return indent_block("\n\n".join(out), "> ")


def render_figure(n):
    img = find(n, "img")
    cap = find(n, "figcaption")
    out = []
    if img is not None:
        src = img.attrs.get("src", "")
        alt = (img.attrs.get("alt") or "").strip()
        out.append(f"![{alt}]({src})")
    if cap is not None:
        out.append(render_inline(cap).strip())
    return "\n\n".join(x for x in out if x)


def cell_text(td):
    txt = render_inline(td).strip()
    return txt.replace("|", "\\|").replace("\n", " ")


def render_table(n):
    rows = []
    thead = find(n, "thead")
    head = []
    body_rows = []
    if thead is not None:
        tr = find(thead, "tr")
        if tr is not None:
            head = [cell_text(th) for th in tr.children if not isinstance(th, str) and th.tag in ("th", "td")]
    for tr in all_with(n, "tr"):
        if thead is not None and is_descendant(thead, tr):
            continue
        cells = [cell_text(td) for td in tr.children if not isinstance(td, str) and td.tag in ("th", "td")]
        if cells:
            body_rows.append(cells)
    if not head and body_rows:
        head, body_rows = body_rows[0], body_rows[1:]
    if not head:
        return ""
    width = len(head)
    lines = ["| " + " | ".join(head) + " |", "| " + " | ".join(["---"] * width) + " |"]
    for r in body_rows:
        r = (r + [""] * width)[:width]
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def is_descendant(anc, node):
    p = node.parent
    while p is not None:
        if p is anc:
            return True
        p = p.parent
    return False


# ---------------------------------------------------------------- page

def extract(page):
    root = parse(page)
    art = find(root, "article")
    if art is None:
        return None
    body = render_blocks(art)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body.strip() + "\n"


def slug_for(url):
    path = url[len("https://" + HOST + "/docs"):] if url.startswith("https://" + HOST + "/docs") else url
    if path in ("", "/"):
        return "index"
    return path.strip("/")


def main():
    urls = [u.strip() for u in open(os.path.join(CACHE, "urls.txt"), encoding="utf-8") if u.strip()]
    os.makedirs(PAGES, exist_ok=True)
    index = {}
    for url in urls:
        slug = slug_for(url).replace("/", "__")
        raw = os.path.join(RAW, slug + ".html")
        if not os.path.exists(raw):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 docs-zh"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            open(raw, "wb").write(data)
        data = open(raw, "rb").read()
        page = data.decode("utf-8", "replace")
        md = extract(page)
        if md is None:
            print("FAIL", url, file=sys.stderr)
            continue
        open(os.path.join(PAGES, slug + ".md"), "w", encoding="utf-8", newline="\n").write(md)
        index[url] = {
            "slug": slug,
            "sha256": hashlib.sha256(data).hexdigest(),
            "md_sha256": hashlib.sha256(md.encode()).hexdigest(),
            "chars": len(md),
        }
    json.dump(index, open(os.path.join(CACHE, "pages", "_index.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(f"{len(index)} pages -> {PAGES}")


if __name__ == "__main__":
    main()
