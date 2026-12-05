---
source_url: https://orca.dev/docs/migrate-from-conductor
source_hash: sha256:8f9efd0f54b8d3941adc7dde3249907ac2d740923f8ef9fa353113aa05eda2fa
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 从 Conductor 迁移

在 Orca 中打开你的 Conductor 工作区，迁移你的安装脚本，恢复你的智能体会话——包括在 Conductor Cloud 关停之前迁移云上工作。

Conductor 和 Orca 共享同一套模型：每个任务都在自己的分支上有自己的 git 工作区，并由一个智能体在其中工作。Conductor 的工作区就是普通的 git 工作区，所以 Orca 可以就地打开它们。不会有任何东西被复制或移动，未提交的改动也留在原处。

时间线：Conductor Cloud 将于 2026 年 11 月 20 日关停，Conductor 桌面应用支持到 2027 年初。

> **用过 Conductor Cloud？**
>
> 云工作区不在你的 Mac 上，所以 Orca 现在还看不到它们。在执行下面这些步骤之前，先用本页末尾的 [迁移你的 Conductor Cloud 工作](#迁移你的-conductor-cloud-工作) 把那部分工作保存下来。Conductor Cloud 会在 **2026 年 11 月 13 日** 变为只读，并从 **2026 年 11 月 20 日** 开始删除云端数据。

## 一览

| Conductor | Orca |
| --- | --- |
| 工作区 | [工作区（Worktree）](model/worktrees.md)——自带分支、文件和智能体终端 |
| `~/conductor/workspaces/<repo>/<name>` | 在 Orca 中就地显示（默认隐藏）；新建的 Orca 工作区放在 Orca 的工作区目录里 |
| `conductor.json` 的 setup 与 archive 脚本 | `orca.yaml` 中的 `scripts.setup` 与 `scripts.archive` |
| Run 按钮与各个动作 | [快速命令（Quick Commands）](terminal.md#快速命令)——一键打开终端标签页并运行 |
| `CONDUCTOR_ROOT_PATH` | `ORCA_ROOT_PATH`——对 setup 和 archive 脚本，Orca 仍会设置 `CONDUCTOR_ROOT_PATH` |
| `CONDUCTOR_WORKSPACE_PATH` | `ORCA_WORKTREE_PATH` |
| `CONDUCTOR_WORKSPACE_NAME` | `ORCA_WORKSPACE_NAME` |
| `CONDUCTOR_PORT` | 无——Orca 不分配端口 |
| Archive workspace | 删除该工作区 |
| Diff、PR 与检查 | [Diff 视图](review/diff-viewer.md)、[提交与推送](review/commit-push.md)、[GitHub](review/github.md) |
| 聊天 | [Chat UI](agents/native-chat.md)——在 **Settings → Agents → Open agents as → Chat** 中打开 |
| Conductor Cloud | 一台 [远程 Orca 服务器](remote-servers.md)，或在你自己掌控的机器上的 [云 VM](ways-to-run.md#4-云-vm按工作区环境) |
| iOS App | [Orca 移动端](mobile.md)，支持 iOS 和 Android |

## 1. 添加你的仓库

[安装 Orca](install.md)，然后点击侧边栏顶部的 **Add project**，选择 **Conductor 用过的同一个检出目录**——不要重新 clone。Conductor 的工作区就是那个检出的工作区，Orca 通过它来找到它们。

不确定是哪个检出？在任意 Conductor 工作区里运行：

```
git rev-parse --path-format=absolute --git-common-dir
```

它会打印一个以 `.git` 结尾的路径。包含它的那个目录就是要添加的检出目录。

## 2. 显示你的 Conductor 工作区

在你自己选择显示之前，Orca 会隐藏不是它创建的工作区。

1. 在侧边栏打开项目的操作菜单，选择 **Show hidden worktrees**（如果默认就显示，这一项会写作 **Hide non-Orca worktrees**）。
2. 在 **Non-Orca worktrees** 下，对每个仍标记为隐藏的 Conductor 工作区点击 **Show**。它们通常位于 `~/conductor/workspaces/` 下，或者在较老版本的 Conductor 里位于仓库内的 `.conductor/` 目录。

每个工作区都保留自己的路径、分支和未提交改动。Orca 不会对它们运行 setup——它们本来就已经配置好了。

如果某个工作区没有出现在列表里，在步骤 1 的检出目录里运行 `git worktree list`，确认它确实属于那个仓库。

> **不要在 Conductor 里归档这些工作区**
>
> 在 Conductor 里归档工作区会删掉它的目录，而那个目录现在也是你的 Orca 工作区。请改为退出 Conductor。

## 3. 迁移你的脚本

### 让智能体来做

在仓库中打开一个工作区，然后对你的智能体说：

```
Convert this repo's Conductor config (conductor.json or .conductor/settings.toml) into orca.yaml,
following https://orca.dev/docs/migrate-from-conductor. Map CONDUCTOR_* variables to ORCA_*,
drop CONDUCTOR_PORT, and list the run actions so I can save them as Quick Commands.
```

想手动做的话，从下面两个选项里挑一个来处理 setup 和 archive 脚本（如果两个都做了，见它们后面的说明），然后把你的运行动作保存为快速命令。

### 选项 A：保存检测到的命令（只影响你自己）

当一个项目里有 `conductor.json` 且 Orca 还没有 setup 时，侧边栏会显示一张 **Add a setup script** 卡片：*Found a setup command in conductor.json*。点击 **Save local setup**。Orca 会把 `setup` 和 `archive` 脚本作为本地命令保存在 **Settings → Repository** 中，然后在那个项目的每个新工作区里运行 `setup`，在删除工作区之前运行 `archive`。运行脚本会被跳过——请把它保存为 [快速命令](#run-按钮与动作快速命令)——并且 `.conductor/settings.toml` 不会被读取，所以其中的命令需要手动复制。

### 选项 B：提交 `orca.yaml`（影响整个团队）

把脚本放到仓库根目录的 `orca.yaml` 里：

```
scripts:
  setup: |
    bun install
    cp "$ORCA_ROOT_PATH/.env" .env
  archive: |
    docker compose down
```

- `setup` 会在 Orca 创建每个新工作区之后立即在其中运行。
- `archive` 会在 Orca 删除工作区之前运行。

把 `orca.yaml` 合并到默认分支，再拉到步骤 1 的检出目录里。新工作区从它们起始的分支上读取 `setup`，删除操作则从该检出目录读取 `archive`。完整生命周期参见 [工作区（Worktrees）](model/worktrees.md)。

> **两个都做了？**
>
> 如果你先保存了那张卡片、后来又添加了 `orca.yaml`，项目的 **Command source & orca.yaml** 设置（**Settings → Repository**）会是 **Local only**，它会忽略 `orca.yaml` 脚本。把它设为 **orca.yaml only**。这里要避免 **Run both**——它会先跑本地命令、紧接着跑 `orca.yaml` 脚本，于是同样的迁移命令会被执行两次。

### Run 按钮与动作：快速命令

Conductor 的 Run 按钮和具名动作会变成 [快速命令](terminal.md#快速命令)。每个只需保存一次——一个标签加一条命令，例如 `bun dev` 或 `bun test`——用 **Settings → Quick Commands** 里的 **Add Command**，或者用工作区标签栏上快速命令菜单里的 **+ Command**。选择 **Project** 作用域表示只在这个仓库的工作区里显示，选 **Global** 则对所有仓库生效。

在任意工作区的标签栏上点击快速命令按钮即可运行：Orca 会在该工作区里打开一个新的终端标签页并执行它。右键终端则可以把命令插入其中。同一份列表也在 [Orca 移动端](mobile.md#快速命令) 上，并且在 [远程 Orca 服务器](remote-servers.md) 上的工作区里同样可用。

### 变量与端口

读取 `CONDUCTOR_ROOT_PATH` 的脚本可以继续工作——Orca 会把它设为与 `ORCA_ROOT_PATH` 相同的路径。把 `CONDUCTOR_WORKSPACE_PATH` 换成 `ORCA_WORKTREE_PATH`（或者直接用当前目录），把 `CONDUCTOR_WORKSPACE_NAME` 换成 `ORCA_WORKSPACE_NAME`。

Orca 不为每个工作区预留端口，所以去掉 `--port $CONDUCTOR_PORT`。大多数开发服务器会自己挑一个空闲端口。

在 `setup` 里复制 `.env` 是可以的，但你也可以改为在 `.worktreeinclude` 中列出被 git 忽略的文件，Orca 会把它们复制到每个新工作区。参见 [共享目录与被 git 忽略的文件](model/worktrees.md#共享目录与被-git-忽略的文件)。

## 4. 接上你的智能体

Claude Code、Codex、Cursor CLI 以及其他[受支持的智能体](agents/supported.md)使用的都是你已有的订阅和密钥。

### 打开 Chat UI，获得 Conductor 那样的聊天观感

默认情况下，Orca 在智能体自己的终端 CLI 中打开它们。想要像 Conductor 那样的聊天视图——有富文本消息、可视内容和图片——请打开 **Settings → Agents**，在 **Open agents as** 下选择 **Chat**。之后受支持智能体的新会话（包括 Claude Code 和 Codex）都会以聊天形式打开。如果某些智能体因为你之前为它们选了 CLI 而仍留在终端里，在确认框中点击 **Set all to Chat**。你仍然可以在该页面的 **Installed** 列表里为每个智能体单独选择 Chat 或 CLI。参见 [Chat UI](agents/native-chat.md)。

### 恢复一段 Conductor 对话

要接上某段 Conductor 对话，选中对应工作区，打开右侧边栏的 **Agents** 标签页（[智能体会话历史](agents/session-history.md)），找到那个会话，点击 **Resume**。Orca 会列出智能体 CLI 保存在其惯常位置（例如 Claude Code 的 `~/.claude`）的每一份记录。想把 Claude Code 或 Codex 对话作为聊天继续，可以从该会话的菜单里选择 **Resume in New Chat**。由于工作区保留了自己的路径，在其终端里执行 `claude --resume` 同样有效。Claude Code 默认会删除超过 30 天的会话，所以更早的聊天可能已经不在了。

想保留每一段 Conductor 聊天的副本，请使用 Conductor 的 **Settings → Account → Export data**。Orca 无法导入该导出文件。

## 5. 退役 Conductor

1. 退出 Conductor，把它移到废纸篓。
2. 只要还有工作区留在 `~/conductor/workspaces/`（或仓库的 `.conductor/` 目录）下，就保留那个目录——删掉它就会删掉你的工作。
3. 处理完一个旧工作区后，从 Orca 里删除它。Orca 会运行你的 archive 脚本、删掉目录，并在分支已完全合并时删除该分支（未合并的分支会保留——参见 [保留的分支](model/worktrees.md#保留的分支)）。
4. 最后一个旧工作区也删完之后，在每个仓库里运行 `git worktree prune`。然后就可以删掉 `~/conductor/workspaces/` 以及任何 `.conductor/` 目录了。

> **删除 ~/conductor/ 之前先确认**
>
> 如果你在 Orca 里添加的某个项目位于 `~/conductor/` 下（在 **Transfer to local** 之后很常见），那个目录就是它所有工作区所依赖的仓库。请保留它，或者先把你的工作迁移到另一个 clone。

## 迁移你的 Conductor Cloud 工作

**2026 年 11 月 13 日** 起，Conductor Cloud 变为只读：你可以查看聊天、导出数据，但智能体不再接收消息。**2026 年 11 月 20 日**，它会关停，Conductor 开始删除云端数据。

Orca 不托管机器。云上的工作要迁到你的 Mac，或迁到一台你自己掌控的常开机器上。

### 保存你的工作

如果可以，请在 11 月 13 日之前完成。

1. **推送每个分支。** 提交所有内容，包括新文件（`git add -A`），然后推送。像 `.env` 这类被 git 忽略的文件不会被推送——请把它们复制到安全的地方。
2. **导出你的聊天。** 在 Conductor 中打开 **Settings → Account → Export data**。那是你云上聊天的唯一副本。

### 在你的 Mac 上继续

1. 在 Conductor 中右键云工作区，选择 **Transfer to local**。这会把该工作区及其聊天迁移到你的 Mac 上。
2. 然后执行上面的步骤 1–4。

被转移的工作区可能挂在 Conductor 自己那份位于 `~/conductor/` 下的仓库副本上，而不是你的 clone。在里面运行 `git rev-parse --path-format=absolute --git-common-dir`。如果路径在 `~/conductor/` 下，就把那个目录添加为项目。或者，既然分支已经推送，就在你常用的 clone 里新建一个工作区，并在 New Workspace 编辑器的 **Branch from** 下选择那个远程分支。

### 合上笔记本也让智能体继续跑

以前云工作区会在你离开时继续工作。在 Orca 里，把智能体跑在你自己拥有的机器上——参见 [运行 Orca 的几种方式](ways-to-run.md)：

- **[远程 Orca 服务器](remote-servers.md)**——让 Orca 一直跑在一台 Mac mini、家用服务器或云 VM 上，从你的笔记本或[手机](mobile.md)连接过去。笔记本休眠时智能体继续运行。
- **[SSH](ssh.md)**——在任意 SSH 主机上运行工作区，UI 仍留在你的笔记本上。
- **[云 VM](ways-to-run.md#4-云-vm按工作区环境)**——用你已经在用的 provider（例如 Fly、Modal 或 Vercel Sandbox）为每个工作区提供独立的沙箱或 VM。

在那台机器上安装并登录 `git` 和各智能体 CLI；你笔记本上的登录状态不会自动带过去。然后从已推送的分支创建工作区，并告诉智能体从哪里接着干——例如：*"Continue the work on this branch. Read the last commits and the open PR first."*

### 迁移你的例行任务

把每个 Conductor routine 重建为一个 [Orca 自动化](cli/automations.md)，并创建在你的远程 Orca 服务器上，这样即使笔记本关机，它也能按计划运行。

## 相关

- [你的第一个 3 智能体会话](first-session.md)
- [工作区（Worktrees）](model/worktrees.md)
- [智能体会话历史](agents/session-history.md)
- [运行 Orca 的几种方式](ways-to-run.md)
- [故障排查](troubleshooting.md)
