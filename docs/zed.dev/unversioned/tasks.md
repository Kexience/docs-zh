---
source_url: https://zed.dev/docs/tasks
source_hash: sha256:d7b3f034a1df1c84bd557109a8a1cb15db3108d779a859b1e55eb1a4f6097e15
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 任务

Zed 支持通过其集成的[终端](./terminal.md)派生（并重新运行）命令，以输出结果。这些命令可以读取 Zed 状态的一小部分子集（例如当前正在编辑的文件路径或选中的文本）。

```json 
[
  {
    "label": "Example task",
    "command": "for i in {1..5}; do echo \"Hello $i/5\"; sleep 1; done",
    //"args": [],
    // Env overrides for the command, will be appended to the terminal's environment from the settings.
    "env": { "foo": "bar" },
    // Current working directory to spawn the command into, defaults to current project root.
    //"cwd": "/path/to/working/directory",
    // Whether to use a new terminal tab or reuse the existing one to spawn the process, defaults to `false`.
    "use_new_terminal": false,
    // Whether to allow multiple instances of the same task to be run, or rather wait for the existing ones to finish, defaults to `false`.
    "allow_concurrent_runs": false,
    // What to do with the terminal pane and tab, after the command was started:
    // * `always` — always show the task's pane, and focus the corresponding tab in it (default)
    // * `no_focus` — always show the task's pane, add the task's tab in it, but don't focus it
    // * `never` — do not alter focus, but still add/reuse the task's tab in its pane
    "reveal": "always",
    // What to do with the terminal pane and tab, after the command has finished:
    // * `never` — Do nothing when the command finishes (default)
    // * `always` — always hide the terminal tab, hide the pane also if it was the last tab in it
    // * `on_success` — hide the terminal tab on task success only, otherwise behaves similar to `always`
    "hide": "never",
    // Which shell to use when running a task inside the terminal.
    // May take 3 values:
    // 1. (default) Use the system's default terminal configuration in /etc/passwd
    //      "shell": "system"
    // 2. A program:
    //      "shell": {
    //        "program": "sh"
    //      }
    // 3. A program with arguments:
    //     "shell": {
    //         "with_arguments": {
    //           "program": "/bin/bash",
    //           "args": ["--login"]
    //         }
    //     }
    "shell": "system",
    // Whether to show the task line in the output of the spawned task, defaults to `true`.
    "show_summary": true,
    // Whether to show the command line in the output of the spawned task, defaults to `true`.
    "show_command": true,
    // Which edited buffers to save before running the task:
    // * `all` — save all edited buffers
    // * `current` — save currently active buffer only
    // * `none` — don't save any buffers
    "save": "none"
    // Represents the tags for inline runnable indicators, or spawning multiple tasks at once.
    // "tags": []
  }
]
```

有两个操作驱动使用任务的工作流：<code class="hljs">task: spawn</code> 和 <code class="hljs">task: rerun</code>。
<code class="hljs">task: spawn</code> 会打开一个模态框，其中列出当前文件中所有可用的任务。
<code class="hljs">task: rerun</code> 会重新运行最近一次派生的任务。你也可以从任务模态框中重新运行任务。

默认情况下，重新运行任务会复用同一个终端（因为 `"use_new_terminal": false` 是默认值），但会等待先前的任务结束之后再开始（因为 `"allow_concurrent_runs": false` 是默认值）。

保持 `"use_new_terminal": false` 并设置 `"allow_concurrent_runs": true`，即可在重新运行时取消先前的任务。

## 任务模板

任务可以定义在：

- 全局 `tasks.json` 文件中；这类任务在你所处理的所有 Zed 项目中都可用。该文件通常位于 `~/.config/zed/tasks.json`。你可以使用 <code class="hljs">zed: open tasks</code> 操作来编辑它们。
- 工作树专用的（本地）`.zed/tasks.json` 文件中；这类任务仅在你所处理的项目包含该工作树时才可用。你可以使用 <code class="hljs">zed: open project tasks</code> 操作来编辑工作树专用任务。
- 通过[一次性任务](#oneshot-tasks)即时创建。这类任务是项目专用的，不会跨会话保留。
- 由语言扩展定义。

## 变量

Zed 任务的行为与你的 shell 完全一样；这也意味着你可以通过类 sh 的 `$VAR_NAME` 语法引用环境变量。为方便起见，还额外设置了一些环境变量。
这些变量让你可以从当前编辑器提取信息并在任务中使用。可用的变量如下：

- `ZED_COLUMN`：当前行列位置
- `ZED_ROW`：当前行号
- `ZED_FILE`：当前打开文件的绝对路径（例如 `/Users/my-user/path/to/project/src/main.rs`）
- `ZED_FILENAME`：当前打开文件的文件名（例如 `main.rs`）
- `ZED_DIRNAME`：当前打开文件去掉文件名后的绝对路径（例如 `/Users/my-user/path/to/project/src`）
- `ZED_RELATIVE_FILE`：当前打开文件相对于 `ZED_WORKTREE_ROOT` 的路径（例如 `src/main.rs`）
- `ZED_RELATIVE_DIR`：当前打开文件所在目录相对于 `ZED_WORKTREE_ROOT` 的路径（例如 `src`）
- `ZED_STEM`：当前打开文件的主文件名（不含扩展名，例如 `main`）
- `ZED_SYMBOL`：当前选中的符号；应与符号面包屑中显示的最后一个符号一致（例如 `mod tests > fn test_task_contexts`）
- `ZED_SELECTED_TEXT`：当前选中的文本
- `ZED_LANGUAGE`：当前打开缓冲区的语言（例如 `Rust`、`Python`、`Shell Script`）
- `ZED_WORKTREE_ROOT`：当前工作树根目录的绝对路径。（例如 `/Users/my-user/path/to/project`）
- `ZED_MAIN_GIT_WORKTREE`：主 git 工作树工作目录的绝对路径。对于普通检出，它等于 `ZED_WORKTREE_ROOT`；对于链式 git 工作树，它则是原始仓库的工作目录。
- `ZED_CUSTOM_RUST_PACKAGE`：（Rust 专用）$ZED_FILE 源文件所属父包的名称。

要在任务中使用变量，请在它前面加上美元符号（`$`）：

```json 
{
  "label": "echo current file's path",
  "command": "echo $ZED_FILE"
}
```

也可以使用详细语法，在给定变量不可用时指定默认值：`${ZED_FILE:default_value}`

这些环境变量同样可以用在任务的 `cwd`、`args` 和 `label` 字段中。

### 变量加引号

处理包含空格或其他特殊字符的路径时，请确保变量被正确转义。

例如，不要这样写（路径中含空格时会失败）：

```json 
{
  "label": "stat current file",
  "command": "stat $ZED_FILE"
}
```

而应写成下面这样：

```json 
{
  "label": "stat current file",
  "command": "stat",
  "args": ["$ZED_FILE"]
}
```

或者像这样显式加上转义引号：

```json 
{
  "label": "stat current file",
  "command": "stat \"$ZED_FILE\""
}
```

### 基于变量过滤任务

如果任务定义中使用了在确定任务列表时并不存在的变量，这些任务会被过滤掉。
例如，下面的任务只有在存在文本选择时才会出现在派生模态框中：

```json 
{
  "label": "selected text",
  "command": "echo \"$ZED_SELECTED_TEXT\""
}
```

为这类变量设置默认值，就能让这些任务始终显示：

```json 
{
  "label": "selected text with default",
  "command": "echo \"${ZED_SELECTED_TEXT:no text selected}\""
}
```

## 一次性任务

通过 <code class="hljs">task: spawn</code> 打开的同一个任务模态框支持执行任意的类 bash 命令：在模态框的文本字段中输入命令，然后使用 `opt-enter` 派生它。

该任务模态框会在会话期间保留这些临时命令，<code class="hljs">task: rerun</code> 也会重新运行这类任务（如果它们是最近派生的任务）。

你也可以在模态框中调整当前选中的任务（`tab` 是默认快捷键）。这样做会把它对应的命令填入一个输入提示中，之后你可以编辑并作为一次性任务派生。

### 临时任务

通过模态框派生任务时，你可以使用 `cmd` 修饰键；以这种方式派生的任务不会增加使用次数（因此它们不会被 <code class="hljs">task: rerun</code> 重新派生，在任务模态框中的排序也不会靠前）。
临时任务的预期用途是在持续使用 <code class="hljs">task: rerun</code> 的工作流中保持专注。

### 更多任务重跑控制

默认情况下，任务会一次性把变量捕获到一个上下文中，并且始终重新运行这个"已解析的任务"。

这可以通过任务的 `"reevaluate_context"` 参数控制：将它设为 `true` 会强制在每次运行前重新求值。

```json 
{
  "context": "Workspace",
  "bindings": {
    "alt-t": ["task::Rerun", { "reevaluate_context": true }]
  }
}
```

## 为任务自定义快捷键

你可以通过给 `task::Spawn` 添加额外参数，为任务定义自己的快捷键。若想把前面提到的 `echo current file's path` 任务绑定到 `alt-g`，你可以在 [`keymap.json`](./key-bindings.md) 文件中加入以下片段：

```json 
{
  "context": "Workspace",
  "bindings": {
    "alt-g": ["task::Spawn", { "task_name": "echo current file's path" }]
  }
}
```

注意，这些任务还可以指定一个 'target'，用来控制派生的任务应显示在何处。
这在启动你希望在中间区域使用的终端应用时很有用：

```json 
// In tasks.json
{
  "label": "start lazygit",
  "command": "lazygit -p $ZED_WORKTREE_ROOT"
}
```

```json 
// In keymap.json
{
  "context": "Workspace",
  "bindings": {
    "alt-g": [
      "task::Spawn",
      { "task_name": "start lazygit", "reveal_target": "center" }
    ]
  }
}
```

## 钩子

除了手动派生之外，任务还可以通过在任务模板的 `hooks` 字段中添加钩子，配置为在发生特定 Zed 事件时自动运行。带有匹配钩子的任务会在该事件触发时被解析并派生。

目前支持以下钩子：

- `create_worktree` — 在 Zed 创建新的链式 Git 工作树之后运行（无论是直接通过 CLI 还是从[工作树选择器](./git.md#git-worktrees)创建）。任务派生时 `ZED_WORKTREE_ROOT` 指向新创建的工作树，`ZED_MAIN_GIT_WORKTREE` 指向原始仓库的工作目录，因此这些钩子非常适合复制未被跟踪的文件（例如 `.env` 文件）或运行按工作树执行的初始化命令。

钩子任务与手动派生的任务一样，都从相同的全局和工作树本地 `tasks.json` 文件中解析，多个任务可以注册同一个钩子；钩子触发时它们都会运行。钩子任务仍然受益于常规的任务配置字段——`cwd`、`env`、`reveal`、`hide` 等等——因此你可以控制在它运行期间显示多少终端界面。

```json 
[
  {
    "label": "copy .env into new worktree",
    "command": "cp",
    "args": ["$ZED_MAIN_GIT_WORKTREE/.env", "$ZED_WORKTREE_ROOT/.env"],
    "hooks": ["create_worktree"],
    "reveal": "no_focus",
    "hide": "on_success"
  }
]
```

定义了 `hooks` 的任务仍然和普通任务一样可以从任务模态框中使用，因此同一个模板可以复用于手动运行。

## 自定义 Git 命令

Git Graph 支持从提交的右键菜单中运行自定义 Git 命令任务。
要添加命令，请在你的全局 `tasks.json` 文件中定义一个带有 `git-command` 标签的任务（暂不支持工作树本地任务）。
从某个提交的右键菜单中显示时，任务会基于所选提交和仓库进行解析，并默认从所选仓库的根目录运行。
右键单击 ref 标签（分支、远程 ref 或标签）会打开一个针对该 ref 的菜单，其中任务还会通过 `ZED_GIT_REF` 额外基于被点击的 ref 解析。

Git Graph 命令任务支持下面这些 Git 专用任务变量。
这些变量仅在解析 Git Graph 命令任务时提供。
其他任务变量，例如 `ZED_FILE`、`ZED_SELECTED_TEXT`、`ZED_WORKTREE_ROOT` 和 `ZED_MAIN_GIT_WORKTREE`，不会提供给 Git Graph 命令任务，除非它们使用了默认值。

- `ZED_GIT_SHA`：所选提交的完整 SHA。
- `ZED_GIT_SHA_SHORT`：所选提交的短 SHA。
- `ZED_GIT_REPOSITORY_NAME`：所选 Git 仓库的名称。
- `ZED_GIT_REPOSITORY_PATH`：所选 Git 仓库工作目录的绝对路径。
- `ZED_GIT_REF`：被点击的 ref 名称（分支、远程 ref 或标签）。仅在从 ref 标签打开菜单时提供。

例如：

```json 
[
  {
    "label": "Branches containing commit: $ZED_GIT_SHA_SHORT",
    "command": "git",
    "args": ["branch", "-a", "--contains", "$ZED_GIT_SHA"],
    "tags": ["git-command"]
  },
  {
    "label": "Check out $ZED_GIT_REF",
    "command": "git",
    "args": ["checkout", "$ZED_GIT_REF"],
    "tags": ["git-command"]
  }
]
```

## VS Code 任务格式

从 `.vscode/tasks.json` 导入 VS Code 任务时，你可以省略 `label` 字段。Zed 会根据任务类型自动生成标签：

- **npm 任务**：`npm: <script>`（例如 `npm: start`）
- **gulp 任务**：`gulp: <task>`（例如 `gulp: build`）
- **shell 任务**：直接使用 `command` 字符串（例如 `echo hello`），若命令为空则使用 `shell`
- **没有 type 的任务**：`Untitled Task`

带有自动生成标签的任务文件示例：

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "type": "npm",
      "script": "start"
    },
    {
      "type": "shell",
      "command": "cargo build --release"
    }
  ]
}
```

这些任务在任务选择器中会显示为 "npm: start" 和 "cargo build --release"。你可以提供显式的 `label` 字段来覆盖生成的标签。

## 将可运行标签绑定到任务模板

Zed 支持通过工作区本地和全局 `tasks.json` 文件覆盖行内可运行指示器的默认操作，优先级由高到低如下：

1. 工作区 `tasks.json`
2. 全局 `tasks.json`
3. 语言提供的标签绑定（默认）。

要给任务打标签，请把可运行标签名称添加到任务模板的 `tags` 字段中：

```json 
{
  "label": "echo current file's path",
  "command": "echo $ZED_FILE",
  "tags": ["rust-test"]
}
```

这样做之后，你就可以改变可运行项指示器中显示的任务。

## 运行绑定到可运行项的任务的快捷键

当你有一个绑定到可运行项的任务定义时，可以通过[代码操作](https://zed.dev/docs/configuring-languages?#code-actions)快速运行它；你可以通过 <code class="hljs">editor: toggle code actions</code> 命令或 `cmd-.`/`ctrl-.` 快捷键触发代码操作。你的任务会排在第一位。如果该行没有其他代码操作，任务会立即运行。

## 运行 Bash 脚本

你可以直接在 Zed 中运行 bash 脚本。打开 `.sh` 或 `.bash` 文件时，Zed 会自动把该脚本识别为可运行项，并在任务选择器中提供。

运行 bash 脚本：

1. 使用 <kbd class="keybinding">cmd-shift-p&#124;ctrl-shift-p</kbd> 打开命令面板
2. 搜索 "task" 并选择 **task: spawn**
3. 从列表中选择该脚本

Bash 脚本带有 `bash-script` 标签，你可以在任务配置中过滤或引用它们。

如果你需要传递参数或自定义执行环境，请在 `.zed/tasks.json` 中添加任务配置：

```json
[
  {
    "label": "run my-script.sh with args",
    "command": "./my-script.sh",
    "args": ["--verbose", "--output=results.txt"],
    "tags": ["bash-script"]
  }
]
```

## Shell 初始化

当 Zed 运行任务时，它会在 login shell 中启动命令。这确保你的 shell 初始化文件（`.bash_profile`、`.zshrc` 等）在任务执行前被加载。

这一行为让任务可以访问你在 shell 配置档中配置的相同环境变量、别名和 PATH 修改。如果某个在你的终端中可用的命令在任务中找不到，请检查你的 shell 配置文件是否已正确设置。

要覆盖任务使用的 shell，请配置 `terminal.shell` 设置：

```json
{
  "terminal": {
    "shell": {
      "program": "/bin/zsh"
    }
  }
}
```

完整的 shell 选项请参见[终端配置](./terminal.md)。
