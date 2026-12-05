#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Prepare docs.expo.dev pages for translation.

Input : .cache/docs.expo.dev/raw/<slug>.md   raw Markdown from https://docs.expo.dev/<slug>.md
Output: .cache/docs.expo.dev/pages/<slug>.md  cleaned page, fenced code blocks replaced
                                             by @@CODE_n@@ placeholders
        .cache/docs.expo.dev/pages/<slug>.code.json  placeholder -> verbatim block
        .work/expo/units.json            translation units (id / slug / src / zh / bytes)
        .work/expo/batches/batchNN.txt   unit ids per batch
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "docs.expo.dev")
RAW = os.path.join(CACHE, "raw")
PAGES = os.path.join(CACHE, "pages")
WORK = os.path.join(ROOT, ".work", "expo")
BATCHES = os.path.join(WORK, "batches")

BANNER = ("This documentation is available as Markdown for AI agents and LLMs. "
          "See the [full Markdown index](https://docs.expo.dev/llms.txt) "
          "or append .md to any documentation URL.")

BATCH_TARGET = 60000  # bytes of prose per batch

SCOPE = """
index
core-concepts
get-started/create-a-project
get-started/set-up-your-environment
get-started/start-developing
get-started/next-steps
workflow/overview
workflow/configuration
workflow/continuous-native-generation
workflow/using-libraries
workflow/customizing
workflow/web
workflow/logging
workflow/development-mode
workflow/common-development-errors
workflow/upgrading-expo-sdk-walkthrough
develop/tools
develop/app-navigation
develop/database
develop/user-interface/splash-screen-and-app-icon
develop/user-interface/safe-areas
develop/user-interface/color-themes
develop/user-interface/animation
develop/user-interface/store-data
debugging/errors-and-warnings
debugging/runtime-issues
debugging/tools
router/introduction
router/installation
router/basics/core-concepts
router/basics/notation
router/basics/navigation-layouts
router/basics/navigation
router/basics/common-navigation-patterns
deploy/build-project
deploy/submit-to-app-stores
""".split()


API_SCOPE_FILE = os.path.join(CACHE, "api_slugs.txt")


def scope():
    slugs = list(SCOPE)
    if os.path.exists(API_SCOPE_FILE):
        for line in open(API_SCOPE_FILE, encoding="utf-8"):
            line = line.strip()
            if line and line not in slugs:
                slugs.append(line)
    return slugs


def unit_id(slug):
    return slug.replace("/", "__")


def split_frontmatter(text):
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            for line in text[4:end].split("\n"):
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            text = text[end + 5:]
    return meta, text


def clean(text):
    text = text.replace("\r\n", "\n")
    meta, body = split_frontmatter(text)
    body = body.replace(BANNER + "\n", "")
    body = re.sub(r"<AgentInstructions>.*?</AgentInstructions>\s*", "", body, flags=re.S)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return meta, body.strip("\n") + "\n"


def extract_code(text):
    blocks = {}

    def repl(m):
        idx = len(blocks) + 1
        blocks[str(idx)] = m.group(0)
        indent = re.match(r"[ \t]*", m.group(0)).group(0)
        return indent + "@@CODE_%d@@" % idx

    prose = re.sub(r"^[ \t]*```[^\n]*\n(?:.*?\n)?[ \t]*```[ \t]*$", repl, text, flags=re.S | re.M)
    return prose, blocks


def main():
    os.makedirs(PAGES, exist_ok=True)
    os.makedirs(BATCHES, exist_ok=True)
    index = {p["slug"]: p for p in
             json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))["pages"]}

    units = []
    for slug in scope():
        meta, body = clean(open(os.path.join(RAW, slug + ".md"), encoding="utf-8").read())
        prose, blocks = extract_code(body)
        uid = unit_id(slug)
        open(os.path.join(PAGES, uid + ".md"), "w", encoding="utf-8", newline="\n").write(prose)
        with open(os.path.join(PAGES, uid + ".code.json"), "w", encoding="utf-8") as f:
            json.dump(blocks, f, indent=1, ensure_ascii=False)
        units.append({
            "id": uid,
            "slug": slug,
            "src": ".cache/docs.expo.dev/pages/%s.md" % uid,
            "zh": ".work/expo/zh/%s.md" % uid,
            "bytes": len(prose.encode()),
            "code_blocks": len(blocks),
            "source_hash": "sha256:" + index[slug]["sha256"],
            "title": meta.get("title", ""),
        })

    with open(os.path.join(WORK, "units.json"), "w", encoding="utf-8") as f:
        json.dump(units, f, indent=1, ensure_ascii=False)

    batch, size, n = [], 0, 1
    for u in units:
        if batch and size + u["bytes"] > BATCH_TARGET:
            open(os.path.join(BATCHES, "batch%02d.txt" % n), "w", encoding="utf-8",
                 newline="\n").write("\n".join(batch) + "\n")
            n, batch, size = n + 1, [], 0
        batch.append(u["id"])
        size += u["bytes"]
    if batch:
        open(os.path.join(BATCHES, "batch%02d.txt" % n), "w", encoding="utf-8",
             newline="\n").write("\n".join(batch) + "\n")

    print("%d units, %d prose bytes, %d code blocks, %d batches" % (
        len(units), sum(u["bytes"] for u in units),
        sum(u["code_blocks"] for u in units), n))
    for u in units:
        print("%6d  %2d  %s" % (u["bytes"], u["code_blocks"], u["slug"]))


if __name__ == "__main__":
    sys.exit(main())
