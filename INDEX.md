# 文档翻译维护列表

一行 = 一个 `<host>/<version>`。**每次任务开始先读这张表挑活，结束必须回填。**

| 站点 | 文档版本 | 译文版本 | 生成时间 | 最近检查 | 页数 | 状态 | 入口 |
|---|---|---|---|---|---|---|---|
| github.com/awesome-opencode/awesome-opencode | unversioned | 1 | 2026-11-18T14:23+08:00 | 2026-11-18T14:23+08:00 | 3 | 已同步 | docs/github.com/awesome-opencode/awesome-opencode/unversioned/index.md |
| java.testcontainers.org | unversioned | 2 | 2026-11-15T10:21+08:00 | 2026-11-15T10:21+08:00 | 102 | 已同步 | docs/java.testcontainers.org/unversioned/README.md |
| openspec.dev | unversioned | 2 | 2026-11-29T10:30+08:00 | 2026-11-29T10:30+08:00 | 22 | 已同步 | docs/openspec.dev/unversioned/index.md |
| opencode.ai | v2 | 4 | 2026-11-29T10:25+08:00 | 2026-11-29T10:25+08:00 | 74 | 已同步 | docs/opencode.ai/unversioned/README.md |
| orca.dev | unversioned | 2 | 2026-12-03T09:35+08:00 | 2026-12-03T09:35+08:00 | 64 | 已同步 | docs/orca.dev/unversioned/index.md |
| odoo.com | 19.0 | 1 | 2026-12-01T11:02+08:00 | 2026-12-01T11:02+08:00 | 148 | 已同步 | docs/odoo.com/19.0/index.md |
| docs.pi.dev | latest | 1 | 2026-12-03T10:53+08:00 | 2026-12-03T10:53+08:00 | 43 | 已同步 | docs/docs.pi.dev/latest/index.md |
| omp.sh | unversioned | 1 | 2026-12-03T11:01+08:00 | 2026-12-03T11:01+08:00 | 59 | 已同步 | docs/omp.sh/unversioned/index.md |
| docs.djangoproject.com | 6.1 | 4 | 2026-12-03T18:35+08:00 | 2026-12-03T18:35+08:00 | 279 | 已同步 | docs/docs.djangoproject.com/6.1/index.md |
| zed.dev | unversioned | 1 | 2026-12-03T16:15+08:00 | 2026-12-03T16:15+08:00 | 191 | 已同步 | docs/zed.dev/unversioned/index.md |

> `github.com/awesome-opencode/awesome-opencode` 是精选清单仓库（README 由 `data/*.yaml` 自动生成，199 个条目），收录其中三页：`README.md` → `index.md`、`contributing.md`、`code-of-conduct.md`。路径镜像仓库地址，版本目录 `unversioned` 置于其下；上游按 commit `c125252`（2026-11-13）抓取。

> `opencode.ai/docs/api` 是 OpenAPI 自动生成的参考页（约 170 个操作、500 个 schema），无 Markdown 源，未翻译；仓库里放的是占位说明页 `docs/opencode.ai/unversioned/api/index.md`，用于接住其他页面对它的 72 条链接。

> `omp.sh/docs` 每页本身就提供 Markdown（`/docs/<slug>.md`），页面清单取自 `https://omp.sh/llms.txt`，共 59 页；本译文按该清单逐页抓取原始 Markdown，路径镜像线上 `/docs/<slug>`，`/docs` → `index.md`，站点无版本号故 `<version>` 取 `unversioned`。

> `docs.pi.dev/latest` 是 Pi（终端 AI 智能体）的官方文档，共 43 页。上游 Markdown 源码在各页 “edit on GitHub” 指向的 `earendil-works/pi` 仓库 `packages/coding-agent/docs/`，本译文以该目录为准逐页抓取（GitHub API），页面路径镜像线上 `/latest/<slug>`，`/latest` → `index.md`；`<version>` 取 `latest`。页面导航分组来自同目录 `docs.json`。

> `docs.djangoproject.com/6.1` 是 Django 6.1 官方文档（英文 `en/6.1`，sitemap 共 681 页）的中文译本，**已译 279 页**：站点入口、`contents/`、`glossary/`、`intro/`、`topics/`、`howto/`、`ref/`、`internals/`、`faq/`、`misc/`，合计约 336 万字符。`releases/` 的 402 页历史发布说明按约定**不翻译**（`_manifest.json` 中标 `pending`，属有意跳过）。流水线：`tools/fetch_django.py`（sitemap 抓取）→ `tools/clean_django.py`（Sphinx HTML 清洗成 Markdown）→ `tools/prep_django.py`（长页在 `## ` 处切分、围栏代码块抽成 `@@CODE_n@@` 占位符）→ `tools/assemble_django.py`（拼回分片、**逐字节还原代码块**、站内链接改相对 `.md`、写 frontmatter）。`source_hash` 取自清洗前的 HTML 快照；引用块内的代码块由 `qa.py` 逐字节比对，曾据此修回一处被误译的代码注释。

> `zed.dev/docs` 是 Zed 编辑器官网文档（mdBook），每页在 `/docs/<slug>.md` 直接提供原始 Markdown，页面清单取自 `https://zed.dev/docs/llms.txt`（与上游 `zed-industries/zed` 仓库 `docs/src/SUMMARY.md` 一致），共 190 页，另加站点根 `/docs/`（内容同 `getting-started`）共 191 页。路径镜像线上 `/docs/<path>`，站点无版本号故 `<version>` 取 `unversioned`；`all-actions`（8452 行操作清单）与 `reference/all-settings` 为超长生成页，翻译时按条目/小节切段后合并。译文流水线为 `tools/fetch_zed.py`、`tools/prep_zed.py`、`tools/qa_zed.py`、`tools/spec_zed.py`、`tools/assemble_zed.py`，`source_hash` 取自站点 `.md` 原文。
