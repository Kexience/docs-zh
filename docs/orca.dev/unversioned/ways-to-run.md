---
source_url: https://orca.dev/docs/ways-to-run
source_hash: sha256:1949b5924a516e791e88f84015dd92a9af530dbb744dbe13df7c664501c024d2
translated_at: 2026-11-18T17:24:00+08:00
translation_version: 1
---

# 运行 Orca 的几种方式

本地桌面、SSH 主机、自托管的 Orca 服务器，以及按工作区按需启动的 VM —— 为每项任务挑对算力。

Orca 并不绑死在你的笔记本上。每个工作区（worktree）都跑在某个地方 —— 你眼前的这台机器、你自己已有的机器、一台常开的共享服务器，或者是为这一个工作区临时拉起的一台云 VM。

本页是总览地图，深入内容放在各个链接页面里。

## 一览

| 模式 | 文件与智能体所在位置 | 机器归谁所有 | 最适合 |
| --- | --- | --- | --- |
| **本地** | 你的桌面 | 你自己 | 日常编码、快速迭代 |
| **SSH 目标** | 一台通过 SSH 连接的远程主机 | 你（或你的团队） | 开发机、GPU 主机、常开的 VPS |
| **远程 Orca 服务器** | 一台运行 Orca 桌面版或 `orca serve` 的机器 | 你（或你的团队） | 常驻的共享运行时、移动端、自动化 |
| **云 VM / 按工作区环境** | 每个工作区一台一次性的 VM/沙箱 | 你的云账号（自带 provider） | 隔离的、临时的智能体算力 |

Orca **不**出售托管式 VPS。远程模式始终使用你自己掌控的机器和云账号。

## 1. 本地桌面

安装 Orca，打开一个项目，创建工作区。智能体、终端和浏览器都与 UI 跑在同一台机器上。

![本地 Mac 上的侧边栏工作区 —— 每张卡片是一个工作区，各自有自己的智能体和分支。](https://orca.dev/docs/ways-to-run-local-sidebar.png)

本地 Mac 上的侧边栏工作区 —— 每张卡片是一个工作区，各自有自己的智能体和分支。

这是大多数人默认的用法。参见 [你的第一个 3 智能体会话](https://orca.dev/docs/first-session) 和 [工作区（Worktrees）](https://orca.dev/docs/model/worktrees)。

## 2. SSH 目标

把 Orca 指向任意一台 SSH 主机 —— 一台更强的 Mac mini、一台 Linux VPS、一台 GPU 机器，或一个带 SSH 的云沙箱。创建工作区时，在 **Run on** 下选择那台主机。智能体和 `git worktree` 在远端运行；编辑器、diff 和 UI 留在你的笔记本上。

![创建工作区 → Run on —— 选择 Local 或一台已配置的远程主机（此处为通过 SSH 连接的 openclaw）。](https://orca.dev/docs/ways-to-run-run-on.png)

创建工作区 → Run on —— 选择 Local 或一台已配置的远程主机（此处为通过 SSH 连接的 openclaw）。

**适合的场景：** 远端已经有你的仓库、工具和凭据，而你想用一个笔记本上的 Orca 来驱动多台机器。

**配置概览：**

1. 在 [设置 → SSH](https://orca.dev/docs/settings) 中添加该主机。

2. 测试连接（若要使用仓库工作区，主机上必须可用 git）。

3. 创建一个工作区，并在 **Run on** 下选择该 SSH 目标。自动补全会列出就绪的主机；对于已连接但尚未针对该项目完成设置的主机，则会显示不可选择的 **setup-needed** 行。

SSH 工作区可以在 VS Code Remote-SSH 中打开，在 SFTP 允许时下载远端文件夹，并且即使远端无法编译终端原生模块，用于文件/git 操作也依然可用。Orca 会在首次连接时在主机上部署自己的托管服务器，因此 Node 版本不对或缺少构建工具都不再阻塞连接。详见：[SSH 工作区](https://orca.dev/docs/ssh) 以及操作指南 [通过 SSH 在远程机器上工作](https://orca.dev/docs/recipes/remote-worktrees)。

## 3. 远程 Orca 服务器

让 Orca 持续运行在一台你自己掌控的机器上——一台旧笔记本、Mac mini、家用服务器、云 VPS 或团队共用机器。把你的笔记本、浏览器客户端或手机与那个运行时配对。**服务器**持有项目、工作区、终端和智能体进程；客户端只是 UI。

**适合的场景：**

- 你希望笔记本休眠后智能体仍在继续运行

- 移动端应能重连到同一批会话

- 自动化或后端应能在一台稳定的主机上启动会话

**最省事的配置方式：** 在两台电脑上都安装 Orca 和 Tailscale。在服务器上打开 **设置 → Remote Orca Servers → Advertise this app as a server → New Link**，选择它的 Tailscale 地址，生成一个访问链接。在客户端选择 **Add Server**，粘贴该链接。

对于无头 Linux 服务器或由服务托管的 VM，可以改用 `orca serve`：

```
orca serve --pairing-address <reachable-tailscale-ip-or-hostname>
```

完整细节：[远程 Orca 服务器](https://orca.dev/docs/remote-servers)。

### SSH 与远程 Orca 服务器

|  | SSH 工作区 | 远程 Orca 服务器 |
| --- | --- | --- |
| 运行时归属 | 笔记本上的 Orca | 远程机器（Orca 桌面版或 `orca serve`） |
| 断开连接 | 智能体继续在主机上运行；笔记本重新连接即可 | 完整会话状态保存在服务器上 |
| 多客户端 | 一台笔记本驱动该主机 | 笔记本、网页、移动端和自动化可共享同一运行时 |
| 典型配置 | 导入 SSH 配置，选择 **Run on** | 共享服务器应用或运行 `orca serve`，再用 URL 配对 |

## 4. 云 VM（按工作区环境）

每个工作区都能从一份签入仓库的 **recipe**（`orca.yaml` + 生命周期脚本）启动自己的按需环境 —— 云沙箱、VM 或本地 Docker 容器。创建工作区时它就会被拉起；recipe 同时定义了挂起、恢复和销毁这些生命周期动作。Orca 只是一层薄封装：你的 provider 账号、镜像和计费仍归你所有。

在产品 UI 中，这个功能位于 [设置 → Experimental](https://orca.dev/docs/settings) 下的 **Cloud VM**。recipe 依然是用来创建按工作区环境的。

目前人们接入的 provider 包括 Vercel Sandbox、Fly、Modal、普通 SSH 主机和本地 Docker。连接方式有两种：**Orca server**（recipe 启动 `orca serve` 并返回配对 URL）或 **SSH**（recipe 返回连接信息，由 Orca 拨号连接）。

![设置 → Experimental → Cloud VM —— 启用该 skill，然后让智能体为仓库配置一份 recipe。](https://orca.dev/docs/ways-to-run-per-workspace-env.png)

设置 → Experimental → Cloud VM —— 启用该 skill，然后让智能体为仓库配置一份 recipe。

**适合的场景：** 你希望每项任务都有干净的隔离、一次性的算力，或者每个智能体都启动到一套标准环境里。

**配置概览：**

1. 在 [设置 → Experimental](https://orca.dev/docs/settings) 下启用 **Cloud VM**。该面板包含一份简短的 **Create a Cloud VM** 指南，以及 recipe/运行时控制项。

2. 如需要，安装/更新 Cloud VM / 按工作区环境 skill。

3. 在任意工作区中，向你的智能体发出指令：

```
Use the orca-per-workspace-env skill to set up a per-workspace environment for this repo.
```

4. 该 skill 会依次走完：前置条件 → 基础快照 → 智能体认证 → `orca.yaml` recipe → doctor 校验。

5. 当 **Recipes** 下出现一份 recipe 后，创建工作区并在 **Run on** 下选择它。

侧边栏会显示由 recipe 支撑的 VM 生命周期状态，包括 setup 和 resume 失败。右键点击工作区可 **Suspend VM** 或 **Resume VM**；挂起时会先让其已打开的面板进入休眠。

只有当 `environmentRecipes` 条目位于项目 `orca.yaml` 的**主**检出（而非仅在某个功能分支）上时，recipe 才会出现在创建工作区的选项中。而在你迭代脚本期间，doctor 和实时 provision 仍可在任意分支上运行。

> **自带云（BYO cloud）—— 不是 Orca 的 VPS**
>
> 云 VM 不会给你一台 Orca 托管的 VPS。provider 由你提供（也由你来付费）。Orca 只负责运行你的 create/suspend/resume/destroy 脚本，并通过它们打印出来的配对 URL 或 SSH 信息建立连接。

## 如何选择

- **留在本地**：如果笔记本足够快，且智能体会话都比较短。

- **SSH**：如果你已经有 VPS 或开发机，想直接在那里跑智能体，而不必再装一套 Orca 运行时。

- **远程 Orca 服务器**：如果你想要一个始终在线的 Orca 运行时，供移动端、浏览器和自动化使用。

- **云 VM / 按工作区环境**：如果每项任务都该拿到一个全新的、由 recipe 定义的沙箱，并且随工作区一起销毁。

你可以在一次安装中混用这些模式：本地工作区做快速修改，SSH 连 GPU 机器，再用 recipe 获得类似 CI 的隔离。

## 相关

- [SSH 工作区](https://orca.dev/docs/ssh)

- [远程 Orca 服务器](https://orca.dev/docs/remote-servers)

- [工作区（Worktrees）](https://orca.dev/docs/model/worktrees)

- [移动端](https://orca.dev/docs/mobile)

- [设置参考](https://orca.dev/docs/settings)
