#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated docs.expo.dev pages into docs/docs.expo.dev/latest/.

Input : .cache/docs.expo.dev/pages_index.json  page list (url / slug / sha256)
        .cache/docs.expo.dev/pages/<unit>.code.json  placeholder -> verbatim code block
        .work/expo/units.json                  translation units
        .work/expo/zh/<unit>.md                translated bodies (with @@CODE_n@@)
Output: docs/docs.expo.dev/latest/<path>.md
        docs/docs.expo.dev/latest/_manifest.json
        .work/expo/report.json                 per-page structural check
"""
import datetime
import json
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "docs.expo.dev")
PAGES = os.path.join(CACHE, "pages")
WORK = os.path.join(ROOT, ".work", "expo")
OUT = os.path.join(ROOT, "docs", "docs.expo.dev", "latest")
HOST = "https://docs.expo.dev"
VERSION = 1


def now():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).replace(
        microsecond=0).isoformat()


def local_path(slug):
    return "index.md" if slug == "index" else slug + ".md"


def link_from(from_local, tgt_slug):
    rel = posixpath.relpath(local_path(tgt_slug), posixpath.dirname(from_local) or ".")
    if rel.startswith(".."):
        return rel
    return rel if "/" in rel else "./" + rel


def rewrite_links(text, slug, known, local):
    """docs.expo.dev/<path>.md -> relative .md when the page is translated,
    otherwise the original absolute URL is kept."""
    base_dir = posixpath.dirname(slug)

    def target(href):
        """Return slug for a site-internal documentation path, else None."""
        path = href
        if path.startswith(HOST):
            path = path[len(HOST):]
        elif path.startswith("/"):
            pass
        else:
            return None
        if path.startswith("/blog/"):
            return None
        path = path.split("?")[0].split("#")[0]
        if not path.endswith(".md"):
            return None
        path = path[:-3].strip("/")
        return path or "index"

    def repl_abs(m):
        label, href = m.group(1), m.group(2)
        frag = ""
        if "#" in href.split("?")[0]:
            body = href.split("?")[0]
            frag = "#" + body.split("#", 1)[1]
        tgt = target(href)
        if tgt is not None and tgt in known:
            return "[" + label + "](" + link_from(local, tgt) + frag + ")"
        return m.group(0)

    def repl_rel(m):
        label, href = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:", href) or href.startswith("#"):
            return m.group(0)
        path = href.split("?")[0].split("#")[0]
        frag = "#" + href.split("#", 1)[1] if "#" in href.split("?")[0] else ""
        if not path.endswith(".md"):
            return m.group(0)
        tgt = posixpath.normpath(posixpath.join(base_dir, path[:-3])).strip("/") or "index"
        if tgt in known:
            return "[" + label + "](" + link_from(local, tgt) + frag + ")"
        return m.group(0)

    text = re.sub(r"\[([^\]]*)\]\((" + re.escape(HOST) + r"[^)\s]*)\)", repl_abs, text)
    text = re.sub(r"\[([^\]]*)\]\(([^)\s]+)\)", repl_rel, text)
    return text


def counts(text):
    return {
        "h2": len(re.findall(r"^## ", text, re.M)),
        "h3": len(re.findall(r"^### ", text, re.M)),
        "h4": len(re.findall(r"^#### ", text, re.M)),
        "links": len(re.findall(r"\[[^\]]*\]\([^)]*\)", text)),
        "tables": len(re.findall(r"^\| --- ", text, re.M)),
        "inline_code": len(re.findall(r"`[^`\n]+`", text)),
    }


def main(only=None):
    idx = json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))
    by_slug = {p["slug"]: p for p in idx["pages"]}
    units = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))
    known = {u["slug"] for u in units}

    os.makedirs(OUT, exist_ok=True)
    stamp = now()
    manifest, report = [], {}
    for u in units:
        slug, uid = u["slug"], u["id"]
        zh_path = os.path.join(WORK, "zh", uid + ".md")
        local = local_path(slug)
        entry = {
            "url": by_slug[slug]["url"],
            "local_path": local,
            "source_hash": u["source_hash"],
        }
        if not os.path.exists(zh_path):
            entry["status"] = "pending"
            manifest.append(entry)
            continue
        zh = open(zh_path, encoding="utf-8").read().replace("\r\n", "\n").strip("\n") + "\n"
        blocks = json.load(open(os.path.join(PAGES, uid + ".code.json"), encoding="utf-8"))

        used = set(re.findall(r"@@CODE_(\d+)@@", zh))
        missing = sorted(set(blocks) - used, key=int)
        unknown = sorted(used - set(blocks))
        src_prose = open(os.path.join(PAGES, uid + ".md"), encoding="utf-8").read()
        raw = open(os.path.join(CACHE, "raw", slug + ".md"), encoding="utf-8").read(
        ).replace("\r\n", "\n")
        not_verbatim = [k for k, v in blocks.items() if v not in raw]

        zh_links = rewrite_links(zh, slug, known, local)
        src_c = counts(src_prose)
        zh_c = counts(zh_links)
        body = re.sub(r"^[ \t]*@@CODE_(\d+)@@[ \t]*$",
                      lambda m: blocks[m.group(1)], zh_links, flags=re.M)

        fm = (
            "---\n"
            "source_url: %s\n"
            "source_hash: %s\n"
            "translated_at: %s\n"
            "translation_version: %d\n"
            "---\n\n" % (entry["url"], entry["source_hash"], stamp, VERSION)
        )
        out_path = os.path.join(OUT, local.replace("/", os.sep))
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        if not (only and local not in only):
            open(out_path, "w", encoding="utf-8", newline="\n").write(fm + body)

        ok = (src_c["h2"] == zh_c["h2"] and src_c["h3"] == zh_c["h3"]
              and src_c["h4"] == zh_c["h4"] and src_c["links"] == zh_c["links"]
              and src_c["tables"] == zh_c["tables"]
              and src_c["inline_code"] == zh_c["inline_code"])
        report[uid] = {
            "ok": ok, "missing_code": missing, "unknown_code": unknown,
            "code_not_verbatim": not_verbatim,
            "src": src_c, "zh": zh_c,
            "bytes": len(body.encode()),
        }
        entry["status"] = "translated"
        entry["translation_version"] = VERSION
        manifest.append(entry)

    # every other page listed by llms.txt is recorded as pending so future runs
    # can diff upstream page lists and hashes
    scoped = {m["url"] for m in manifest}
    for page in idx["pages"]:
        if page["url"] in scoped:
            continue
        manifest.append({
            "url": page["url"],
            "local_path": None,
            "status": "pending",
            "reason": "out-of-scope (not in this translation pass)",
            "source_hash": "sha256:" + page["sha256"],
        })

    done = [m for m in manifest if m["status"] == "translated"]
    doc = {
        "host": "docs.expo.dev",
        "doc_version": "latest",
        "translation_version": VERSION,
        "updated_at": stamp,
        "source": HOST + "/",
        "scope": ("core guides + SDK API reference: %d of %d pages listed by llms.txt"
                  % (len(units), idx["count"])),
        "counts": {
            "total": len(manifest),
            "translated": len(done),
            "pending": len(manifest) - len(done),
            "upstream_total": idx["count"],
        },
        "pages": manifest,
    }
    with open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
    json.dump(report, open(os.path.join(WORK, "report.json"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)

    bad = {k: v for k, v in report.items()
           if not v["ok"] or v["missing_code"] or v["unknown_code"] or v["code_not_verbatim"]}
    print("translated %d / %d units" % (len(done), len(units)))
    for k, v in bad.items():
        print("CHECK", k, json.dumps(v, ensure_ascii=False)[:400])
    return 0


if __name__ == "__main__":
    sys.exit(main())
