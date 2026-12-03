---
source_url: https://orca.dev/docs/troubleshooting
source_hash: sha256:638e9435f7054e1247995182df96d6d78b22cf75692345a57e6256869ceb89b0
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 故障排查与常见问题

## 智能体无法启动

- 在 Orca 之外的普通终端里运行该智能体的 CLI。如果那里也失败，请检查 CLI 安装和登录。如果只在 Orca 中失败，请看下面的指引。
- 确认该 CLI 在 Orca 能看到的 `PATH` 上（检查 [Settings → Agents](settings.md)）。
- 试试标签页上的 **Restart** 胶囊。

## Codex 报 `path must be shorter than SUN_LEN`

把 Orca 更新到 v1.4.212 或更高版本。在 Orca 托管的账号主目录下，Codex 0.157 及之后版本可能因为后台守护进程的套接字路径太长而报这个错误。Orca 现在会自动调整受影响的主目录；你不需要移动账号，也不需要修改系统的 `~/.codex/config.toml`。参见 [在 Orca 中使用 Codex](agents/codex.md)。

## Orca 询问使用哪一份 profile 副本

如果你 profile 的 JSON 和 SQLite 两份副本都可读但内容不一致，Orca 会显示它们各自最后保存的时间。选择 **Use SQLite (Recommended)** 或 **Use JSON** 保留那一份；Orca 会应用你的选择并重启。如果你需要先检查这些副本，选择 **Quit**。其他 profile 恢复错误仍可能显示各自的命令指引。

## Diff 视图看起来不对 / 卡住

- 点击 diff 工具栏上的刷新图标——Orca 会重新读取工作区。
- 外部的 `git` 操作（rebase、reset）可能发生在两次刷新之间。

## 工作区创建失败

- 起始 ref 可能还没有被 fetch。在仓库中打开终端并运行 `git fetch origin`。
- 目标目录里可能已经有该分支的工作区——删除它，或换一个新分支名。

## Orca CLI 提示 "command not found"

在 [Settings → General → Orca CLI](settings.md) 下注册 CLI。在 macOS 上会安装一个 shim 到 `~/.local/bin`；确保它在 shell 的 `PATH` 上。在 Windows 上，`orca` 是安装程序添加到 `PATH` 的原生程序。

## SSH 能连上，但远程终端失败

- Orca 会在主机上搭好自己管理的服务器，所以 Node 版本不对或缺少构建工具都不再会阻塞连接。**Settings → SSH Hosts** 会说明某台主机运行的是哪个服务器，**Settings → Managed servers** 可以更新、回滚或恢复它。参见 [SSH 工作区 → 托管 Orca 服务器](ssh.md#托管-orca-服务器)。
- 托管服务器无法运行的主机不再回退到旧的 SSH 运行时：**Settings → SSH Hosts** 会解释原因，而连接会带着该原因失败。要继续连接那台主机，请使用较旧的 Orca 版本。
- 从 v1.4.224 沿用下来的终端仍能收发输入输出，但它们没有 `orca` CLI。要在同一个主机上使用 `orca` 命令，请新开一个终端。

## SSH 对文件可用，但 "Download Folder" 不行

文件夹下载需要递归的 SFTP 传输。在仅使用系统 SSH 的连接上，文件下载仍可能可用。可以退回使用终端里的 `tar` / `scp`。

## "Open in VS Code" 被禁用或只有 Local 选项

- 使用 SSH 工作区（而不是活动运行时为远程 Orca 服务器的场景）。
- 把 Open-in 命令设为 VS Code / Insiders，而不是 Cursor 或带多参数的 shell 命令。
- 如果主机已被移除，刷新 SSH 目标。

## Kerberos 登录失败

- 确认 `klist` 能显示该主机 realm 的有效票据。
- 在 OpenSSH 配置中确认该 Host 的 `GSSAPIAuthentication yes`，然后在 Settings → SSH 中重新导入或重新测试该目标。

## 浏览器报 `browser_no_tab`

当前工作区里没有打开任何标签页。用 `orca tab create --url ...` 打开一个，或者手动打开浏览器窗格并导航。

## 性能与内存

- 关掉你不活跃使用的工作区。每个工作区都会维持文件监视器。
- 带很多浏览器标签页的分屏布局是内存占用大户——关掉不需要的浏览器。

## GitHub PR 面板 / 检查 / Tasks 报错

速率限制、`gh` 认证有问题、缺少 scope 以及仓库访问问题，都会显示在 Source Control 和 PR Checks 面板中。完整的对照表参见 **[GitHub 错误排查](github-errors.md)**（包括为什么 Settings 里的 **GitHub API Budget** 看起来正常，而 REST 仍被阻塞）。

如果 `gh` 在你的终端里能用，Orca 却说 GitHub CLI 未安装，很可能是 `PATH` 上某个 `gh` 启动器卡住了。Orca 会越过卡住的启动器继续寻找，并使用通过版本检查的那一份，而不是把 CLI 报成缺失。

快速检查：

```
gh auth status -h github.com
gh api user
gh api rate_limit --jq '.resources.core'
```

## 日志

**Help → Open Logs** 会打开包含 Orca 日志的目录。提 bug 时请附上这些日志。

## 报告问题

- **Help → Send Feedback**（应用内）——把截图粘贴或拖进对话框，或选择图片文件；提交前会先显示缩略图。当 bug 难以复现时附上[日志](#日志)。
- [GitHub Issues](https://github.com/stablyai/orca/issues) —— bug 与功能请求。
- [Discord](https://discord.gg/fzjDKHxv8Q) —— 实时帮助。
