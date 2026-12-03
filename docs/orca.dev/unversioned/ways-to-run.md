---
source_url: https://orca.dev/docs/ways-to-run
source_hash: sha256:86717d9217592dda03dbf1c3596597c5b4f5d8699dc6697140700142d893707c
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 运行 Orca 的几种方式

本地桌面、SSH 主机、自托管的 Orca 服务器，以及按工作区按需启动的 VM——为每个任务挑对算力。

Orca 并不绑死在你的笔记本上。每个工作区都跑在某个地方——你眼前的这台机器、你自己已有的机器、一台常开的共享服务器，或者是为这一个工作区临时拉起的一台全新云 VM。

本页是总览地图，深入内容放在各个链接页面里。

## 一览

| 模式 | 文件与智能体所在位置 | 机器归谁所有 | 最适合 |
| --- | --- | --- | --- |
| **本地** | 你的桌面 | 你自己 | 日常编码、快速迭代 |
| **SSH 目标** | 一台通过 SSH 连接的远程主机 | 你（或你的团队） | 开发机、GPU 主机、常开的 VPS |
| **远程 Orca 服务器** | 一台运行 Orca 桌面版或 `orca serve` 的机器 | 你（或你的团队） | 常驻的共享运行时、移动端、自动化 |
| **云 VM / 按工作区环境** | 每个工作区一台一次性的 VM / 沙箱 | 你的云账号（自带 provider） | 隔离的、临时的智能体算力 |

Orca **不**出售托管式 VPS。远程模式始终使用你自己掌控的机器和云账号。

## 1. 本地桌面

安装 Orca，打开一个项目，创建工作区。智能体、终端和浏览器都与 UI 跑在同一台机器上。

![本地 Mac 上的侧边栏工作区——每张卡片是一个工作区，各自有自己的智能体和分支。](https://orca.dev/docs/ways-to-run-local-sidebar.png)

本地 Mac 上的侧边栏工作区——每张卡片是一个工作区，各自有自己的智能体和分支。

这是大多数人默认的用法。参见 [你的第一个 3 智能体会话](first-session.md) 和 [工作区（Worktrees）](model/worktrees.md)。

## 2. SSH 目标

把 Orca 指向任意一台 SSH 主机——一台更强的 Mac mini、一台 Linux VPS、一台 GPU 机器，或一个带 SSH 的云沙箱。创建工作区时，在 **Run on** 下选择那台主机。智能体和 `git worktree` 在远端运行；编辑器、diff 和 UI 留在你的笔记本上。

![创建工作区 → Run on——选择 Local 或一台已配置的远程主机（这里是 openclaw，通过 SSH）。](https://orca.dev/docs/ways-to-run-run-on.png)

创建工作区 → Run on——选择 Local 或一台已配置的远程主机（这里是 openclaw，通过 SSH）。

**适合的场景：** 远端已经有你的仓库、工具和凭据，而你想用一台笔记本上的 Orca 驱动多台机器。

**配置概要：**

1. 在 [Settings → SSH](settings.md) 下添加主机。
2. 测试连接（做仓库工作区时，主机上必须能用到 git）。
3. 创建一个工作区，并在 **Run on** 下选择该 SSH 目标。输入框的自动补全会列出就绪的主机；对于已连接但尚未为这个项目配置好的主机，会显示不可选的 **setup-needed** 行。

SSH 工作区可以在 VS Code Remote-SSH 中打开，在 SFTP 允许时下载远端文件夹，即使远端无法编译终端原生模块，也能继续用于文件和 git 操作。首次连接时，Orca 会在主机上搭好自己管理的服务器，所以 Node 版本不对或缺少构建工具都不再会卡住连接。详情见 [SSH 工作区](ssh.md) 以及那份操作指南 [通过 SSH 在远程机器上工作](recipes/remote-worktrees.md)。

## 3. 远程 Orca 服务器

让 Orca 一直跑在一台你自己掌控的机器上——一台旧笔记本、Mac mini、家用服务器、云 VPS 或团队机器。把你的笔记本、浏览器客户端或手机配对到那个运行时。**服务器**拥有项目、工作区、终端和智能体进程；客户端只是 UI。

**适合的场景：**

- 你希望笔记本休眠后智能体仍在继续运行
- 移动端应该重连到同一批会话
- 自动化或后端需要在一台稳定主机上启动会话

**最简单的配置方式：** 在两台电脑上都安装 Orca 和 Tailscale。在服务器上打开 **Settings → Remote Orca Servers → Advertise this app as a server → New Link**，选择它的 Tailscale 地址，然后生成访问链接。在客户端上选择 **Add Server**，粘贴该链接。

对于无图形界面的 Linux 服务器或由服务管理的 VM，可以用 `orca serve` 作为替代方案：

```
orca serve --pairing-address <reachable-tailscale-ip-or-hostname>
```

完整说明：[远程 Orca 服务器](remote-servers.md)。

### SSH 与远程 Orca 服务器

|  | SSH 工作区 | 远程 Orca 服务器 |
| --- | --- | --- |
| 运行时归属 | 笔记本上的 Orca | 远程机器（Orca 桌面版或 `orca serve`） |
| 断开连接 | 智能体继续在主机上运行；笔记本重新挂接 | 完整会话状态保存在服务器上 |
| 多客户端 | 一台笔记本驱动该主机 | 笔记本、Web、移动端和自动化可以共享同一运行时 |
| 典型配置 | 导入 SSH 配置，选择 **Run on** | 共享服务器应用或运行 `orca serve`，然后用 URL 配对 |

## 4. 云 VM（按工作区环境）

每个工作区都可以从仓库中提交的**配方（recipe）**（`orca.yaml` 加生命周期脚本）启动自己的按需环境——云沙箱、VM 或本地 Docker 容器。创建时把它拉起来；配方还定义了挂起、恢复和销毁这些生命周期动作。Orca 只是一层薄封装：provider 账号、镜像和账单都还是你自己的。

在产品 UI 中，这个界面在 [Settings → Experimental](settings.md) 下标记为 **Cloud VM**。配方创建的仍然是按工作区环境。

目前人们接过的 provider 包括 Vercel Sandbox、Fly、Modal、普通 SSH 主机和本地 Docker。连接方式要么是 **Orca 服务器**（配方启动 `orca serve` 并返回配对 URL），要么是 **SSH**（配方返回连接信息，由 Orca 拨号）。

![Settings → Experimental → Cloud VM——启用该技能，然后让一个智能体为仓库配置配方。](https://orca.dev/docs/ways-to-run-per-workspace-env.png)

Settings → Experimental → Cloud VM——启用该技能，然后让一个智能体为仓库配置配方。

**适合的场景：** 你希望每个任务都有干净的隔离环境、可随时丢弃的算力，或者让每个智能体都启动到一套标准环境里。

**配置概要：**

1. 在 [Settings → Experimental](settings.md) 下启用 **Cloud VM**。该面板里有一段简短的 **Create a Cloud VM** 指南，以及配方 / 运行时控制项。
2. 如有需要，安装或更新 Cloud VM / 按工作区环境技能。
3. 在任意工作区里让你的智能体执行：`Use the orca-per-workspace-env skill to set up a per-workspace environment for this repo.`
4. 该技能会依次走过前提条件 → 基础快照 → 智能体认证 → `orca.yaml` 配方 → doctor 校验。
5. 配方出现在 **Recipes** 下之后，创建一个工作区并在 **Run on** 下选择它。

侧边栏会显示由配方驱动的 VM 生命周期状态，包括配置失败和恢复失败。右键工作区可以 **Suspend VM** 或 **Resume VM**；挂起会先让它打开的面板休眠。

只有 `orca.yaml` 的 `environmentRecipes` 条目出现在项目的**主**检出上（而不只是某个功能分支上）时，配方才会出现在创建工作区的选项里。在迭代脚本期间，doctor 和实时开通过程仍然可以在任意分支上运行。

> **自带云（BYO cloud）——不是 Orca 的 VPS**
>
> 云 VM 不会给你一台 Orca 托管的 VPS。provider 由你提供（也由你付费）。Orca 只是运行你的 create / suspend / resume / destroy 脚本，并通过它们打印的配对 URL 或 SSH 信息去连接。

## 如何选择

- **留在本地**：笔记本性能够用，且智能体任务都比较短。
- **SSH**：你已经有 VPS 或开发机，想直接在上面跑智能体，而不想再装第二个 Orca 运行时。
- **远程 Orca 服务器**：你想要一个常开的 Orca 运行时，供移动端、浏览器和自动化使用。
- **云 VM / 按工作区环境**：每个任务都应该拿到一个全新的、由配方定义的沙箱，并随工作区一起销毁。

同一次安装里可以混用多种模式：本地工作区用于快速修改，SSH 用于 GPU 机器，配方用于类似 CI 的隔离。

## 相关

- [SSH 工作区](ssh.md)
- [远程 Orca 服务器](remote-servers.md)
- [工作区（Worktrees）](model/worktrees.md)
- [移动端](mobile.md)
- [设置参考](settings.md)
