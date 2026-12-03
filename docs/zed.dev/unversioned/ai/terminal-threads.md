---
source_url: https://zed.dev/docs/ai/terminal-threads
source_hash: sha256:2f0bc820cd0f21d7594fd9ce1a73ec18357a8b254feb940463470637236fb967
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 终端会话

终端会话是[会话侧栏](./parallel-agents.md#threads-sidebar)中以终端为载体的会话。当你想直接在 Zed 中运行智能体 CLI 或 TUI 时使用它们。

终端会话与[外部智能体](./external-agents.md)不同。外部智能体通过 ACP 与 Zed 集成，并渲染为智能体会话。终端会话则在一个被 Zed 组织成会话的终端中运行原生命令行工具。

## Zed 负责什么 {#what-zed-owns}

Zed 负责会话的外壳：

- 会话侧栏中以终端为载体的会话
- 按项目对会话分组
- 与其他会话一起切换和组织该终端会话

## CLI 负责什么 {#what-the-cli-owns}

在终端内运行的 CLI 或 TUI 自己负责：

- 认证
- 模型/提供方配置
- 订阅或 API 密钥
- 工具配置
- 技能和指令文件
- MCP 配置

[Zed Agent 配置档](./agent-profiles.md)、Zed Agent 工具权限、Zed 技能和 Zed Agent 的 MCP 设置不会自动应用于终端会话。

## 打开终端会话 {#opening-a-terminal-thread}

从[智能体面板](./agent-panel.md)打开新建会话菜单：使用左侧的智能体选择器按钮，或面板工具栏右上角的 `+` 图标，然后选择 **Terminal**。终端会话会在面板主体中打开，就像切换到智能体会话一样。

你可以打开任意数量的终端会话。每个都会在会话侧栏中拥有自己的条目。

## 自动运行命令 {#terminal-thread-init-command}

如果你总是用终端会话运行同一个 CLI，可以设置 `agent.terminal_init_command`，让 Zed 在每次创建终端会话 shell 时自动运行一条命令：

```json 
{
  "agent": {
    "terminal_init_command": "claude"
  }
}
```

该命令会像你手动输入一样被发送给 shell，因此会由你配置的 shell 来解释——包括在 Windows 上以及在远程或 WSL 项目中——并且在命令退出后终端仍然是普通的交互式 shell。它会在创建新的终端会话时运行，也会在重新打开项目后恢复已保存的终端会话时运行。

你也可以在 Settings UI 的 **AI** 下，通过 "Terminal Thread Init Command" 字段配置它。

## 终端会话标题 {#terminal-thread-titles}

工具栏中的终端标题会自动更新，以反映正在运行的 shell 或进程。你可以点击标题或悬停时出现的铅笔图标来设置自定义名称。在会话侧栏中右键某个终端会话并选择 **Rename Title**，或选中它并按 <kbd class="keybinding">shift-r&#124;shift-r</kbd>。

要从智能体面板编辑活动终端会话的标题，请在 `keymap.json` 中自定义映射 <code class="hljs">agent: rename selected thread</code>。它的默认绑定范围仅限于会话侧栏。

## 通知 {#terminal-thread-notifications}

当终端在未获得焦点时产生响铃字符，Zed 会像智能体完成任务那样通知你：显示一个可视化弹窗，并可选择播放声音。点击该通知会让终端获得焦点并清除指示。

同样适用 `agent.notify_when_agent_waiting` 和 `agent.play_sound_when_agent_done` 设置。

## 关闭终端会话 {#closing-terminal-threads}

与智能体会话不同，终端会话是被关闭而不是归档。它们不会进入会话历史。要关闭一个，请在会话侧栏中悬停其上并点击 **×** 按钮，或选中它并按 <kbd class="keybinding">shift-backspace&#124;shift-backspace</kbd>。

## CLI/TUI 配置说明 {#cli-setup}

一些智能体 CLI 和 TUI 可以发送终端信号，例如响铃通知或标题更新，Zed 会用它们在侧栏中显示有用的上下文。

### Claude Code 通知 {#claude-code-notifications}

Claude Code 可以在完成任务或暂停等待权限时通知你。要启用这一点，请在 Claude Code 的用户设置中把 `preferredNotifChannel` 设为 `"terminal_bell"`：

```json
{
  "preferredNotifChannel": "terminal_bell"
}
```

你也可以在 Claude Code 内运行 `/config`，选择 `Local Notifications`，然后选择 `Terminal Bell` 来设置。

> 如果你在 tmux 中运行 Claude Code，除非启用 passthrough，否则响铃通知可能无法到达外层终端。请把这段加到 `~/.tmux.conf`：
>
> ```
> set -g allow-passthrough on
> ```

更多信息见 [Claude Code 文档](https://code.claude.com/docs/en/terminal-config)。

### Amp 通知 {#amp-notifications}

Amp 会自动更新终端标题，也能在你需要关注时通知你。要在 Zed 终端会话中启用通知，请把 `AMP_FORCE_BEL=1` 添加到终端环境设置中：

```json 
{
  "terminal": {
    "env": {
      "AMP_FORCE_BEL": "1"
    }
  }
}
```

添加该环境变量后请重启 Amp。

### OpenCode 通知 {#opencode-notifications}

OpenCode 可以自动更新终端标题。要在 Zed 中获得通知，请添加一个 OpenCode 插件，在 OpenCode 需要你关注时发出终端响铃。

在你的项目中创建 `.opencode/plugins/zed-bell.js`，或创建 `~/.config/opencode/plugins/zed-bell.js` 以便全局使用：

```js
export const ZedBell = async () => {
  return {
    event: async ({ event }) => {
      if (process.env.OPENCODE_CLIENT === "acp") return;

      if (event.type === "session.idle" || event.type === "permission.asked") {
        process.stdout.write("\x07");
      }
    },
  };
};
```

添加插件后请重启 OpenCode。

### Pi 通知 {#pi-notifications}

Pi 可以用一个扩展在完成一轮对话时发出通知。在你的项目中创建 `.pi/extensions/zed-bell.ts`，或创建 `~/.pi/agent/extensions/zed-bell.ts` 以便全局使用：

```ts
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  pi.on("agent_end", async () => {
    process.stdout.write("\x07");
  });
}
```

添加扩展后请重启 Pi；如果该扩展位于 Pi 自动发现的扩展位置之一，也可以运行 `/reload`。

### Codex 终端标题 {#codex-terminal-titles}

Codex 可以在工作时更新终端标题，Zed 会用它在侧栏中为 Codex 终端会话显示有用的上下文，例如项目、当前状态、分支、模型或任务进度。

要在 Codex 内配置这一点，请运行 `/title`，用选择器决定显示哪些字段以及它们的顺序。Codex 会把选择保存到 `~/.codex/config.toml` 中的 `tui.terminal_title`。你也可以直接编辑它：

```toml
[tui]
terminal_title = ["spinner", "project-name", "run-state", "thread-title"]
```

## 凭据与远程项目 {#credentials-and-remote-projects}

凭据来自终端会话以及在其中运行的 CLI/TUI。

在远程项目中，CLI 可能读取远程 shell 环境和远程配置文件。在本地终端会话中，它读取本地 shell 环境和本地配置文件。Zed 不会把[来自 LLM 提供方设置的 API 密钥](./use-api-access.md)复制到终端会话中。

## 何时使用终端会话 {#when-to-use-terminal-threads}

在以下情况下使用终端会话：

- 你想要该工具原生的 CLI/TUI 体验
- 没有 ACP 集成
- 你希望订阅行为由该 CLI 拥有
- 你希望该 CLI 使用自己的原生配置文件

对于通过 ACP 集成的智能体，见[外部智能体](./external-agents.md)。
