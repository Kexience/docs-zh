---
source_url: https://zed.dev/docs/migrate/webstorm
source_hash: sha256:50db1d773c580eb384b1ea00736e8f3879b01d1b5d689f52e9039997fc0d006c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 如何从 WebStorm 迁移到 Zed

本指南介绍如果你来自 WebStorm，作为一名 JavaScript/TypeScript 开发者，该如何设置 Zed，包括快捷键、设置以及你应该预期的差异。

## 安装 Zed

Zed 提供 macOS、Windows 和 Linux 版本。

在 macOS 上，你可以从 zed.dev/download 下载，或通过 Homebrew 安装：

```sh
brew install --cask zed
```

在 Windows 上，从 zed.dev/download 下载安装程序，或通过 winget 安装：

```sh
winget install Zed.Zed
```

对大多数 Linux 用户来说，安装 Zed 最简单的方式是使用我们的安装脚本：

```sh
curl -f https://zed.dev/install.sh | sh
```

安装后，你可以从 Applications 文件夹（macOS）、开始菜单（Windows）启动 Zed，或直接在终端使用：
`zed .`
这会在 Zed 中打开当前目录。

## 设置 JetBrains 键位映射

如果你来自 WebStorm，最快找到熟悉感的方式是使用 JetBrains 键位映射。在引导流程中，你可以把它选为基础键位映射。如果你错过了那一步，随时可以更改：

1. 用 <kbd class="keybinding">cmd-,&#124;ctrl-,</kbd> 打开设置
2. 搜索 `Base Keymap`
3. 选择 `JetBrains`

这会把熟悉的快捷键映射过来，例如 <kbd class="keybinding">cmd-o&#124;ctrl-alt-shift-n</kbd> 用于 Go to Class、<kbd class="keybinding">shift shift&#124;shift shift</kbd> 用于 Find Action。

在编辑器中，JetBrains 键位映射还会让 `Alt+Left` / `Alt+Right` 和 `Shift+Alt+Left` / `Shift+Alt+Right` 按子词移动和选择，因此像 `camelCase` 和 `snake_case` 这样的标识符会像 WebStorm 的 CamelHumps 导航那样运作。

## 设置编辑器偏好

你可以在设置编辑器（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中配置大多数设置。对于高级设置，请从命令面板运行 <code class="hljs">zed: open settings file</code> 直接编辑设置文件。

WebStorm 用户通常会先配置这些设置：

| Zed 设置                | 作用                                                                            |
| ----------------------- | ------------------------------------------------------------------------------- |
| `format_on_save`        | 保存时自动格式化。设为 `"on"` 启用。                                            |
| `soft_wrap`             | 长行换行。选项：`"none"`、`"editor_width"`、`"preferred_line_length"`           |
| `preferred_line_length` | 换行和标尺的列宽。默认值为 80。                                                 |
| `inlay_hints`           | 内联显示参数名和类型提示，类似 WebStorm 的提示。                                |
| `relative_line_numbers` | 如果你来自 IdeaVim，这会很有用。                                                |

Zed 也支持按项目设置。在项目根目录创建一个 `.zed/settings.json` 文件即可覆盖该项目的全局设置，类似于你可能在 WebStorm 中使用 `.idea` 文件夹的方式。

> **提示：** 如果你加入的是一个已有项目，请在第一次提交前检查 `format_on_save`。否则你可能在本只想改一行时意外格式化了整个文件。

## 打开或创建项目

设置完成后，使用 <kbd class="keybinding">cmd-shift-n&#124;ctrl-alt-n</kbd> 打开文件夹。它就成为你在 Zed 中的工作区。与 WebStorm 不同，没有项目配置向导、没有框架选择对话框，也无需设置项目结构。

要开始新项目，用你的终端或文件管理器创建一个目录，然后在 Zed 中打开它。编辑器会把这个文件夹当作项目的根。对于新项目，你通常会先运行 `npm init`、`pnpm create` 或你框架的 CLI 工具，然后在 Zed 中打开生成的文件夹。

你也可以在任意文件夹内的终端中这样启动 Zed：
`zed .`

进入项目后：

- 使用 <kbd class="keybinding">cmd-shift-n&#124;ctrl-alt-n</kbd> 在文件之间快速跳转（类似 WebStorm 的“Recent Files”）
- 使用 <kbd class="keybinding">shift shift&#124;shift shift</kbd> 打开命令面板（类似 WebStorm 的“Search Everywhere”）
- 使用 <kbd class="keybinding">cmd-o&#124;ctrl-alt-shift-n</kbd> 搜索符号（类似 WebStorm 的“Go to Symbol”）

打开的缓冲区会以标签页形式出现在顶部。项目面板显示你的文件树和 Git 状态。用 <kbd class="keybinding">cmd-1&#124;alt-1</kbd> 切换它（就像 WebStorm 的 Project 工具窗口）。

## 快捷键的差异

如果你在引导流程中选择了 JetBrains 键位映射，大多数快捷键应该已经让你感到熟悉。以下是启用 JetBrains 键位映射后常见操作及其快捷键的快速对照参考。

### 常见共用快捷键

| 操作                          | Zed 快捷键                                                                                        |
| ----------------------------- | ----------------------------------------------------------------------------------------------------- |
| Search Everywhere             | <kbd class="keybinding">shift shift&#124;shift shift</kbd>                                                               |
| Find Action / 命令面板        | <kbd class="keybinding">shift shift&#124;shift shift</kbd>                                                               |
| Go to File                    | <kbd class="keybinding">cmd-shift-n&#124;ctrl-alt-n</kbd>                                                                   |
| Go to Symbol                  | <kbd class="keybinding">cmd-o&#124;ctrl-alt-shift-n</kbd>                                                               |
| Recent Files                  | <kbd class="keybinding">cmd-shift-n&#124;ctrl-alt-n</kbd>                                                                   |
| Go to Definition              | <kbd class="keybinding">cmd-b&#124;ctrl-b</kbd>                                                                |
| Find Usages                   | <kbd class="keybinding">cmd-alt-f7&#124;ctrl-alt-f7</kbd>                                                             |
| Rename Symbol                 | <kbd class="keybinding">shift-f6&#124;shift-f6</kbd>                                                                        |
| Reformat Code                 | <kbd class="keybinding">cmd-alt-l&#124;ctrl-alt-l</kbd>                                                                        |
| 切换项目面板                  | <kbd class="keybinding">cmd-1&#124;alt-1</kbd>                                                            |
| 切换终端                      | <kbd class="keybinding">alt-f12&#124;alt-f12</kbd>                                                                |
| 复制行                        | <kbd class="keybinding">cmd-d&#124;ctrl-d</kbd>                                                            |
| 删除行                        | <kbd class="keybinding">cmd-backspace&#124;ctrl-y</kbd>                                                                    |
| 上移/下移行                   | <kbd class="keybinding">shift-alt-up&#124;shift-alt-up</kbd> / <kbd class="keybinding">shift-alt-down&#124;shift-alt-down</kbd>                             |
| 扩展/收缩选区                 | <kbd class="keybinding">alt-up&#124;ctrl-w</kbd> / <kbd class="keybinding">alt-down&#124;ctrl-shift-w</kbd>      |
| 按子词移动                    | <kbd class="keybinding">alt-left&#124;alt-left</kbd> / <kbd class="keybinding">alt-right&#124;alt-right</kbd>     |
| 按子词选择                    | <kbd class="keybinding">shift-alt-left&#124;shift-alt-left</kbd> / <kbd class="keybinding">shift-alt-right&#124;shift-alt-right</kbd> |
| 注释行                        | <kbd class="keybinding">cmd-/&#124;ctrl-/</kbd>                                                                |
| 后退 / 前进                   | <kbd class="keybinding">cmd-alt-left&#124;ctrl-alt-left</kbd> / <kbd class="keybinding">cmd-alt-right&#124;ctrl-alt-right</kbd>                                        |
| 切换断点                      | <kbd class="keybinding">ctrl-f8&#124;ctrl-f8</kbd>                                                              |

### 不同的快捷键（WebStorm → Zed）

| 操作                   | WebStorm    | Zed（JetBrains 键位映射）   |
| ---------------------- | ----------- | ------------------------ |
| 文件结构               | `Cmd + F12` | `Cmd + F12`（大纲）      |
| 导航到下一个错误       | `F2`        | `F2`                     |
| 运行                   | `Ctrl + R`  | `Ctrl + Alt + R`（任务） |
| 调试                   | `Ctrl + D`  | `Alt + Shift + F9`       |
| 停止                   | `Cmd + F2`  | `Ctrl + F2`              |

### Zed 独有

| 操作               | 快捷键                       | 说明                                                         |
| ------------------ | -------------------------------- | ------------------------------------------------------------- |
| 切换右侧停靠区     | <kbd class="keybinding">cmd-r&#124;ctrl-alt-b</kbd> | 智能体面板、通知                                              |
| 向右拆分窗格       | <kbd class="keybinding">cmd-d&#124;ctrl-shift-5</kbd>           | 使用其他方向键可向不同方向创建拆分                            |

### 如何自定义快捷键

- 打开命令面板（<kbd class="keybinding">shift shift&#124;shift shift</kbd>）
- 运行 <code class="hljs">zed: open keymap</code>

这会打开所有可用绑定的列表。你可以覆盖单个快捷键或消除冲突。

Zed 也支持按键序列（多键快捷键）。

## 用户界面的差异

### 没有索引

如果你在大型项目上用过 WebStorm，你就知道那种等待。打开一个依赖很多的项目，可能意味着要盯着“Indexing...” 30 秒到几分钟。WebStorm 会为整个代码库和 `node_modules` 建立索引来驱动其代码智能，并在依赖变化时重新索引。

Zed 不建立索引。你打开文件夹就立刻开始编码——没有进度条，没有“Indexing paused”横幅。无论项目规模多大、有多少 `node_modules` 依赖，文件搜索和导航都保持快速。

WebStorm 的索引实现了在整个代码库中查找所有用法、追踪导入层次结构、在项目范围内标记未使用导出等功能。Zed 依靠语言服务器做这些分析，覆盖面可能没那么广。

**如何适应：**

- 用 <kbd class="keybinding">cmd-o&#124;ctrl-alt-shift-n</kbd> 在项目中搜索符号（由 TypeScript 语言服务器驱动）
- 用 <kbd class="keybinding">cmd-shift-n&#124;ctrl-alt-n</kbd> 按名称查找文件
- 用 <kbd class="keybinding">cmd-shift-f&#124;ctrl-shift-f</kbd> 做文本搜索——即使在大型 monorepo 中也保持快速
- 当你需要更深层的项目级分析时，从终端运行 `tsc --noEmit` 或 `eslint .`

### LSP 与原生语言智能

WebStorm 拥有由 JetBrains 构建的 JavaScript 和 TypeScript 分析引擎。这个引擎深入理解你的代码：它解析类型、追踪数据流、了解框架专属模式，并提供专用重构。

Zed 使用语言服务器协议（LSP）来实现代码智能。对 JavaScript 和 TypeScript，Zed 支持：

- **vtsls**（默认）— 性能出色的快速 TypeScript 语言服务器
- **typescript-language-server** — 标准的 TypeScript LSP 实现
- **ESLint** — Lint 集成
- **Prettier** — 代码格式化（内置）

TypeScript 的 LSP 体验得到了良好支持。你能获得准确的补全、类型检查、跳转到定义和查找引用。体验与 VS Code 相当，后者使用相同的底层 TypeScript 服务。

你可能会注意到差异的地方：

- 框架专属智能（Angular 模板、Vue SFC）可能集成度较低
- 某些复杂重构（带正确导入的提取组件）可能不够精细
- 自动导入建议取决于语言服务器对你项目的了解程度

**如何适应：**

- 使用 <kbd class="keybinding">alt-enter&#124;alt-enter</kbd> 查看可用的代码操作——列表会因语言服务器而异
- 确保你的 `tsconfig.json` 配置正确，以便语言服务器理解你的项目结构
- 使用 Prettier 获得一致的格式化（JS/TS 默认启用它）
- 要做类似 WebStorm“Inspect Code”的代码检查，请查看诊断面板（<kbd class="keybinding">cmd-6&#124;alt-6</kbd>）——ESLint 和 TypeScript 一起能发现许多相同的问题

### 没有项目模型

WebStorm 通过 `.idea` 文件夹管理项目，其中包含 XML 配置文件、框架检测和运行配置。这个模型让 WebStorm 记住你的项目设置、通过 UI 管理 npm 脚本，并持久化运行/调试设置。

Zed 采用不同的方式：一个项目就是一个文件夹。没有设置向导、没有框架检测对话框、没有需要配置的项目结构。

实际影响是：

- 运行配置不存在。改为在 `tasks.json` 中定义可复用命令。注意你现有的 `.idea/` 配置不会迁移过来——你需要重新设置你需要的那些。
- npm 脚本在终端中。直接运行 `npm run dev`、`pnpm build` 或 `yarn test`——没有专属的 npm 面板。
- 没有框架检测。Zed 对待 React、Angular、Vue 和原生 JS/TS 的方式完全相同。

**如何适应：**

- 在项目根目录创建 `.zed/settings.json` 以存放项目专属设置
- 在 `tasks.json` 中定义常用命令（通过命令面板打开：<code class="hljs">zed: open tasks</code>）：

```json
[
  {
    "label": "dev",
    "command": "npm run dev"
  },
  {
    "label": "build",
    "command": "npm run build"
  },
  {
    "label": "test",
    "command": "npm test"
  },
  {
    "label": "test current file",
    "command": "npm test -- $ZED_FILE"
  }
]
```

- 用 <kbd class="keybinding">shift-f10&#124;shift-f10</kbd> 快速运行任务
- 任务覆盖不到的事情依靠终端（<kbd class="keybinding">alt-f12&#124;alt-f12</kbd>）

### 没有框架集成

WebStorm 在 Web 开发中的价值很大程度上来自其框架集成。React 组件受到特殊对待。Angular 有专属工具。Vue 单文件组件被完全理解。npm 工具窗口显示你所有的脚本。

Zed 完全没有内置这些。TypeScript 语言服务器把代码就当 TypeScript 看——它不会理解某个函数是 React 组件，或某个文件是 Angular 服务。

**如何适应：**

- 大量使用 grep 和文件搜索。带正则的 <kbd class="keybinding">cmd-shift-f&#124;ctrl-shift-f</kbd> 可以找到组件定义、路由配置或 API 端点。
- 导航时依赖语言服务器的“查找引用”（<kbd class="keybinding">cmd-alt-f7&#124;ctrl-alt-f7</kbd>）——它能用，只是没有框架上下文
- 考虑从 Zed 的终端使用框架专属的 CLI 工具（`ng`、`next`、`vite`）
- 对 React 而言，JSX/TSX 语法和 TypeScript 类型仍能提供不错的智能

> **提示：** 对于配置复杂的项目，请把框架文档放在手边。Zed 的速度是以对框架专属功能较少手把手支持为代价的。

### 工具窗口与停靠区

WebStorm 把辅助视图组织成带编号的工具窗口。Zed 使用类似的概念，称为“停靠区（dock）”：

| WebStorm 工具窗口    | Zed 对应物     | Zed 快捷键                                 |
| -------------------- | -------------- | ------------------------------------------ |
| Project              | 项目面板       | <kbd class="keybinding">cmd-1&#124;alt-1</kbd> |
| Git                  | Git 面板       | <kbd class="keybinding">cmd-0&#124;alt-0</kbd>     |
| Terminal             | 终端面板       | <kbd class="keybinding">alt-f12&#124;alt-f12</kbd>     |
| Structure            | 大纲面板       | <kbd class="keybinding">cmd-7&#124;alt-7</kbd> |
| Problems             | 诊断           | <kbd class="keybinding">cmd-6&#124;alt-6</kbd>        |
| Debug                | 调试面板       | <kbd class="keybinding">cmd-5&#124;alt-5</kbd>   |

Zed 有三个停靠位置：左侧、底部和右侧。面板可以通过拖动或通过设置在各停靠区之间移动。

注意 Zed 中没有专属的 npm 工具窗口。请使用终端，或为常用的 npm 脚本定义任务。

### 调试

WebStorm 和 Zed 都为 JavaScript 和 TypeScript 提供集成调试：

- Zed 使用 `vscode-js-debug`（与 VS Code 使用的调试适配器相同）
- 用 <kbd class="keybinding">ctrl-f8&#124;ctrl-f8</kbd> 设置断点
- 用 <kbd class="keybinding">alt-shift-f9&#124;alt-shift-f9</kbd> 开始调试
- 用 <kbd class="keybinding">f7&#124;f7</kbd>（步入）、<kbd class="keybinding">f8&#124;f8</kbd>（步过）、<kbd class="keybinding">shift-f8&#124;shift-f8</kbd>（步出）单步执行代码
- 用 <kbd class="keybinding">f9&#124;f9</kbd> 继续执行

Zed 可以调试：

- Node.js 应用和脚本
- Chrome/浏览器 JavaScript
- Jest、Mocha、Vitest 及其他测试框架
- Next.js（服务端和客户端）

如需更多控制，请创建 `.zed/debug.json` 文件：

```json
[
  {
    "label": "Debug Current File",
    "adapter": "JavaScript",
    "program": "$ZED_FILE",
    "request": "launch"
  },
  {
    "label": "Debug Node Server",
    "adapter": "JavaScript",
    "request": "launch",
    "program": "${workspaceFolder}/src/server.js"
  },
  {
    "label": "Attach to Chrome",
    "adapter": "JavaScript",
    "request": "attach",
    "port": 9222
  }
]
```

Zed 也能识别 `.vscode/launch.json` 配置，因此现有的 VS Code 调试设置通常开箱即用。

### 运行测试

WebStorm 有专用的测试运行器，提供可视化界面显示每个测试的通过/失败状态。Zed 通过以下方式提供测试运行：

- **装订线图标** — 点击测试函数或 describe 块旁边的播放按钮
- **任务** — 在 `tasks.json` 中定义测试命令
- **终端** — 直接运行 `npm test`、`jest`、`vitest` 等

Zed 支持自动检测常见测试框架：

- Jest
- Mocha
- Vitest
- Jasmine
- Bun test
- Node.js 测试运行器

测试输出出现在终端面板中。对 Jest，使用 `--verbose` 获得详细输出，或使用 `--watch` 在开发过程中持续测试。

### 扩展与插件

WebStorm 的插件目录涵盖额外语言支持、主题和工具集成。

Zed 的扩展目录更小、更聚焦：

- 语言支持与语法高亮
- 主题
- 上下文服务器

WebStorm 中需要插件的若干功能在 Zed 中是内置的：

- 带语音聊天的实时协作
- AI 编码辅助
- 内置终端
- 任务运行器
- 基于 LSP 的代码智能
- Prettier 格式化
- ESLint 集成

### Zed 中没有什么

为了明确预期，以下是 WebStorm 提供而 Zed 没有的东西：

- **npm 工具窗口** — 改为使用终端或任务
- **HTTP 客户端** — 使用 Postman、Insomnia 或 curl 之类的工具
- **数据库工具** — 使用 DataGrip、DBeaver 或 TablePlus
- **框架专属工具**（Angular schematics、React 重构）— 使用 CLI 工具
- **可视化 package.json 编辑器** — 直接编辑该文件
- **内置 REST 客户端** — 使用外部工具或扩展
- **性能剖析器集成** — 使用 Chrome DevTools 或 Node.js 的性能剖析工具

## Zed 与 WebStorm 中的协作

WebStorm 以单独的 Code With Me 功能提供协作。Zed 把协作内建在核心体验中。

- 在左侧停靠区打开 Collab 面板
- 创建一个频道并[邀请你的协作者](https://zed.dev/docs/collaboration#inviting-a-collaborator)加入
- 直接[共享你的屏幕或代码库](https://zed.dev/docs/collaboration#share-a-project)

连接后，你会实时看到彼此的光标、选区和编辑。语音聊天已包含在内。无需单独的工具或第三方登录。

## 在 Zed 中使用 AI

如果你习惯了 WebStorm 中的 AI 助手（例如 GitHub Copilot、JetBrains AI Assistant 或 Junie），Zed 以更灵活的方式提供类似能力。

### 配置 GitHub Copilot

1. 用 <kbd class="keybinding">cmd-,&#124;ctrl-,</kbd> 打开设置
2. 导航到 **AI → Edit Predictions**
3. 点击“Configure Providers”旁的 **Configure**
4. 在 **GitHub Copilot** 下点击 **Sign in to GitHub**

登录后，直接开始输入即可。Zed 会内联提供建议供你接受。

### 其他 AI 选项

要在 Zed 中使用其他 AI 模型，你有几种选择：

- 使用 Zed 托管的模型，速率限制更高。需要通过 [Zed Pro](https://zed.dev/docs/account/zed-hosted-models.html)完成[认证](../authentication.md)并获取访问权限。
- 自带 [API 密钥](https://zed.dev/docs/ai/use-api-access.html)，无需认证
- 使用[外部智能体，例如 Claude Agent](https://zed.dev/docs/ai/external-agents.html)

## 高级配置与生产力调整

Zed 为想要精细调整环境的高级用户暴露了高级设置。

以下是面向 JavaScript/TypeScript 开发者的一些有用调整：

**保存时格式化：**

```json
"format_on_save": "on"
```

**把 Prettier 配置为默认格式化器**（需要手动编辑 JSON）：

```json
{
  "formatter": {
    "external": {
      "command": "prettier",
      "arguments": ["--stdin-filepath", "{buffer_path}"]
    }
  }
}
```

**启用 ESLint 代码操作**（需要手动编辑 JSON）：

```json
{
  "lsp": {
    "eslint": {
      "settings": {
        "codeActionOnSave": {
          "rules": ["import/order"]
        }
      }
    }
  }
}
```

**配置 TypeScript 严格模式提示：**

在你的 `tsconfig.json` 中启用严格模式以获得更好的类型检查：

```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true
  }
}
```

**启用 direnv 支持（对使用 direnv 管理环境变量的项目很有用）：**

```json
"load_direnv": "shell_hook"
```

## 下一步

现在你已经设置完成，以下资源可以帮助你充分利用 Zed：

- [所有设置](../reference/all-settings.md) — 自定义设置、主题和编辑器行为
- [快捷键](../key-bindings.md) — 学习如何自定义和扩展你的键位映射
- [任务](../tasks.md) — 为你的项目设置构建和运行命令
- [AI 功能](../ai/overview.md) — 探索 Zed 在代码补全之外的 AI 能力
- [协作](../collaboration/overview.md) — 实时共享你的项目和代码
- [Zed 中的 JavaScript](../languages/javascript.md) — JavaScript 专属的设置与配置
- [Zed 中的 TypeScript](../languages/typescript.md) — TypeScript 专属的设置与配置
