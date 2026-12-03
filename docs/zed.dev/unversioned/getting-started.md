---
source_url: https://zed.dev/docs/getting-started
source_hash: sha256:fa7ff9e6c4579c63de9320479953e0fba81a519a5b0f84caa93a4a283ff5de5f
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 快速上手

Zed 是一款开源代码编辑器，内置协作与 AI 工具。

本指南介绍必备命令、环境配置与导航基础。

## 快速开始

### 欢迎页

不带文件夹打开 Zed 时，主编辑区会显示欢迎页。欢迎页提供打开文件夹、克隆仓库、查看文档等快捷操作。一旦打开文件夹或文件，欢迎页即消失。如果你把编辑器拆分为多个窗格，欢迎页只在中间窗格为空时出现——其他窗格显示标准的空状态。

要重新打开欢迎页，关闭中间窗格中的所有项目，或在命令面板中搜索 "Welcome"。

### 1. 打开项目

从命令行打开文件夹：

```sh
zed ~/projects/my-app
```

也可以在 Zed 内用 `Cmd+O`（macOS）/ `Ctrl+O`（Linux/Windows）打开文件夹。

默认情况下，新项目在当前窗口的会话侧栏中打开。若要改为在新窗口中打开，使用 `zed -n ~/projects/my-app`，或者在 Open Recent 中选择时按 `Cmd+Enter`。详见[窗口与项目](./windows-and-projects.md)。

### 2. 掌握必备命令

| 操作 | macOS | Linux/Windows |
| --------------- | ------------- | -------------- |
| 命令面板 | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| 跳转到文件 | `Cmd+P` | `Ctrl+P` |
| 跳转到符号 | `Cmd+Shift+O` | `Ctrl+Shift+O` |
| 在项目中查找 | `Cmd+Shift+F` | `Ctrl+Shift+F` |
| 切换终端 | `` Ctrl+` ``  | `` Ctrl+` ``   |
| 打开设置 | `Cmd+,`       | `Ctrl+,`       |

[命令面板](./command-palette.md)（`Cmd+Shift+P`）是通往 Zed 中每个操作的入口。忘记某个快捷键时，在那里搜索即可。

### 面板布局

如果希望 [智能体面板](ai/agent-panel.md)与会话侧栏并排显示在左侧，可从标题栏的用户菜单选择 **Panel Layout > Agentic**（或执行 <code class="hljs">workspace: use agentic layout</code> 操作）。要恢复面向编辑器的布局，使用 **Panel Layout > Classic**（或 <code class="hljs">workspace: use classic layout</code>）。

### 3. 配置编辑器

用 `Cmd+,`（macOS）或 `Ctrl+,`（Linux/Windows）打开设置编辑器。搜索任意设置项即可直接修改。

常见的首批修改：

- **主题**：按 `Cmd+K Cmd+T`（macOS）或 `Ctrl+K Ctrl+T`（Linux/Windows）打开主题选择器
- **字体**：在 Settings 中搜索 [`buffer_font_family`](reference/all-settings.md#buffer-font-family)
- **保存时格式化**：搜索 `format_on_save` 并设为 `on`

### 4. 配置语言

Zed 内置支持多种语言。其余语言需要安装扩展：

1. 用 `Cmd+Shift+X`（macOS）或 `Ctrl+Shift+X`（Linux/Windows）打开扩展
2. 搜索你的语言
3. 点击 Install

各语言的专门设置说明见[语言](./languages.md)。

### 5. 试用 AI 功能

Zed 内置 AI 辅助。用 `Cmd+Shift+A`（macOS）或 `Ctrl+Shift+A`（Linux/Windows）打开智能体面板并开始对话，或用 `Cmd+Enter`（macOS）/ `Ctrl+Enter`（Linux/Windows）获得行内辅助。

要配置提供方并了解可用能力，见 [AI 概览](ai/overview.md)。

## 从其他编辑器迁移？

我们为从其他编辑器切换过来的人准备了专门的指南：

- [VS Code](migrate/vs-code.md) — 导入设置、映射快捷键、寻找对应功能
- [IntelliJ IDEA](migrate/intellij.md) — 适应 Zed 的导航与重构方式
- [PyCharm](migrate/pycharm.md) — 在 Zed 中搭建 Python 开发环境
- [WebStorm](migrate/webstorm.md) — 配置 JavaScript/TypeScript 工作流
- [RustRover](migrate/rustrover.md) — 在 Zed 中进行 Rust 开发

你也可以启用熟悉的快捷键方案：

- **Vim**：在设置中启用 `vim_mode`。见 [Vim 模式](./vim.md)。
- **Helix**：在设置中启用 `helix_mode`。见 [Helix 模式](./helix.md)。

## 加入社区

Zed 是开源的。欢迎来 GitHub 或 Discord 贡献代码、报告缺陷或提出功能建议。

- [Discord](https://discord.com/invite/zedindustries)
- [GitHub Discussions](https://github.com/zed-industries/zed/discussions)
- [Zed Reddit](https://www.reddit.com/r/ZedEditor)
