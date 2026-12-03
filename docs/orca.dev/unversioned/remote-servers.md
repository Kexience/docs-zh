---
source_url: https://orca.dev/docs/remote-servers
source_hash: sha256:4a9a6fc426f7228b3425e68b710df5165bce94e17c5bded286ec4f5e9ce794d6
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 远程 Orca 服务器

让 Orca 一直跑在另一台电脑上，从你的笔记本连接过去。

远程 Orca 服务器让一台电脑干活，另一台电脑提供 UI。服务器保存项目、工作区、终端、标签页、provider 账号和智能体会话。你的笔记本连接到那个正在运行的 Orca 实例。

最简单的配置方式是两台电脑都装 Orca 桌面应用，通过 [Tailscale](https://tailscale.com/) 互联。这条路径不需要运行 `orca serve`。

> **Beta**
>
> 远程 Orca 服务器处于 beta。请让服务器和客户端都跑在你掌控的私有网络路径上，例如同一个 Tailscale tailnet 或局域网。

## 各自运行什么

```
Client computer · Orca client
  Shows the UI and sends your input
                 │
                 │ private network route
                 ▼
Server computer · Orca server
  Stores repos and worktrees
  Runs terminals and agents
```

在**服务器电脑**上安装并认证 Codex、Claude Code、OpenCode、`git` 以及各 provider 的 CLI。你笔记本上的登录不会自动带到服务器上。

在无图形界面的 `orca serve` 主机上，请从服务器 shell 注册托管的 Claude / Codex 账号（远程客户端会禁用 **Add account**）：

```
orca account add --agent claude
orca account add --agent codex
orca account list
```

没有 Settings UI 时，也可以安装或刷新智能体技能：

```
orca skills install --skill orca-cli --skill orchestration
orca skills update --all
```

## 推荐：桌面应用 + Tailscale

你需要：

- 两台电脑都安装并更新了 Orca
- 两台电脑都安装了 Tailscale
- 两台电脑都登录同一个 tailnet
- 服务器电脑处于唤醒、在线并运行 Orca 的状态

Tailscale 会给服务器一个通常以 `100.` 开头的私有地址。Orca 会把该地址排在其连接地址选择器的第一位。

### 1. 在服务器上创建访问链接

在应该持续运行会话的那台电脑上：

1. 打开 Orca 桌面应用。
2. 打开 **Settings → Remote Orca Servers**。
3. 在 **Advertise this app as a server** 下点击 **New Link**。
4. 在 **Connection address** 处选择 Tailscale 地址。它通常形如 `100.x.y.z`。
5. 点击 **Generate Access Link**。
6. 复制 **Pair another Orca client** 下的链接。

如果看不到 Tailscale 地址，请确认 Tailscale 已连接，然后点击 **Connection address** 旁的刷新按钮。

![在服务器上：选择它的 Tailscale 地址，生成访问链接，并复制打码后的配对 URL。授权之后可以撤销。](https://orca.dev/docs/remote-server-share-desktop.png)

在服务器上：选择它的 Tailscale 地址，生成访问链接，并复制打码后的配对 URL。授权之后可以撤销。

> **妥善保管访问链接**
>
> 配对 URL 能授予对这个 Orca 运行时的访问权限。请像对待密码一样对待它，只发给你打算配对的那台客户端。

### 2. 在你的笔记本上添加服务器

在你打算用作客户端的那台电脑上：

1. 打开 **Settings → Remote Orca Servers**。
2. 点击 **Add Server**。
3. 输入一个能认出来的名字，例如 `Remote Server`。
4. 粘贴来自服务器的访问链接。
5. 点击 **Add Server**。
6. 如果保存的服务器显示 **Disconnected**，点击 **Connect**。

![在客户端上：给服务器命名，粘贴它的访问链接，然后添加。示例中的配对码已打码。](https://orca.dev/docs/remote-server-add-client.png)

在客户端上：给服务器命名，粘贴它的访问链接，然后添加。示例中的配对码已打码。

添加服务器只是保存它，并不会强制把所有新项目都放到它上面。只有当你希望由服务器承载的项目、终端、provider 检查以及浏览器或移动端移交默认使用该服务器时，才打开 **Advanced → Active Server**。

## 使用远程服务器

当服务器显示 **Connected** 后，选中它或它的某个项目，然后照常使用 Orca。终端、智能体进程、文件、工作区和会话状态都放在服务器电脑上。

当多个已配对客户端共享同一台服务器时，侧边栏筛选可以提供 **Hide other-client workspaces**，让本设备只列出它创建的工作区。参见 [工作区 → 侧边栏布局](model/worktrees.md#侧边栏布局)。

也就是说：

- 客户端笔记本休眠或断开时，智能体仍在继续运行；
- 服务器需要具备那些智能体所用的仓库、工具和凭据；
- 服务器必须保持唤醒并连接到 tailnet；
- 重新连接客户端或重新打开 Orca，会回到由服务器拥有的工作区、标签页和可见窗格状态，且不会复制已配对的标签页；已配对服务器的标签页跨桌面端重启保留，而你关闭的标签页保持关闭；
- 宿主应用重启后，已配对的终端会重新接受输入；网络掉线后远程浏览器标签页会回来；`orca serve` 重启后手机仍保留它的终端；
- 在远程主机上创建工作区不会把其他已连接的桌面端拽过去；
- 你在服务器上删除的项目会从每个已配对客户端的侧边栏中消失（不会留下永久的幽灵行）。

## 访问与安全

Orca 会为每个已配对客户端创建独立、可撤销的 token。服务器在 **Shared Server Access** 下列出它们。

- 点击某个授权旁的垃圾桶按钮即可撤销。使用该授权的活动客户端会立即断开。
- 生成另一个链接会替换上一个**未使用**的链接。已经配对的客户端保留各自的授权，直到你撤销它们。
- 在设置允许的前提下，尽量把 Tailscale ACL 或 grants 收窄。
- 不要把 Orca 端口直接转发到公网。优先使用 Tailscale、WireGuard、可信局域网、SSH 转发或经过认证的隧道。
- 不要为另一台电脑选择 `127.0.0.1`。那个地址只在服务器本机上有效。

## 备选方案：`orca serve`

当宿主应当不打开桌面窗口运行时——例如无图形界面的 Linux 服务器或由服务管理的 VM——使用 `orca serve`。对于可以保持登录状态的 MacBook 或台式机，上面的应用内配置更简单。

在服务器上安装 Orca 及其随附的 CLI，然后运行：

```
orca serve --pairing-address <server-tailscale-ip-or-hostname>
```

例如：

```
orca serve --pairing-address 100.64.1.20
```

该命令会：

- 启动 Orca 运行时而不打开桌面窗口；
- 在前台运行，直到你按 `Ctrl-C`；
- 打印绑定的端点和运行时配对 URL；
- 只在决定客户端应拨号的地址时使用 `--pairing-address`。

`orca serve` 默认运行在 Orca 自己的 Node 服务器（orcad）上。如果 orcad 无法在那台电脑上提供服务，Orca 会回退到桌面应用自带的服务器，并打印一行说明原因。打包版 macOS 应用目前总是使用桌面应用的服务器，以便已配对客户端仍能更新它；设置 `ORCA_SERVE_RUNTIME=electron` 可以强制走那条路径。

把打印出来的配对 URL 粘贴到客户端的 **Settings → Remote Orca Servers → Add Server**。

当防火墙、隧道或服务定义要求固定端口时，加上 `--port 6768`：

```
orca serve --port 6768 --pairing-address 100.64.1.20
```

同一时间只使用一种宿主模式。如果 Orca 桌面应用已经在那台电脑上共享服务，不要再为同一套配置启动第二个 `orca serve` 进程。

### 从无头服务器连接移动端

对于 Orca 移动端 App，请申请移动端作用域的二维码和链接：

```
orca serve --pairing-address 100.64.1.20 --mobile-pairing
```

让手机留在同一个 tailnet 上，打开 Orca Mobile，选择 **Pair**，扫描终端里的二维码或粘贴打印出的链接。

### 把 `orca serve` 作为服务

要在服务管理器下保持服务器运行，`orca serve` 可以自我监管，并能安装自己的按用户服务：

```
orca serve service install --port 6768
orca serve service status
orca serve service uninstall
```

`install` 会写入 macOS 上的 LaunchAgent 或 Linux 上的 systemd user unit，为该 profile 运行 `orca serve --supervise --no-pairing`。监管进程会以逐渐延长的延迟重启服务器，而不是在反复失败中死循环，并在更新替换应用时等待。该服务从不把配对链接打印到日志里——请从桌面应用配对客户端，或在服务停止时在终端里运行 `orca serve`。在 Linux 上，除非开启了 lingering（`loginctl enable-linger`），服务会在登出时停止，install 会报告这一点。`status` 说明它是否在运行，`uninstall` 会停止它并移除 unit，同时保留终端守护进程及其会话。这些服务命令在 Windows 上尚不可用。

当已有其他服务管理器或容器负责重启进程时，直接使用 `orca serve --supervise`。

## 桌面应用还是 `orca serve`？

|  | 服务器上的桌面应用 | `orca serve` |
| --- | --- | --- |
| 最适合 | 一台旧笔记本、Mac mini 或台式机 | 无图形界面的 Linux 机器、VM 或托管服务 |
| 配置方式 | 设置和按钮 | 终端命令与服务配置 |
| 服务器窗口 | 打开 | 无 |
| 访问链接 | **New Link → Generate Access Link** | 在终端中打印 |
| 生命周期 | 桌面应用运行期间 | 前台进程或服务运行期间 |

## 远程 Orca 服务器还是 SSH？

当你希望笔记本上的 Orca 拥有运行时、只用另一台机器来跑选定的工作区和终端时，使用 [SSH 工作区](ssh.md)。

当你希望另一台机器拥有完整的 Orca 运行时，并为桌面、浏览器、移动端或自动化客户端保留共享会话时，使用远程 Orca 服务器。

完整对比见 [运行 Orca 的几种方式](ways-to-run.md)。

## 故障排查

### 列表里没有 Tailscale 地址

在服务器上确认 Tailscale 已连接，然后点击 **Connection address** 旁的刷新按钮。两台电脑必须登录同一个 tailnet。Tailscale 的 IPv4 地址通常以 `100.` 开头。

### 服务器显示已断开

确认服务器电脑已唤醒、Orca 仍在运行，且 Tailscale 显示两台设备都在线。如果一台设备无法到达另一台，检查你的 tailnet ACL 或 grants。

如果服务器行报告协议版本不兼容，请把两台电脑上的 Orca 都更新。

### 访问链接发给了错误的人

在服务器上打开 **Settings → Remote Orca Servers → Shared Server Access** 并撤销该授权。为目标客户端生成一个新链接。

### 服务器找不到某个智能体 CLI

在服务器电脑上安装并认证该 CLI。远程会话使用的是服务器的 `PATH`、主目录和凭据——而不是客户端的。

### `orca serve` 公布了错误的地址

停止该命令，并用客户端可达的地址重启：

```
orca serve --pairing-address <reachable-tailscale-ip-or-hostname>
```

不要为远程客户端使用通配地址或 `127.0.0.1`。

## 下一步

- 在 [运行 Orca 的几种方式](ways-to-run.md) 中对比所有运行模式。
- 当你希望笔记本拥有 Orca 运行时时，使用 [SSH 工作区](ssh.md)。
- `orca serve` 的参数和自动化命令见 [Orca CLI 参考](cli/reference.md)。
