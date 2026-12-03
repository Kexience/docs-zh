---
source_url: https://zed.dev/docs/languages/python
source_hash: sha256:5f026774856ddd43c0fb9b5129a8d7e82ebe973d01d150438cd762bbb3fcce58
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 如何在 Zed 中配置 Python

Zed 原生支持 Python。

- Tree-sitter：[tree-sitter-python](https://github.com/zed-industries/tree-sitter-python)
- 语言服务器：
  - [DetachHead/basedpyright](https://github.com/DetachHead/basedpyright)
  - [astral-sh/ruff](https://github.com/astral-sh/ruff)
  - [astral-sh/ty](https://github.com/astral-sh/ty)
  - [facebook/pyrefly](https://github.com/facebook/pyrefly)
  - [microsoft/pyright](https://github.com/microsoft/pyright)
  - [python-lsp/python-lsp-server](https://github.com/python-lsp/python-lsp-server)（PyLSP）
- 调试适配器：[debugpy](https://github.com/microsoft/debugpy)

## 安装 Python

开始之前你需要同时安装好 Zed 和 Python。

### 第 1 步：安装 Python

Zed 不捆绑 Python 运行时，所以你需要自己安装一个。
从以下选项中选择一种：

- uv（推荐）

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

想了解更多，请访问 [Astral 的安装指南](https://docs.astral.sh/uv/getting-started/installation/)。

- Homebrew：

```bash
brew install python
```

- Python.org 安装程序：从 [python.org/downloads](https://python.org/downloads) 下载最新版本。

### 第 2 步：验证 Python 安装

确认 Python 已安装并在你的 shell 中可用：

```bash
python3 --version
```

你应该会看到类似 `Python 3.x.x` 的输出。

## 在 Zed 中打开你的第一个 Python 项目

安装好 Zed 和 Python 后，打开一个包含 Python 代码的文件夹即可开始工作。

### 第 1 步：用 Python 项目启动 Zed

打开 Zed。
从菜单栏选择 File > Open Folder，或从终端启动：

```bash
zed path/to/your/project
```

Zed 会使用原生的 tree-sitter-python 解析器自动识别 `.py` 文件，无需插件或手动设置。

### 第 2 步：使用集成终端（可选）

Zed 内置集成终端，可从底部面板访问。如果 Zed 检测到你的项目使用了[虚拟环境](#virtual-environments)，它会在新建终端时自动激活。你可以通过 [`detect_venv`](../reference/all-settings.md#terminal-detect_venv) 设置来配置该行为。

## 在 Zed 中配置 Python 语言服务器

Zed 开箱即用地提供多个 Python 语言服务器。默认情况下，[basedpyright](https://github.com/DetachHead/basedpyright) 是主语言服务器，[Ruff](https://github.com/astral-sh/ruff) 用于格式化和 lint。

其他内置语言服务器有：

- [Ty](https://docs.astral.sh/ty/)&mdash;Astral 出品的新锐语言服务器，为速度而构建。
- [Pyrefly](https://pyrefly.org)&mdash;使用推断实现精确定位和类型安全的语言服务器与类型检查器。
- [Pyright](https://github.com/microsoft/pyright)&mdash;basedpyright 的基础。
- [PyLSP](https://github.com/python-lsp/python-lsp-server)&mdash;基于插件的语言服务器，可与 `pycodestyle`、`autopep8` 和 `yapf` 等工具集成。

这些默认处于禁用状态，`"..."` 也不包含它们。请在设置中按名称列出它们来启用。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Python 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "Python": {
      "language_servers": [
        // Enable ty, disable basedpyright, and enable all other
        // language servers that are enabled by default (e.g. ruff).
        "ty",
        "!basedpyright",
        "..."
      ]
    }
  }
}
```

关于如何启用和禁用语言服务器的更多信息，请参见：[使用语言服务器](../configuring-languages.md#working-with-language-servers)。

### Basedpyright

从 Zed v0.204.0 起，[basedpyright](https://docs.basedpyright.com/latest/) 是 Zed 中的主 Python 语言服务器。它提供核心语言服务器功能，例如导航（跳转到定义/查找所有引用）和类型检查。与 Pyright 相比，它增加了对更多语言服务器功能（例如内联提示）和检查规则的支持。

注意，basedpyright 单独使用时默认采用 `recommended`[类型检查模式](https://docs.basedpyright.com/latest/benefits-over-pyright/better-defaults/#typecheckingmode)，而 Zed 默认把它配置为不那么严格的 `standard` 模式，这与 Pyright 的行为一致。你可以通过 `pyrightconfig.json` 或 `pyproject.toml` 中的 `typeCheckingMode` 设置来为项目设定类型检查模式，它会覆盖 Zed 的默认值。继续往下阅读可了解有关配置 basedpyright 的更多细节。

#### Basedpyright 配置

basedpyright 从两类不同的来源读取配置选项：

- 语言服务器设置（"工作区配置"），必须按编辑器配置（在 Zed 中就是 `settings.json`），但会应用于该编辑器中打开的所有项目
- 配置文件（`pyrightconfig.json`、`pyproject.toml`），与编辑器无关，但只针对它们所在的项目

一条经验法则是：只有从编辑器使用 basedpyright 时才相关的选项必须放在语言服务器设置中，而即使[作为命令行工具](https://docs.basedpyright.com/latest/configuration/command-line/)运行时也相关的选项必须放在配置文件中。与内联提示相关的设置属于第一类，[诊断类别](https://docs.basedpyright.com/latest/configuration/config-files/#diagnostic-categories)设置属于第二类。

下面提供了两类配置的示例。可用选项的完整列表请参见 basedpyright 关于[语言服务器设置](https://docs.basedpyright.com/latest/configuration/language-server-settings/)和[配置文件](https://docs.basedpyright.com/latest/configuration/config-files/)的文档。

##### 语言服务器设置

Zed 中 basedpyright 的语言服务器设置可以在 `settings.json` 的 `lsp` 部分设置。

例如，要：

- 诊断工作区中的所有文件，而不是默认的只诊断打开的文件
- 禁用函数参数上的内联提示

你可以使用以下配置：

```json 
{
  "lsp": {
    "basedpyright": {
      "settings": {
        "basedpyright": {
          "analysis": {
            "diagnosticMode": "workspace",
            "inlayHints": {
              "callArgumentNames": false
            }
          }
        }
      }
    }
  }
}
```

为兼容较旧的配置，Zed 也接受 `basedpyright.analysis` 作为 `settings` 内的顶层键。

##### 配置文件

basedpyright 从 `pyrightconfig.json` 配置文件以及 `pyproject.toml` 清单中的 `[tool.basedpyright]` 和 `[tool.pyright]` 部分读取项目专用配置。如果两处都存在配置，`pyrightconfig.json` 会覆盖 `pyproject.toml`。

下面是一个 `pyrightconfig.json` 示例，它把 basedpyright 配置为使用 `strict` 类型检查模式，并且不对 `__pycache__` 目录中的任何文件发出诊断：

```json
{
  "typeCheckingMode": "strict",
  "ignore": ["**/__pycache__"]
}
```

### PyLSP

[python-lsp-server](https://github.com/python-lsp/python-lsp-server/)，通常称为 PyLSP，默认会集成若干外部工具（autopep8、mccabe、pycodestyle、yapf），而其他工具是可选并且必须显式启用和配置的（flake8、pylint）。

更多信息请参见 [Python Language Server 配置](https://github.com/python-lsp/python-lsp-server/blob/develop/CONFIGURATION.md)。

### Pyrefly

[Pyrefly](https://pyrefly.org) 是 Meta 出品的现代 Python 类型检查器和语言服务器，具备强大的 IDE 功能。

#### 显示类型错误

默认情况下，只有当你的项目中存在配置文件时，Pyrefly 才会显示类型错误。要在 Zed 中看到类型错误：

**创建配置文件**（推荐）：在项目根目录添加 `pyrefly.toml`，或在 `pyproject.toml` 中配置 `[tool.pyrefly]`。这是使用 Pyrefly 的标准方式，也允许你自定义它的行为。

最小的 `pyrefly.toml` 示例：

```toml
# Check all Python files in your project
project-includes = ["."]
```

完整配置选项请参见 [Pyrefly 配置文档](https://pyrefly.org/docs/configuration)。

或者，把以下内容添加到你的 Zed 配置文件的 `lsp` 部分，告诉 Pyrefly 始终显示类型错误：

```json
"lsp": {
  "pyrefly": {
    "initialization_options": {
      "python": {
        "pyrefly": {
          "displayTypeErrors": "force-on"
        }
      }
    }
  }
}
```

## 虚拟环境

[虚拟环境](https://docs.python.org/3/library/venv.html)是一种有用的工具，可以为特定项目固定 Python 版本和依赖集合，并与同一机器上的其他项目隔离。Zed 内置支持发现、配置和激活虚拟环境，其基础是与语言无关的[工具链](../toolchains.md)概念。

注意，如果你有全局的 Python 安装，它也会被 Zed 视为一个工具链。

### 创建虚拟环境

如果你的项目还没有设置虚拟环境，可以按以下方式创建一个：

```bash
python3 -m venv .venv
```

另外，如果你使用 `uv`，运行 `uv sync` 会在首次运行时创建一个虚拟环境。

### Zed 如何使用 Python 工具链

Zed 会以以下方式使用为你的项目选定的 Python 工具链：

- 内置语言服务器会自动配置好工具链 Python 解释器以及（如果适用）虚拟环境的路径。这一点很重要，因为它们需要据此解析依赖。（注意，由扩展提供的语言服务器目前无法这样自动配置。）
- Python 任务（例如 pytest 测试）会使用工具链的 Python 解释器运行。
- 如果工具链是一个虚拟环境，当你在 Zed 的集成终端中启动新的 shell 时，会自动运行该环境的激活脚本，让你方便地访问选定的 Python 解释器和依赖集合。
- 如果某个内置语言服务器安装在当前活动的虚拟环境中，将使用该二进制文件而不是 Zed 私有自动安装的二进制文件。这同样适用于 debugpy。

### 选择工具链

对大多数项目来说，Zed 会自动选择合适的 Python 工具链。在包含多个虚拟环境的复杂项目中，可能需要覆盖这一选择。你可以使用[工具链选择器](../toolchains.md#selecting-toolchains)从 Zed 发现的列表中挑选工具链，或者在它不在列表中时[手动指定工具链路径](../toolchains.md#adding-toolchains-manually)。

## 代码格式化与 Lint

Zed 使用 [Ruff](https://github.com/astral-sh/ruff) 格式化和 lint Python 代码。具体来说，它通过 `ruff server` 子命令把 Ruff 作为 LSP 服务器运行。

### 配置格式化

Zed 中的格式化遵循两阶段流水线：首先执行格式化时的代码操作（`code_actions_on_format`），然后运行配置的格式化器。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Python 下配置格式化，或添加到你的设置文件：

```json 
{
  "languages": {
    "Python": {
      "code_actions_on_format": {
        "source.organizeImports.ruff": true
      },
      "formatter": {
        "language_server": {
          "name": "ruff"
        }
      }
    }
  }
}
```

这两个阶段是独立的。例如，如果你更希望用 [Black](https://github.com/psf/black) 格式化代码，但想保留 Ruff 的导入排序，只需修改格式化器阶段。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Python 下配置，或添加到你的设置文件：

```json 
{
  "languages": {
    "Python": {
      "code_actions_on_format": {
        // Phase 1: Ruff still handles organize imports
        "source.organizeImports.ruff": true
      },
      "formatter": {
        // Phase 2: Black handles formatting
        "external": {
          "command": "black",
          "arguments": ["--stdin-filename", "{buffer_path}", "-"]
        }
      }
    }
  }
}
```

要完全切换到另一个工具并阻止 Ruff 对代码做任何修改，除了更换格式化器之外，你还必须在 `code_actions_on_format` 部分把 `source.organizeImports.ruff` 显式设为 false。

要禁止保存时执行任何格式化操作，你可以为 Python 文件关闭保存时格式化。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Python 下配置，或添加到你的设置文件：

```json 
{
  "languages": {
    "Python": {
      "format_on_save": "off"
    }
  }
}
```

### 配置 Ruff

与 basedpyright 一样，在 Zed 中使用 Ruff 时，它会同时从 Zed 的语言服务器设置和配置文件（`ruff.toml`）读取选项。与 basedpyright 不同的是，_所有_选项都可以在这两处中的任一处配置，因此把 Ruff 配置放在哪里取决于你希望它在项目之间共享但对 Zed 专用（此时应使用语言服务器设置），还是只针对某个项目但适用于所有 Ruff 调用（此时应使用 `ruff.toml`）。

下面是一个在 Zed 的 `settings.json` 中使用语言服务器设置来禁用 Zed 中所有 Ruff lint（同时仍使用 Ruff 作为格式化器）的示例：

```json 
{
  "lsp": {
    "ruff": {
      "initialization_options": {
        "settings": {
          "exclude": ["*"]
        }
      }
    }
  }
}
```

下面是一个包含 lint 和格式化选项的 `ruff.toml` 示例，改编自 Ruff 文档：

```toml
[lint]
# Avoid enforcing line-length violations (`E501`)
ignore = ["E501"]

[format]
# Use single quotes when formatting.
quote-style = "single"
```

更多细节请参见 Ruff 关于[配置文件](https://docs.astral.sh/ruff/configuration/)和[语言服务器设置](https://docs.astral.sh/ruff/editors/settings/)的文档，以及[选项列表](https://docs.astral.sh/ruff/settings/)。

### 内嵌语言高亮

Zed 支持通过添加带有语言名的注释，为嵌入在 Python 字符串中的代码提供语法高亮。

```python
# sql
query = "SELECT * FROM users"

#sql
query = """
    SELECT *
    FROM users
"""

result = func( #sql
    "SELECT * FROM users"
)
```

## 调试

Zed 通过 `debugpy` 适配器支持 Python 调试。你可以不做任何配置直接开始，也可以在 `.zed/debug.json` 中定义自定义启动配置档。

### 无需设置直接开始调试

Zed 可以自动检测可调试的 Python 入口点。按 F4（或在命令面板中运行 debugger: start）即可查看当前项目的可用选项。
这适用于：

- Python 脚本
- 模块
- pytest 测试

Zed 底层使用 `debugpy`，但无需手动配置适配器。

### 定义自定义调试配置

为了可复用的配置，请在项目根目录创建一个 `.zed/debug.json` 文件。这样你就能更精细地控制 Zed 如何运行和调试你的代码。

- [debugpy 配置文档](https://github.com/microsoft/debugpy/wiki/Debug-configuration-settings#launchattach-settings)

#### 调试当前文件

```json 
[
  {
    "label": "Python Active File",
    "adapter": "Debugpy",
    "program": "$ZED_FILE",
    "request": "launch"
  }
]
```

这会运行编辑器中当前打开的文件。

#### 调试 Flask 应用

对于使用 Flask 的项目，可以定义完整的启动配置：

```
.venv/
app/
  init.py
  main.py
  routes.py
templates/
  index.html
static/
  style.css
requirements.txt
```

…可以使用以下配置：

```json 
[
  {
    "label": "Python: Flask",
    "adapter": "Debugpy",
    "request": "launch",
    "module": "app",
    "cwd": "$ZED_WORKTREE_ROOT",
    "env": {
      "FLASK_APP": "app",
      "FLASK_DEBUG": "1"
    },
    "args": [
      "run",
      "--reload", // Enables Flask reloader that watches for file changes
      "--debugger" // Enables Flask debugger
    ],
    "autoReload": {
      "enable": true
    },
    "jinja": true,
    "justMyCode": true
  }
]
```

这些配置可以组合使用，以便为 Web 服务器、测试运行器或自定义脚本量身定制体验。

#### 调试 Django 应用

对于结构类似下面这样的 Django 项目：

```
my_django_project/
  manage.py
  …
  my_django_app/
    migrations/
    templates/
    models.py
    urls.py
    …
```

…可以使用以下配置：

```json 
[
  {
    "label": "Python: Django",
    "adapter": "Debugpy",
    "request": "launch",
    "program": "manage.py",
    "args": ["runserver"],
    "django": true
  }
]
```

## 故障排查

Zed 中的 Python 问题通常涉及虚拟环境、语言服务器或工具配置。

### 解决语言服务器启动问题

如果语言服务器没有响应，或者诊断、自动补全等功能不可用：

- 检查你的 Zed 日志（使用 <code class="hljs">zed: open log</code> 操作）中与你要使用的语言服务器相关的错误。如果语言服务器完全启动失败，你很可能在这里找到有用的信息。
- 使用语言服务器日志视图了解受影响语言服务器的生命周期。你可以通过 <code class="hljs">dev: open language server logs</code> 操作访问该视图，或点击状态栏中的闪电图标并选择你的语言服务器。该视图中最有用的数据是：
  - "Server Logs"，显示语言服务器打印的任何错误
  - "Server Info"，显示语言服务器启动方式的详细信息
- 验证你的 `settings.json` 或 `pyrightconfig.json` 语法正确。
- 重启 Zed 以重新初始化语言服务器连接，或尝试使用 <code class="hljs">editor: restart language server</code> 重启语言服务器

如果语言服务器无法解析导入，而你在使用虚拟环境，请确保在选择器中选对了环境。你可以用 "Server Info" 视图确认 Zed 向语言服务器发送的是哪个虚拟环境&mdash;查看末尾的 `* Configuration` 部分。
