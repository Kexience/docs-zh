---
source_url: https://zed.dev/docs/editing-code
source_hash: sha256:068cc545cf24f37dbc3232eb45eeeaeef73d1b4e87c105593b8d7bfad824d8f4
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 编辑代码

Zed 提供帮助你高效编写和修改代码的工具。本节介绍与你的语言服务器协同工作的核心编辑功能。

## 本节内容

- **[代码补全](./completions.md)** — 来自语言服务器的自动补全，以及 AI 驱动的编辑预测
- **[代码片段](./snippets.md)** — 插入带制表位（tab stops）的可复用代码模板
- **[格式化与 Lint](./configuring-languages.md#formatting-and-linting)** — 配置自动代码格式化与 linter 集成
- **[诊断与快速修复](./diagnostics.md)** — 查看错误与警告，并应用来自语言服务器的修复
- **[多重缓冲区](./multibuffers.md)** — 使用多光标同时编辑多个文件

## 这些功能如何协同工作

在你编辑代码时，Zed 会合并来自多个来源的输入：

1. **语言服务器**根据项目的类型和结构提供补全、诊断与快速修复
2. **[编辑预测](ai/edit-prediction.md)**在你输入时建议多字符或多行的修改
3. **多重缓冲区**让你一次操作即可跨文件应用修改

例如，你可能会：

- 使用语言服务器的重命名重构来重命名一个函数
- 在显示所有受影响文件的多重缓冲区中查看结果
- 使用多光标在所有位置做进一步编辑
- 如果某处出错，立即获得诊断反馈

## 相关功能

- [AI 功能](ai/overview.md) — 智能体式编辑、行内代码转换与 AI 代码补全
- [配置语言](./configuring-languages.md) — 为你的项目设置语言服务器
- [快捷键](./key-bindings.md) — 自定义编辑命令的键盘快捷键
