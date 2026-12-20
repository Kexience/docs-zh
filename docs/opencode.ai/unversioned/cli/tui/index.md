---
source_url: https://opencode.ai/docs/cli/tui/
source_hash: sha256:9dc955d14370cd914dd3e6a112c28367e62a49e48f5134fdb0095629113dd521
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 3
---

# TUI

在你的项目目录中运行 OpenCode，输入请求，然后按 **Enter**。

```bash
cd ~/code/my-project
opencode
```

```text
Explain how authentication works in this project
```

按 **Shift+Enter**、**Ctrl+Enter**、**Alt+Enter** 或 **Ctrl+J** 可以换行。当 OpenCode 正在工作时，**Enter** 用于干预当前会话；按 **Ctrl+X** 再按 **Enter** 可以把提示词排入队列稍后执行。

## 项目与目录

你启动 OpenCode 的目录就是它搜索文件和运行 shell 命令的位置。同一 Git 仓库中的目录（包括其 worktree）属于同一个项目。没有版本控制的目录各自是独立项目。

传入一个目录即可在另一个项目中启动：

```bash
opencode ~/code/another-project
```

按 **Ctrl+O** 打开最近的会话和项目。在项目上按 **右方向键** 列出它的 worktree，在那里按 **Ctrl+N** 可以新建一个。

## 上下文

输入 `@` 搜索文件，选中后即可把该文件附加到提示词中。在 `@` 之后继续输入可以缩小结果范围。

```text
Review @src/auth.ts for error handling problems
```

可以在路径后面附加行号或行范围。

```text
Explain @src/auth.ts#20-45
```

## Shell

在空提示词的开头输入 `!` 进入 shell 模式。输入命令后按 **Enter**；按 **Esc** 可以在未执行命令的情况下退出 shell 模式。

```text
!git status
```

Shell 命令在会话的工作目录中运行，其输出会保留在会话中。

## 命令

输入 `/` 列出斜杠命令。继续输入可以过滤列表，然后按 **Enter** 运行选中的命令。

```text
/models
```

常用命令包括 `/new`、`/sessions`、`/models`、`/agents`、`/undo`、`/redo` 和 `/editor`。按 **Ctrl+P** 打开命令面板，可以查看当前视图下所有可用的操作。

部分稳定版包含版本亮点。更新到此类版本后，OpenCode 会在主屏幕上一次性展示这些亮点，`/highlights` 可重新打开该对话框。不含亮点的构建没有此命令。在 [`cli.json`](../config/index.md#alerts) 中设置 `"highlights": false` 可关闭自动弹出；命令在可用时仍可手动运行。

## 题外话提问

运行 `/btw <question>` 可以就目前的对话快速提问。回答会使用会话的上下文和当前模型，但不会被加入对话，因此不影响后续的提示词。`/btw` 运行期间会在提示词页脚显示一个指示器，回答完成后在一个对话框中打开；按 **C** 可以复制。

```text
/btw why did the test in step 2 fail?
```

## 模型

按 **Ctrl+X** 再按 **M** 选择模型，或运行 `/models`。按 **F2** 可以在最近使用的模型之间循环切换。

按 **Ctrl+X** 再按 **A** 选择 agent，或运行 `/agents`。按 **Shift+Tab** 可以循环切换 agent。

## 会话

每个会话都是独立的对话，有自己的历史和目录。运行 `/new` 或按 **Ctrl+X** 再按 **N** 可以为一个独立的任务新建会话；先前的会话仍然可用。新会话在你启动 OpenCode 的目录中开始；当 [`session.new_location`](../config/index.md#sessions) 设为 `inherit` 时，则在当前会话的目录中开始。

按 **Ctrl+X** 再按 **L**，或运行 `/sessions`，可以回到已有的会话。在该列表中，**Ctrl+A** 在当前目录的会话和所有项目的会话之间切换。**Ctrl+O** 同时打开最近的会话和项目。

标签页默认启用。使用 **Ctrl+Tab** 和 **Ctrl+Shift+Tab** 在标签页之间切换，按 **Ctrl+X** 再按 **W** 关闭一个标签页，按 **Ctrl+Shift+T** 重新打开最近关闭的标签页。

## 历史

按 **Ctrl+X** 再按 **U**，或运行 `/undo`，可以回退最近一条用户消息及其后续工作。被回退的提示词会回到输入框，方便你编辑。

按 **Ctrl+X** 再按 **R**，或运行 `/redo`，可以恢复被回退的工作。改为发送一条新提示词则意味着接受这次回退，并从该时间点继续。

## 编辑器

设置 `VISUAL` 或 `EDITOR`，然后按 **Ctrl+X** 再按 **E**，或运行 `/editor`，即可在对应编辑器中编辑当前提示词。保存并退出后，文本会返回输入框，按 **Enter** 发送。

```bash
export EDITOR="nvim"
opencode
```

前导键默认为 **Ctrl+X**。要修改这些快捷键，请参阅[按键绑定](../keybinds/index.md)。
