# 文档翻译维护列表

一行 = 一个 `<host>/<version>`。**每次任务开始先读这张表挑活，结束必须回填。**

| 站点 | 文档版本 | 译文版本 | 生成时间 | 最近检查 | 页数 | 状态 | 入口 |
|---|---|---|---|---|---|---|---|
| github.com/awesome-opencode/awesome-opencode | unversioned | 1 | 2026-11-18T14:23+08:00 | 2026-11-18T14:23+08:00 | 3 | 已同步 | docs/github.com/awesome-opencode/awesome-opencode/unversioned/index.md |
| github.com/morluto/rea | unversioned | 1 | 2026-12-06T11:06+08:00 | 2026-12-06T11:06+08:00 | 1 | 已同步 | docs/github.com/morluto/rea/unversioned/getting-started/installation.md |
| java.testcontainers.org | unversioned | 2 | 2026-11-15T10:21+08:00 | 2026-11-15T10:21+08:00 | 102 | 已同步 | docs/java.testcontainers.org/unversioned/README.md |
| openspec.dev | unversioned | 2 | 2026-11-29T10:30+08:00 | 2026-11-29T10:30+08:00 | 22 | 已同步 | docs/openspec.dev/unversioned/index.md |
| opencode.ai | v2 | 4 | 2026-11-29T10:25+08:00 | 2026-11-29T10:25+08:00 | 74 | 已同步 | docs/opencode.ai/unversioned/README.md |
| orca.dev | unversioned | 2 | 2026-12-03T09:35+08:00 | 2026-12-03T09:35+08:00 | 64 | 已同步 | docs/orca.dev/unversioned/index.md |
| odoo.com | 19.0 | 1 | 2026-12-01T11:02+08:00 | 2026-12-01T11:02+08:00 | 148 | 已同步 | docs/odoo.com/19.0/index.md |
| docs.pi.dev | latest | 1 | 2026-12-03T10:53+08:00 | 2026-12-03T10:53+08:00 | 43 | 已同步 | docs/docs.pi.dev/latest/index.md |
| omp.sh | unversioned | 1 | 2026-12-03T11:01+08:00 | 2026-12-03T11:01+08:00 | 59 | 已同步 | docs/omp.sh/unversioned/index.md |
| docs.djangoproject.com | 6.1 | 4 | 2026-12-03T18:35+08:00 | 2026-12-03T18:35+08:00 | 279 | 已同步 | docs/docs.djangoproject.com/6.1/index.md |
| zed.dev | unversioned | 1 | 2026-12-03T16:15+08:00 | 2026-12-03T16:15+08:00 | 191 | 已同步 | docs/zed.dev/unversioned/index.md |
| nextjs.org | 16.5.0 | 1 | 2026-12-05T13:08+08:00 | 2026-12-05T13:08+08:00 | 313 | 已同步 | docs/nextjs.org/16.5.0/index.md |
| reactnative.dev | 0.90 | 1 | 2026-12-05T14:21+08:00 | 2026-12-05T14:21+08:00 | 253 | 已同步 | docs/reactnative.dev/0.90/index.md |
| docs.expo.dev | latest | 1 | 2026-12-05T13:52+08:00 | 2026-12-05T13:52+08:00 | 165 | 部分失败 | docs/docs.expo.dev/latest/index.md |

> `github.com/morluto/rea` 是 REA（逆向工程智能体工具链）的 GitHub 文档仓库，本轮只译 `docs/getting-started/installation.md` 一页（147 KB，42 个代码块），上游按 commit `fbd8952`（2026-12-06）抓取；路径镜像仓库地址，版本目录 `unversioned`。该页指向的 `cli.md`、`client-configuration.md`、`../providers/*`、`../reference/*` 等页面本轮未抓取，链接保留为绝对 GitHub URL；代码块逐字节比对与原文一致（42/42），`source_hash` 取自原文 Markdown 字节。

> `github.com/awesome-opencode/awesome-opencode` 是精选清单仓库（README 由 `data/*.yaml` 自动生成，199 个条目），收录其中三页：`README.md` → `index.md`、`contributing.md`、`code-of-conduct.md`。路径镜像仓库地址，版本目录 `unversioned` 置于其下；上游按 commit `c125252`（2026-11-13）抓取。

> `opencode.ai/docs/api` 是 OpenAPI 自动生成的参考页（约 170 个操作、500 个 schema），无 Markdown 源，未翻译；仓库里放的是占位说明页 `docs/opencode.ai/unversioned/api/index.md`，用于接住其他页面对它的 72 条链接。

> `omp.sh/docs` 每页本身就提供 Markdown（`/docs/<slug>.md`），页面清单取自 `https://omp.sh/llms.txt`，共 59 页；本译文按该清单逐页抓取原始 Markdown，路径镜像线上 `/docs/<slug>`，`/docs` → `index.md`，站点无版本号故 `<version>` 取 `unversioned`。

> `docs.pi.dev/latest` 是 Pi（终端 AI 智能体）的官方文档，共 43 页。上游 Markdown 源码在各页 “edit on GitHub” 指向的 `earendil-works/pi` 仓库 `packages/coding-agent/docs/`，本译文以该目录为准逐页抓取（GitHub API），页面路径镜像线上 `/latest/<slug>`，`/latest` → `index.md`；`<version>` 取 `latest`。页面导航分组来自同目录 `docs.json`。

> `docs.djangoproject.com/6.1` 是 Django 6.1 官方文档（英文 `en/6.1`，sitemap 共 681 页）的中文译本，**已译 279 页**：站点入口、`contents/`、`glossary/`、`intro/`、`topics/`、`howto/`、`ref/`、`internals/`、`faq/`、`misc/`，合计约 336 万字符。`releases/` 的 402 页历史发布说明按约定**不翻译**（`_manifest.json` 中标 `pending`，属有意跳过）。流水线：`tools/fetch_django.py`（sitemap 抓取）→ `tools/clean_django.py`（Sphinx HTML 清洗成 Markdown）→ `tools/prep_django.py`（长页在 `## ` 处切分、围栏代码块抽成 `@@CODE_n@@` 占位符）→ `tools/assemble_django.py`（拼回分片、**逐字节还原代码块**、站内链接改相对 `.md`、写 frontmatter）。`source_hash` 取自清洗前的 HTML 快照；引用块内的代码块由 `qa.py` 逐字节比对，曾据此修回一处被误译的代码注释。

> `reactnative.dev` 是 React Native 官方文档，线上 `llms.txt` 共 297 条（其中 `blog/` 26 篇历史发布公告按约定不译，`showcase`、`versions` 为站点页面非文档，不译），实际文档页 253 篇，**253 页已全部译完**（`docs/` 225 页、`architecture/` 9 页、`contributing/` 12 页、`community/` 4 页、`releases/` 3 页），`_manifest.json` 中无 `pending`；第二轮剩余 128 页由 4 个 Orca worker 并行翻译（共享 `.work/rn/TRANSLATE_SPEC.md`、`GLOSSARY.md` 与各批 `BATCH-n.md` 清单），全程用 `qa_rn.py` 比对代码块字节/行内代码/链接/图片/表格行，最终 398 个单元 0 告警；拼装时对 CJK 与行内代码之间的空格做了统一（`assemble_rn.py: normalize_spacing`）**。原文取自上游仓库 `facebook/react-native-website`（`docs/**`、`website/{architecture,community,contributing,releases}/**`，main 分支 commit `185bbb7`）：站点自带的 `/docs/<slug>.md` 导出会丢掉 Tab 分栏（Kotlin/Swift 变体）和 SnackPlayer 示例，且代码块每行之间被插入空行，故不采用。流水线：`tools/fetch_rn.py`（llms.txt 清单 + 缓存）→ `tools/prep_rn.py`（MDX 清洗：去 `import`/JSX 包装、`<Tabs>/<TabItem>` 转小节标题、局部 `_*.mdx` 片段就地内联、HTML 卡片网格转列表、`javascript-environment` 的 HTML 表转 Markdown 表、代码块用占位符保护后原样保留、`SnackPlayer` → `tsx`）→ `.work/rn/zh/*.md` 译文 → `tools/assemble_rn.py`（拼页、写 frontmatter、站内链接改相对 `.md`/未译页保留绝对 URL、生成 `_manifest.json`）→ `tools/qa_rn.py`（逐单元比对代码块字节、行内代码/链接/表格行/`:::` 数量）。`doc_version` 取当前稳定版 `0.90`；站点根 `/` 的落地页译作 `index.md`（`source_hash` 取自线上 `/index.md`）。

> `zed.dev/docs` 是 Zed 编辑器官网文档（mdBook），每页在 `/docs/<slug>.md` 直接提供原始 Markdown，页面清单取自 `https://zed.dev/docs/llms.txt`（与上游 `zed-industries/zed` 仓库 `docs/src/SUMMARY.md` 一致），共 190 页，另加站点根 `/docs/`（内容同 `getting-started`）共 191 页。路径镜像线上 `/docs/<path>`，站点无版本号故 `<version>` 取 `unversioned`；`all-actions`（8452 行操作清单）与 `reference/all-settings` 为超长生成页，翻译时按条目/小节切段后合并。译文流水线为 `tools/fetch_zed.py`、`tools/prep_zed.py`、`tools/qa_zed.py`、`tools/spec_zed.py`、`tools/assemble_zed.py`，`source_hash` 取自站点 `.md` 原文。

> `nextjs.org/docs` 是 Next.js 16.5.0 官方文档，页面清单取自 `https://nextjs.org/docs/llms.txt`（313 页：站点入口 1 页、Getting Started 19 页、Guides 85 页、API Reference 199 页、Glossary 1 页、Architecture 5 页、Community 3 页），每页在 `<url>.md` 直接提供原始 Markdown，`<version>` 取文档版本 `16.5.0`。**Pages Router 文档**（`/docs/pages/*`，独立的 `llms.txt`，57 页）不在本轮范围，未抓取；站内指向它的链接按约定保留绝对 URL。流水线：`tools/fetch_nextjs.py`（llms.txt 清单 + 逐页 `.md` 抓取，含 6 个 `##` 小节入口页）→ `tools/prep_nextjs.py`（去 frontmatter 与页首页尾 llms 提示条、围栏代码块抽成 `@@CODE@@` 占位符、按 100 KB 装批）→ `.work/nextjs/zh/*.md` 译文（并行 worker 逐批翻译，只译散文、保留占位符）→ `tools/qa_nextjs.py`（逐单元比对占位符/标题/列表/链接/表格/引用块数量）→ `tools/assemble_nextjs.py`（拼回代码块**逐字节还原**、站内链接改相对 `.md`、未抓取页保留绝对 URL、写 frontmatter 与 `_manifest.json`，并复核代码块字节与结构计数）。`source_hash` 取自站点 `.md` 原文。

> `docs.expo.dev` 是 Expo（React Native 官方推荐框架）文档，线上每页在 `<path>.md` 直接提供原始 Markdown，页面清单取自 `https://docs.expo.dev/llms.txt`（623 页，另有站点根 `/` 一页，共 624 页）；sitemap 的 1745 个 URL 中另含 1081 个 `/versions/*` SDK API 参考页（自动生成，未收入清单）与 40 个 `/ja/*` 日文教程，均不译。本轮译**核心指南集 36 页**：站点入口、`core-concepts`、`get-started/*`（4 页，含 480 段落的 `set-up-your-environment` 全量）、`workflow/*`（10 页，含 CNG、app config、库使用、升级 SDK）、`develop/*`（工具、导航、数据库、UI 4 页）、`debugging/*`（3 页）、`router/*`（简介、安装、Router 101 全 5 节）、`deploy/*`（2 页）；其余 **588 页在 `_manifest.json` 中标 `pending`**（`reason` 注明属本轮范围外，不是失败）。页面路径镜像线上 `/latest/<path>`，站点无固定版本号故 `<version>` 取 `latest`。流水线：`tools/fetch_expo.py`（llms.txt 清单 + 逐页缓存 `.cache/docs.expo.dev/raw/`）→ `tools/prep_expo.py`（去站点横幅与 `<AgentInstructions>` 反馈/导航块、把围栏代码块——含列表内缩进的块——抽成 `@@CODE_n@@` 占位符）→ `.work/expo/zh/*.md` 译文 → `tools/blocks_expo.py`（`set-up-your-environment` 这类按平台/设备重复的页面按唯一块译一次再回填）→ `tools/fix_tree_expo.py`（目录树缩进用源文件的 U+2002 字符对齐）→ `tools/assemble_expo.py`（拼回代码块**逐字节还原**、站内链接改相对 `.md`、未译页保留绝对 URL、写 frontmatter 与 `_manifest.json`）；`assemble_expo.py` 同时校验标题/链接/表格/行内代码数量与代码块是否与原文完全一致。
> 第二轮补入 **SDK API 参考全量 129 页**（`versions/latest` 总览 + `versions/latest/sdk/*` 124 个包 + `versions/latest/config/{app,metro,babel,package-json}`），站内累计 **165/625 页**：`## API` / `## Methods` / `## Props` / `## Enums` / 类型签名等接口小节逐条译出，属性名、类型、默认值、枚举常量保持英文，只译说明文字。该轮由 Orca worker 并行产出：129 页按体量切成 21 批（~121 KB/批），`--agent pi --model magpie/opencode-go/deepseek-v4.1-flash`，4 个并发，每批用 `tools/qa_expo.py` 自检占位符与标题/链接/表格/行内代码数量后才收；收回后统一 `assemble_expo.py` 回填 1387 个代码块（逐字节）并转站内链接。其余 460 页（`eas/*` 99、`guides/*` 63、`router/*` 进阶 46、`tutorial/*` 40、`eas-update/*` 29 等）按当前口径继续 `pending`，非失败。

