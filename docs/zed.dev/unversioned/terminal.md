---
source_url: https://zed.dev/docs/terminal
source_hash: sha256:a271333cb1413f05e95710e495241b497f50c88db63e20e641215be1e8552eb3
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 终端

Zed 包含一个内置终端模拟器，支持多个终端实例、自定义 shell，以及与编辑器的深度集成。

## 打开终端

| 操作                    | macOS           | Linux/Windows   |
| ----------------------- | --------------- | --------------- |
| 切换终端面板            | `` Ctrl+` ``    | `` Ctrl+` ``    |
| 打开新终端              | `Ctrl+~`        | `Ctrl+~`        |
| 在中间窗格打开终端      | 命令面板        | 命令面板        |

你也可以从命令面板用 <code class="hljs">terminal panel: toggle</code> 或 <code class="hljs">workspace: new terminal</code> 打开终端。

### 终端面板与中间终端

终端可以打开在两个位置：

- **终端面板（Terminal Panel）** — 停靠在工作区底部（默认）、左侧或右侧。用 `` Ctrl+` `` 切换。
- **中间窗格（Center Pane）** — 作为常规标签页与你的文件并列打开。从命令面板使用 <code class="hljs">workspace: new center terminal</code>。

## 使用多个终端

在终端面板中获得焦点时，用 `Cmd+N`（macOS）或 `Ctrl+N`（Linux/Windows）创建更多终端。每个终端在面板中显示为一个标签页。

用 `Cmd+D`（macOS）或 `Ctrl+Shift+5`（Linux/Windows）水平拆分终端。

## 配置 Shell

默认情况下，Zed 使用系统的默认 shell（Unix 系统上来自 `/etc/passwd`）。要使用不同的 shell：

```json 
{
  "terminal": {
    "shell": {
      "program": "/bin/zsh"
    }
  }
}
```

要向 shell 传递参数：

```json 
{
  "terminal": {
    "shell": {
      "with_arguments": {
        "program": "/bin/bash",
        "args": ["--login"]
      }
    }
  }
}
```

## 工作目录

控制新终端的启动位置：

| 值                                            | 行为                                                                                                              |
| --------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `"current_file_directory"`                    | 使用当前文件所在目录，回退到项目目录，再回退到工作区中的第一个项目                                                 |
| `"current_project_directory"`                 | 使用当前文件所属的项目目录（默认）                                                                                 |
| `"first_project_directory"`                   | 使用工作区中的第一个项目                                                                                           |
| `"always_home"`                               | 始终在你的主目录中启动                                                                                             |
| `{ "always": { "directory": "~/projects" } }` | 始终在指定目录中启动                                                                                               |

```json 
{
  "terminal": {
    "working_directory": "first_project_directory"
  }
}
```

## 环境变量

为所有终端会话添加环境变量：

```json 
{
  "terminal": {
    "env": {
      "EDITOR": "zed --wait",
      "MY_VAR": "value"
    }
  }
}
```

> **提示：** 在单个变量中使用 `:` 分隔多个值：`"PATH": "/custom/path:$PATH"`

### Python 虚拟环境检测

Zed 可以在打开终端时自动激活 Python 虚拟环境。默认情况下，它会查找 `.env`、`env`、`.venv` 和 `venv` 目录：

```json 
{
  "terminal": {
    "detect_venv": {
      "on": {
        "directories": [".venv", "venv"],
        "activate_script": "default"
      }
    }
  }
}
```

`activate_script` 选项支持 `"default"`、`"csh"`、`"fish"` 和 `"nushell"`。

要禁用虚拟环境检测：

```json 
{
  "terminal": {
    "detect_venv": "off"
  }
}
```

## 字体与外观

终端可以使用与编辑器不同的字体：

```json 
{
  "terminal": {
    "font_family": "JetBrains Mono",
    "font_size": 14,
    "font_features": {
      "calt": false
    },
    "line_height": "comfortable"
  }
}
```

行高选项：

- `"comfortable"` — 1.618 比例，适合阅读（默认）
- `"standard"` — 1.3 比例，更适合使用制表符绘制（box-drawing）的 TUI 应用
- `{ "custom": 1.5 }` — 自定义比例

### 光标

配置光标外观：

```json 
{
  "terminal": {
    "cursor_shape": "bar",
    "blinking": "on"
  }
}
```

光标形状：`"block"`、`"bar"`、`"underline"`、`"hollow"`

闪烁选项：`"off"`、`"terminal_controlled"`（默认）、`"on"`

### 最小对比度

Zed 会调整终端颜色以保持可读性。默认值 `45` 可确保文本保持可见。设为 `0` 可禁用对比度调整并使用主题的精确颜色：

```json 
{
  "terminal": {
    "minimum_contrast": 0
  }
}
```

## 滚动

使用以下快捷键浏览终端历史：

| 操作           | macOS                          | Linux/Windows    |
| ---------------- | ------------------------------ | ---------------- |
| 向上滚动一页     | `Shift+PageUp` 或 `Cmd+Up`     | `Shift+PageUp`   |
| 向下滚动一页     | `Shift+PageDown` 或 `Cmd+Down` | `Shift+PageDown` |
| 向上滚动一行     | `Shift+Up`                     | `Shift+Up`       |
| 向下滚动一行     | `Shift+Down`                   | `Shift+Down`     |
| 滚动到顶部       | `Shift+Home` 或 `Cmd+Home`     | `Shift+Home`     |
| 滚动到底部       | `Shift+End` 或 `Cmd+End`       | `Shift+End`      |

用以下设置调整滚动速度：

```json 
{
  "terminal": {
    "scroll_multiplier": 3.0
  }
}
```

## 复制与粘贴

| 操作 | macOS   | Linux/Windows  |
| ------ | ------- | -------------- |
| 复制   | `Cmd+C` | `Ctrl+Shift+C` |
| 粘贴   | `Cmd+V` | `Ctrl+Shift+V` |

### 选中即复制

自动将选中的文本复制到剪贴板：

```json 
{
  "terminal": {
    "copy_on_select": true
  }
}
```

### 复制后保留选区

默认情况下，复制后文本会保持选中。要清除选区：

```json 
{
  "terminal": {
    "keep_selection_on_copy": false
  }
}
```

## 搜索

用 `Cmd+F`（macOS）或 `Ctrl+Shift+F`（Linux/Windows）搜索终端内容。这会打开与编辑器中相同的搜索栏。

## Vi 模式

用 `Ctrl+Shift+Space` 切换终端中的 vi 风格导航。这让你可以使用 vi 快捷键浏览和选择文本。

## 清空终端

清除终端屏幕：

- macOS：`Cmd+K`
- Linux/Windows：`Ctrl+Shift+L`

## Option 作为 Meta（macOS）

对于 Emacs 用户或使用 Meta 组合键的应用，启用 Option as Meta：

```json 
{
  "terminal": {
    "option_as_meta": true
  }
}
```

这会把 Option 键重新解释为 Meta，使 `Alt+X` 等序列正常工作。

## 交替滚动模式

启用后，在 `vim` 或 `less` 等应用中，鼠标滚动事件会被转换为方向键按下：

```json 
{
  "terminal": {
    "alternate_scroll": "on"
  }
}
```

## 路径超链接

Zed 会检测终端输出中的文件路径并使其可点击。`Cmd+Click`（macOS）或 `Ctrl+Click`（Linux/Windows）会在 Zed 中打开该文件，如果检测到行号则跳转到相应行。

可识别的常见格式：

- `src/main.rs:42` — 在第 42 行打开
- `src/main.rs:42:10` — 在第 42 行第 10 列打开
- `File "script.py", line 10` — Python 回溯

默认情况下，即使正在运行的应用启用了鼠标报告（例如启用了 `mouse=a` 的 vim、htop），`Cmd+Click`/`Ctrl+Click` 仍会打开链接。如果你更希望这些点击被转发给应用，请禁用 `open_links_in_mouse_mode`；此时仍可用 `Shift+Cmd+Click`（`Shift+Ctrl+Click`）打开链接：

```json
{
  "terminal": {
    "open_links_in_mouse_mode": false
  }
}
```

## 面板配置

### 停靠位置

```json 
{
  "terminal": {
    "dock": "bottom"
  }
}
```

选项：`"bottom"`（默认）、`"left"`、`"right"`

### 默认尺寸

```json 
{
  "terminal": {
    "default_width": 640,
    "default_height": 320
  }
}
```

### 终端按钮

隐藏状态栏中的终端按钮：

```json 
{
  "terminal": {
    "button": false
  }
}
```

### 工具栏

在面包屑工具栏中显示终端标题：

```json 
{
  "terminal": {
    "toolbar": {
      "breadcrumbs": true
    }
  }
}
```

标题可由你的 shell 使用转义序列 `\e]2;Title\007` 设置。

## 与任务集成

终端与 Zed 的[任务系统](./tasks.md)集成。当你运行任务时，它会在终端中执行。从终端重新运行上一个任务：

- macOS：`Cmd+Alt+R`
- Linux/Windows：`Ctrl+Shift+R` 或 `Alt+T`

## AI 辅助

通过[行内助手](ai/inline-assistant.md)获取终端命令方面的帮助：

- macOS：`Ctrl+Enter`
- Linux/Windows：`Ctrl+Enter` 或 `Ctrl+I`

这会打开行内助手，帮助解释错误、建议命令或排查问题。[智能体面板](ai/agent-panel.md)中的智能体也可以在其工作流中运行终端命令。

## 发送文本与按键

对于高级的快捷键自定义，你可以向终端发送原始文本或按键：

```json 
{
  "context": "Terminal",
  "bindings": {
    "alt-left": ["terminal::SendText", "\u001bb"],
    "ctrl-c": ["terminal::SendKeystroke", "ctrl-c"]
  }
}
```

## 所有终端设置

终端设置的完整列表见[所有设置中的终端部分](reference/all-settings.md#terminal)。

## 接下来

- [任务](./tasks.md) — 从 Zed 运行命令与脚本
- [REPL](./repl.md) — 交互式代码执行
- [CLI 参考](reference/cli.md) — 用于在 Zed 中打开文件的命令行接口
