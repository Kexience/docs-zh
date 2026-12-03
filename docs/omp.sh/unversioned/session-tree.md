---
source_url: https://omp.sh/docs/session-tree
source_hash: sha256:a08c5e460351f318aca6eb8e149bac9ab6b25412bd5e9b27cc25f6f4b27aee1f
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 会话树

> 回退到更早的轮次、在会话内部切换分支，或者分叉成独立会话而不丢掉之前的工作。

每个 omp 会话都是一棵树，而不是平铺的对话记录。当你退回到更早的消息并换一个方向时，omp 会把原来的路径完整保留在新路径旁边，让你在试验的同时不丢失之前的工作。

要查看当前会话文件内部并跳到任意位置，运行：

```text
/tree
```

## 回退、开分支、看树还是分叉？

根据你想要新的会话文件还是会话内的分支，选择相应命令：

| 你想做的事 | 使用 | 会发生什么 |
| --- | --- | --- |
| 回退到**新会话**里更早的轮次，当前会话保持不变 | `/rewind`（别名 `/branch`），或在空输入框上按两次 `Escape` | 打开全屏对话回退选择器；按你的选择新建一个截止到该点的会话，把选中的用户提示词恢复到编辑器，并提供 **Undo** 提示条。 |
| 在**同一个会话文件内**切换路径或尝试替代方案 | `/tree` | 打开树导航器；就地移动当前端点，同时把所有分支保留在同一张图里。 |
| 把当前整个会话立刻克隆成一个检查点 | `/fork` | 把当前会话（树和产物）复制成新会话并立即切换过去。 |
| 在新终端窗格或窗口里并排打开分叉 | `/fork pane`、`/fork window` 或 `/fork tab` | 分叉当前会话，把副本启动到新的复用器或 [Tern](tern.md) 窗格/窗口。 |

在空输入框上按两次 `Escape` 会遵循 `doubleEscapeAction`：`rewind`（默认）、`tree` 或 `none`。在 `/settings` 的 **Interaction → Input** 里修改。

## 回退对话记录（`/rewind` 或 `/branch`）

运行 `/rewind`（或 `/branch`），或在空输入框上按两次 `Escape`。回退选择器用真实的对话卡片显示你的分支，让你看清事情到底从哪里跑偏。

- `Up` / `Down`：逐条走过用户提示词和助手回复。
- `Left` / `Right`：在用户轮次之间跳转，或当某轮有分叉时进入兄弟分支列。
- `Ctrl+O`：就地展开或折叠工具卡片。
- `f`：按关键词过滤轮次（加载完整分支历史）。
- `a`：加载全部更早的历史（长分支默认只打开最近约 600 条）。
- `Enter`：从高亮位置创建新会话。

选中**用户提示词**会保留该提示词**之前**的所有内容，并把提示词（含其图片附件）恢复到输入框，供你修改后重发。选中**助手回复**则落在该回复之后，输入框为空。

如果原会话已保存在磁盘上，回退确认提示条会提供 **Undo** 操作，直接跳回去。你也可以之后用 `/resume` 重新打开原会话。

## 就地浏览分支（`/tree`）

`/tree` 把整个会话显示为父子条目组成的树。

```text
• You: Investigate the failing build
  • Assistant: The failure starts in authentication
    ├─ • You: Patch the token refresh path
    │    • Assistant: Tests now pass
    └─ [baseline] You: First check whether the cache is stale
         Assistant: The cache is healthy
```

- 圆点（`•`）标出**当前激活路径**上的每个条目。
- 标签（`[baseline]`）是书签，之后可以跳回来。
- 缩进极深时会自动压缩，保证消息文本可读。

### 按 `Enter` 会发生什么

- **用户消息**：把当前端点移到该消息之前，并把它的文本和图片附件恢复到空输入框。提交后会在原轮次旁创建一个新的兄弟分支。
- **助手消息或其他条目**：直接落在该条目上，输入框为空，你的下一条提示词从这里继续。
- **过去的 `ask` 问题回答**：重新打开原来的问题表单；提交新答案会创建兄弟分支，同时保留旧答案。
- **当前端点**：用 **Already at this point** 关闭导航器（当前叶节点的 `ask` 回答例外，仍可重新回答）。

### 跨分支切换时携带上下文

当 `branchSummary.enabled` 为 `true`（默认 `false`）时，在 `/tree` 里按 `Enter` 会询问如何处理你离开的路径：

- **No summary**：只带选中路径上的上下文继续。
- **Summarize**：在被放弃的路径上生成一份回顾，附加到新分支。
- **Summarize with custom prompt**：告诉 omp 回顾应保留什么。

按 `Shift+Enter` 可立即摘要并切换，不等待提示词（即使 `branchSummary.enabled` 为 `false` 也有效）。摘要运行时按 `Escape` 可取消并回到树。

### 树导航按键与过滤器

| 按键 | 作用 |
| --- | --- |
| `Up` / `Down` | 移动一行可见内容（到两端会回绕）。 |
| `Alt+Up` / `Alt+Down` | 跳到上一个或下一个用户/助手轮次。 |
| `PageUp` / `PageDown`，或 `Left` / `Right` | 移动一页。 |
| `Home` / `End` | 跳到第一行或最后一行可见内容。 |
| 输入文字（`Backspace` 删除） | 模糊搜索可见消息、标签、角色和工具片段。 |
| `Enter` | 切换到高亮条目。 |
| `Shift+Enter` | 摘要离开的路径，然后切换。 |
| `Shift+L` | 在高亮条目上添加、编辑或清除标签（搜索为空时可用）。 |
| `Ctrl+O` / `Ctrl+Shift+O` | 向前或向后循环过滤器。 |
| `Alt+D`、`Alt+T`、`Alt+U`、`Alt+L`、`Alt+A` | 直接跳到 `default`、`no-tools`、`user-only`、`labeled-only` 或 `all`。 |
| `Escape` / `Ctrl+C` | 先清除激活的搜索，否则关闭 `/tree`。 |

你还可以在 `keybindings.yml` 里绑定 `app.tree.previousBranch` 和 `app.tree.nextBranch`（默认未绑定），直接在可见分支之间跳转。用 `treeFilterMode`（默认 `default`）设置初始过滤器。

## 分叉成独立会话（`/fork`）

运行 `/fork` 会把当前整个会话——它的树、历史和产物——复制成一个新的已保存会话，并立即切换过去。与 `/rewind` 不同，`/fork` 不要求你选更早的轮次；它快照的是你此刻的位置。

- `/fork`：克隆并在此终端里切换。
- `/fork pane`：克隆并在新窗格里打开。
- `/fork window`（或 `/fork tab`）：克隆并在新窗口或标签页里打开。
- `omp --fork <session-id-or-jsonl>`：从 shell 把某个已保存会话分叉进当前项目。

`/fork` 需要有已保存的会话（`--no-session` 下不可用），且在响应流式生成时不能运行。

## 压缩与从误操作中恢复

[压缩](context.md)只摘要某条路径上发给模型的内容——它不会把树压平，也不会删除原始轮次。导航到压缩边界之前的某个点，你就能从未压缩的历史继续。

如果你在 `/tree` 里跳错了位置，什么都不会丢：

1. 再运行一次 `/tree`。
2. 搜索有辨识度的文字，或按 `Alt+L` 跳到你之前设的标签。
3. 高亮原始路径的端点并按 `Enter`。

## 设置

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `doubleEscapeAction` | `rewind` | 在空输入框上按两次 `Escape` 打开什么：`rewind`、`tree` 或 `none`。 |
| `treeFilterMode` | `default` | 打开 `/tree` 时的初始过滤器（`default`、`no-tools`、`user-only`、`labeled-only`、`all`）。 |
| `branchSummary.enabled` | `false` | 在 `/tree` 里用 `Enter` 切换时，是否询问摘要被放弃的分支。 |

## 相关

- [会话](sessions.md)：续接、重命名、固定、移动、导出和共享已保存的会话。
- [上下文与压缩](context.md)：压缩摘要与分支摘要的区别。
- [使用 omp](using.md)：日常引导、排队和侧问。
- [快捷键](keybindings.md)：绑定 `app.tree.previousBranch`、`app.tree.nextBranch` 以及会话相关快捷键。
