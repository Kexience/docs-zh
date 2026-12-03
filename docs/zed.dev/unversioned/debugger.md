---
source_url: https://zed.dev/docs/debugger
source_hash: sha256:3cffe0bdcd78f3a40b0687e2eb0832721163ad404040b819e03a881b77328c6b
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 调试器

Zed 使用 [Debug Adapter Protocol (DAP)](https://microsoft.github.io/debug-adapter-protocol/) 在多种编程语言中提供调试功能。
DAP 是一种标准化协议，定义了调试器、编辑器和 IDE 之间如何互相通信。
它让 Zed 无需实现特定语言的调试逻辑，就能支持各种调试器。
Zed 实现该协议的客户端一侧，各种_调试适配器_（debug adapter）实现服务器一侧。

该协议使设置断点、单步执行代码、查看变量等功能能够在不同的编程语言和运行时环境中以一致的方式工作。

## 支持的语言

要调试用某种语言编写的代码，Zed 需要找到适用于该语言的调试适配器。部分调试适配器由 Zed 直接提供，无需额外配置；另一些则由[语言扩展](extensions/debugger-extensions.md)提供。目前以下语言已有可用的调试适配器：

<!-- 保持此列表有序 -->

- [C](languages/c.md#debugging)（内置）
- [C++](languages/cpp.md#debugging)（内置）
- [Go](languages/go.md#debugging)（内置）
- [Java](languages/java.md#debugging)（由扩展提供）
- [JavaScript](languages/javascript.md#debugging)（内置）
- [PHP](languages/php.md#debugging)（内置）
- [Python](languages/python.md#debugging)（内置）
- [Ruby](languages/ruby.md#debugging)（由扩展提供）
- [Rust](languages/rust.md#debugging)（内置）
- [Swift](languages/swift.md#debugging)（由扩展提供）
- [TypeScript](languages/typescript.md#debugging)（内置）

> 如果你的语言不在列表中，你可以为它添加调试适配器来做出贡献。更多信息请查看我们的[调试器扩展](extensions/debugger-extensions.md)文档。

请点击这些链接查看特定语言和适配器的信息与示例，或继续往下阅读，了解 Zed 适用于所有适配器的通用调试功能。

## 快速上手

对大多数语言来说，最快的上手方式是运行 <code class="hljs">debugger: start</code>（<kbd class="keybinding">f4&#124;f4</kbd>）。这会打开_新建进程模态框_，其中显示当前项目预配置调试任务的上下文列表。调试任务来自测试、入口点（例如 `main` 函数）以及其他来源——关于支持内容的完整信息，请查阅你所使用语言的文档。

你也可以点击调试面板右上角的"加号"按钮打开同一个模态框。

对于不提供预配置调试任务的语言（包括 C、C++ 以及部分由扩展支持的语言），你可以在项目根目录的 `.zed/debug.json` 文件中定义调试配置。该文件应是一个配置对象数组：

```json 
[
  {
    "adapter": "CodeLLDB",
    "label": "First configuration"
    // ...
  },
  {
    "adapter": "Debugpy",
    "label": "Second configuration"
    // ...
  }
]
```

请查阅你所使用语言的文档，获取覆盖常见用例的示例配置。一旦你把配置添加到 `.zed/debug.json`，它们就会出现在新建进程模态框的列表中。

如果在 `.zed/debug.json` 中找不到任何配置，Zed 还会从 `.vscode/launch.json` 加载调试配置，并在新建进程模态框中显示它们。

#### 全局调试配置

如果你在多个项目中运行相同的启动配置档，可以只把它们保存一份到用户配置中。从命令面板调用 <code class="hljs">zed: open debug tasks</code> 打开全局 `debug.json` 文件；Zed 会把它创建在你的用户 `settings.json` 旁边，并与调试器界面保持同步。该文件位于：

- **macOS：** `~/Library/Application Support/Zed/debug.json`
- **Linux/BSD：** `$XDG_CONFIG_HOME/zed/debug.json`（回退到 `~/.config/zed/debug.json`）
- **Windows：** `%APPDATA%\Zed\debug.json`

把与你在 `.zed/debug.json` 中放置的相同的对象数组填入该文件。在其中定义的任何场景都会合并到每个工作区，因此你常用的启动预设会自动出现在 "New Debug Session" 对话框中。

### 启动与附加

Zed 调试器提供两种调试程序的方式；你可以_启动_程序的新实例，也可以_附加_到已有进程。
选择哪一种取决于你想达成什么目标。

启动新实例时，与附加到已有进程相比，Zed（以及底层调试适配器）通常能更好地获取调试信息，因为它掌控着整个程序的生命周期。
运行单元测试或应用程序的调试构建就是启动的典型用例。

与启动相比，附加到已有进程看起来可能逊色，但事实远非如此；有些情况下你无法承受重启程序的代价，例如这个 bug 无法在生产环境之外或其他环境下复现。

## 配置

Zed 要求所有调试任务都包含 `adapter` 和 `label` 字段。此外，Zed 会用 `build` 字段在调试器启动前运行任何必要的设置步骤[（见下文）](#build-tasks)，并且可以接受 `tcp_connection` 字段以连接到已有进程。

所有其他字段都由调试适配器提供，其中可以包含[任务变量](./tasks.md#variables)。大多数适配器支持 `request`、`program` 和 `cwd`：

```json 
[
  {
    // The label for the debug configuration and used to identify the debug session inside the debug panel & new process modal
    "label": "Example Start debugger config",
    // The debug adapter that Zed should use to debug the program
    "adapter": "Example adapter name",
    // Request:
    //  - launch: Zed will launch the program if specified, or show a debug terminal with the right configuration
    //  - attach: Zed will attach to a running program to debug it, or when the process_id is not specified, will show a process picker (only supported for node currently)
    "request": "launch",
    // The program to debug. This field supports path resolution with ~ or . symbols.
    "program": "path_to_program",
    // cwd: defaults to the current working directory of your project ($ZED_WORKTREE_ROOT)
    "cwd": "$ZED_WORKTREE_ROOT"
  }
]
```

关于适配器支持的字段，请查阅其文档了解更多信息。

### 构建任务

Zed 允许在 `build` 字段中内嵌一个 Zed 任务，该任务会在调试器启动前运行。这对于在调试器启动前准备环境或执行必要的设置步骤很有用。

```json 
[
  {
    "label": "Build Binary",
    "adapter": "CodeLLDB",
    "program": "path_to_program",
    "request": "launch",
    "build": {
      "command": "make",
      "args": ["build", "-j8"]
    }
  }
]
```

构建任务也可以通过未替换的标签引用已有的任务：

```json 
[
  {
    "label": "Build Binary",
    "adapter": "CodeLLDB",
    "program": "path_to_program",
    "request": "launch",
    "build": "my build task" // Or "my build task for $ZED_FILE"
  }
]
```

### 自动创建场景

给定一个 Zed 任务，Zed 可以自动为你创建场景。自动创建场景也是我们从装订线创建场景的实现基础。
目前自动创建场景支持 Rust、Go、Python、JavaScript 和 TypeScript。

## 断点

要设置断点，只需点击编辑器装订线中的行号旁边。
断点可以根据需要调整；要访问给定断点的更多选项，请右键单击装订线中的断点图标并选择所需选项。
目前你可以：

- 给断点添加日志，这样每次命中该断点时会输出一条日志消息。
- 让断点带条件，只有在条件满足时才会在断点处停下。条件语法由适配器决定。
- 给断点添加命中次数，只有命中一定次数后才会在断点处停下。
- 禁用断点，使其不会被命中，同时仍在装订线中保持可见。

某些调试适配器（例如 CodeLLDB 和 JavaScript）还会_验证_你的断点是否可以被命中；无法命中的断点会在界面中更加醒目地显示。

为给定项目启用的所有断点也会列在调试会话界面的 "Breakpoints" 项中。你还可以从界面中的 "Breakpoints" 项管理异常断点。
这样当发生给定类型的异常时，调试适配器就会停下。支持哪些异常类型取决于调试适配器。

## 使用拆分窗格

在使用多个拆分窗格进行调试时，Zed 会在一个窗格中显示当前调试行，并在其他窗格中保持你的布局。如果你在多个窗格中打开了同一个文件，调试器会选择一个该文件已是活动标签页的窗格——它不会在文件处于非活动状态的窗格中切换标签页。

调试器选定一个窗格后，会在本次会话后续的断点中继续使用该窗格。如果你把带有活动调试行的标签页拖到另一个拆分中，调试器会跟踪这一移动并使用新的窗格。

这确保在不同文件之间单步调试代码时，调试器不会打乱你的工作流。

## 设置

在设置编辑器中，打开 **Panels → Debugger Panel** 来配置面板的
停靠位置、默认宽度和默认高度。

调试器的设置分组在 `settings.json` 中的 `debugger` 键下：

- `dock`：确定调试面板在界面中的位置。
- `default_width`：停靠到左侧或右侧时的默认宽度，单位为像素（默认值：`300`）。
- `default_height`：停靠到底部时的默认高度，单位为像素（默认值：`300`）。
- `stepping_granularity`：确定单步的粒度。
- `save_breakpoints`：是否应在 Zed 会话之间复用断点。
- `button`：是否在状态栏中显示调试按钮。
- `timeout`：连接到 TCP 调试适配器时直到超时错误的毫秒数。
- `log_dap_communications`：是否记录活动调试适配器与 Zed 之间的消息。
- `format_dap_log_messages`：在把 DAP 消息添加到调试适配器日志时是否格式化这些消息。

### 停靠

- 描述：调试面板在界面中的位置。
- 默认值：`bottom`
- 设置项：debugger.dock

**选项**

1. `left` - 调试面板将停靠在界面左侧。
2. `right` - 调试面板将停靠在界面右侧。
3. `bottom` - 调试面板将停靠在界面底部。

```json 
"debugger": {
  "dock": "bottom"
},
```

### 单步粒度

- 描述：调试器使用的单步粒度
- 默认值：`line`
- 设置项：`debugger.stepping_granularity`

**选项**

1. Statement - 单步应允许程序运行，直到当前语句执行完毕。
   语句的含义由适配器决定，它可能被认为等同于一行。
   例如 `for(int i = 0; i < 10; i++)` 可以被认为包含 3 条语句：`int i = 0`、`i < 10` 和 `i++`。

```json 
{
  "debugger": {
    "stepping_granularity": "statement"
  }
}
```

2. Line - 单步应允许程序运行，直到当前源代码行执行完毕。

```json 
{
  "debugger": {
    "stepping_granularity": "line"
  }
}
```

3. Instruction - 单步应允许执行一条指令（例如一条 x86 指令）。

```json 
{
  "debugger": {
    "stepping_granularity": "instruction"
  }
}
```

### 保存断点

- 描述：是否应在 Zed 会话之间保存断点。
- 默认值：`true`
- 设置项：`debugger.save_breakpoints`

**选项**

`boolean` 值

```json 
{
  "debugger": {
    "save_breakpoints": true
  }
}
```

### 按钮

- 描述：是否在调试器工具栏中显示该按钮。
- 默认值：`true`
- 设置项：`debugger.button`

**选项**

`boolean` 值

```json 
{
  "debugger": {
    "button": true
  }
}
```

### 超时

- 描述：连接到 TCP 调试适配器时直到超时错误的毫秒数。
- 默认值：`2000`
- 设置项：`debugger.timeout`

**选项**

`integer` 值

```json 
{
  "debugger": {
    "timeout": 3000
  }
}
```

### 行内值

- 描述：是否在调试会话期间启用编辑器内联提示，显示代码中变量的值。
- 默认值：`true`
- 设置项：`inlay_hints.show_value_hints`

**选项**

```json 
{
  "inlay_hints": {
    "show_value_hints": false
  }
}
```

也可以从编辑器工具栏的 Editor Controls 菜单中切换行内值提示。

### 记录 DAP 通信

- 描述：是否记录活动调试适配器与 Zed 之间的消息。（用于 DAP 开发）
- 默认值：false
- 设置项：debugger.log_dap_communications

**选项**

`boolean` 值

```json 
{
  "debugger": {
    "log_dap_communications": true
  }
}
```

### 格式化 DAP 日志消息

- 描述：在把 DAP 消息添加到调试适配器日志时是否格式化这些消息。（用于 DAP 开发）
- 默认值：false
- 设置项：debugger.format_dap_log_messages

**选项**

`boolean` 值

```json 
{
  "debugger": {
    "format_dap_log_messages": true
  }
}
```

### 自定义调试适配器

- 描述：自定义程序路径和参数，用于覆盖 Zed 启动特定调试适配器的方式。
- 默认值：取决于适配器
- 设置项：`dap.$ADAPTER.binary` 和 `dap.$ADAPTER.args`

你可以只传 `binary`、只传 `args`，或两者都传。`binary` 应是_调试适配器_（例如 `lldb-dap`）的路径，而不是_调试器_（例如 `lldb` 本身）的路径。`args` 设置会覆盖 Zed 原本会传给适配器的任何参数。

```json 
{
  "dap": {
    "CodeLLDB": {
      "binary": "/Users/name/bin/lldb-dap",
      "args": ["--wait-for-debugger"]
    }
  }
}
```

## 主题

调试器支持以下主题选项：

- `debugger.accent`：用于强调断点及断点相关符号的颜色
- `editor.debugger_active_line.background`：当前调试行的背景色

## 故障排查

如果你在使用调试器时遇到问题，请[提交 GitHub issue](https://github.com/zed-industries/zed/issues/new?template=04_bug_debugger.yml)，并尽可能提供更多上下文。还有一些功能可以用来收集关于问题的更多信息：

- 当调试面板中有会话在运行时，你可以运行 <code class="hljs">dev: copy debug adapter arguments</code> 操作，把描述 Zed 如何初始化该会话的 JSON 数据块复制到剪贴板。这在会话启动失败时尤其有用，也是你提交 GitHub issue 时很好的上下文。
- 你还可以使用 <code class="hljs">dev: open debug adapter logs</code> 操作，查看最近几次调试会话期间 Zed 与调试适配器之间所有通信的追踪记录。
