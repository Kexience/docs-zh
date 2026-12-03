---
source_url: https://omp.sh/docs/keybindings
source_hash: sha256:1e121cac0027b443e10b20cb5f52bc6c339cf12aedc115b64311fe2f4212052e
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# 快捷键

> 了解 omp 各部分的默认快捷键，并重新映射你想改的那些。

快捷键取决于焦点在哪里：提示词框、对话记录、选择器或对话框。本页按位置列出默认值，然后说明如何修改。

在会话里，`/hotkeys` 显示同一份列表，应用了你的重新映射并采用你平台上的键名。

## 最该先学的快捷键

| 按键 | 作用 |
|---|---|
| `Enter` | 发送提示词。 |
| `Shift+Enter`、`Ctrl+J`、`Alt+Enter` | 插入新行。 |
| `Esc` | 关闭菜单，或在 omp 工作时打断它。 |
| `Ctrl+Q`、`Ctrl+Enter` | 排队一条跟进消息，当前轮次结束后发送。 |
| `Ctrl+O` | 展开或折叠工具输出。 |
| `Ctrl+R` | 搜索你的提示词历史。 |
| `Shift+Tab` | 循环思考级别。 |
| `Ctrl+P` | 在你的角色模型之间循环。 |
| `Ctrl+C` | 清空提示词。再按一次退出。 |
| `Ctrl+D` | 提示词为空时退出。 |

## 提示词框

**ID** 列是你重新映射时用的名字。标为*固定*的行不能重新映射。

### 发送与引导

| 按键 | 作用 | ID |
|---|---|---|
| `Enter` | 发送提示词。 | *固定* |
| `Shift+Enter`、`Ctrl+J` | 插入新行。`Alt+Enter` 也有效且固定。 | `tui.input.newLine` |
| `Ctrl+Q`、`Ctrl+Enter` | 排队一条跟进消息。 | `app.message.followUp` |
| `Alt+Up`、`Shift+Up` | 把最后一条排队消息拉回提示词。 | `app.message.dequeue` |
| `Esc` | 关闭自动补全，或打断正在运行的轮次。 | `app.interrupt` |
| `Esc` `Esc` | 提示词为空时，回退到更早的消息。用 `doubleEscapeAction` 设置修改（`rewind`、`tree` 或 `none`）。 | *固定* |
| `F5`、`Alt+R` | 重试上一个失败的轮次。 | `app.retry` |
| `Ctrl+C` | 清空提示词；再按一次退出。清空后按 `Up` 找回草稿。 | `app.clear` |
| `Ctrl+D` | 提示词为空时退出。提示词里有文字时删除下一个字符。 | `app.exit` |
| `Ctrl+Z` | 把 omp 挂起到后台。用 `fg` 恢复。 | `app.suspend` |

### 编辑文本

| 按键 | 作用 | ID |
|---|---|---|
| `Up`、`Down` | 移动光标。提示词为空时浏览更早的提示词。 | `tui.editor.cursorUp`、`tui.editor.cursorDown` |
| `Left`、`Right`（`Ctrl+B`、`Ctrl+F`） | 移动一个字符。 | `tui.editor.cursorLeft`、`tui.editor.cursorRight` |
| `Alt+Left`、`Alt+Right`（`Ctrl+Left`、`Ctrl+Right`、`Alt+B`、`Alt+F`） | 移动一个词。 | `tui.editor.cursorWordLeft`、`tui.editor.cursorWordRight` |
| `Home`、`Ctrl+A` | 到行首。 | `tui.editor.cursorLineStart` |
| `End`、`Ctrl+E` | 到行尾。 | `tui.editor.cursorLineEnd` |
| `Ctrl+W`、`Alt+Backspace`、`Ctrl+Backspace` | 删除前一个词。 | `tui.editor.deleteWordBackward` |
| `Alt+D`、`Alt+Delete`、`Ctrl+Delete` | 删除后一个词。 | `tui.editor.deleteWordForward` |
| `Ctrl+U` | 删除到行首。 | `tui.editor.deleteToLineStart` |
| `Ctrl+K` | 删除到行尾。 | `tui.editor.deleteToLineEnd` |
| `Ctrl+Y` | 贴回最后删除的文本。`Alt+Y` 在更早的删除间循环。 | `tui.editor.yank`、`tui.editor.yankPop` |
| `Ctrl+-` | 撤销。 | `tui.editor.undo` |
| `Ctrl+]` | 向前跳到下一个你输入的字符。`Ctrl+Alt+]` 向后跳。 | `tui.editor.jumpForward`、`tui.editor.jumpBackward` |
| `Ctrl+.` | 显示拼写建议。 | `tui.editor.spellingSuggestions` |
| `Tab` | 补全路径或接受高亮建议。 | `tui.input.tab` |
| `Ctrl+G` | 在 `$VISUAL` 或 `$EDITOR` 里编辑草稿。 | `app.editor.external` |
| `Ctrl+R` | 搜索提示词历史。 | `app.history.search` |

### 复制与粘贴

| 按键 | 作用 | ID |
|---|---|---|
| `Ctrl+V` | 从剪贴板粘贴。图片会被附加；否则粘贴文本。macOS 上还可用 `Cmd+V`，Windows 上是 `Alt+V`。 | `app.clipboard.pasteImage` |
| `Ctrl+Shift+V`、`Alt+Shift+V` | 原样粘贴文本，不折叠大段粘贴。 | `app.clipboard.pasteTextRaw` |
| `Alt+Shift+L` | 复制提示词的当前行。 | `app.clipboard.copyLine` |
| `Alt+Shift+C` | 复制整个提示词。 | `app.clipboard.copyPrompt` |

### 会启动别的东西的字符

这些作为提示词的第一个字符输入，或在注明处内联输入。

| 输入 | 作用 |
|---|---|
| `/` | 打开[斜杠命令](slash.md)菜单。 |
| `!` | 运行 shell 命令。`!!` 运行它但不把输出加入对话。 |
| `$` | 在共享内核里运行 Python。`$$` 运行它但不把输出加入对话。 |
| `#` | 打开提示词操作：复制、撤销或移动光标。 |
| `#123` | 按编号引用 GitHub issue 或 pull request。 |

## 模型、思考与模式

| 按键 | 作用 | ID |
|---|---|---|
| `Ctrl+P` | 在你的角色模型间向前循环（`slow`、`default`、`smol`）。 | `app.model.cycleForward` |
| `Shift+Ctrl+P` | 向后循环。 | `app.model.cycleBackward` |
| `Alt+P` | 仅为本会话挑一个模型。 | `app.model.selectTemporary` |
| `Alt+M` | 打开模型选择器并分配角色。 | `app.model.select` |
| `Shift+Tab` | 循环思考级别。 | `app.thinking.cycle` |
| `Ctrl+T` | 显示或隐藏思考块。 | `app.thinking.toggle` |
| `Alt+Shift+P` | 切换计划模式。 | `app.plan.toggle` |

## 对话记录

| 按键 | 作用 | ID |
|---|---|---|
| `Ctrl+O` | 展开或折叠工具输出。 | `app.tools.expand` |
| `Ctrl+Shift+O` | 循环工具活动的显示量：详细、简洁、隐藏。 | `app.tools.toggleVisibility` |
| `Alt+O` | 给屏幕上的链接打标签，让你输入标签来选一个。再按一次浏览对话记录里的每个链接。 | `app.links.hint` |
| `Alt+L` | 重绘屏幕。 | `app.display.reset` |

以下按键在全屏模式（`tui.screen: fullscreen`）下有效。默认的内联模式下由终端滚动对话记录，这些按键交给提示词框。

| 按键 | 作用 | ID |
|---|---|---|
| `PageUp`、`PageDown` | 滚动一页。 | `app.transcript.pageUp`、`app.transcript.pageDown` |
| `Ctrl+Up`、`Ctrl+Down` | 滚动一行。`Ctrl+Shift+Up` 和 `Ctrl+Shift+Down` 也有效。 | `app.transcript.lineUp`、`app.transcript.lineDown` |
| `Ctrl+Home`、`Ctrl+End` | 跳到开头，或跳到结尾并跟随新输出。 | `app.transcript.top`、`app.transcript.bottom` |
| `Alt+PageUp`、`Alt+PageDown` | 跳到你发送的上一条或下一条提示词。 | `app.transcript.previousPrompt`、`app.transcript.nextPrompt` |
| `Alt+/` | 在对话记录里查找文本。 | `app.transcript.search` |
| `Alt+C`、`Ctrl+Shift+C`、`Cmd+C` | 复制选中的文本。 | `app.transcript.copySelection` |

## 选择器与菜单

每个列表都用同样的按键：命令菜单、模型选择器、设置和对话框。

| 按键 | 作用 | ID |
|---|---|---|
| `Up`、`Down` | 移动选择。 | `tui.select.up`、`tui.select.down` |
| `PageUp`、`PageDown` | 移动一页。 | `tui.select.pageUp`、`tui.select.pageDown` |
| `Enter` | 确认。 | `tui.select.confirm` |
| `Esc`、`Ctrl+C` | 取消。 | `tui.select.cancel` |

多数列表输入即可过滤。

## 续接选择器

这些按键在 `/resume` 和 `omp --resume` 打开的会话列表里生效。

| 按键 | 作用 | ID |
|---|---|---|
| `Enter` | 打开选中的会话。 | `tui.select.confirm` |
| `Tab` | 在本文件夹的会话与所有项目之间切换。 | *固定* |
| `F2` | 重命名选中的会话。 | *固定* |
| `Alt+K` | 把选中的会话固定到顶部。 | `app.session.pin` |
| `Alt+Shift+K` | 取消固定。 | `app.session.unpin` |
| `Backspace`、`Delete` | 确认后删除选中的会话。你在输入搜索时，`Backspace` 改为编辑搜索。 | `app.session.delete` |
| `Esc` | 关闭选择器。 | `app.interrupt` |

在会话树（`/tree`）里，`Alt+Up` 和 `Alt+Down` 在轮次间跳转，`Ctrl+O` 循环过滤器。见[会话树](session-tree.md)。

## 提问与审批

| 按键 | 作用 | ID |
|---|---|---|
| `Ctrl+Enter`、`Ctrl+Q` | 批准待处理的工具调用。`Esc` 拒绝它。 | `app.approval.approve` |
| `Alt+H` | 把 omp 的待处理提问缩成一行，或恢复它。 | `app.ask.hide` |
| `N`、`Alt+N` | 给高亮的答案加笔记。 | `app.ask.note` |

## 智能体

| 按键 | 作用 | ID |
|---|---|---|
| `Alt+A`、`Ctrl+S` | 打开智能体中心，即你的子代理视图。 | `app.agents.hub`、`app.session.observe` |
| `Left` `Left` | 提示词为空时，也会打开智能体中心。 | *固定* |
| `Alt+G` | 挑一个会话的 `local://` 暂存文件并在编辑器里打开。 | `app.local.open` |
| `Alt+I` | 把 `/btw` 答案里建议的跟进发到主会话。需要 `btw.inject` 设置。 | `app.btw.inject` |

## 语音

| 按键 | 作用 | ID |
|---|---|---|
| 按住 `Space` | 按住时录音，松开时转写。`stt.enabled` 开启时有效。轻按仍是输入空格。 | `app.stt.pushToTalk` |
| 未绑定 | 按一下开始或停止听写。 | `app.stt.toggle` |
| `Ctrl+L` | 开始或停止实时语音模式，同 `/live`。 | `app.live.toggle` |

见[语音](voice.md)。

## 修改快捷键

快捷键放在自己的文件里，不在你的设置文件里：

```text
~/.omp/agent/keybindings.yml
```

每行把上表里的 ID 映射到一个键、一个键列表或空列表：

```yaml
# One key
app.plan.toggle: f7

# Several keys
app.message.followUp: [ctrl+q, f6]

# Turn a shortcut off
app.history.search: []
```

重启 omp，然后运行 `/hotkeys` 检查结果。

- **重新映射会替换默认值。** 列出你想保留的每个键。
- **键名不区分大小写。** 用 `+` 连接：`ctrl+p`、`alt+shift+p`、`shift+enter`。修饰键顺序无关。
- **修饰键**是 `ctrl`、`shift`、`alt` 和 `super`。macOS 上 `alt` 是 Option，`super` 是 Command。
- **具名键**包括 `enter`、`escape`、`tab`、`space`、`backspace`、`delete`、`home`、`end`、`pageUp`、`pageDown`、方向键 `up` `down` `left` `right`，以及 `f1` 到 `f12`。`esc` 和 `return` 也有效。
- **不支持按键序列。** 一个快捷键是一次带修饰键的按键。
- **命名 profile** 先读默认 profile 的文件，再读自己的，后者逐行获胜。

### 没有默认键的快捷键

这些动作在你给它们一个键之前什么都不做。

| ID | 作用 |
|---|---|
| `app.session.new` | 开始新会话。 |
| `app.session.resume` | 打开续接选择器。 |
| `app.session.tree` | 打开会话树。 |
| `app.session.fork` | 分叉会话。 |
| `app.tree.previousBranch`、`app.tree.nextBranch` | 在 `/tree` 里在分支间跳转。 |
| `app.stt.toggle` | 开始或停止听写。 |
| `app.transcript.halfPageUp`、`app.transcript.halfPageDown` | 全屏对话记录滚动半页。 |
| `app.transcript.selectLeft`、`selectRight`、`selectUp`、`selectDown`、`selectLineStart`、`selectLineEnd`、`clearSelection` | 用键盘改变或清除全屏文本选择。每个 ID 都以 `app.transcript.` 开头。 |

示例：用切换键听写而不是按住 `Space`。

```yaml
app.stt.pushToTalk: []
app.stt.toggle: ctrl+shift+s
```

## 在提示词里使用 Vim 键

Vim 编辑默认关闭。在 `/settings` 里打开 **Vim Editing Mode**，或设置 `tui.vimMode: true`。提示词随后以插入模式开始，`Esc` 切到普通模式。`Ctrl` 快捷键、`Enter` 和 `Tab` 在每种模式下都有效。

## 修复不工作的快捷键

| 症状 | 解决方式 |
|---|---|
| `Shift+Enter` 发送而不是换行 | 你的终端不上报该键。用 `Ctrl+J` 或 `Alt+Enter`。 |
| `Ctrl+Enter` 在 Windows Terminal 里没反应 | 用 `Ctrl+Q`。 |
| Windows 上 `Ctrl+V` 不粘贴图片 | 终端占用了该键。用 `Alt+V`。 |
| `Alt+Up` 在 macOS Terminal 里没反应 | Terminal 用 Option 输入特殊字符。用 `Shift+Up`。 |
| 重新映射没有效果 | 检查文件是 `~/.omp/agent` 里的 `keybindings.yml`，ID 与上表完全一致，且你重启了 omp。 |
| 某个键做了别的事 | 另一个界面有焦点。按 `Esc` 关闭它再试。 |
| 按键根本到不了 omp | 你的终端、复用器或桌面占用了它。改那个绑定，或在 omp 里换一个键。 |

## 相关

- [斜杠命令](slash.md)：相同动作的命令
- [使用 omp](using.md)：提示词、对话记录和引导轮次
- [设置](settings.md)：这里提到的设置，例如 `tui.screen` 和 `tui.vimMode`
- [语音](voice.md)：设置听写和实时语音
