---
source_url: https://zed.dev/docs/migrate/intellij
source_hash: sha256:27f4c96b83246c0bd94eff351c49662845da70d1c20cda4527e66c7f7406799f
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 如何从 IntelliJ IDEA 迁移到 Zed

本指南介绍如果你来自 IntelliJ IDEA，该如何设置 Zed，包括快捷键、设置以及你应该预期的差异。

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

如果你来自 IntelliJ，最快找到熟悉感的方式是使用 JetBrains 键位映射。在引导流程中，你可以把它选为基础键位映射。如果你错过了那一步，随时可以更改：

1. 用 `Cmd+,`（macOS）或 `Ctrl+,`（Linux/Windows）打开设置
2. 搜索 `Base Keymap`
3. 选择 `JetBrains`

这会把熟悉的快捷键映射过来，例如 `Shift Shift` 用于 Search Everywhere、`Cmd+O` 用于 Go to Class、`Cmd+Shift+A` 用于 Find Action。

在编辑器中，JetBrains 键位映射还会让 `Alt+Left` / `Alt+Right` 和 `Shift+Alt+Left` / `Shift+Alt+Right` 按子词移动和选择，因此像 `camelCase` 和 `snake_case` 这样的标识符会像 IntelliJ 的 CamelHumps 导航那样运作。

## 设置编辑器偏好

你可以在设置编辑器（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中配置大多数设置。对于高级设置，请从命令面板运行 <code class="hljs">zed: open settings file</code> 直接编辑设置文件。

IntelliJ 用户通常会先配置这些设置：

| Zed 设置                | 作用                                                                            |
| ----------------------- | ------------------------------------------------------------------------------- |
| `format_on_save`        | 保存时自动格式化。设为 `"on"` 启用。                                            |
| `soft_wrap`             | 长行换行。选项：`"none"`、`"editor_width"`、`"preferred_line_length"`           |
| `preferred_line_length` | 换行和标尺的列宽。默认值为 80。                                                 |
| `inlay_hints`           | 内联显示参数名和类型提示，类似 IntelliJ 的提示。                                |
| `relative_line_numbers` | 如果你来自 IdeaVim，这会很有用。                                                |

Zed 也支持按项目设置。在项目根目录创建一个 `.zed/settings.json` 文件即可覆盖该项目的全局设置，类似于你可能在 IntelliJ 中使用 `.idea` 文件夹的方式。

> **提示：** 如果你加入的是一个已有项目，请在第一次提交前检查 `format_on_save`。否则你可能在本只想改一行时意外格式化了整个文件。

## 打开或创建项目

设置完成后，按 `Cmd+Shift+O`（使用 JetBrains 键位映射）打开文件夹。它就成为你在 Zed 中的工作区。与 IntelliJ 不同，没有项目配置向导、没有 `.iml` 文件，也无需设置 SDK。

要开始新项目，用你的终端或文件管理器创建一个目录，然后在 Zed 中打开它。编辑器会把这个文件夹当作项目的根。

你也可以在任意文件夹内的终端中这样启动 Zed：
`zed .`

进入项目后：

- 使用 `Cmd+Shift+O` 或 `Cmd+E` 在文件之间快速跳转（类似 IntelliJ 的“Recent Files”）
- 使用 `Cmd+Shift+A` 或 `Shift Shift` 打开命令面板（类似 IntelliJ 的“Search Everywhere”）
- 使用 `Cmd+O` 搜索符号（类似 IntelliJ 的“Go to Class”）

打开的缓冲区会以标签页形式出现在顶部。项目面板显示你的文件树和 Git 状态。用 `Cmd+1` 切换它（就像 IntelliJ 的 Project 工具窗口）。

## 快捷键的差异

如果你在引导流程中选择了 JetBrains 键位映射，大多数快捷键应该已经让你感到熟悉。以下是 Zed 与 IntelliJ 的快速对照参考。

### 常见共用快捷键（使用 JetBrains 键位映射的 Zed ↔ IntelliJ）

| 操作                          | 快捷键                     |
| ----------------------------- | -------------------------- |
| Search Everywhere             | `Shift Shift`              |
| Find Action / 命令面板        | `Cmd + Shift + A`          |
| Go to File                    | `Cmd + Shift + O`          |
| Go to Symbol / Class          | `Cmd + O`                  |
| Recent Files                  | `Cmd + E`                  |
| Go to Definition              | `Cmd + B`                  |
| Find Usages                   | `Alt + F7`                 |
| Rename Symbol                 | `Shift + F6`               |
| Reformat Code                 | `Cmd + Alt + L`            |
| 切换项目面板                  | `Cmd + 1`                  |
| 切换终端                      | `Alt + F12`                |
| 复制行                        | `Cmd + D`                  |
| 删除行                        | `Cmd + Backspace`          |
| 上移/下移行                   | `Shift + Alt + Up/Down`    |
| 扩展/收缩选区                 | `Alt + Up/Down`            |
| 按子词移动                    | `Alt + Left/Right`         |
| 按子词选择                    | `Shift + Alt + Left/Right` |
| 注释行                        | `Cmd + /`                  |
| 后退 / 前进                   | `Cmd + [` / `Cmd + ]`      |
| 切换断点                      | `Ctrl + F8`                |

### 不同的快捷键（IntelliJ → Zed）

| 操作                   | IntelliJ    | Zed（JetBrains 键位映射）   |
| ---------------------- | ----------- | ------------------------ |
| 文件结构               | `Cmd + F12` | `Cmd + F12`（大纲）      |
| 导航到下一个错误       | `F2`        | `F2`                     |
| 运行                   | `Ctrl + R`  | `Ctrl + Alt + R`（任务） |
| 调试                   | `Ctrl + D`  | `Alt + Shift + F9`       |
| 停止                   | `Cmd + F2`  | `Ctrl + F2`              |

### Zed 独有

| 操作               | 快捷键                     | 说明                           |
| ------------------ | -------------------------- | ------------------------------ |
| 切换右侧停靠区     | `Cmd + R`                  | 智能体面板、通知               |
| 拆分窗格           | `Cmd + K`，然后按方向键    | 向任意方向创建拆分             |

### 如何自定义快捷键

- 打开命令面板（`Cmd+Shift+A` 或 `Shift Shift`）
- 运行 <code class="hljs">zed: open keymap</code>

这会打开所有可用绑定的列表。你可以覆盖单个快捷键或消除冲突。

Zed 也支持按键序列（多键快捷键）。

## 用户界面的差异

### 没有索引

如果你在大型项目上用过 IntelliJ，你就知道那种等待：“Indexing...” 可能耗时 30 秒到 15 分钟，取决于项目规模。IntelliJ 会为整个代码库建立一份完整的索引来驱动其代码智能，并在依赖变化后或构建后重新索引。

Zed 不建立索引。你打开文件夹就立刻开始工作。无论项目规模多大，文件搜索和导航都是即时的。

IntelliJ 的索引驱动了在整个代码库中查找所有用法、理解类层次结构、检测死代码等功能。Zed 把这些工作交给语言服务器，它们分析得可能没那么深入。

**如何适应：**

- 项目级符号搜索请使用 `Cmd+O` / Go to Symbol（依赖你的语言服务器）
- 按名称查找文件请使用 `Cmd+Shift+O` / Go to File
- 跨文件文本搜索请使用 `Cmd+Shift+F`——即使在大代码库上也很快
- 如果你需要对 JVM 代码做深度静态分析，可以考虑把 IntelliJ 的检查作为单独步骤运行，或使用 Checkstyle、PMD、SpotBugs 之类的独立工具

### LSP 与原生语言智能

IntelliJ 为每门受支持的语言都从零构建了自己的语言分析引擎。对于 Java、Kotlin 和其他 JVM 语言，这个引擎深入理解你的代码：它解析类型、追踪数据流、了解框架注解，并提供数十种专用重构。

Zed 使用语言服务器协议（LSP）来实现代码智能。每门语言都有自己的服务器：Java 用 `jdtls`，Rust 用 `rust-analyzer`，等等。

对某些语言来说，LSP 体验非常出色。TypeScript、Rust 和 Go 拥有成熟的语言服务器，能提供快速、准确的补全、诊断和重构。对 JVM 语言而言，差距可能更明显。基于 Eclipse 的 Java 语言服务器能力不弱，但在以下方面无法达到 IntelliJ 的深度：

- Spring 和 Jakarta EE 注解处理
- 复杂重构（提取接口、上拉成员、带全部调用者的修改签名）
- 框架感知的检查
- 带自定义排序规则的自动导入优化

**如何适应：**

- 使用 `Alt+Enter` 查看可用的代码操作——列表会因语言服务器而异
- 对 Java，请确保在设置中为 `jdtls` 正确配置了你的 JDK 路径

### 没有项目模型

IntelliJ 通过 `.idea` 文件夹管理项目，其中包含 XML 配置文件、`.iml` 模块定义、SDK 分配和运行配置。这个模型让 IntelliJ 能理解多模块项目、自动管理依赖，并持久化复杂的运行/调试设置。

Zed 没有项目模型。一个项目就是一个文件夹。没有向导、没有 SDK 选择界面、没有模块配置。

这意味着：

- 构建命令是手动的。Zed 不会检测 Maven 或 Gradle 项目。
- 运行配置不存在。你定义任务或使用终端。
- SDK 管理是外部的。你的语言服务器使用 PATH 上的那个 JDK。
- 没有模块边界。Zed 看到的是文件夹，而不是项目结构。

**如何适应：**

- 在项目根目录创建 `.zed/settings.json` 以存放项目专属设置
- 在 `tasks.json` 中定义常用命令（通过命令面板打开：<code class="hljs">zed: open tasks</code>）：

```json
[
  {
    "label": "build",
    "command": "./gradlew build"
  },
  {
    "label": "run",
    "command": "./gradlew bootRun"
  },
  {
    "label": "test current file",
    "command": "./gradlew test --tests $ZED_STEM"
  }
]
```

- 用 `Ctrl+Alt+R` 快速运行任务
- 任务覆盖不到的事情依靠终端（`Alt+F12`）
- 对于多模块项目，你可以把每个模块作为一个独立的 Zed 窗口打开，或打开根目录并通过文件查找器导航

### 没有框架集成

IntelliJ 在企业级 Java 开发中的价值很大程度上来自其框架集成。Spring bean 能被理解并可导航。JPA 实体受到特殊对待。端点被索引并可搜索。Jakarta EE 注解会改变 IDE 分析你代码的方式。

Zed 完全没有这些。语言服务器把 Java 代码就当 Java 代码看，因此它不会理解 `@Autowired` 有特殊含义，也不知道这个类是 REST 控制器。

其他技术栈同样如此：没有 Rails 集成，没有 Django 感知，没有 TypeScript 语言服务器之外的 Angular/React 专属工具。

**如何适应：**

- 大量使用 grep 和文件搜索。带正则的 `Cmd+Shift+F` 可以找到端点定义、bean 名称或注解用法。
- 导航时依赖语言服务器的“查找引用”（`Alt+F7`）——它能用，只是没有框架上下文
- 对 Spring Boot，可保留 Actuator 端点或用单独的工具来理解 bean 装配
- 考虑从 Zed 的终端使用框架专属的 CLI 工具（Spring CLI、Rails 生成器）

> **提示：** 数据库工作请选用 DataGrip、DBeaver 或 TablePlus 之类的专用工具。许多转向 Zed 的开发者会专门保留 DataGrip 来处理 SQL——它能很好地配合你现有的 JetBrains 许可证。

如果你的日常工作严重依赖框架感知的导航和重构，你会感到这个缺口。当你更习惯通过搜索而非专用工具来导航代码，或当你的语言有强大的 LSP 支持足以覆盖你的大部分需求时，Zed 表现最佳。

### 工具窗口与停靠区

IntelliJ 把辅助视图组织成带编号的工具窗口（Project = 1，Git = 9，Terminal = Alt+F12 等）。Zed 使用类似的概念，称为“停靠区（dock）”：

| IntelliJ 工具窗口    | Zed 对应物     | 快捷键（JetBrains 键位映射） |
| -------------------- | -------------- | --------------------------- |
| Project (1)          | 项目面板       | `Cmd + 1`                   |
| Git (9 或 Cmd+0)     | Git 面板       | `Cmd + 0`                   |
| Terminal (Alt+F12)   | 终端面板       | `Alt + F12`                 |
| Structure (7)        | 大纲面板       | `Cmd + 7`                   |
| Problems (6)         | 诊断           | `Cmd + 6`                   |
| Debug (5)            | 调试面板       | `Cmd + 5`                   |

Zed 有三个停靠位置：左侧、底部和右侧。面板可以通过拖动或通过设置在各停靠区之间移动。

> **提示：** IntelliJ 有一个“Override IDE shortcuts”设置，让 `Ctrl+Left/Right` 这类终端快捷键能正常工作。在 Zed 中，终端快捷键是独立的——如果熟悉的快捷键在终端面板中不能用，请检查你的键位映射。

### 调试

IntelliJ 和 Zed 都提供集成调试，但体验不同：

- Zed 的[调试器](../debugger.md)使用调试适配器协议（DAP），支持多种语言
- 用 `Ctrl+F8` 设置断点
- 用 `Alt+Shift+F9` 开始调试
- 用 `F7`（步入）、`F8`（步过）、`Shift+F8`（步出）单步执行代码
- 用 `F9` 继续执行

调试面板（`Cmd+5`）显示变量、调用堆栈和断点——类似 IntelliJ 的 Debug 工具窗口。

### 扩展与插件

IntelliJ 拥有庞大的插件目录，涵盖从语言支持到数据库工具再到部署集成的方方面面。

Zed 的扩展目录更小、更聚焦：

- 语言支持与语法高亮
- 主题
- 上下文服务器

其他编辑器中需要插件的若干功能在 Zed 中是内置的：

- 带语音聊天的实时协作
- AI 编码辅助
- 内置终端
- 任务运行器
- 基于 LSP 的代码智能

你不会为每个 IntelliJ 插件找到一对一的替代品，尤其是框架专属工具、数据库客户端或应用服务器集成。对于这些工作流，你可能需要在 Zed 之外使用外部工具。

## Zed 与 IntelliJ 中的协作

IntelliJ 以单独的 Code With Me 插件提供协作。Zed 把协作内建在核心体验中。

- 在左侧停靠区打开 Collab 面板
- 创建一个频道并[邀请你的协作者](https://zed.dev/docs/collaboration#inviting-a-collaborator)加入
- 直接[共享你的屏幕或代码库](https://zed.dev/docs/collaboration#share-a-project)

连接后，你会实时看到彼此的光标、选区和编辑。语音聊天已包含在内。无需单独的工具或第三方登录。

## 在 Zed 中使用 AI

如果你习惯了 IntelliJ 中的 AI 助手（例如 GitHub Copilot 或 JetBrains AI），Zed 以更灵活的方式提供类似能力。

### 配置 GitHub Copilot

1. 用 `Cmd+,`（macOS）或 `Ctrl+,`（Linux/Windows）打开设置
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

以下是一些有用的调整：

**保存时格式化：**

```json
"format_on_save": "on"
```

**启用 direnv 支持：**

```json
"load_direnv": "shell_hook"
```

**配置语言服务器**（需要手动编辑 JSON）：对于 Java 开发，你可能想在设置中配置 Java 语言服务器：

```json
{
  "lsp": {
    "jdtls": {
      "settings": {
        "java_home": "/path/to/jdk"
      }
    }
  }
}
```

## 下一步

现在你已经设置完成，以下资源可以帮助你充分利用 Zed：

- [所有设置](../reference/all-settings.md) — 自定义设置、主题和编辑器行为
- [快捷键](../key-bindings.md) — 学习如何自定义和扩展你的键位映射
- [任务](../tasks.md) — 为你的项目设置构建和运行命令
- [AI 功能](../ai/overview.md) — 探索 Zed 在代码补全之外的 AI 能力
- [协作](../collaboration/overview.md) — 实时共享你的项目和代码
- [语言](../languages.md) — 语言专属设置指南，包括 Java 和 Kotlin
