---
source_url: https://zed.dev/docs/key-bindings
source_hash: sha256:b128ec2222c7d57495a6a3c9f24b324b8c1c238eefd6be35f08d9ef784fcb7bf
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 快捷键

Zed 的快捷键系统完全可自定义。你可以重新绑定任意操作、创建按键序列，并定义特定上下文下的绑定。

## 预置键位映射

如果你习惯了某个编辑器的默认键位，可以通过设置窗口（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）或直接通过 `settings.json` 文件（<kbd class="keybinding">cmd-alt-,&#124;ctrl-alt-,</kbd>）更改 `base_keymap`。
目前支持：

- Zed（默认）
- VS Code
- Atom
- Emacs（Beta）
- JetBrains
- Sublime Text
- TextMate
- Cursor
- None（禁用*所有*按键绑定）

这项设置也可以通过命令面板用 <code class="hljs">zed: toggle base keymap selector</code> 操作来更改。

你也可以启用 `vim_mode` 或 `helix_mode`，它们会添加模态绑定。
更多信息见 [Vim 模式](./vim.md)和 [Helix 模式](./helix.md)的文档。

## 键位映射编辑器

你可以通过 <kbd class="keybinding">cmd-k cmd-s&#124;ctrl-k ctrl-s</kbd> 操作，或从[命令面板](./command-palette.md)运行 <code class="hljs">zed: open keymap</code> 操作来打开键位映射编辑器。使用命令面板左下角的 `Change Keybinding` 或 `Add Keybinding` 按钮，可以很方便地为某个操作添加或更改快捷键。

在其中你可以看到 Zed 中所有现有的操作，以及默认绑定到它们的快捷键。

你也可以直接在那里自定义它们：点击悬停在某个操作上时出现的铅笔图标、双击该操作所在行，或按下 `enter` 键。

你在键位映射编辑器中所做的任何更改也会反映到 `keymap.json` 文件中。

## 用户键位映射

键位映射文件在各平台存放于以下位置：

- macOS/Linux：`~/.config/zed/keymap.json`
- Windows：`~\AppData\Roaming\Zed/keymap.json`

你可以从命令面板用 <code class="hljs">zed: open keymap file</code> 操作打开键位映射文件。

该文件包含一个由带 `"bindings"` 的对象组成的 JSON 数组。
如果没有设置 `"context"`，这些绑定始终生效。
如果设置了，则只有当[上下文匹配](#contexts)时该绑定才生效。

在每个绑定段中，一个[按键序列](#keybinding-syntax)被映射到[一个操作](#actions)。
如果检测到冲突，会按[下文所述](#precedence)解决。

如果你使用非 QWERTY 的拉丁字符键盘，可能需要把 `use_key_equivalents` 设为 `true`。更多信息见[非 QWERTY 键盘](#non-qwerty-keyboards)。

例如：

```json 
[
  {
    "bindings": {
      "ctrl-right": "editor::SelectLargerSyntaxNode",
      "ctrl-left": "editor::SelectSmallerSyntaxNode"
    }
  },
  {
    "context": "ProjectPanel && not_editing",
    "bindings": {
      "o": "project_panel::Open"
    }
  }
]
```

你可以在默认键位映射文件中查看 Zed 在各平台的全部默认绑定：

- [macOS](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-macos.json)
- [Windows](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-windows.json)
- [Linux](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-linux.json)。

如果你想调试自定义键位映射的问题，可以从命令面板使用 <code class="hljs">dev: open key context view</code>。
如果你遇到你认为应该能正常工作但没有的情况，请[提交 issue](https://github.com/zed-industries/zed)。

### 快捷键语法

Zed 不仅能匹配单次按键，还能匹配按顺序输入的一串按键。`"bindings"` 映射中的每个键都是一串按键，用空格分隔。

每次按键由若干修饰键后跟一个键组成。修饰键包括：

- `ctrl-` 控制键
- `cmd-`、`win-` 或 `super-` 表示平台修饰键（macOS 上是 Command，Windows 上是 Windows 键，Linux 上是 Super 键）。
- `alt-` 表示 alt（macOS 上是 option）
- `shift-` shift 键
- `fn-` 功能键
- `secondary-` 在 macOS 上运行 Zed 时等同于 `cmd`，在 Windows 和 Linux 上等同于 `ctrl`

键可以是你的键盘能产生的任意单个 Unicode 码点（例如 `a`、`0`、`£` 或 `ç`），也可以是任意具名键（`tab`、`f1`、`shift` 或 `cmd`）。如果你使用非拉丁键盘布局（例如西里尔文），既可以绑定西里尔字符，也可以绑定该键在按下 `cmd` 时产生的拉丁字符。

几个例子：

```json 
{
  "bindings": {
    "cmd-k cmd-s": "zed::OpenKeymap", // matches ⌘-k then ⌘-s
    "space e": "editor::ShowCompletions", // type space then e
    "ç": "editor::ShowCompletions", // matches ⌥-c
    "shift shift": "file_finder::Toggle" // matches pressing and releasing shift twice
  }
}
```

`shift-` 修饰键只能与字母组合使用，以表示大写版本。例如 `shift-g` 匹配输入 `G`。尽管在许多键盘上 shift 用于输入 `(` 这类标点字符，但那次按键不被视为被修饰，因此 `shift-(` 不匹配。

在许多布局上，`alt-` 修饰键可以用来产生不同的键。例如在 macOS 的美式键盘上，组合 `alt-c` 输入的是 `ç`。在键位映射文件中你可以匹配其中任一种，不过按惯例 Zed 把该组合写作 `alt-c`。

也可以匹配单独按下某个修饰键。例如 `shift shift` 可用于实现 JetBrains 的 "Search Everywhere" 快捷键。这种情况下，绑定在按键释放时触发，而不是按下时。

### 上下文

如果某个绑定组含有 `"context"` 键，它会被拿来与 Zed 中当前活动的上下文进行匹配。

Zed 的上下文构成一棵树，根是 `Workspace`。工作区包含窗格和面板，窗格又包含编辑器，等等。要查看某一时刻有哪些上下文处于活动状态，最方便的方式是键上下文视图，你可以在命令面板中用 <code class="hljs">dev: open key context view</code> 命令打开它。

例如：

```
# in an editor, it might look like this:
Workspace os=macos keyboard_layout=com.apple.keylayout.QWERTY
  Pane
    Editor mode=full extension=md vim_mode=insert

# in the project panel
Workspace os=macos
  Dock
    ProjectPanel not_editing
```

上下文表达式可以包含以下语法：

- `X && Y`、`X || Y` 表示对两个条件取与/或
- `!X` 检查某个条件为假
- `(X)` 用于分组
- `X > Y` 当树中某个祖先匹配 X 且当前层匹配 Y 时匹配。

例如：

- `"context": "Editor"` - 匹配任意编辑器（包括行内输入框）
- `"context": "Editor && mode == full"` - 匹配用于编辑代码的主编辑器
- `"context": "!Editor && !Terminal"` - 匹配除编辑器或终端获得焦点之外的任何位置
- `"context": "os == macos > Editor"` - 匹配 macOS 上的任意编辑器。

值得注意的是，属性只在定义它的节点上可用。这意味着，如果你想要（例如）只在调试器停在 vim 普通模式时启用某个快捷键，需要写成 `debugger_stopped > vim_mode == normal`。

> 注意：在 Zed v0.197.x 之前，`!` 运算符一次只查看一个节点，而 `>` 表示"父级"而不是"祖先"。这就导致 `!Editor` 会匹配上下文 `Workspace > Pane > Editor`，因为（令人困惑地）Pane 匹配 `!Editor`；而 `os == macos > Editor` 无法匹配上下文 `Workspace > Pane > Editor`，因为有中间的 `Pane` 节点。

如果你使用 Vim 模式，我们提供了关于 [vim 模式如何影响上下文](./vim.md#selecting-the-correct-context)的说明。Helix 模式构建在 Vim 模式之上，使用相同的上下文。

### 操作

Zed 几乎所有的功能都以操作的形式暴露。
虽然没有明确整理的文档列表，但你可以通过在命令面板中搜索、查看默认键位映射（[macOS](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-macos.json)、[Windows](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-windows.json) 或 [Linux](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-linux.json)），或在键位映射文件中使用 Zed 的自动补全来找到其中大部分。

大多数操作不需要任何参数，因此你可以把它们绑定为字符串：`"ctrl-a": "language_selector::Toggle"`。有些操作需要一个参数，必须以数组形式绑定：`"cmd-1": ["workspace::ActivatePane", 0]`。有些操作需要多个参数，绑定为一个字符串加一个对象的数组：`"ctrl-a": ["pane::DeploySearch", { "replace_enabled": true }]`。

### 优先级

当多个绑定具有相同的按键并且在同一时间都处于活动状态时，优先级按两种方式确定：

- 在上下文树中更深的节点上匹配的绑定优先。这意味着如果你有一个上下文为 `Editor` 的绑定，它会优先于上下文为 `Workspace` 的绑定。没有上下文的绑定在树的最后一层匹配。
- 如果在树的同一层有多个绑定匹配，那么后定义的绑定优先。由于用户绑定在系统绑定之后加载，这使用户绑定能够优先于内置绑定。

另一种冲突是当一个绑定是另一个绑定的前缀时。例如你有 `"ctrl-w":"editor::DeleteToNextWordEnd"` 和 `"ctrl-w left":"editor::DeleteToEndOfLine"`。

出现这种情况且两个绑定在当前上下文中都处于活动状态时，Zed 会在你输入 `ctrl-w` 之后等待 1 秒，看你是否要接着输入 `left`。如果你没有输入任何内容，或输入了别的键，就会触发 `DeleteToNextWordEnd`。如果你输入了 `left`，则触发 `DeleteToEndOfLine`。

当可打印文本可能开启一个多段绑定输入时，Zed 也会先等待再插入。例如在 `j k` 绑定下，输入 `j` 会短暂等待 `k`；否则在超时后插入 `j`。

只要有多段输入处于待定状态，状态栏就会显示一个带有待定按键的指示器。悬停其上会列出仍可能匹配的绑定。如果输入设有超时，指示器还会显示倒计时，悬停会暂停该超时，方便你阅读这些绑定。指针移开时，超时以剩余时长继续。没有超时的情况下，待定按键会显示出来但没有倒计时。可以用 `{"status_bar": {"pending_keystrokes_indicator": false}}` 隐藏该指示器。Vim 和 Helix 模式仍使用它们现有的待定按键指示器。

当按键序列（组合键）处于待定状态时，按 <kbd class="keybinding">alt-/&#124;alt-/</kbd>
可以在不移动焦点的情况下打开指示器的绑定列表。列表会随着你继续输入而更新，并一直打开，直到该组合完成或被清除。
在它打开期间，即使指针移开，超时也保持暂停。

<code class="hljs">which key: show pending bindings</code> 操作只在组合键待定期间有效，且只在绑定到单个按键时有效。当组合键待定时，
它会优先于使用同一按键的更长绑定，例如 `ctrl-b alt-/` 或 `alt-/ x`。要在组合键中间使用这些绑定，
请重新绑定或禁用该快捷键。

你以 `alt-/` 开头的组合键（例如 `alt-/ x`）会像任何首按键也被绑定的组合键那样超时。你可以用常规的[快捷键优先级](#precedence)覆盖或禁用默认绑定；只有禁用它才能去掉该超时。例如，把下面这段加入你的 `keymap.json` 可将该快捷键改为 `alt-h`：

```json 
[
  {
    "context": "Workspace",
    "use_key_equivalents": true,
    "bindings": {
      "alt-/": null,
      "alt-h": "which_key::ShowPendingBindings"
    }
  }
]
```

如果还想使用更大的 which-key 菜单，请打开设置编辑器并搜索 `Show Which-key Menu`。启用该菜单时待定按键指示器仍然可见，悬停它仍会暂停超时，但它的绑定列表弹窗会被禁用。或者把下面这段添加到你的 settings.json：

```json 
{
  "which_key": {
    "enabled": true
  }
}
```

设置 `which_key.delay_ms` 可以更改 Zed 打开菜单前等待的时长。

### 非 QWERTY 键盘

Zed 对非 QWERTY 键盘的支持仍在进行中。

如果你的键盘能输入完整的 ASCII 范围（DVORAK、COLEMAK 等），那么快捷键应该能按你的预期工作。

否则，请继续往下读……

#### macOS

在西里尔文、希伯来文、亚美尼亚文等大多为非 ASCII 的键盘上，当按住 `cmd` 时 macOS 会自动把按键映射到 ASCII 范围。Zed 更进一步：无论修饰键和 `use_key_equivalents` 设置如何，它总能将按键与 ASCII 布局或真实布局进行匹配。例如在泰文键盘上，按 `ctrl-ๆ` 会匹配与 `ctrl-q` 或 `ctrl-ๆ` 关联的绑定。

在支持扩展拉丁字母的键盘上（法语 AZERTY、德语 QWERTZ 等），通常无法在不按 `option` 的情况下输入完整的 ASCII 范围。这会带来歧义：`option-2` 产生的是 `@`。为确保所有内置快捷键在这些键盘上仍可输入，我们会挪动按键绑定。例如在 QWERTY 上绑定到 `@` 的快捷键，在西班牙语布局上会被移到 `"`。这种映射基于 macOS 的系统默认值，可以通过从命令面板运行 <code class="hljs">dev: open key context view</code> 查看。

如果你在个人键位映射中定义快捷键，可以在键位映射中把 `use_key_equivalents` 设为 `true`，以启用键等价映射：

```json 
[
  {
    "use_key_equivalents": true,
    "bindings": {
      "ctrl->": "editor::Indent" // parsed as ctrl-: when a German QWERTZ keyboard is active
    }
  }
]
```

### Linux

自 v0.196.0 起，在 Linux 上，如果你输入的键不产生 ASCII 字符，我们会为快捷键使用 QWERTY 布局中的等价键。这意味着许多快捷键在多种布局上都能输入。

我们尚未重映射快捷键，使每个内置快捷键都能在每种布局上输入。如果你的布局无法输入某些 ASCII 字符，你可能需要自定义快捷键。我们计划改进这一点。

## 技巧与窍门

### 禁用某个绑定

如果你希望某个绑定在某个上下文中什么都不做，可以把 `null` 用作操作。这在你误触该快捷键想禁用它、或想输入该序列本应输入的字符、或想禁用以该键开头的多键绑定时很有用。

```json 
[
  {
    "context": "Workspace",
    "bindings": {
      "cmd-r": null // cmd-r will do nothing when the Workspace context is active
    }
  }
]
```

`null` 绑定遵循与普通操作相同的优先级规则，因此它也会禁用所有在树上更上层匹配的绑定。如果你希望树上更上层的绑定优先于更下层的绑定，需要在期望的上下文中把它重新绑定到你想要的操作。

这在防止 Zed 回退到默认快捷键时很有用——当你指定的操作是条件性的并会向上传播时。例如 `buffer_search::DeployReplace` 只在搜索栏未显示时触发。如果搜索栏已显示，它会传播并触发为那个快捷键设置的默认操作，例如打开右侧停靠区。要防止这种情况：

```json 
[
  {
    "context": "Workspace",
    "bindings": {
      "cmd-r": null // cmd-r will do nothing when the search bar is in view
    }
  },
  {
    "context": "Workspace",
    "bindings": {
      "cmd-r": "buffer_search::DeployReplace" // cmd-r will deploy replace when the search bar is not in view
    }
  }
]
```

### 重映射按键

一个常见的需求是把单次按键映射为一个序列。你可以用 `workspace::SendKeystrokes` 操作实现。

```json 
[
  {
    "bindings": {
      // Move down four times
      "alt-down": ["workspace::SendKeystrokes", "down down down down"],
      // Expand the selection (editor::SelectLargerSyntaxNode);
      // copy to the clipboard; and then undo the selection expansion.
      "cmd-alt-c": [
        "workspace::SendKeystrokes",
        "ctrl-shift-right ctrl-shift-right ctrl-shift-right cmd-c ctrl-shift-left ctrl-shift-left ctrl-shift-left"
      ]
    }
  },
  {
    "context": "Editor && vim_mode == insert",
    "bindings": {
      "j k": ["workspace::SendKeystrokes", "escape"]
    }
  }
]
```

这有一些限制，主要是：

- 任何异步操作都要等你的所有按键绑定派发完毕之后才会发生。例如，这意味着你可以用绑定打开文件（如 `cmd-alt-r` 例子所示），但无法再发送后续按键并期望它们被新视图解释。
- 其他异步的例子包括：打开命令面板、与语言服务器通信、更改缓冲区的语言、任何走网络的操作。
- 一次最多模拟 100 个按键。

`SendKeystrokes` 的参数是一个用空格分隔的按键列表（使用与上面相同的语法）。由于按键的解析方式，任何未被识别为按键的片段都会被原样发送到当前获得焦点的输入框。

如果 `SendKeystrokes` 的参数中包含触发它所用的绑定，它会使用该绑定的次高优先级定义。这使你可以扩展某个快捷键的默认行为。

### 把按键转发给终端

如果你在 Linux 或 Windows 上，可能希望把按键组合转发给内置终端，而不是由 Zed 处理。

例如，`ctrl-n` 在 Linux 上会在 Zed 中新建一个标签页。如果你希望在内置终端获得焦点时把 `ctrl-n` 发送给它，请把以下内容加入键位映射：

```json 
{
  "context": "Terminal",
  "bindings": {
    "ctrl-n": ["terminal::SendKeystroke", "ctrl-n"]
  }
}
```

### 任务快捷键

你也可以把按键绑定到启动 `tasks.json` 中定义的 Zed 任务。
更多信息见[任务文档](tasks.md#custom-keybindings-for-tasks)。

### 子词导航

Zed 把单词移动和子词移动暴露为不同的操作。单词移动在空白和标点边界处停止，而子词移动还会在 `camelCase`、`PascalCase` 和 `snake_case` 这类标识符内部停止。

JetBrains 基础键位映射使用编辑器局部的 `alt-left` / `alt-right` 和 `shift-alt-left` / `shift-alt-right` 进行子词导航，以匹配 JetBrains 风格的 CamelHump 导航。如果你使用其他基础键位映射并希望有这种行为，请把以下内容加入 `keymap.json`：

```json 
[
  {
    "context": "Editor",
    "bindings": {
      "alt-left": "editor::MoveToPreviousSubwordStart",
      "alt-right": "editor::MoveToNextSubwordEnd",
      "shift-alt-left": "editor::SelectToPreviousSubwordStart",
      "shift-alt-right": "editor::SelectToNextSubwordEnd"
    }
  }
]
```

如果你使用 JetBrains 基础键位映射，并希望 `alt-left` / `alt-right` 继续在编辑器内的标签页之间移动，请添加这个覆盖：

```json 
[
  {
    "context": "Editor",
    "bindings": {
      "alt-left": "pane::ActivatePreviousItem",
      "alt-right": "pane::ActivateNextItem"
    }
  }
]
```
