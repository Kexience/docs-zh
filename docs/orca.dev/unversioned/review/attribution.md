---
source_url: https://orca.dev/docs/review/attribution
source_hash: sha256:aa75e442ed3e3addad35831634937768001ae97e81686b6532c320e486aef6d1
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 归属

Orca 会为它看到的每一行被智能体触碰过的代码跟踪来源，所以当你阅读 diff 时，一眼就能看出哪些行是人写的、哪些来自 AI。

## 工作原理

当智能体通过它的工具写入文件时，Orca 会记录这些范围。diff 视图会用装订线上的细微标记渲染 AI 来源的行。在 AI 代码之上的人工编辑会把归属翻回人类。

## 为什么重要

- 你知道 PR 的哪些部分值得格外留意。
- 安全与合规审计可以把 AI 写的代码与人类写的代码分开。
- 审查更快——你不必再重读自己刚手写的那段代码。

## 范围

归属信息只存在于 Orca 本地——不会被提交到 git。如果你想要持久的归属信息，请从 diff 工具栏导出 diff 元数据。
