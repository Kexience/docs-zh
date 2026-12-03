---
source_url: https://docs.pi.dev/latest/usage
source_hash: sha256:6dfe7446c81d601d5ebef5769523115229f802da364fe90fcdf96e322ae9fbcd
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 在终端中使用 Pi [#use-pi-in-the-terminal]

在希望工作的目录中运行 `pi`。Pi 用该目录发现文件、指令和配置，并据此归类保存的会话。如果还没安装 Pi 或选择模型，请先看[快速入门](quickstart.md)。

在加载项目资源之前，Pi 可能会询问你是否信任该工作目录。见[项目信任](security.md#understand-project-trust)。

<p align="center"><img src="images/interactive-mode.png" alt="Pi 交互模式，显示对话、编辑器和状态信息" width="750"></p>

转录区显示你的提示词、Pi 的回复、工具调用、结果和错误。你在编辑器中编写提示词和命令。页脚显示当前目录、会话、模型、上下文用量，以及累计用量与费用。

## 输入提示词 [#enter-a-prompt]

输入请求并按 `Enter` 发送。用 `Shift+Enter` 换行，或按 `Ctrl+G` 在配置好的外部编辑器中撰写较长的提示词。

要加入文件或图片：

- 输入 `@` 搜索文件并将其加入提示词。
- 按 `Tab` 补全路径。
- 粘贴图片，或把图片拖入兼容的终端。

## 跟进 Pi 的工作 [#follow-pis-work]

Pi 工作时会显示每次工具调用和结果。按 `Ctrl+O` 展开或折叠工具输出。按 `Ctrl+T` 显示或隐藏思考块。

启动时的头部列出 Pi 加载的指令和资源。编辑器边框表示当前的思考级别。页脚随模型消耗上下文而更新并报告用量。

Pi 不会在每次工具调用前询问。请检查命令和改动过的文件，不受信任或无人值守的工作请使用沙箱。见[安全](security.md)。

## 改变方向 [#change-direction]

Pi 工作时你仍可以继续输入：

| 你想做的事 | 操作 |
|---|---|
| 调整当前任务 | 输入消息并按 `Enter` |
| 在当前任务之后追加工作 | 输入消息并按 `Alt+Enter` |
| 把排队消息退回编辑器 | 按 `Alt+Up` |
| 停止当前任务 | 按 `Escape` |

用 `Enter` 发送的消息会等待当前回复及其工具调用完成，然后引导下一次回复。用 `Alt+Enter` 发送的后续消息会等 Pi 完成当前任务后再处理。中止会把排队消息退回编辑器。

Windows Terminal 保留了部分 Alt 快捷键。Windows 上的替代方案见[终端配置](terminal-setup.md)。

## 切换模型或设置 [#change-the-model-or-settings]

输入 `/` 搜索可用命令。最常用的命令是：

- `/model` 选择模型。按 `Ctrl+L` 打开同一个选择器。
- `/thinking` 选择当前模型使用多少推理。按 `Shift+Tab` 在受支持的级别间循环。
- `/login` 和 `/logout` 管理提供商访问。
- `/settings` 修改常用偏好。

提示词模板、技能和扩展可以在同一菜单中添加更多命令。见[选择模型](models.md)、[配置](configuration.md)或完整的[斜杠命令参考](slash-commands.md)。

## 继续或重新开始 [#continue-or-start-over]

除非关闭会话持久化，Pi 会自动保存会话。

- `/new` 开始新会话。
- `/resume` 打开另一个已保存的会话。
- `/name` 给当前会话起一个可辨识的名字。
- `/session` 显示其文件、ID、消息数、令牌用量和费用。

想在不丢失现有工作的情况下探索另一种思路时，使用 `/tree`、`/fork` 或 `/clone`。用 `/compact` 减少发送给模型的对话历史。这些工作流见[会话与上下文](sessions.md)。

离开 Pi 后，在同一目录运行 `pi --continue` 即可恢复其最近的会话。

## 执行终端命令 [#run-a-terminal-command]

在命令前加 `!` 即可执行它并把输出纳入对话：

```text
!git status
```

如果希望执行命令但不把输出发送给模型，请使用 `!!`。

## 复制、导出或分享结果 [#copy-export-or-share-results]

按 `Ctrl+X` 或运行 `/copy` 复制最后一条助手回复。用 `/export` 把会话保存为 HTML 或 JSONL。

用 `/share` 上传会话并获取查看链接。默认情况下，Radius 认证会让该产物对你的 Radius 组织可见；否则 Pi 通过 GitHub CLI 创建一个私有 GitHub gist。[`sessionShareDestination`](settings.md#sessions-and-context) 设置可以强制指定其中一种目标。分享前请先检查会话，因为它可能包含对话中暴露的提示词、工具输出、文件内容和凭据。

## 调整终端 [#adjust-the-terminal]

全屏模式（默认）让编辑器和状态区固定，转录区在终端窗口内滚动。常规模式使用终端自身的回滚缓冲。可通过 `/settings` 或 `--tui-mode` 选择模式。

终端对鼠标输入、键盘快捷键和行内图片的支持各不相同。平台相关的配置见[终端配置](terminal-setup.md)，所有可配置快捷键见[快捷键](keybindings.md)。运行 `/hotkeys` 查看当前会话中生效的快捷键。

## 收集诊断信息 [#collect-diagnostic-information]

排查终端渲染或对话状态问题时，运行 `/debug`。Pi 会把渲染后的终端行和当前会话消息写入[智能体目录](configuration.md#agent-directory)中的 `pi-debug.log`。

分享该文件前请先检查。它可能包含提示词、模型回复、工具输出、文件内容和终端数据。
