#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Convert upstream react-native-website MDX sources into clean Markdown units.

Source : .work/rn_repo/react-native-website-main (repo tarball, main branch)
Page list: .cache/reactnative.dev/pages_index.json  (reactnative.dev/llms.txt)

For every page the site serves at /<route>:
  * pick the upstream file (frontmatter id / slug -> route)
  * strip MDX (imports, JSX wrappers, Tabs/TabItem, includes, HTML wrappers)
  * keep fenced code blocks byte-for-byte (SnackPlayer -> tsx)
  * split long pages into translation units at "## " boundaries

Outputs:
  .cache/reactnative.dev/clean/<slug>.md     cleaned English Markdown (1 page = 1 file)
  .work/rn/units/<unit>.md                   translation input units
  .work/rn/units.json                        unit list + page mapping + source hashes
"""
import hashlib
import json
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "reactnative.dev")
CLEAN = os.path.join(CACHE, "clean")
REPO = os.path.join(ROOT, ".work", "rn_repo", "react-native-website-main")
WORK = os.path.join(ROOT, ".work", "rn")
UNITS = os.path.join(WORK, "units")
HOST = "https://reactnative.dev"

TAB_LABEL = {
    "kotlin": "Kotlin", "java": "Java", "typescript": "TypeScript",
    "javascript": "JavaScript", "npm": "npm", "yarn": "Yarn", "android": "Android",
    "ios": "iOS", "objc": "Objective-C", "swift": "Swift", "flow": "Flow",
    "web": "Web", "macos": "macOS", "windows": "Windows", "linux": "Linux",
    "before": "Before", "after": "After", "apple": "Apple",
}


def read(path):
    return open(path, encoding="utf-8").read()


def route_map():
    """route slug (e.g. 'docs/view') -> upstream file path"""
    routes = {}

    def add(rid, f):
        routes[rid] = f

    for f in glob_files(os.path.join(REPO, "docs")):
        rel = os.path.relpath(f, os.path.join(REPO, "docs")).replace(os.sep, "/")
        if os.path.basename(rel).startswith("_"):
            continue
        head = read(f)[:4000]
        rid = fm(head, "id") or rel.rsplit(".", 1)[0].split("/")[-1]
        slug = fm(head, "slug")
        if slug:
            rid = slug.strip("/")
        d = posixpath.dirname(rel)
        add(("docs/" + d + "/" + rid).strip("/") if d else "docs/" + rid, f)
    for section in ("architecture", "community", "contributing", "releases"):
        for f in glob_files(os.path.join(REPO, "website", section)):
            rel = os.path.relpath(f, os.path.join(REPO, "website", section)).replace(os.sep, "/")
            if os.path.basename(rel).startswith("_"):
                continue
            head = read(f)[:4000]
            rid = fm(head, "id") or rel.rsplit(".", 1)[0]
            slug = fm(head, "slug")
            if slug:
                rid = slug.strip("/")
            add(section + "/" + rid, f)
    return routes


def glob_files(base):
    out = []
    for dirpath, _dirs, files in os.walk(base):
        for name in files:
            if name.endswith((".md", ".mdx")):
                out.append(os.path.join(dirpath, name))
    return sorted(out)


def fm(head, key):
    m = re.search(r"^%s:\s*(.+)$" % key, head, re.M)
    return m.group(1).strip().strip("'\"") if m else None


# ---------------------------------------------------------------- conversion

INCLUDE_IMPORT = re.compile(r"import\s+(\w+)\s+from\s+['\"]([^'\"]+)['\"];?")


def inline_includes(text, path, depth=0):
    """Replace <X/> for locally imported partials with their converted body."""
    if depth > 3:
        return text
    # prettier wraps long import statements; glue them back together
    text = re.sub(r";\s*\n(?=\w+\s+from\s+['\"])", "; ", text)
    text = re.sub(r"\bimport\s*\n\s*", "import ", text)
    text, saved = protect(text)
    imports = {}
    for name, src in INCLUDE_IMPORT.findall(text):
        if src.startswith((".", "@site/docs", "@site/website")):
            imports[name] = src
    text = INCLUDE_IMPORT.sub("", text)
    text = re.sub(r"^(import|export)\s+.*$", "", text, count=0, flags=re.M)
    for name, src in imports.items():
        src = src.replace("\\_", "_").replace("\\", "/")
        cands = []
        if src.startswith("@site/"):
            cands.append(os.path.join(REPO, src[len("@site/"):]))
        else:
            cands.append(os.path.normpath(os.path.join(os.path.dirname(path), src)))
        target = next((c for c in cands if os.path.exists(c)), None)
        if not target:
            continue
        body = convert(open(target, encoding="utf-8").read(), target, depth + 1)
        text = re.sub(r"<%s\s*/>" % name, lambda _m: "\n" + body.strip() + "\n", text)
        text = re.sub(r"<%s(\s[^>]*)?>.*?</%s>" % (name, name),
                      lambda m: "\n" + body.strip() + "\n", text, flags=re.S)
    return restore(text, saved)


FENCE_RE = re.compile(r"^```.*?^```[ \t]*$", re.M | re.S)
INLINE_RE = re.compile(r"`[^`\n]+`")


def protect(text):
    """Hide fenced blocks and inline code behind placeholders so HTML/JSX
    rewriting never touches code samples."""
    saved = []

    def stash(m):
        saved.append(m.group(0))
        return "\x00%d\x00" % (len(saved) - 1)

    text = FENCE_RE.sub(stash, text)
    text = INLINE_RE.sub(stash, text)
    return text, saved


def restore(text, saved):
    for i, val in enumerate(saved):
        text = text.replace("\x00%d\x00" % i, val)
    return text


def convert(text, path, depth=0):
    text = text.replace("\r\n", "\n")
    text = inline_includes(text, path, depth)

    # MDX comments
    text = re.sub(r"\{\s*/\*.*?\*/\s*\}", "", text, flags=re.S)
    text = re.sub(r"^\[//\]: # .*$", "", text, flags=re.M)

    # CodeBlock component -> fenced block (before fences get protected)
    def codeblock(m):
        attrs, body = m.group(1), m.group(2)
        lang = (re.search(r'language=["\']([^"\']+)["\']', attrs) or [None, ""])[1]
        title = re.search(r'title=["\']([^"\']+)["\']', attrs)
        body = body.strip()
        body = re.sub(r"^\{\s*`", "", body)
        body = re.sub(r"`\s*\}$", "", body)
        out = ""
        if title:
            out += "`%s`\n\n" % title.group(1)
        return out + "```" + lang + "\n" + body.strip("\n") + "\n```"

    text = re.sub(r"<CodeBlock([^>]*)>\s*(\{.*?\})\s*</CodeBlock>", codeblock, text, flags=re.S)
    text = re.sub(r"^```SnackPlayer[^\n]*$", "```tsx", text, flags=re.M)

    # component card grids -> link list
    def card(m):
        href, head, desc = m.group(1), m.group(2), m.group(3)
        return "- [**%s**](%s): %s" % (head.strip(), href, desc.strip())

    text = re.sub(
        r'<div className="component">\s*<a href="([^"]+)">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>\s*</a>\s*</div>',
        card, text, flags=re.S)
    text = re.sub(r'<div className="component-grid[^"]*">', "", text)

    if "<table>" in text:
        text = html_table(text)

    text, saved = protect(text)

    # Tabs / TabItem
    text = re.sub(r"</?Tabs(\s[^>]*)?>", "", text)
    text = re.sub(r'<TabItem value="([^"]*)"[^>]*>', lambda m: "\n#### " + tab_label(m.group(1)) + "\n", text)
    text = re.sub(r"</TabItem>", "", text)

    # JSX expression noise
    text = text.replace("{' '}", " ").replace('{" "}', " ").replace("{'\\n'}", "\n")
    def _br(line):
        if line.lstrip().startswith("|"):
            return re.sub(r"<br\s*/?>", "<br />", line)
        return re.sub(r"<br\s*/?>", "\n", line)

    text = "\n".join(_br(line) for line in text.split("\n"))
    text = re.sub(r"\$\{getTemplateBranchNameForCurrentVersion\(\)\}", "0.90-stable", text)
    text = re.sub(r"\{getCurrentVersion\(\)\}", "0.90", text)

    # ThemedImage -> image (light source)
    def themed(m):
        block = m.group(0)
        alt = re.search(r'alt=["\']([^"\']*)["\']', block)
        light = re.search(r"light:\s*['\"]([^'\"]+)['\"]", block)
        if not light:
            return ""
        return "![%s](%s)" % (alt.group(1) if alt else "", light.group(1))

    text = re.sub(r"<ThemedImage\b.*?/>", themed, text, flags=re.S)

    # HTML tables cells / TableRow component
    def tablerow(m):
        attrs = m.group(1)
        name = re.search(r'name="([^"]*)"', attrs)
        code = re.search(r'code="([^"]*)"', attrs)
        url = re.search(r'url="([^"]*)"', attrs)
        n = name.group(1) if name else ""
        c = code.group(1) if code else ""
        if url:
            n = "[%s](%s)" % (n, url.group(1))
        return "<tr><td>%s</td><td><code>%s</code></td></tr>" % (n, c.replace("<", "&lt;").replace(">", "&gt;"))

    text = re.sub(r"<TableRow\b([^>]*)/>", tablerow, text)

    # inline HTML -> Markdown
    text = re.sub(r'<code>(.*?)</code>', lambda m: "`" + m.group(1) + "`", text, flags=re.S)
    text = re.sub(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',
                  lambda m: "[" + re.sub(r"<[^>]+>", "", m.group(2)) + "](" + m.group(1) + ")", text, flags=re.S)
    text = re.sub(r'<img\s+[^>]*src=["\']([^"\']+)["\'][^>]*alt=["\']([^"\']*)["\'][^>]*/?>',
                  lambda m: "![%s](%s)" % (m.group(2), m.group(1)), text)
    text = re.sub(r'<img\s+[^>]*/?>', "", text)
    text = re.sub(r'<\w*Link\s+href=["\']([^"\']+)["\'][^>]*>(.*?)</\w*Link>',
                  lambda m: "[" + m.group(2) + "](" + m.group(1) + ")", text, flags=re.S)
    text = re.sub(r'<\w*Link\s+href=["\']([^"\']+)["\'][^>]*/>',
                  lambda m: "[" + m.group(1) + "](" + m.group(1) + ")", text)
    text = re.sub(r'<abbr\s+[^>]*>(.*?)</abbr>', lambda m: m.group(1), text, flags=re.S)
    text = re.sub(r"<span[^>]*>|</span>", "", text)
    text = re.sub(r"(?m)^\[\s*\n*\s*\]\([^)]*\)\s*$", "", text)
    text = re.sub(r"(?<!!)\[\]\([^)]*\)", "", text)
    text = re.sub(r"<h([1-6])(?:\s[^>]*)?>(.*?)</h\1>",
                  lambda m: "#" * int(m.group(1)) + " " + m.group(2).strip(), text, flags=re.S)
    text = re.sub(r"<kbd>(.*?)</kbd>", lambda m: "`" + m.group(1) + "`", text, flags=re.S)
    text = re.sub(r"<summary>(.*?)</summary>",
                  lambda m: "#### " + re.sub(r"^\*\*|\*\*$", "", m.group(1).strip()), text, flags=re.S)
    text = re.sub(r"<strong>(.*?)</strong>", lambda m: "**" + m.group(1) + "**", text, flags=re.S)
    text = re.sub(r"<b>(.*?)</b>", lambda m: "**" + m.group(1) + "**", text, flags=re.S)
    text = re.sub(r"<em>(.*?)</em>", lambda m: "*" + m.group(1) + "*", text, flags=re.S)
    text = re.sub(r"<ins[^>]*/>", "", text)
    text = re.sub(r"<ins[^>]*>(.*?)</ins>", lambda m: m.group(1), text, flags=re.S)
    text = re.sub(r"</?center>", "", text)
    text = re.sub(r"</?figure[^>]*>", "", text)
    text = re.sub(r"</?figcaption>", "", text)
    text = re.sub(r"</?p>", "", text)
    text = re.sub(r"</?thead>", "", text)
    text = re.sub(r"</?tbody>", "", text)
    text = re.sub(r"</?details[^>]*>", "", text)
    text = re.sub(r"<ul>|</ul>|<li>|</li>", "", text)

    # platform label divs: "### prop <div className=\"label ios\">iOS</div>"
    def labeldiv(m):
        cls, inner = m.group(1), m.group(2)
        line_start = m.string.rfind("\n", 0, m.start()) + 1
        prefix = m.string[line_start:m.start()]
        if prefix.startswith("#"):
            return "（%s）" % inner
        return inner

    text = re.sub(r'<div className="(label[^"]*)"[^>]*>(.*?)</div>', labeldiv, text, flags=re.S)
    text = re.sub(r'<div className="banner-native-code-required"[^>]*>', "", text)
    text = re.sub(r'<div className="(component-grid[^"]*|component)"[^>]*>', "", text)
    text = re.sub(r"<div[^>]*>|</div>", "\n", text)

    # leftover JSX tags and attributes
    text = re.sub(r"<(?!/?br\b)[A-Za-z][\w.]*(\s[^<>]*)?/>", "", text)
    text = re.sub(r"</[A-Za-z][\w.]*\s*>", "", text)
    text = text.replace("&nbsp;", " ").replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")

    # tidy whitespace outside code fences
    out, fence = [], None
    for line in text.split("\n"):
        if line.startswith("```"):
            if fence is None:
                fence = line[3:].strip()
            else:
                fence = None
            out.append(line.strip() if line.lstrip().startswith(("- [**", "![")) else line.rstrip())
            continue
        if fence is not None:
            out.append(line)
            continue
        out.append(line.strip() if line.lstrip().startswith(("- [**", "![")) else line.rstrip())
    text = "\n".join(out)
    text = re.sub(r"(?m)^(?:\*\s*){3}$", "", text)
    text = re.sub(r"(?m)^(?:-\s*){3}$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = restore(text, saved)
    text = re.sub(r"^```SnackPlayer[^\n]*$", "```tsx", text, flags=re.M)
    return text.strip() + "\n"


def html_table(text):
    """Convert the javascript-environment HTML table into Markdown."""
    start = text.index("<table>")
    end = text.index("</table>") + len("</table>")
    block = text[start:end]
    rows = ["| 转换 | 代码 |", "| --- | --- |"]
    token = re.compile(r"<tr><td[^>]*>(.*?)</td></tr>"
                       r'|<TableRow\b((?:[^>"]|"(?:[^"\\]|\\.)*")*?)/>', re.S)
    for m in token.finditer(block):
        if m.group(1) is not None:
            rows.append("| **%s** | |" % re.sub(r"<[^>]+>", "", m.group(1)).strip())
            continue
        attrs = m.group(2)
        name = re.search(r'name="([^"]*)"', attrs)
        code = re.search(r'code="(.*?)"(?:\s+url=|\s*$)', attrs, re.S)
        url = re.search(r'url="([^"]*)"', attrs)
        n = name.group(1) if name else ""
        if url:
            n = "[%s](%s)" % (n, url.group(1))
        c = (code.group(1) if code else "").replace("|", "\\|")
        rows.append("| %s | `%s` |" % (n, c))
    return text[:start] + "\n".join(rows) + text[end:]


def tab_label(value):
    return TAB_LABEL.get(value, value[:1].upper() + value[1:])


def strip_frontmatter(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def split_units(slug, body, limit=7000):
    """Split a cleaned page at '## ' headings; keep code fences intact."""
    if len(body) <= limit:
        return [body]
    blocks, cur, fence = [], [], None
    for line in body.split("\n"):
        if line.startswith("```"):
            fence = None if fence is not None else line[3:].strip()
        if fence is None and re.match(r"^## ", line) and cur:
            blocks.append("\n".join(cur).strip("\n"))
            cur = []
        cur.append(line)
    if cur:
        blocks.append("\n".join(cur).strip("\n"))
    units, buf = [], ""
    for b in blocks:
        if buf and len(buf) + len(b) > limit:
            units.append(buf.strip("\n"))
            buf = ""
        buf += ("\n\n" if buf else "") + b
    if buf.strip():
        units.append(buf.strip("\n"))
    return [u + "\n" for u in units]


def main():
    os.makedirs(CLEAN, exist_ok=True)
    os.makedirs(UNITS, exist_ok=True)
    index = json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))
    routes = route_map()

    pages, n_units = [], 0
    for page in index["pages"]:
        slug = page["slug"]
        src = routes.get(slug)
        if not src:
            print(f"  skip (no upstream source): {slug}")
            continue
        raw = open(src, "rb").read()
        text = raw.decode("utf-8")
        title = fm(text[:4000], "title") or slug.rsplit("/", 1)[-1]
        body = convert(strip_frontmatter(text), src)
        if not body.startswith("# "):
            body = "# " + title + "\n\n" + body
        clean_path = os.path.join(CLEAN, slug.replace("/", os.sep) + ".md")
        os.makedirs(os.path.dirname(clean_path), exist_ok=True)
        open(clean_path, "w", encoding="utf-8").write(body)

        units = split_units(slug, body)
        names = []
        for i, u in enumerate(units):
            name = slug.replace("/", "__") + ("" if len(units) == 1 else f"--{i}")
            open(os.path.join(UNITS, name + ".md"), "w", encoding="utf-8").write(u)
            names.append(name)
            n_units += 1
        pages.append({
            "slug": slug,
            "url": page["url"],
            "section": page["section"],
            "upstream": os.path.relpath(src, REPO).replace(os.sep, "/"),
            "source_sha256": "sha256:" + hashlib.sha256(raw).hexdigest(),
            "bytes": len(body),
            "units": names,
        })

    json.dump({"host": "reactnative.dev", "doc_version": "0.90",
               "commit": "185bbb706f4b56d9309988c3ac6e73f05dd86d4e",
               "pages": pages}, open(os.path.join(WORK, "units.json"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print(f"{len(pages)} pages, {n_units} units, {sum(p['bytes'] for p in pages)} bytes")


if __name__ == "__main__":
    sys.exit(main())
