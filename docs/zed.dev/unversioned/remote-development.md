---
source_url: https://zed.dev/docs/remote-development
source_hash: sha256:bb7f2febd3633082e5120b3dd7c09863dc3d45a6ff60c48e01a457fe0de62f90
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 远程开发

远程开发让你在本地运行 Zed，同时编辑远程服务器上的代码。UI 运行在你的机器上，因此始终响应流畅；而语言服务器、任务和终端运行在服务器上。

在日常工作中，把远程开发与[任务](./tasks.md)、[终端](./terminal.md)和[调试器](./debugger.md)配合使用。

## 概览

远程开发需要两台计算机：运行 Zed UI 的本地机器，以及运行 Zed 无头服务器的远程服务器。两者通过 SSH 通信，因此你需要能够从本地机器 SSH 登录到远程服务器才能使用此功能。

![Zed 远程开发的架构概览](https://zed.dev/img/remote-development/diagram.png)

在本地机器上，Zed 运行其 UI、与语言模型通信、使用 Tree-sitter 解析代码并做语法高亮，同时保存未保存的改动和最近项目。源代码、语言服务器、任务和终端全部运行在远程服务器上。远程会话中[AI 功能](ai/overview.md)同样可用，包括智能体面板和行内助手。

> **注意：** 远程开发的原始版本通过 Zed 的服务器转发流量。自 Zed v0.157 起，你不能再使用该模式。

## 设置

1. 下载并安装最新的 [Zed](https://zed.dev/releases)。你需要至少 Zed v0.159。
1. 使用 <kbd class="keybinding">ctrl-cmd-shift-o&#124;alt-ctrl-shift-o</kbd> 打开 "Remote Projects" 对话框。
1. 点击 "Connect New Server"，输入你用来 SSH 登录该服务器的命令。可传入的选项见[支持的 SSH 选项](#supported-ssh-options)。
1. 本地机器会使用 `PATH` 中的 `ssh` 二进制尝试连接远程服务器。连接成功后，Zed 会在远程主机上下载并启动服务器。
1. Zed 服务器启动后，系统会提示你选择要在远程服务器上打开的路径。
   > **注意：** Zed 目前对打开超大目录（例如可能包含超过 100,000 个文件的 `/` 或 `~`）处理得并不好。我们正在改进这一点，同时建议只打开具体项目，或超大单体仓库的子文件夹。

对于不需要任何 SSH 参数的简单场景，你可以运行 `zed ssh://[<user>@]<host>[:<port>]/<path>` 直接打开远程文件夹/文件。CLI 也接受 scp 风格的 `zed ssh://[<user>@]<host>:~/project` 或 `zed ssh://[<user>@]<host>:/absolute/path`。如果你想热链接到 SSH 项目，请使用如下格式的链接：`zed://ssh/[<user>@]<host>[:<port>]/<path>`。

## 支持的平台

远程机器必须能够运行 Zed 的服务器。以下平台应该可用，但请注意我们并未对每个 Linux 发行版都做过详尽测试：

- macOS 12.0 (Monterey) 或更高版本（Intel 或 Apple Silicon）
- Linux（x86_64 或 arm64，我们尚不支持 32 位平台）
- Windows（x86_64 或 arm64）

## 配置

远程服务器列表保存在你的设置文件 <kbd class="keybinding">cmd-,&#124;ctrl-,</kbd> 中。你可以用 Remote Projects 对话框 <kbd class="keybinding">ctrl-cmd-shift-o&#124;alt-ctrl-shift-o</kbd> 编辑该列表，这样做更稳妥——例如它会在写入设置文件之前检查连接能否建立。

```json 
{
  "ssh_connections": [
    {
      "host": "192.168.1.10",
      "projects": [{ "paths": ["~/code/zed/zed"] }]
    }
  ]
}
```

Zed 会调用你 `PATH` 中的 `ssh`，因此它会继承你在 `~/.ssh/config` 中为该主机配置的任何内容。话虽如此，如果你需要覆盖某些内容，可以在每个连接上配置以下附加选项：

```json 
{
  "ssh_connections": [
    {
      "host": "192.168.1.10",
      "projects": [{ "paths": ["~/code/zed/zed"] }],
      // any argument to pass to the ssh master process
      "args": ["-i", "~/.ssh/work_id_file"],
      "port": 22, // defaults to 22
      // defaults to your username on your local machine
      "username": "me"
    }
  ]
}
```

每个连接还有两个 Zed 特有的选项：`upload_binary_over_ssh` 和 `nickname`：

```json 
{
  "ssh_connections": [
    {
      "host": "192.168.1.10",
      "projects": [{ "paths": ["~/code/zed/zed"] }],
      // by default Zed will download the server binary from the internet on the remote.
      // When this is true, it'll be downloaded to your laptop and uploaded over SSH.
      // This is useful when your remote server has restricted internet access.
      "upload_binary_over_ssh": true,
      // Shown in the Zed UI to help distinguish multiple hosts.
      "nickname": "lil-linux"
    }
  ]
}
```

如果你通过命令行执行 `zed ssh://192.168.1.10/~/.vimrc` 来连接某个主机，那么额外选项会从你的设置文件中读取：找出第一个与命令行 URL 的 host/username/port 匹配的连接。

此外值得注意的是，虽然你可以在命令行 `zed ssh://user:password@host/~` 中传入 password，但我们不支持把 password 写入设置文件。如果你要反复连接同一台主机，应配置基于密钥的认证。

## Windows 上的远程开发（SSH）

Windows 上的 Zed 支持 SSH 远程连接，并会在需要时提示输入凭据。

如果你遇到认证问题，请确认 SSH 密钥代理正在运行（例如 ssh-agent 或你的 Git 客户端的代理），并确认 ssh.exe 在 PATH 上。

### Windows 上 SSH 的故障排查

当系统提示输入凭据时，请使用图形化 askpass 对话框。如果它没有出现，请检查凭据管理器冲突，并确认 GUI 提示没有被终端阻止。

## WSL 支持

在 Windows 上，Zed 原生支持打开 WSL 内的文件夹。

### 在 WSL 中打开本地文件夹

要在 WSL 容器内打开本地文件夹，请使用 <code class="hljs">projects: open folder in wsl</code> 操作，并选择你想打开的文件夹。随后会列出可用的 WSL 发行版，供你选择用哪一个打开该文件夹。

### 打开已在 WSL 中的文件夹

要打开已经位于 WSL 容器内的文件夹，请使用 <code class="hljs">projects: open wsl</code> 操作并选择该 WSL 发行版。该发行版会被添加到 `Remote Projects` 窗口，你可以在那里打开该文件夹。

## 端口转发

如果你希望从本地机器连接远程服务器上的端口，可以在设置文件中配置端口转发。这在开发网站时特别有用，这样你工作时就能在浏览器里加载站点。

```json 
{
  "ssh_connections": [
    {
      "host": "192.168.1.10",
      "port_forwards": [{ "local_port": 8080, "remote_port": 80 }]
    }
  ]
}
```

这会把本地机器发往 `localhost:8080` 的请求转发到远程机器的 80 端口。底层使用的是 ssh 的 `-L` 参数。

默认情况下这些端口绑定在 localhost 上，因此与你的开发机器处于同一网络的其他计算机无法访问它们。你可以设置 local_host 来绑定不同的网络接口，例如 0.0.0.0 会绑定到所有本地接口。

```json 
{
  "ssh_connections": [
    {
      "host": "192.168.1.10",
      "port_forwards": [
        {
          "local_port": 8080,
          "remote_port": 80,
          "local_host": "0.0.0.0"
        }
      ]
    }
  ]
}
```

这些端口在远程主机上也默认绑定到 `localhost` 接口。如果你需要更改，还可以设置远程主机：

```json 
{
  "ssh_connections": [
    {
      "host": "192.168.1.10",
      "port_forwards": [
        {
          "local_port": 8080,
          "remote_port": 80,
          "remote_host": "docker-host"
        }
      ]
    }
  ]
}
```

## Zed 设置

打开远程项目时，有三处相关的设置位置：

- 本地机器上的本地 Zed 设置（macOS 在 `~/.zed/settings.json`，Linux 在 `~/.config/zed/settings.json`）。
- 远程服务器上的服务器 Zed 设置（同一位置）。
- 项目设置（位于项目的 `.zed/settings.json` 或 `.editorconfig`）。

本地 Zed 和服务器 Zed 都会读取受支持的项目设置。Zed 会把你的本地用户设置转发到服务器，在服务器上服务器设置会覆盖它们。

Git 自动获取运行在服务器上，并把更新后的分支信息发送到本地 Zed 窗口。可在用户设置或服务器设置中启用 `git.auto_fetch`。Git 设置不会从项目的 `.zed/settings.json` 文件读取。配置方式与凭据要求见[自动获取](reference/all-settings.md#auto-fetch)。

该用哪个设置文件取决于你想做的设置类型：

- 项目设置应用于影响项目的内容：缩进设置、使用哪个格式化程序 / 语言服务器等。
- 服务器设置应用于影响服务器的内容：语言服务器的路径、代理设置等。
- 本地设置应用于影响 UI 的内容：字体大小等。

此外，你在本地安装的任何扩展都会传播到远程服务器。这意味着语言服务器等都能正确运行。

## 代理配置

远程服务器不会使用你本地机器的代理配置，因为两者可能处于不同的网络策略之下。如果你的远程服务器需要代理才能访问互联网，你必须在远程服务器本身上配置它。

大多数情况下，远程服务器已经配置了代理环境变量。Zed 在下载语言服务器、与 LLM 模型通信等场景会自动使用它们。

如有需要，你可以在服务器的 shell 配置中设置这些环境变量（例如 `~/.bashrc`）：

```bash
export http_proxy="http://proxy.example.com:8080"
export https_proxy="http://proxy.example.com:8080"
export no_proxy="localhost,127.0.0.1"
```

或者，你也可以在远程机器的 `~/.config/zed/settings.json`（Linux）或 `~/.zed/settings.json`（macOS）中配置代理：

```json
{
  "proxy": "http://proxy.example.com:8080"
}
```

支持的代理类型和附加配置选项见[代理文档](reference/all-settings.md#network-proxy)。

## 初始化远程服务器

提供 SSH 选项后，Zed 会在本地机器上调用 `ssh`，用你提供的选项创建一个 ControlMaster 连接。

SSH 需要的任何提示都会显示在 UI 中，因此你可以验证主机密钥、输入密钥密码等。

主连接建立后，Zed 会检查远程 `~/.zed_server` 中是否存在服务器二进制，以及其版本是否与你正在使用的 Zed 当前版本匹配。

如果它不存在或版本不匹配，Zed 会尝试下载最新版本。默认情况下它会直接从 `https://zed.dev` 下载；但如果你在设置中为该服务器设置了：`{"upload_binary_over_ssh":true}`，它会先把二进制下载到本地机器，再上传到远程服务器。

如果你愿意，也可以自己维护服务器二进制。你可以从 [GitHub](https://github.com/zed-industries/zed/releases) 下载我们预构建的版本，或者[自行构建](./development.md)：

```bash
cargo build --release --package remote_server
llvm-objcopy --strip-debug target/release/remote-server
```

剥离调试符号与 [`script/bundle-linux`](https://github.com/zed-industries/zed/blob/main/script/bundle-linux) 中的打包步骤一致，能让二进制的体积更接近 Zed 预构建下载的大小。优先使用 `llvm-objcopy`，因为 GNU `objcopy` 可能无法理解较新 LLVM 生成的 CREL 段。

官方 Linux 发布版构建的是 musl/静态 remote server。如果你需要这样的版本，请遵循 [`script/bundle-linux`](https://github.com/zed-industries/zed/blob/main/script/bundle-linux) 中当前的目标与标志；对于 x86-64 Linux，大概是这样：

```bash
RUSTFLAGS="-C target-feature=+crt-static" cargo build --release --package remote_server --target x86_64-unknown-linux-musl
llvm-objcopy --strip-debug target/x86_64-unknown-linux-musl/release/remote-server
```

如果这样做，你必须把它上传到服务器上的 `~/.zed_server/zed-remote-server-{RELEASE_CHANNEL}-{VERSION}`，例如 `~/.zed_server/zed-remote-server-stable-0.217.3+stable.105.80433cb239e868271457ac376673a5f75bc4adb1`。该版本必须与你正在使用的 Zed 本身的版本完全一致。

## 维护 SSH 连接

服务器初始化完成后，Zed 会创建新的 SSH 连接（复用已有的 ControlMaster）来运行远程开发服务器。

每个连接都会尝试以代理模式运行开发服务器。该模式会在守护进程未运行时启动它，在已运行时重新连接它。这样一来，当你的连接断开并重启后，你可以不中断地继续工作。

如果重连失败，该守护进程不会被复用。话虽如此，未保存的改动默认会持久化在本地，因此你不会丢失工作。你随时可以在之后重新连接该项目，Zed 会恢复未保存的改动。

如果你正被连接问题困扰，可以在 Zed 日志 `cmd-shift-p Open Log` 中看到更多信息。如果你看到意外情况，请提交 [GitHub issue](https://github.com/zed-industries/zed/issues/new)，或在 [Discord](https://zed.dev/community-links) 的 #support 论坛中求助。

## 支持的 SSH 选项

底层上，Zed 调用 `ssh` 二进制来连接远程服务器。我们为每个项目创建一个 SSH 控制主连接，然后用它为 Zed 协议本身、你打开的任何终端以及你运行的任务多路复用 SSH 连接。我们会从你的 SSH 配置文件读取设置，但如果你想给 SSH 控制主连接指定附加选项，可以配置 Zed 来设置它们。

在 "Connect New Server" 对话框中输入时，你可以使用 bash 风格的引号来传入包含空格的选项。创建服务器后，它会被添加到设置文件的 `"ssh_connections": []` 数组中。你可以直接编辑设置文件来修改 SSH 连接。

支持的选项：

- `-p` / `-l` - 等同于在主机字符串中传入端口和用户名。
- `-L` / `-R` 用于端口转发
- `-i` - 使用指定的密钥文件
- `-o` - 设置自定义选项
- `-J` / `-w` - 为 SSH 连接使用代理
- `-F` 用于指定 `ssh_config`
- 还有…… `-4`、`-6`、`-A`、`-B`、`-C`、`-D`、`-I`、`-K`、`-P`、`-X`、`-Y`、`-a`、`-b`、`-c`、`-i`、`-k`、`-l`、`-m`、`-o`、`-p`、`-w`、`-x`、`-y`

请注意我们有意禁用了一些选项（例如 `-t` 或 `-T`），这些会由 Zed 为你设置。

## 已知限制

- 你无法通过在远程终端中输入 `zed` 命令来打开文件。

## 另见

- [运行与测试](./running-testing.md)：在远程工作时运行任务、终端命令和调试器会话。
- [Git 工作树](./git.md#git-worktrees)：创建并在链接的 Git 工作树之间切换。当远程连接处于活动状态时，Zed 在远程项目中支持工作树选择器。
- [配置 Zed](https://zed.dev/docs/configuring-zed)：管理共享设置与项目设置，包括 `.zed/settings.json`。
- [智能体面板](ai/agent-panel.md)：在远程项目中使用 AI 工作流。
- [zed.dev 上的远程开发](https://zed.dev/remote-development)：产品概览与发布更新。
