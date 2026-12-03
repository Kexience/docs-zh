#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Split docs.pi.dev source Markdown into prose + fenced code blocks.

Reads  .cache/docs.pi.dev/src/<slug>.md   (upstream Markdown, one per page)
Writes .work/pi/prose/<slug>.md           prose only, fences -> @@CODE_n@@
       .work/pi/blocks/<slug>.json        ordered fenced blocks (byte-exact)
       .work/pi/index.json                page order + docs.json navigation
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, ".cache", "docs.pi.dev", "src")
PROSE = os.path.join(ROOT, ".work", "pi", "prose")
BLOCKS = os.path.join(ROOT, ".work", "pi", "blocks")

FENCE = re.compile(r"^(?P<indent>\s*)(?P<fence>`{3,}|~{3,})(?P<info>.*)$")

# Navigation order mirrors docs.json on the live site.
ORDER = [
    "index", "quickstart", "how-pi-works",
    "usage", "models", "sessions", "security", "containerization",
    "llama-cpp", "nvidia-rtx-llama-cpp", "terminal-setup", "shell-aliases",
    "tmux", "windows", "termux",
    "configuration", "prompt-templates", "skills", "themes", "packages",
    "mcp", "extensions", "custom-provider", "virtual-models", "tui",
    "cli-integration", "sdk",
    "cli", "codemode", "slash-commands", "settings", "models-configuration",
    "environment-variables", "keybindings", "providers", "subscriptions",
    "session-format", "compaction", "json", "rpc", "rpc-commands",
    "rpc-extension-ui", "message-types",
]


def split_fences(text):
    """Return ordered parts: ('prose', text) and ('code', text) blocks."""
    lines = text.split("\n")
    parts = []
    buf = []
    fence = None
    fence_len = 0
    for ln in lines:
        m = FENCE.match(ln)
        if fence is None:
            if m:
                # decide if this opens a block by checking a closing fence later
                tok = m.group("fence")
                fence = tok[0]
                fence_len = len(tok)
                if buf:
                    parts.append(("prose", "\n".join(buf)))
                    buf = []
                cur = [ln]
                continue
            buf.append(ln)
            continue
        cur.append(ln)
        # closing fence: same char, >= length, nothing after it
        if m and m.group("fence")[0] == fence and len(m.group("fence")) >= fence_len \
                and m.group("info").strip() == "":
            parts.append(("code", "\n".join(cur)))
            fence = None
            cur = []
    if fence is not None:
        # unterminated fence: treat as prose so nothing is lost
        parts.append(("prose", "\n".join(buf + cur)))
    elif buf:
        parts.append(("prose", "\n".join(buf)))
    return parts


def main():
    os.makedirs(PROSE, exist_ok=True)
    os.makedirs(BLOCKS, exist_ok=True)
    index = []
    for slug in ORDER:
        path = os.path.join(SRC, slug + ".md")
        if not os.path.exists(path):
            print("MISSING", slug, file=sys.stderr)
            continue
        text = open(path, encoding="utf-8", newline="").read()
        parts = split_fences(text)
        prose = []
        blocks = []
        for kind, chunk in parts:
            if kind == "code":
                blocks.append(chunk)
                prose.append("@@CODE_%d@@" % (len(blocks) - 1))
            else:
                prose.append(chunk)
        p = "\n".join(prose)
        open(os.path.join(PROSE, slug + ".md"), "w", encoding="utf-8", newline="").write(p)
        with open(os.path.join(BLOCKS, slug + ".json"), "w", encoding="utf-8") as f:
            json.dump({"blocks": blocks, "count": len(blocks)}, f, ensure_ascii=False, indent=1)
        index.append({"slug": slug, "source": os.path.relpath(path, ROOT),
                      "blocks": len(blocks), "bytes": len(text.encode("utf-8")),
                      "prose_bytes": len(p.encode("utf-8"))})
    with open(os.path.join(ROOT, ".work", "pi", "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)

    tot = sum(i["prose_bytes"] for i in index)
    print("pages %d  code blocks %d  prose bytes %d (%.0f%% of source)"
          % (len(index), sum(i["blocks"] for i in index), tot,
             100.0 * tot / sum(i["bytes"] for i in index)))
    for i in index:
        print("  %-24s blocks %3d  prose %6d" % (i["slug"], i["blocks"], i["prose_bytes"]))


if __name__ == "__main__":
    main()
