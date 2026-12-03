---
source_url: https://zed.dev/docs/ai/sandboxing
source_hash: sha256:0fa0834e9c8b8d8b118c5a7f1516d891aca1953eb3c0a0307963a8307b3a52f1
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 沙箱

你可以用多种方式限制 [Zed 智能体](./zed-agent.md) 能运行哪些操作。一种方式是
[工具权限](./tool-permissions.md)，但当智能体想在终端中运行复杂脚本之类的事情时，
它们的用处有限。

沙箱则使用操作系统特性来强制限制一次工具调用可以访问哪些资源。这 _不_ 依赖智能体
遵循某组特定指令。如果智能体尝试访问被沙箱限制的资源，操作系统会阻止它。更多细节见
[我能多大程度信任沙箱？](#trust)。

[工具权限](./tool-permissions.md) 可以与沙箱配合使用：

- 工具权限限制智能体首先是否有能力执行某些工具操作
- 一旦工具操作真正开始运行，沙箱限制它能做什么

沙箱仅适用于 Zed 智能体。它不会沙箱化 Zed 本身、语言服务器、扩展、任务、你普通的
终端标签页、[外部智能体](./external-agents.md) 或[终端会话](./terminal-threads.md)。

## 受沙箱限制的工具 {#sandboxed-tools}

Zed 智能体沙箱目前适用于 `terminal` 和 `fetch` 工具。

| 工具 | 沙箱限制的内容 |
| ---------- | ----------------------------------------------------------------------------------------------------- |
| `terminal` | 智能体运行的命令的文件系统写入与出站网络访问；Git 元数据受保护。 |
| `fetch` | 可以访问的主机。 |

工具仍受[工具权限](./tool-permissions.md)、[智能体配置档](./agent-profiles.md)
和项目信任约束，但它们目前不在该 OS 沙箱内运行。

## 要求 {#requirements}

沙箱在所有平台上都以某种形式受支持。要对 `terminal` 工具调用进行沙箱化，需要满足：

- 在 Linux 上，`$PATH` 中必须有一个可运行的非 setuid `bwrap` 二进制文件。见[安装 Bubblewrap](#installing-bubblewrap)。
- 在 Windows 上，需要支持进程安全环境（Process Security Environment）的 Windows 11：版本 24H2、25H2 或 26H1 且已安装 2026 年 8 月更新或更新版本，或 26H2 且已安装 2026 年 9 月更新或更新版本。见 [Windows](#windows)。

在 MacOS 上没有额外要求。

`fetch` 工具在任何平台上都没有额外要求。

## 默认访问权限 {#default-access}

默认情况下，受沙箱限制的 Zed 智能体工具操作具有以下限制：

| 访问类型 | 默认行为 |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 文件系统读取 | 终端命令可以读取文件系统的大部分内容，包括受保护的 Git 元数据。 |
| 项目写入 | 终端命令可以写入已打开的项目目录内，受保护的 Git 元数据除外。 |
| Git 元数据 | `.git` 目录以及链接工作树的 Git 元数据在沙箱中保持可读但不可写。 |
| 临时文件 | 终端命令会获得一个可写的临时位置。具体行为因平台而异。 |
| 其他写入 | 对默认可写位置之外的写入会被阻止，除非你批准更宽泛的沙箱请求。 |
| 出站网络 | 网络访问会被阻止，除非你批准特定主机或不受限制的网络沙箱请求。 |
| 本地 IPC 套接字 | 受沙箱限制的命令无法打开 Unix 域套接字（例如连接到桌面会话总线或容器守护进程），否则这些套接字可能被用来在沙箱之外运行命令。 |

## 我能多大程度信任沙箱？ {#trust}

启用沙箱会大幅降低多种攻击的风险。
但它并不能完全消除这些风险。

首先，沙箱依赖操作系统级特性，这些特性可能存在缺陷。
操作系统在安全特性方面历史上有过缺陷。而且尽管我们做了充分测试，Zed 的实现中也可能
存在缺陷。这些缺陷可能导致提权——例如，允许智能体写入它本应只有读取权限的文件。

沙箱也只施加用户所请求的限制。如果智能体请求对你主目录的写入权限，沙箱不会（也不
应该！）阻止智能体向 `$HOME/.ssh` 中添加恶意密钥。

请谨慎授予智能体权限。你可以随时把鼠标悬停在会话右上角的挂锁图标上，查看沙箱状态。
如果智能体请求了过于宽泛的权限，请拒绝，并要求它使用更小的授权。智能体在请求提权时
必须提供一个 `reason`，该内容会显示在提示中。请阅读它，并在批准前判断是否合理。

此外，沙箱**仅**限制 Zed 智能体中 `terminal` 和 `fetch` 工具能做什么。
它对 Zed 的其他部分**没有影响**，包括：

- 语言服务器
- 内置 git 客户端
- 普通终端
- 以及更多……

即使启用了沙箱，你也应保持警惕。恶意或不守规矩的智能体可能利用这些侧信道来提权。例如：

- 智能体可能向你的代码库中添加恶意的 Rust 过程宏，它会被 `rust-analyzer` **在沙箱之外**自动执行。
- 智能体可能修改 `Makefile` 以注入恶意脚本，当你下次在内置终端中运行 `make` 时，该脚本会**在沙箱之外**执行。
- 智能体无法写入你仓库受保护的 `.git` 目录，但它可以在你的项目下创建一个子模块，其 Git 元数据（包括 `core.fsmonitor` 之类的配置）完全由它控制。当你随后在普通终端中运行 Git 命令时，这些元数据可能**在沙箱之外**被执行。你的 shell 提示符甚至可能在每次渲染时都执行 Git 命令！

你可以采取一些措施来缓解这些问题。例如：

- 禁用会执行项目中用户自定义代码的语言服务器（例如 Rust 过程宏）。
- 使用不执行仓库定义程序的 shell 提示符来报告 Git 状态。
- 在运行 `git commit` 之前审查差异

但这些都不会改变一个基本原则：**沙箱不能替代良好的安全实践**。它是纵深防御策略中的一层。

Zed 的默认配置档力求在安全与便利之间取得平衡，但我们鼓励你根据自己的安全需求和
风险状况来调整设置。被禁用的沙箱并不是很有效的沙箱。

## 批准提示 {#approval-prompts}

当智能体需要默认沙箱之外的访问权限时，Zed 会在工具操作运行之前显示沙箱批准提示。
根据工具请求的内容，提示可能会要求你允许：

- 访问特定主机的网络，例如 `github.com` 或 `*.npmjs.org`
- 访问任意主机的网络
- 写入特定的文件系统路径
- 不受限制的文件系统写入，受保护的 Git 元数据除外
- 在沙箱之外运行终端命令

你可以按以下范围授予沙箱请求：

- 一次工具操作
- 当前会话的其余部分
- 始终

对会话其余部分的批准仅对该会话有效。以“始终”授予的批准会保存在
`settings.json` 的 `agent.sandbox_permissions` 下。

## 持久沙箱权限 {#persistent-sandbox-permissions}

如果你希望预先批准常见的沙箱请求，请把持久权限添加到设置文件：

```json 
{
  "agent": {
    "sandbox_permissions": {
      "network_hosts": ["github.com", "*.npmjs.org"],
      "write_paths": ["/Users/you/.cache/my-tool"]
    }
  }
}
```

可用的选项有：

| 设置项 | 说明 |
| -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `network_hosts` | 受沙箱限制的工具可以无需提示即可访问的主机。条目可以是精确主机名或以 `*.` 开头的通配符。 |
| `allow_all_hosts` | 允许受沙箱限制的工具无需提示即可访问任意主机。 |
| `write_paths` | 受沙箱限制的终端命令可以无需提示即可写入的目录子树。路径为绝对路径。 |
| `allow_fs_write_all` | 允许受沙箱限制的终端命令无需提示即可写入除受保护 Git 元数据之外的任意位置。 |
| `allow_unsandboxed` | 完全关闭 Zed 智能体终端命令的沙箱。fetch 工具将不受限制。 |

优先使用窄范围的授权（如特定主机或写入路径），而不是 `allow_all_hosts`、`allow_fs_write_all` 或
`allow_unsandboxed`。

## Git 元数据 {#git-metadata}

终端命令处于沙箱中时，Git 元数据的写入不可授权。这包括对 `.git` 目录、
链接工作树元数据、refs、索引、钩子、本地 Git 配置以及其他由 Git 控制的元数据文件的写入。
批准某个特定可写路径或 `allow_fs_write_all` 并不会使 Git 元数据变为可写。

## 平台支持 {#platform-support}

沙箱在每个平台上使用不同的操作系统机制。面向用户的提示相似，但
执行细节不同。

### macOS {#macos}

在 macOS 上，Zed 通过 `sandbox-exec` 使用 Apple 的 Seatbelt 沙箱。

受沙箱限制的终端命令：

- 可以读取文件系统
- 可以写入已打开的项目目录内，受保护的 Git 元数据除外
- 可以写入通过 `$TMPDIR`、`$TMP` 和 `$TEMP` 暴露的每会话临时目录
- 可以读取受保护的 Git 元数据
- 不能写入受保护的 Git 元数据，即使你批准了更宽泛的写入权限
- 不能写入其他位置，除非你批准额外的路径或更宽泛的写入权限
- 不能访问网络，除非你批准网络访问
- 只能访问开发工具所需的 macOS 系统（Mach）服务白名单；可能被滥用来逃逸沙箱（LaunchServices 和 launchd，它们可以在沙箱之外启动进程）、读取剪贴板（粘贴板）或捕获音频的服务不可访问

在 macOS 上批准网络访问时，Zed 使用 HTTP/HTTPS 代理，以便访问可以限制在已批准的主机上。
不遵循代理环境变量的工具（例如 SSH、FTP 和原始套接字客户端）即使批准了特定主机的网络访问也可能无法工作。
对于需要网络的终端命令，尽可能优先使用 HTTPS URL 而不是 SSH URL。

### Linux {#linux}

在 Linux 上，Zed 使用 [Bubblewrap][bubblewrap]（`bwrap`）进行沙箱化。

Zed 只使用非 setuid 的 `bwrap` 二进制文件。它的沙箱完全建立在无特权的用户命名空间上，因此
setuid-root 的 `bwrap` 不会提供额外功能，而运行它意味着用部分源自模型影响输入的参数
执行 root 特权设置。如果你 `PATH` 上找到的唯一 `bwrap` 是 setuid-root 的，Zed 会拒绝运行它；
请安装非 setuid 的 Bubblewrap 以启用沙箱。

受沙箱限制的终端命令：

- 可以读取文件系统，包括受保护 Git 元数据的内容
- 可以写入已打开的项目目录内，受保护的 Git 元数据除外
- 可以写入 `/tmp`，它由一个全新的临时文件系统支撑，并在终端工具调用之间被清空（当你批准不受限制的文件系统写入时，`/tmp` 反而是你真实的宿主机 `/tmp`，而不是全新的临时文件系统）
- 不能写入受保护的 Git 元数据
- 不能写入其他位置，除非你批准额外的路径或更宽泛的写入权限
- 不能访问网络，除非你批准网络访问

在 Linux 上批准特定主机的网络访问时，Zed 使用 HTTP/HTTPS 代理，以便访问可以限制在已批准的
主机上。不遵循代理环境变量的工具（例如 SSH、FTP 和原始套接字客户端）即使批准了特定主机的网络访问
也可能无法工作。

如果 Bubblewrap 不可用或无法在当前环境中创建沙箱，Zed 可能在没有 OS
沙箱的情况下运行命令，并在工具输出中显示警告。

> **警告**：在 Linux 和 Windows 上，对文件系统对象的限制是在 _沙箱创建时_
> 确定的。除其他影响外，这意味着被授予对非 Git 仓库目录 `/foo` 访问权限的
> 智能体可以创建 `/foo/.git`。关于这一点的含义，见[我能多大程度信任沙箱？](#trust)。

#### 安装 Bubblewrap {#installing-bubblewrap}

Zed 需要你的 `$PATH` 上有一个可运行的非 setuid `bwrap` 二进制文件。从你的发行版包管理器
安装 `bubblewrap` 通常就够了。

你可以用以下命令测试它是否工作：

```sh
bwrap --ro-bind / / -- echo "working"
```

这里的“非 setuid”指的是 [setuid 位][setuid bit]。历史上，
bubblewrap 同时提供 setuid 和非 setuid 二进制文件。出于安全考虑，setuid 二进制文件
正在被淘汰，因此 Zed 的沙箱 _会显式拒绝 setuid 的 `bwrap` 二进制文件_。

##### Ubuntu 专属要求 {#installing-bubblewrap-ubuntu}

Bubblewrap 依赖称为“命名空间”的 Linux 内核特性。许多系统上的无特权
用户可以创建命名空间，但历史上该特性曾被用于各种攻击。

为此，在 Ubuntu 23.10 中，Canonical [添加了一项安全
措施][ubuntu blog]，限制无特权用户命名空间。这些
限制由 AppArmor 强制执行。

因此，你在安装 bubblewrap 之后可能还需要为它安装一个 AppArmor 配置档。这是一个配置文件，
它让 bubblewrap 能够无需 `sudo` 就创建命名空间。

```sh
sudo apt install bubblewrap

# On Ubuntu 25.04 and later, `apparmor` ships with a profile for bubblewrap by default.
# Make sure you're up-to-date
sudo apt install --only-upgrade apparmor

# On older versions, manually install the profile
sudo apt update
sudo apt install apparmor-profiles apparmor-utils
sudo install -m 0644 \
  /usr/share/apparmor/extra-profiles/bwrap-userns-restrict \
  /etc/apparmor.d/bwrap-userns-restrict
sudo apparmor_parser -r /etc/apparmor.d/bwrap-userns-restrict
```

### Windows {#windows}

在 Windows 上，Zed 在 Windows AppContainer 中运行受沙箱限制的终端命令。
不支持 Windows 10；见[要求](#requirements)。如果无法创建沙箱，Zed 会询问是否在
没有沙箱的情况下运行该命令。

受沙箱限制的终端命令：

- 在 PowerShell 而不是 Git Bash 中运行，你批准在非沙箱中运行的命令也是如此
- 可以读取本地驱动器上的文件系统
- 可以写入已打开的项目目录内，受保护的 Git 元数据除外
- 可以写入通过 `%TEMP%` 和 `%TMP%` 暴露的每条命令临时目录，命令结束时该目录会被删除
- 可以读取受保护的 Git 元数据
- 不能写入受保护的 Git 元数据，即使你批准了更宽泛的写入权限
- 不能写入其他位置，除非你批准额外的路径或更宽泛的写入权限
- 不能访问网络，除非你批准网络访问

在 Windows 上批准特定主机的网络访问时，Zed 使用 HTTP/HTTPS 代理，以便访问可以限制在
已批准的主机上。该代理通过代理环境变量以及作为命令的 WinHTTP 代理来设置。两者都不遵循的工具
可能需要显式配置代理。

有些程序尚不兼容 AppContainer，必须在没有沙箱的情况下运行。

## 选择批准什么 {#choosing-what-to-approve}

在审查沙箱提示时，优先选择能让任务继续的最窄权限：

- 当目标已知时，批准特定主机而不是所有主机
- 批准特定的写入路径而不是不受限制的文件系统写入
- 仅在命令无法在沙箱内工作时才批准非沙箱执行
- 对不熟悉的命令使用一次性批准
- 只对你预期会复用的访问使用会话级或始终批准

如果某条命令因为沙箱阻止访问而失败，在批准更宽泛的请求之前先问智能体为什么需要该访问。

[bubblewrap]: https://github.com/containers/bubblewrap
[setuid bit]: https://en.wikipedia.org/wiki/Setuid
[ubuntu blog]: https://ubuntu.com/blog/ubuntu-23-10-restricted-unprivileged-user-namespaces
