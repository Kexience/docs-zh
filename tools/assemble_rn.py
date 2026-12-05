#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated reactnative.dev pages into docs/reactnative.dev/0.90/.

Input : .work/rn/units.json          page/unit map + source hashes
        .work/rn/zh/<unit>.md        translated units (missing => pending)
Output: docs/reactnative.dev/0.90/<path>.md
        docs/reactnative.dev/0.90/_manifest.json
"""
import datetime
import json
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, ".work", "rn")
ZH = os.path.join(WORK, "zh")
OUT = os.path.join(ROOT, "docs", "reactnative.dev", "0.90")
HOST = "https://reactnative.dev"
VERSION = 1


def local_path(slug):
    if slug == "index":
        return "index.md"
    if slug.startswith("docs/"):
        return slug[len("docs/"):] + ".md"
    return slug + ".md"


def url_path(slug):
    return "/" if slug == "index" else "/" + slug


def rel_link(from_local, to_local):
    rel = posixpath.relpath(to_local, posixpath.dirname(from_local) or ".")
    if "/" not in rel and not rel.startswith("."):
        rel = "./" + rel
    return rel


def resolve(href, slug):
    """Map a source-relative link to a canonical slug, or None if external."""
    if re.match(r"^[a-z]+:", href) or href.startswith("#") or href.startswith("//"):
        return None
    href = href.split("#", 1)[0]
    if not href:
        return None
    if href.endswith(".md"):
        href = href[:-3]
    if href.startswith("/"):
        cand = href.lstrip("/")
        if cand in ("docs", "docs/index"):
            return "docs/getting-started"
        return cand
    base = posixpath.dirname(slug)
    cand = posixpath.normpath(posixpath.join(base, href))
    return cand


def normalize_spacing(text):
    """Insert a space between CJK characters and inline-code backticks (outside
    fences) so all 253 pages use the same convention."""
    out, fence = [], None
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = None if fence is not None else line[3:].strip()
            out.append(line)
            continue
        if fence is not None:
            out.append(line)
            continue
        line = re.sub(r"([\u4e00-\u9fff])`", r"\1 `", line)
        line = re.sub(r"`([\u4e00-\u9fff])", r"` \1", line)
        out.append(line)
    return "\n".join(out)


def rewrite_links(text, slug, known):
    out, fence = [], None
    me = local_path(slug)

    def fix(href):
        target = resolve(href, slug)
        if target is None:
            return href
        frag = ""
        if "#" in href:
            frag = "#" + href.split("#", 1)[1]
        if target in known:
            return rel_link(me, known[target]) + frag
        return HOST + url_path(target) + frag

    para = []

    def flush():
        if not para:
            return
        block = "\n".join(para)
        block = re.sub(r"\]\(([^)\s]+)\)",
                       lambda m: "](" + fix(m.group(1)) + ")", block)
        out.append(block)
        para.clear()

    for line in text.split("\n"):
        if line.startswith("```"):
            flush()
            fence = None if fence is not None else line[3:].strip()
            out.append(line)
            continue
        if fence is not None:
            out.append(line)
        else:
            para.append(line)
    flush()
    return "\n".join(out)


def main():
    data = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))
    pages = data["pages"]

    def done(page):
        return all(os.path.exists(os.path.join(ZH, u + ".md")) for u in page["units"])

    known = {p["slug"]: local_path(p["slug"]) for p in pages if done(p)}

    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    stamp = now.isoformat(timespec="seconds")
    counts = {"total": len(pages), "translated": 0, "failed": 0, "pending": 0}
    manifest = []

    for page in pages:
        parts, ok = [], True
        for unit in page["units"]:
            path = os.path.join(ZH, unit + ".md")
            if not os.path.exists(path):
                ok = False
                break
            parts.append(open(path, encoding="utf-8").read().strip())
        lp = local_path(page["slug"])
        entry = {
            "url": page["url"],
            "local_path": lp,
            "source_hash": page["source_sha256"],
            "upstream": page["upstream"],
            "translation_version": VERSION,
        }
        if not ok:
            entry["status"] = "pending"
            counts["pending"] += 1
            manifest.append(entry)
            continue
        body = "\n\n".join(parts).strip() + "\n"
        body = rewrite_links(body, page["slug"], known)
        body = normalize_spacing(body)
        front = (
            "---\n"
            "source_url: %s\n"
            "source_hash: %s\n"
            "translated_at: %s\n"
            "translation_version: %d\n"
            "---\n\n" % (page["url"], page["source_sha256"], stamp, VERSION)
        )
        dest = os.path.join(OUT, lp.replace("/", os.sep))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(front + body)
        entry["status"] = "translated"
        counts["translated"] += 1
        manifest.append(entry)

    index = {
        "host": "reactnative.dev",
        "doc_version": data["doc_version"],
        "upstream_commit": data.get("commit"),
        "translation_version": VERSION,
        "updated_at": stamp,
        "counts": counts,
        "pages": manifest,
    }
    os.makedirs(OUT, exist_ok=True)
    json.dump(index, open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print(json.dumps(counts, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
