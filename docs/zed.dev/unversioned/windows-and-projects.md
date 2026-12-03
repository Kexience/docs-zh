---
source_url: https://zed.dev/docs/windows-and-projects
source_hash: sha256:4c46ac05a0e4baf6cdc2f0087741bcab0e916b4dec622a4cf49720255748c3dc
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 窗口与项目

Zed 让你在单个窗口中处理多个项目。项目显示在左侧的会话侧栏中，你可以在它们之间切换，同时保持上下文不丢失。

使用标题栏用户菜单中的 **Panel Layout > Agentic**（或 <code class="hljs">workspace: use agentic layout</code> 操作）可以让会话侧栏与[智能体面板](ai/agent-panel.md)一起停靠在左侧。使用 **Panel Layout > Classic**（或 <code class="hljs">workspace: use classic layout</code>）可恢复面向编辑器的布局。

## 项目的打开方式

默认情况下，你在 Zed 中打开一个文件夹时，它会作为新项目在当前窗口的会话侧栏中打开，而不是创建新窗口。这样可以让相关工作保持在一起，并保留你的智能体会话和布局。

| 操作                   | 结果                                        |
| ------------------ | ----------------------------------------- |
| File > Open        | 在当前窗口打开（会话侧栏）                  |
| File > Open Recent | 在当前窗口打开（会话侧栏）                  |
| 将文件夹拖入 Zed     | 在当前窗口打开（会话侧栏）                  |
| `zed ~/project`    | 在当前窗口打开（会话侧栏）                  |

## 处理多个项目

当你打开了多个项目时：

- 点击项目标题可折叠或展开其会话；按 Cmd+点击（macOS）或 Ctrl+点击（Linux/Windows）可切换到该项目
- 每个项目有自己的文件树、git 状态和搜索范围
- 智能体会话与其项目上下文绑定
- 你的工作区布局（拆分、标签页）按项目保留

可以把会话侧栏中的项目想象成浏览器标签页，只不过对应的是代码仓库。

## 在新窗口中打开

有时你希望完全独立的窗口。方法如下：

### 从 Open Recent

使用 File > Open Recent（<kbd class="keybinding">ctrl-r&#124;ctrl-r</kbd>）时：

- **Enter** 或**点击**会在当前窗口打开（会话侧栏）
- **Cmd+Enter** 或 **Cmd+点击**（macOS）/ **Ctrl+Enter** 或 **Ctrl+点击**（Linux/Windows）会在新窗口中打开

### 从 CLI

使用 `-n` 标志强制在新窗口中打开：

```sh
zed -n ~/projects/other-project
```

其他用于控制窗口行为的 CLI 选项：

| 标志            | 行为                                               |
| --------------- | -------------------------------------------------- |
| `-n`, `--new`   | 始终在新窗口中打开                                 |
| `-a`, `--add`   | 添加到当前窗口的会话侧栏                           |
| `-r`, `--reuse` | 替换现有窗口中的当前项目                           |

完整细节见 [CLI 参考](reference/cli.md)。

### 通过设置

你可以通过设置 `cli_default_open_behavior`（控制 CLI 打开）和 `default_open_behavior`（控制 UI 项目打开和外部打开请求，例如 macOS Finder 的 `Open With > Zed`）来更改默认行为。

要使用独立窗口，打开设置编辑器并搜索 `CLI Default Open Behavior` 或 `Default Open Behavior`，将其中任一或两者设为 `new_window`。或者把以下内容加入你的 settings.json：

```json 
{
  "default_open_behavior": "new_window",
  "cli_default_open_behavior": "new_window"
}
```

这两个设置接受相同的值：

- `existing_window`（默认）：在当前窗口的会话侧栏中打开文件夹。不属于任何已打开项目的文件也可以在现有窗口中打开。
- `new_window`：优先使用新窗口。对于外部或 CLI 的文件打开，已打开项目中的非忽略文件会在该项目的窗口中打开，而无关文件在新窗口中打开。

值得注意的是，显式传给 CLI 的标志会覆盖 CLI 设置。特别是，即使路径匹配已打开的项目，`-n` 也会强制使用新窗口。可用标志见 [CLI 参考](reference/cli.md)。

## 向项目添加文件夹

如果你想向当前项目添加文件夹（而不是作为会话侧栏中的独立项目），有几种选择：

- **File 菜单**：File > Add Folder to Project
- **[项目面板](./project-panel.md)**：在项目面板中右键点击并选择“Add Folders to Project”
- **Open Recent**：选择一个最近项目并点击“Add Folder to this Project”按钮

这会把该文件夹作为当前项目文件树的额外根目录加入，类似于 VS Code 的多根工作区。

## 另见

- [会话侧栏](ai/parallel-agents.md#threads-sidebar)：跨项目管理会话
- [快速上手](./getting-started.md)：必备命令与配置
- [从 VS Code 迁移](migrate/vs-code.md)：Zed 的项目模型与 VS Code 有何不同
