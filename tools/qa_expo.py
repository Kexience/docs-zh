#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Check translated units before assembly.

    python tools/qa_expo.py versions__latest__sdk__haptics [...]   # explicit ids
    python tools/qa_expo.py --scope api                           # every versions/* unit
    python tools/qa_expo.py --all                                 # every unit with a .zh file

Checks per unit: every @@CODE_n@@ placeholder kept exactly once, no invented
placeholders, and the count of h2/h3/h4 headings, links, tables and inline code
spans identical to the source prose (the source prose has code fences replaced by
placeholders, so inline-code counts compare like for like).
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "docs.expo.dev")
WORK = os.path.join(ROOT, ".work", "expo")


def counts(text):
    return {
        "h2": len(re.findall(r"^## ", text, re.M)),
        "h3": len(re.findall(r"^### ", text, re.M)),
        "h4": len(re.findall(r"^#### ", text, re.M)),
        "links": len(re.findall(r"\[[^\]]*\]\([^)]*\)", text)),
        "tables": len(re.findall(r"^\| --- ", text, re.M)),
        "inline_code": len(re.findall(r"`[^`\n]+`", text)),
    }


def check(u):
    uid = u["id"]
    src = open(os.path.join(CACHE, "pages", uid + ".md"), encoding="utf-8").read()
    zh_path = os.path.join(WORK, "zh", uid + ".md")
    if not os.path.exists(zh_path):
        return uid, None
    zh = open(zh_path, encoding="utf-8").read()
    blocks = json.load(open(os.path.join(CACHE, "pages", uid + ".code.json"), encoding="utf-8"))
    used = re.findall(r"@@CODE_(\d+)@@", zh)
    missing = sorted(set(blocks) - set(used), key=int)
    dupes = sorted({i for i in used if used.count(i) > 1}, key=int)
    unknown = sorted(set(used) - set(blocks), key=int)
    src_c, zh_c = counts(src), counts(zh)
    diff = {k: (src_c[k], zh_c[k]) for k in src_c if src_c[k] != zh_c[k]}
    return uid, {
        "missing_code": missing, "duplicate_code": dupes, "unknown_code": unknown,
        "count_diff": diff, "ok": not (missing or dupes or unknown or diff),
    }


def main(argv):
    units = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))
    by_id = {u["id"]: u for u in units}
    if argv and argv[0] == "--all":
        targets = units
    elif argv and argv[0] == "--scope" and len(argv) > 1:
        prefix = argv[1]
        targets = [u for u in units if u["slug"].startswith(prefix)]
    else:
        targets = [by_id[a.replace(".md", "")] for a in argv if a.replace(".md", "") in by_id]

    bad = 0
    pending = 0
    for u in targets:
        uid, res = check(u)
        if res is None:
            pending += 1
            print("MISSING  %s" % uid)
            continue
        if res["ok"]:
            print("ok       %s" % uid)
        else:
            bad += 1
            print("FAIL     %s  %s" % (uid, json.dumps(res, ensure_ascii=False)))
    print("\n%d checked, %d failed, %d not translated" % (len(targets), bad, pending))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
