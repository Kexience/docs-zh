---
source_url: https://orca.dev/docs/agents/hooks-memory
source_hash: sha256:7d1ed8188e4efea60fd02b49e8c617d48fe3f18e180ba2e7fb11102dce1165a6
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 智能体钩子与记忆

Orca 与 Claude Code、Codex 已经在用的钩子和记忆约定配合良好——它会读取、尊重这些约定，并为那些在 IDE 语境下讲得通的部分提供 UI。

## 按仓库的钩子

Orca 会读取每个仓库的 `.claude/` 和 `.codex/` 配置。当 Orca 在该仓库的某个工作区里启动智能体时，你已有的钩子会照常运行。

## 工作区配置钩子

配置在工作区创建后自动运行的命令——例如 `pnpm install`、`direnv allow`，或一个恢复 `.env` 文件的脚本。在 [Settings → Repository → Hooks](../settings.md) 下设置。

## 记忆文件

Claude 的 `CLAUDE.md` 和 Codex 的 `AGENTS.md`（位于仓库根目录或嵌套目录）保持不动——它们属于智能体。Orca 像对待其他文件一样在文件浏览器中呈现它们，让你可以就地编辑。

## 智能体状态钩子

**Settings → Agents → Agent status hooks** 控制那些由 Orca 管理、向 UI 上报 working / waiting / done 的钩子。关闭该设置会移除这些托管钩子并停止重新安装；重新打开会恢复它们，且**无需重启 Orca**（在 Windows 上，WSL 钩子中继遵循同一套实时开关）。CLI 等价命令：`orca agent hooks status|on|off --json`。Orca 只在有变化时才把它的 Codex 钩子写入 `~/.codex`，而不是每次启动都写，这样 Codex 就不会反复提示要求批准它。

## 挺过重启

钩子端点会写入磁盘（POSIX 上是 `{userData}/agent-hooks/endpoint.env`，Windows 上是 `endpoint.cmd`），并在每次调用钩子时重新 source，因此长时间运行的智能体会话即使在应用重启后也仍能连到活动的 Orca 服务器——不会再出现那种活过了上个会话的 PTY 向死掉端口发 POST 的情况。

> Orca CLI 暴露了一个注释形式的工作区状态字段，智能体可以自行更新它。参见 [工作区检查点](../cli/worktree-checkpoints.md)。
