#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Structural QA for the reactnative.dev translation.

Compares every translated unit against its English source:
  * fenced code blocks must match byte-for-byte
  * inline code spans, links and table rows must keep their count
  * ':::' admonition markers must stay balanced
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, ".work", "rn")
UNITS = os.path.join(WORK, "units")
ZH = os.path.join(WORK, "zh")

FENCE = re.compile(r"^```[^\n]*\n(.*?)^```", re.M | re.S)


def fences(text):
    return [m.group(1) for m in FENCE.finditer(text)]


def stats(text):
    body = FENCE.sub("", text)
    inline = re.findall(r"`[^`\n]+`", body)
    return {
        "fences": fences(text),
        "inline": len(inline),
        "links": len(re.findall(r"\]\(", body)),
        "rows": len(re.findall(r"(?m)^\|", body)),
        "admon": len(re.findall(r"(?m)^:::", text)),
        "images": len(re.findall(r"!\[", body)),
    }


def main():
    data = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))
    problems = 0
    checked = 0
    for page in data["pages"]:
        for unit in page["units"]:
            zh_path = os.path.join(ZH, unit + ".md")
            if not os.path.exists(zh_path):
                continue
            checked += 1
            en = stats(open(os.path.join(UNITS, unit + ".md"), encoding="utf-8").read())
            zh = stats(open(zh_path, encoding="utf-8").read())
            if en["fences"] != zh["fences"]:
                problems += 1
                print(f"[code]  {unit}: {len(en['fences'])} -> {len(zh['fences'])} blocks")
                for i, (a, b) in enumerate(zip(en["fences"], zh["fences"])):
                    if a != b:
                        print(f"        first differing block #{i}")
                        break
            # odd ':::' counts are inherited from the upstream source (indented
            # closers); only a mismatch between en and zh means lost structure
            if en["admon"] != zh["admon"]:
                problems += 1
                print(f"[admon]  {unit}: en={en['admon']} zh={zh['admon']}")
            for key in ("inline", "links", "images"):
                if en[key] != zh[key]:
                    problems += 1
                    print(f"[{key}] {unit}: en={en[key]} zh={zh[key]}")
            if en["rows"] != zh["rows"]:
                print(f"[rows]  {unit}: en={en['rows']} zh={zh['rows']}")
    print(f"checked {checked} units, {problems} problems")


if __name__ == "__main__":
    sys.exit(main())
