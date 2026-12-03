#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Structural QA for zed.dev translations (source vs Chinese body).

Usage:
  python tools/qa_zed.py --batch 03     # check one batch
  python tools/qa_zed.py --all          # check everything translated so far
  python tools/qa_zed.py --unit ai__overview
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, ".work", "zed")
BATCHES = os.path.join(WORK, "batches")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")


def split_code(text):
    """Return (prose_without_code, [code blocks verbatim])."""
    prose, blocks = [], []
    cur, marker = None, None
    for ln in text.split("\n"):
        m = FENCE.match(ln)
        if cur is None:
            if m:
                cur, marker = [ln], m.group(1)
                prose.append("@@CODE@@")
                continue
            prose.append(ln)
            continue
        cur.append(ln)
        if m and m.group(2).strip() == "" and m.group(1)[0] == marker[0] and \
                len(m.group(1)) >= len(marker):
            blocks.append("\n".join(cur))
            cur, marker = None, None
    if cur is not None:
        blocks.append("\n".join(cur))
    return "\n".join(prose), blocks


def norm_code(blocks):
    """Ignore trailing spaces (an artifact of the site's fence info string);
    everything else must match, so translated code still gets caught."""
    return ["\n".join(l.rstrip() for l in b.split("\n")) for b in blocks]


def counts(text):
    body, _ = split_code(text)
    return {
        "headings": len(re.findall(r"^#{1,6} ", body, re.M)),
        "images": len(re.findall(r"!\[[^\]]*\]\(", body)),
        "links": len(re.findall(r"(?<!!)\[[^\]]*\]\(", body)),
        "table_rows": len([l for l in body.split("\n") if l.strip().startswith("|")]),
        "anchors": len(re.findall(r"\{#[^}]+\}", body)),
    }


def check(unit):
    src = open(os.path.join(ROOT, unit["src"]), encoding="utf-8").read()
    zh_path = os.path.join(ROOT, unit["zh"])
    if not os.path.exists(zh_path):
        return {"id": unit["id"], "status": "missing"}
    zh = open(zh_path, encoding="utf-8").read()
    s_body, s_code = split_code(src)
    z_body, z_code = split_code(zh)
    s_c, z_c = counts(src), counts(zh)
    diffs = {k: [s_c[k], z_c[k]] for k in s_c if s_c[k] != z_c[k]}
    res = {
        "id": unit["id"],
        "status": "ok",
        "code_identical": norm_code(s_code) == norm_code(z_code),
        "code_blocks": [len(s_code), len(z_code)],
        "diffs": diffs,
    }
    if not res["code_identical"] or diffs:
        res["status"] = "mismatch"
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch")
    ap.add_argument("--unit")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    units = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))["units"]
    by_id = {u["id"]: u for u in units}
    if args.batch:
        ids = open(os.path.join(BATCHES, f"batch{int(args.batch):02d}.txt"),
                   encoding="utf-8").read().split()
    elif args.unit:
        ids = [args.unit]
    else:
        ids = [u["id"] for u in units]
    problems, missing = [], []
    for uid in ids:
        r = check(by_id[uid])
        if r["status"] == "missing":
            missing.append(uid)
        elif r["status"] != "ok":
            problems.append(r)
    print(f"checked {len(ids)} units: {len(ids) - len(problems) - len(missing)} ok, "
          f"{len(problems)} mismatch, {len(missing)} missing")
    for uid in missing:
        print("MISSING", uid)
    for r in problems:
        print("MISMATCH", r["id"], "code_identical=" + str(r["code_identical"]),
              "blocks=" + str(r["code_blocks"]), "diffs=" + json.dumps(r["diffs"]))
    return 1 if (problems or missing) else 0


if __name__ == "__main__":
    sys.exit(main())
