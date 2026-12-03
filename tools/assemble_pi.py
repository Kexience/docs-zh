#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble docs.pi.dev translations into docs/docs.pi.dev/latest/.

Inputs:  .cache/docs.pi.dev/src/<slug>.md   upstream Markdown (hash + headings)
         .work/pi/blocks/<slug>.json       fenced code blocks (byte-exact)
         .work/pi/zh/<slug>.md             translated prose (@@CODE_n@@ placeholders)
Output:  docs/docs.pi.dev/latest/<slug>.md  (index.md for /)
         docs/docs.pi.dev/latest/_manifest.json

Usage: python tools/assemble_pi.py [--check]
"""
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "docs.pi.dev"
DOC_VERSION = "latest"
SRC = os.path.join(ROOT, ".cache", "docs.pi.dev", "src")
ZH = os.path.join(ROOT, ".work", "pi", "zh")
BLOCKS = os.path.join(ROOT, ".work", "pi", "blocks")
OUT = os.path.join(ROOT, "docs", HOST, DOC_VERSION)
GIT = "https://github.com/earendil-works/pi/blob/main/packages/coding-agent/"
GIT_TREE = "https://github.com/earendil-works/pi/tree/main/packages/coding-agent/"

PH = re.compile(r"@@CODE_(\d+)@@")
HEAD = re.compile(r"^(#{1,6})\s+(\S.*?)\s*$")
ANCHORED = re.compile(r"^(#{1,6})\s+(\S.*?)\s*\[#([^\]]+)\]\s*$")
MDLINK = re.compile(r"\]\((\.\.?/[^)\s]+|[a-z0-9._-]+\.md(?:#[^)\s]*)?)\)")
TITLES = {}


def slugify(text):
    s = text.strip()
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    return s


def source_headings(text):
    out = []
    fence = None
    for ln in text.split("\n"):
        m = re.match(r"^(\s*)(`{3,}|~{3,})(.*)$", ln)
        if m:
            tok = m.group(2)
            if fence is None:
                fence = tok[0]
            elif tok[0] == fence:
                fence = None
            continue
        if fence:
            continue
        h = HEAD.match(ln)
        if h:
            out.append((len(h.group(1)), h.group(2)))
    return out


def main():
    check = "--check" in sys.argv
    now = datetime.now(timezone(timedelta(hours=8))).replace(microsecond=0).isoformat()
    errors = []
    pages = []
    used_anchors = {}
    rendered = {}

    slugs = sorted(f[:-3] for f in os.listdir(ZH) if f.endswith(".md"))
    for slug in slugs:
        src_text = open(os.path.join(SRC, slug + ".md"), encoding="utf-8", newline="").read()
        zh_text = open(os.path.join(ZH, slug + ".md"), encoding="utf-8", newline="").read()
        blocks = json.load(open(os.path.join(BLOCKS, slug + ".json"), encoding="utf-8"))["blocks"]

        # placeholder integrity
        found = [int(x) for x in PH.findall(zh_text)]
        if sorted(found) != list(range(len(blocks))):
            missing = set(range(len(blocks))) - set(found)
            dup = [i for i in set(found) if found.count(i) > 1]
            errors.append("%s: placeholder mismatch missing=%s dup=%s" % (slug, sorted(missing), dup))
        # heading parity with source
        src_h = source_headings(src_text)
        zh_h = source_headings(zh_text)
        if [lvl for lvl, _ in src_h] != [lvl for lvl, _ in zh_h]:
            errors.append("%s: heading levels differ (src %s vs zh %s)"
                          % (slug, len(src_h), len(zh_h)))
        anchors = {}
        for (lvl, stext), (_, ztext) in zip(src_h, zh_h):
            anchors[slugify(stext)] = ztext
        for aid in re.findall(r'<a id="([^"]+)"></a>', zh_text):
            anchors[aid] = aid
        used_anchors[slug] = anchors

        # add explicit english anchors to headings, in order
        lines = zh_text.split("\n")
        hi = 0
        for i, ln in enumerate(lines):
            h = HEAD.match(ln)
            if not h or ANCHORED.match(ln):
                continue
            if hi < len(src_h):
                lvl, stext = src_h[hi]
                hi += 1
                lines[i] = "%s %s [#%s]" % (h.group(1), h.group(2), slugify(stext))
        zh_text = "\n".join(lines)

        # restore code blocks byte-for-byte
        def sub(m):
            return blocks[int(m.group(1))]
        body = PH.sub(sub, zh_text)

        # rewrite source-relative repo links to code host
        def repo_link(m):
            path = m.group(1)
            base = GIT_TREE if path.endswith("/") else GIT
            return "](" + base + path + ")"
        body = re.sub(r"\]\(\.\./((?:examples|src)/[^)\s]+)\)", repo_link, body)

        url = "https://docs.pi.dev/latest" + ("" if slug == "index" else "/" + slug)
        src_hash = "sha256:" + hashlib.sha256(src_text.encode("utf-8")).hexdigest()
        front = ("---\nsource_url: %s\nsource_hash: %s\ntranslated_at: %s\n"
                 "translation_version: 1\n---\n\n" % (url, src_hash, now))
        rendered[slug] = front + body if False else body
        pages.append({
            "url": url,
            "local_path": "index.md" if slug == "index" else slug + ".md",
            "status": "translated",
            "source_hash": src_hash,
            "translation_version": 1,
        })
        rendered[slug] = front + body

    # link + anchor validation across the translated set
    all_slugs = set(slugs)
    planned = {f[:-3] for f in os.listdir(SRC) if f.endswith(".md")}
    pending = set()
    for slug, text in rendered.items():
        for target in re.findall(r"\]\(([^)\s]+\.md)(#[^)\s]*)?\)", text):
            path, frag = target[0], target[1]
            if path.startswith("http"):
                continue
            tslug = path[2:] if path.startswith("./") else path
            tslug = tslug[:-3]
            if tslug not in all_slugs:
                if tslug in planned:
                    pending.add(tslug)
                else:
                    errors.append("%s: link to missing page %s" % (slug, path))
                continue
            if frag:
                want = frag.lstrip("#")
                if want not in used_anchors.get(tslug, {}):
                    errors.append("%s: bad anchor %s -> %s" % (slug, frag, path))

    if errors:
        print("FAILED %d issue(s):" % len(errors))
        for e in errors:
            print("  " + e)
        if check:
            sys.exit(1)

    if pending:
        print("pending (source exists, not yet translated): %s" % ", ".join(sorted(pending)))
    if check:
        print("OK: %d pages, code blocks and anchors consistent" % len(pages))
        return

    os.makedirs(OUT, exist_ok=True)
    for slug, text in rendered.items():
        name = "index.md" if slug == "index" else slug + ".md"
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f:
            f.write(text)

    order = json.load(open(os.path.join(ROOT, ".work", "pi", "index.json"), encoding="utf-8"))
    rank = {p["slug"]: i for i, p in enumerate(order)}
    pages.sort(key=lambda p: rank.get(p["local_path"][:-3], 999))
    manifest = {
        "host": HOST,
        "doc_version": DOC_VERSION,
        "translation_version": 1,
        "updated_at": now,
        "source": "https://docs.pi.dev/latest",
        "counts": {"total": len(pages), "translated": len(pages), "failed": 0},
        "pages": pages,
    }
    with open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print("wrote %d pages + _manifest.json to %s" % (len(pages), os.path.relpath(OUT, ROOT)))


if __name__ == "__main__":
    main()
