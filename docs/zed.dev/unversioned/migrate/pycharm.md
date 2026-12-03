---
source_url: https://zed.dev/docs/migrate/pycharm
source_hash: sha256:5b1071304febd0e674f49060211daf0fb3003e5f86c513f94b1d46240360eea9
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 如何从 PyCharm 迁移到 Zed

本指南介绍如果你来自 PyCharm，该如何设置 Zed，包括快捷键、设置以及你应该预期的差异。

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

如果你来自 PyCharm，最快找到熟悉感的方式是使用 JetBrains 键位映射。在引导流程中，你可以把它选为基础键位映射。如果你错过了那一步，随时可以更改：

1. 用 `Cmd+,`（macOS）或 `Ctrl+,`（Linux/Windows）打开设置
2. 搜索 `Base Keymap`
3. 选择 `JetBrains`

这会把熟悉的快捷键映射过来，例如 `Shift Shift` 用于 Search Everywhere、`Cmd+O` 用于 Go to Class、`Cmd+Shift+A` 用于 Find Action。

在编辑器中，JetBrains 键位映射还会让 `Alt+Left` / `Alt+Right` 和 `Shift+Alt+Left` / `Shift+Alt+Right` 按子词移动和选择，因此像 `camelCase` 和 `snake_case` 这样的标识符会像 PyCharm 的 CamelHumps 导航那样运作。

## 设置编辑器偏好

你可以在设置编辑器（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中配置大多数设置。对于高级设置，请从命令面板运行 <code class="hljs">zed: open settings file</code> 直接编辑设置文件。

PyCharm 用户通常会先配置这些设置：

| Zed 设置                | 作用                                                                                 |
| ----------------------- | ------------------------------------------------------------------------------- |
| `format_on_save`        | 保存时自动格式化。设为 `"on"` 启用。                                            |
| `soft_wrap`             | 长行换行。选项：`"none"`、`"editor_width"`、`"preferred_line_length"`           |
| `preferred_line_length` | 换行和标尺的列宽。默认值为 80，PEP 8 建议 79。                                  |
| `inlay_hints`           | 内联显示参数名和类型提示，类似 PyCharm 的提示。                                 |
| `relative_line_numbers` | 如果你来自 IdeaVim，这会很有用。                                                |

Zed 也支持按项目设置。在项目根目录创建一个 `.zed/settings.json` 文件即可覆盖该项目的全局设置，类似于你可能在 PyCharm 中使用 `.idea` 文件夹的方式。

> **提示：** 如果你加入的是一个已有项目，请在第一次提交前检查 `format_on_save`。否则你可能在本只想改一行时意外格式化了整个文件。

## 打开或创建项目

设置完成后，按 `Cmd+Shift+O`（使用 JetBrains 键位映射）打开文件夹。它就成为你在 Zed 中的工作区。与 PyCharm 不同，没有项目配置向导、没有解释器选择对话框，也无需设置项目结构。

要开始新项目，用你的终端或文件管理器创建一个目录，然后在 Zed 中打开它。编辑器会把这个文件夹当作项目的根。

你也可以在任意文件夹内的终端中这样启动 Zed：
`zed .`

进入项目后：

- 使用 `Cmd+Shift+O` 或 `Cmd+E` 在文件之间快速跳转（类似 PyCharm 的“Recent Files”）
- 使用 `Cmd+Shift+A` 或 `Shift Shift` 打开命令面板（类似 PyCharm 的“Search Everywhere”）
- 使用 `Cmd+O` 搜索符号（类似 PyCharm 的“Go to Symbol”）

打开的缓冲区会以标签页形式出现在顶部。项目面板显示你的文件树和 Git 状态。用 `Cmd+1` 切换它（就像 PyCharm 的 Project 工具窗口）。

## 快捷键的差异

如果你在引导流程中选择了 JetBrains 键位映射，大多数快捷键应该已经让你感到熟悉。以下是 Zed 与 PyCharm 的快速对照参考。

### 常见共用快捷键

| 操作                          | 快捷键                     |
| ----------------------------- | -------------------------- |
| Search Everywhere             | `Shift Shift`              |
| Find Action / 命令面板        | `Cmd + Shift + A`          |
| Go to File                    | `Cmd + Shift + O`          |
| Go to Symbol                  | `Cmd + O`                  |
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

### 不同的快捷键（PyCharm → Zed）

| 操作                   | PyCharm     | Zed（JetBrains 键位映射）   |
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

如果你在大型项目上用过 PyCharm，你就知道那种等待：“Indexing...” 可能耗时 30 秒到几分钟，取决于项目规模和依赖。PyCharm 会为整个代码库建立一份完整的索引来驱动其代码智能，并在依赖变化或安装新包时重新索引。

Zed 不建立索引。你打开文件夹就立刻开始工作。无论项目规模多大，文件搜索和导航都保持快速，无需等待索引暂停。

PyCharm 的索引驱动了在整个代码库中查找所有用法、理解类层次结构、在项目范围内检测未使用导入等功能。Zed 把这些工作交给语言服务器，它们分析得可能没那么深入或广泛。

**如何适应：**

- 项目级符号搜索请使用 `Cmd+O` / Go to Symbol（依赖你的语言服务器）
- 按名称查找文件请使用 `Cmd+Shift+O` / Go to File
- 跨文件文本搜索请使用 `Cmd+Shift+F`——即使在大代码库上也很快
- 深度静态分析可以考虑从终端运行 `mypy`、`pylint` 或 `ruff check` 之类的工具

### LSP 与原生语言智能

PyCharm 拥有专为 Python 构建的语言分析引擎。这个引擎深入理解你的代码：它能在没有类型标注的情况下解析类型、追踪数据流、了解 Django 模型和 Flask 路由，并提供专用重构。

Zed 使用语言服务器协议（LSP）来实现代码智能。对 Python，Zed 开箱提供多个语言服务器：

- **basedpyright**（默认）— 快速类型检查与补全
- **Ruff**（默认）— Lint 与格式化
- **ty** — 来自 Astral 的新兴语言服务器，为速度而构建
- **Pyright** — Microsoft 的类型检查器
- **PyLSP** — 带工具集成的基于插件的服务器

Python 的 LSP 体验很强。basedpyright 提供准确的补全、类型检查和导航。Ruff 以出色的性能处理格式化和 lint。

你可能会注意到差异的地方：

- 框架专属智能（Django ORM、Flask 路由）不是内置的
- 某些复杂重构（带正确作用域分析的提取方法）可能不够精细
- 自动导入建议取决于语言服务器对你环境的了解程度

**如何适应：**

- 使用 `Alt+Enter` 查看可用的代码操作——列表会因语言服务器而异
- 确保已选择你的虚拟环境，以便语言服务器能解析你的依赖
- 使用 Ruff 进行快速、一致的格式化（它默认启用）
- 要做类似 PyCharm“Inspect Code”的代码检查，请运行 `ruff check .` 或查看诊断面板（`Cmd+6`）——basedpyright 和 Ruff 一起能发现许多相同的问题

### 虚拟环境与解释器

在 PyCharm 中，你通过 GUI 选择 Python 解释器，PyCharm 管理你的项目与该解释器之间的连接。它会显示可用包、让你安装新包，并跟踪每个项目使用哪个环境。

Zed 通过其[工具链系统](../toolchains.md)处理虚拟环境：

- Zed 会自动在常见位置（`.venv`、`venv`、`.env`、`env`）发现虚拟环境
- 检测到虚拟环境时，终端会自动激活它
- 语言服务器会自动配置为使用所发现的环境
- 如果自动检测选错了，你可以手动选择工具链

**如何适应：**

- 用 `python -m venv .venv` 或 `uv sync` 创建你的虚拟环境
- 在 Zed 中打开该文件夹——它会自动检测环境
- 如果你需要切换环境，使用工具链选择器
- 对于 conda 环境，请确保在启动 Zed 之前它们已在你 shell 中激活

> **提示：** 如果 basedpyright 对你已安装的包显示导入错误，请检查 Zed 是否选择了正确的虚拟环境。使用工具链选择器核实或更改活动环境。

### 没有项目模型

PyCharm 通过 `.idea` 文件夹管理项目，其中包含 XML 配置文件、解释器分配和运行配置。这个模型让 PyCharm 记住你的解释器选择、通过 UI 管理依赖，并持久化复杂的运行/调试设置。

Zed 没有项目模型。一个项目就是一个文件夹。没有向导、没有解释器选择界面、没有项目结构配置。

这意味着：

- 运行配置不存在。你定义任务或使用终端。你在 `.idea/` 中现有的 PyCharm 运行配置不会被读取——你需要在 `tasks.json` 中重建你需要的那些。
- 解释器管理是外部的。Zed 会发现环境但不会创建它们。
- 依赖通过 pip、uv、poetry 或 conda 管理——而不是通过编辑器。
- 没有 Python Console（交互式 REPL）面板。改为在终端中使用 `python` 或 `ipython`。

**如何适应：**

- 在项目根目录创建 `.zed/settings.json` 以存放项目专属设置
- 在 `tasks.json` 中定义常用命令（通过命令面板打开：<code class="hljs">zed: open tasks</code>）：

```json
[
  {
    "label": "run",
    "command": "python main.py"
  },
  {
    "label": "test",
    "command": "pytest"
  },
  {
    "label": "test current file",
    "command": "pytest $ZED_FILE"
  }
]
```

- 用 `Ctrl+Alt+R` 快速运行任务
- 任务覆盖不到的事情依靠终端（`Alt+F12`）

### 没有框架集成

PyCharm Professional 在 Web 开发中的价值很大程度上来自其框架集成。Django 模板能被理解并可导航。Flask 路由被索引。SQLAlchemy 模型受到特殊对待。模板变量可以自动补全。

Zed 完全没有这些。语言服务器把 Python 代码就当 Python 代码看——它不会理解 `@app.route` 定义了一个端点，也不知道某个 Django 模型类会创建数据库表。

**如何适应：**

- 大量使用 grep 和文件搜索。带正则的 `Cmd+Shift+F` 可以找到路由定义、模型类或模板用法。
- 导航时依赖语言服务器的“查找引用”（`Alt+F7`）——它能用，只是没有框架上下文
- 考虑从 Zed 的终端使用框架专属的 CLI 工具（`python manage.py`、`flask routes`）

> **提示：** 数据库工作请选用 DataGrip、DBeaver 或 TablePlus 之类的专用工具。许多转向 Zed 的开发者会专门保留 DataGrip 来处理 SQL。

### 工具窗口与停靠区

PyCharm 把辅助视图组织成带编号的工具窗口（Project = 1，Python Console = 4，Terminal = Alt+F12 等）。Zed 使用类似的概念，称为“停靠区（dock）”：

| PyCharm 工具窗口    | Zed 对应物     | 快捷键（JetBrains 键位映射） |
| ------------------- | -------------- | --------------------------- |
| Project (1)         | 项目面板       | `Cmd + 1`                   |
| Git (9 或 Cmd+0)    | Git 面板       | `Cmd + 0`                   |
| Terminal (Alt+F12)  | 终端面板       | `Alt + F12`                 |
| Structure (7)       | 大纲面板       | `Cmd + 7`                   |
| Problems (6)        | 诊断           | `Cmd + 6`                   |
| Debug (5)           | 调试面板       | `Cmd + 5`                   |

Zed 有三个停靠位置：左侧、底部和右侧。面板可以通过拖动或通过设置在各停靠区之间移动。

### 调试

PyCharm 和 Zed 都提供集成调试，但体验不同：

- Zed 使用 `debugpy`（与 VS Code 使用的调试适配器相同）
- 用 `Ctrl+F8` 设置断点
- 用 `Alt+Shift+F9` 开始调试，或按 `F4` 并选择一个调试目标
- 用 `F7`（步入）、`F8`（步过）、`Shift+F8`（步出）单步执行代码
- 用 `F9` 继续执行

Zed 可以自动检测可调试的入口点。按 `F4` 查看可用选项，包括：

- Python 脚本
- 模块
- pytest 测试

如需更多控制，请创建 `.zed/debug.json` 文件：

```json
[
  {
    "label": "Debug Current File",
    "adapter": "Debugpy",
    "program": "$ZED_FILE",
    "request": "launch"
  },
  {
    "label": "Debug Flask App",
    "adapter": "Debugpy",
    "request": "launch",
    "module": "flask",
    "args": ["run", "--debug"],
    "env": {
      "FLASK_APP": "app.py"
    }
  }
]
```

### 运行测试

PyCharm 有专用的测试运行器，提供可视化界面显示每个测试的通过/失败状态。Zed 通过以下方式提供测试运行：

- **装订线图标** — 点击测试函数或类旁边的播放按钮
- **任务** — 在 `tasks.json` 中定义 pytest 或 unittest 命令
- **终端** — 直接运行 `pytest`

测试输出出现在终端面板中。对 pytest，使用 `--tb=short` 获得简洁的回溯，或使用 `-v` 获得详细输出。

### 扩展与插件

PyCharm 拥有庞大的插件目录，涵盖从额外语言支持到数据库工具再到部署集成的方方面面。

Zed 的扩展目录更小、更聚焦：

- 语言支持与语法高亮
- 主题
- 上下文服务器

PyCharm 中需要插件的若干功能在 Zed 中是内置的：

- 带语音聊天的实时协作
- AI 编码辅助
- 内置终端
- 任务运行器
- 基于 LSP 的代码智能
- Ruff 格式化与 lint

### Zed 中没有什么

为了明确预期，以下是 PyCharm 提供而 Zed 没有的东西：

- **科学模式 / Jupyter 集成** — 对于 notebook 和数据科学工作流，请在用 Zed 编辑 Python 的同时使用 JupyterLab 或带 Jupyter 扩展的 VS Code
- **数据库工具** — 使用 DataGrip、DBeaver 或 TablePlus
- **Django/Flask 模板导航** — 使用文件搜索和 grep
- **可视化包管理器** — 从终端使用 pip、uv 或 poetry
- **远程解释器** — Zed 有远程开发，但工作方式不同
- **性能剖析器集成** — 在外部使用 cProfile、py-spy 或类似工具

## Zed 与 PyCharm 中的协作

PyCharm 以单独的 Code With Me 插件提供协作。Zed 把协作内建在核心体验中。

- 在左侧停靠区打开 Collab 面板
- 创建一个频道并[邀请你的协作者](https://zed.dev/docs/collaboration#inviting-a-collaborator)加入
- 直接[共享你的屏幕或代码库](https://zed.dev/docs/collaboration#share-a-project)

连接后，你会实时看到彼此的光标、选区和编辑。语音聊天已包含在内。无需单独的工具或第三方登录。

## 在 Zed 中使用 AI

如果你习惯了 PyCharm 中的 AI 助手（例如 GitHub Copilot 或 JetBrains AI Assistant），Zed 以更灵活的方式提供类似能力。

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

**启用 direnv 支持（对使用 direnv 的 Python 项目很有用）：**

```json
"load_direnv": "shell_hook"
```

**自定义虚拟环境检测**（需要手动编辑 JSON）：

```json
{
  "terminal": {
    "detect_venv": {
      "on": {
        "directories": [".venv", "venv", ".env", "env"],
        "activate_script": "default"
      }
    }
  }
}
```

**配置 basedpyright 类型检查严格程度：**

如果你觉得 basedpyright 太严格或太宽松，请在项目的 `pyrightconfig.json` 中配置它：

```json
{
  "typeCheckingMode": "basic"
}
```

选项有 `"off"`、`"basic"`、`"standard"`（默认）、`"strict"` 或 `"all"`。

## 下一步

现在你已经设置完成，以下资源可以帮助你充分利用 Zed：

- [所有设置](../reference/all-settings.md) — 自定义设置、主题和编辑器行为
- [快捷键](../key-bindings.md) — 学习如何自定义和扩展你的键位映射
- [任务](../tasks.md) — 为你的项目设置构建和运行命令
- [AI 功能](../ai/overview.md) — 探索 Zed 在代码补全之外的 AI 能力
- [协作](../collaboration/overview.md) — 实时共享你的项目和代码
- [Zed 中的 Python](../languages/python.md) — Python 专属的设置与配置
