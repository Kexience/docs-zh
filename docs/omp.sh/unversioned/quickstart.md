---
source_url: https://omp.sh/docs/quickstart
source_hash: sha256:f194b7045747066404722b2a02b95e2bb7bfcd802f2197b4e680d95b5f7f9ecc
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 快速上手

> 安装 omp、登录模型 provider、完成第一个编程任务，并在稍后续接这个会话。

本指南带你从一个空终端走到一次完成并验证过的代码改动。开始之前不需要任何配置文件。

## 1. 安装 omp

macOS 或 Linux：

```sh
curl -fsSL https://omp.sh/install | sh
```

Windows（PowerShell）：

```powershell
irm https://omp.sh/install.ps1 | iex
```

确认命令在 `PATH` 上：

```sh
omp --version
```

你应该能看到已安装的版本号。如果 shell 找不到 `omp`，运行安装器打印的 `PATH` 那行命令并打开新终端。Homebrew、Bun、Nix 或 mise 安装见[安装与更新](install.md)。

## 2. 打开项目并启动 omp

切换到一个你熟悉的仓库。启动 `omp` 的目录会成为本会话的项目根目录。

```sh
cd ~/code/my-project
```

如果你打算用 API key 而不是浏览器登录，先在当前 shell 里导出它：

```sh
export ANTHROPIC_API_KEY=sk-ant-...
```

启动交互式应用：

```sh
omp
```

## 3. 登录并挑选模型

第一次交互式启动会打开六步设置向导：

1. **登录你的 provider：** 选择一个订阅或 OAuth provider 并按 `Enter`，在浏览器里完成登录，然后回到终端。你应该能在列表下方看到 **Signed in to `<provider>`**。你可以连接多个 provider；完成后按 `Esc`（如果你已经导出 API key，可以直接按）。
2. **选择默认模型：** 登录会发现该 provider 的模型，并在未设置默认模型时自动选一个。按 `Enter` 确认高亮项，或输入关键字搜索，为新会话另选一个模型。
3. **选择字形模式：** 根据哪一行预览渲染干净，挑 **Nerd Font**、**Unicode** 或 **ASCII**。
4. **选择输入框样式：** 挑选你的提示词与状态栏布局。
5. **挑一个主题：** 在列表里移动即可实时预览，然后按 `Enter` 保存。
6. **保持 omp 更新：** 选择 **Update automatically**（下次启动时应用后台更新）或 **Notify me**（只在启动时提示）。

**注意：** 如果你以前在启用其他智能体家目录配置的情况下运行过 omp（例如 `~/.claude`、`~/.codex` 或 `~/.config/opencode`），omp 会显示一次性提示，询问把这些文件 **Keep, symlinked**、**Keep, copied** 还是 **Don't keep** 到 `~/.omp/agent`，因为 omp 现在只读取其他智能体的项目级文件。

向导结束后，输入框会在你的项目目录里打开，状态栏显示当前模型和 git 分支。之后再启动会直接进入输入框。用 `/login` 添加 provider，用 `/model` 更换默认模型，或用 `/setup` 重跑向导。

## 4. 运行第一个任务

输入一个具体请求，并给出明确的验证方式：

```text
Inspect this project for one small bug or inconsistency that can be verified locally. Explain what you found, make the smallest safe fix, and run the most relevant check.
```

按 `Enter`。omp 工作期间你会看到：

- **工具卡片**，对应读文件、搜索、编辑和 shell 命令。按 `Ctrl+O` 展开或折叠完整工具输出与 diff，按 `Ctrl+Shift+O` 在详细、简洁（每次调用一行）和隐藏三种工具显示模式间循环。
- **流式推理与最终总结**，说明改了什么、检查结果如何。

如果 omp 在轮次中途跑偏了，按 `Esc` 停止该轮并发送纠正，或者直接输入消息按 `Enter` 引导它。

## 5. 审查改动

接受编辑之前，在同一个会话里检查它。

- 运行 `/git` 打开全屏 git 视图，查看分栏 diff 并按块暂存。
- 或者用日常语言询问：

```text
Show me the diff and explain each changed file. Do not make more changes.
```

改动看起来没问题时，让 omp 再验证一次，或者运行 `/commit` 只提交 omp 改过的文件，而不动你工作区里无关的编辑。

## 6. 退出并在稍后续接

按 `Ctrl+D`，或输入 `/exit`（也可以在空会话里输入 `exit`、`quit` 或 `q`）离开。omp 会自动把每个会话保存在本地。

要在同一个项目目录里接着最近一个会话：

```sh
omp --continue
```

对话记录和模型会从你离开的地方重新打开。若想从最近的会话里挑一个——在选择界面按 `Tab` 还能跨所有项目挑选——运行：

```sh
omp --resume
```

## 故障排查

| 症状 | 解决方式 |
|---|---|
| **Choose your default model** 里没有模型 | 按 `Esc` 结束设置，然后运行 `/login` 登录，或导出某个 provider 的 API key 后重启 `omp` |
| 图标显示成方框或问号 | 运行 `/setup`，把 **Choose glyph mode** 改成 **Unicode** 或 **ASCII** |
| `Shift+Enter` 直接发送消息，而不是换行 | 在无法区分 `Shift+Enter` 的终端里改用 `Ctrl+J` 或 `Alt+Enter` |

## 相关

- [使用 omp](using.md)：掌握输入框、引导、跟进队列和 shell 快捷方式。
- [omp 如何工作](how-it-works.md)：理解会话、工具、审批、上下文压缩和子代理。
- [Provider](providers.md)：连接更多 OAuth 账号、API key 和本地端点。
- [最佳实践](best-practices.md)：把提示词写清楚、大改动前先规划、让会话保持精简。
