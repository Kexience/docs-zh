---
source_url: https://docs.expo.dev/get-started/create-a-project
source_hash: sha256:4a0c898a9c1e296c1d4b42bcb15515247ef9b32868fe90d0d524b3fe2dc3f13b
translated_at: 2026-12-05T10:28:55+08:00
translation_version: 1
---

# 创建一个项目

了解如何创建一个新的 Expo 项目。

Expo 是一个 React Native 框架，让 Android 和 iOS 应用的开发更轻松。我们的框架提供了基于文件的路由、一套标准的原生模块库等等。Expo 是开源的，在 [GitHub](https://github.com/expo/expo) 和 [Discord](https://chat.expo.dev) 上都有活跃的社区。

我们还提供 [Expo Services](https://expo.dev/services)：一组在开发流程的每个环节补充 Expo 框架的服务。

> **刚接触编程？** 你不需要写代码，只要向 AI 编码智能体提出需求，就能构建你的第一个 Expo 应用。请按 [Build with AI 教程](https://docs.expo.dev/tutorial/build-with-ai/introduction.md)操作，其中涵盖从零开始的配置过程。

## 系统要求

-   [Node.js（LTS）](https://nodejs.org/en/)。
-   支持 macOS、Windows（PowerShell 和 [WSL 2](https://expo.fyi/wsl)）以及 Linux。

## 从默认项目开始

我们建议从 [`create-expo-app`](https://docs.expo.dev/more/create-expo.md) 创建的默认项目开始。默认项目包含示例代码，帮助你快速上手。

要创建新项目，运行以下命令：

```sh
# npm
npx create-expo-app@latest

# yarn
yarn create expo-app

# pnpm
pnpm create expo-app

# bun
bun create expo
```

> 你可以通过添加 [`--template` 选项](https://docs.expo.dev/more/create-expo.md#--template)来选择其他模板。

## 从示例开始

除了默认项目，你还可以从某个 [Expo 示例](https://github.com/expo/examples)开始。这些小型应用各自演示一个具体功能或集成，例如 Expo Router、Expo Widgets 或相机页面。

要浏览完整列表并以交互方式挑选一个，可以不带项目名、只带 [`--example`](https://docs.expo.dev/more/create-expo.md#--example) 选项运行 `create-expo-app`：

```sh
# npm
npx create-expo-app@latest --example

# yarn
yarn create expo-app --example

# pnpm
pnpm create expo-app --example

# bun
bun create expo --example
```

要直接创建某个已知示例，传入它的名字即可：

```sh
# npm
npx create-expo-app@latest --example with-widgets

# yarn
yarn create expo-app --example with-widgets

# pnpm
pnpm create expo-app --example with-widgets

# bun
bun create expo --example with-widgets
```

> 本 **“开始使用”** 章节的其余指南都以默认项目为准。示例应用的目录组织可能不同，但概念是一样的。

## 配置 AI 智能体

新项目包含 **AGENTS.md**，其中为 AI 智能体提供了项目上下文。如果已安装 Claude Code，项目还会包含 **.claude/settings.json** 以启用 Expo 插件。Claude Code 和 Codex 都有官方的 Expo 插件。用一条命令，你就可以安装 [Expo Skills](https://docs.expo.dev/skills.md) 并注册 [Expo Model Context Protocol (MCP) 服务器](https://docs.expo.dev/mcp.md)：

#### Claude Code

```sh
claude plugin install expo@claude-plugins-official
```

然后在 Claude Code 会话中运行 `/mcp`，登录你的 Expo 账户。

#### Codex

```sh
codex plugin add expo2@openai-curated-remote
```

然后登录你的 Expo 账户。在 Codex 会话中输入 `/apps`，搜索 **Expo2**，并选择 **Install on ChatGPT**。在打开的浏览器窗口中连接该应用并登录你的 Expo 账户，然后回到 Codex 确认安装完成。

该插件还会安装一个技能，教会智能体了解新 Expo 项目中各个文件的位置：

[expo-project-structure](https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-project-structure/SKILL.md) — 新 Expo 应用的目录结构。

对于 Cursor 和其他智能体，请分别安装 [Expo Skills](https://docs.expo.dev/skills.md) 和 [Expo MCP 服务器](https://docs.expo.dev/mcp.md)。[AI 智能体与 Expo](https://docs.expo.dev/agents.md) 概览页介绍了每类智能体的配置方式。

## 下一步

你已经有了一个项目。现在该配置开发环境，以便开始开发了。
