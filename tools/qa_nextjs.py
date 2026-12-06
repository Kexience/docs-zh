#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Structural QA for nextjs.org translations (source prose vs Chinese prose).

Usage:
  python tools/qa_nextjs.py --batch 01
  python tools/qa_nextjs.py --all
  python tools/qa_nextjs.py --unit app__getting-started__installation
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, ".work", "nextjs")
UNITS = os.path.join(WORK, "units")
ZH = os.path.join(WORK, "zh")


def counts(text):
    return {
        "h": len(re.findall(r"^#{1,6} ", text, re.M)),
        "code": text.count("@@CODE@@"),
        "img": len(re.findall(r"!\[[^\]]*\]\(", text)),
        "link": len(re.findall(r"(?<!!)\[[^\]]*\]\(", text)),
        "table": len([l for l in text.split("\n") if l.strip().startswith("|")]),
        "li": len(re.findall(r"^\s*(?:[-*+]|\d+\.)\s", text, re.M)),
        "quote": len(re.findall(r"^\s*>", text, re.M)),
        "html": len(re.findall(r"^\s*</?[A-Za-z][^>]*>\s*$", text, re.M)),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--unit")
    a = ap.parse_args()
    data = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))
    units = data["units"]
    ids = None
    if a.unit:
        ids = [a.unit]
    elif a.batch:
        p = os.path.join(WORK, "batches", f"batch{a.batch}.txt")
        ids = open(p, encoding="utf-8").read().split()
    if ids is not None:
        units = [u for u in units if u["id"] in ids]
    bad, missing = [], []
    for u in units:
        src = open(os.path.join(ROOT, u["src"]), encoding="utf-8").read()
        zp = os.path.join(ROOT, u["zh"])
        if not os.path.exists(zp):
            missing.append(u["id"])
            continue
        zh = open(zp, encoding="utf-8").read()
        cs, cz = counts(src), counts(zh)
        diffs = {k: (cs[k], cz[k]) for k in cs if cs[k] != cz[k]}
        if diffs:
            bad.append((u["id"], diffs))
    print(f"checked {len(units) - len(missing)}, missing {len(missing)}, problems {len(bad)}")
    for i, d in bad:
        print("BAD", i, d)
    if missing:
        print("MISSING", " ".join(missing))


if __name__ == "__main__":
    sys.exit(main())
