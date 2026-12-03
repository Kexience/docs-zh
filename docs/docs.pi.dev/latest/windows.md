---
source_url: https://docs.pi.dev/latest/windows
source_hash: sha256:65433b9fe5bb3186e8bd469c4e599d03cffdf4ec4f5534ad19cb972f5d4f3070
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 在 Windows 上运行 Pi [#run-pi-on-windows]

Pi 可以作为原生 Windows 进程运行，也可以运行在 Windows Subsystem for Linux（WSL）中。原生 Windows 默认使用 Git Bash 执行 Bash 命令，并可选择把 PowerShell 暴露给模型。WSL 中的 Pi 使用 Linux 环境及其 Bash 安装。

按主[快速入门](quickstart.md)安装并认证 Pi。本页用于选择和配置它的命令环境。

## 选择原生 Windows 还是 WSL [#choose-native-windows-or-wsl]

| 环境 | 命令环境 | 适用场景 |
|---|---|---|
| 原生 Windows + Git Bash | 内置 `bash` 工具和 `!` 命令使用 Git Bash | 你的文件和开发工具主要在 Windows 上 |
| 原生 Windows + `powershell` 工具 | 模型工具调用使用 PowerShell；`!` 命令仍可用 Bash | 任务依赖 PowerShell 模块或 Windows 原生命令 |
| WSL | 所选 WSL 发行版内的 Linux Bash 和工具 | 你的文件和工具链已在 Linux 或 WSL 中 |

## 在原生 Windows 上使用 Git Bash [#use-git-bash-on-native-windows]

对大多数原生 Windows 用户，安装 [Git for Windows](https://git-scm.com/download/win) 即可。

Pi 按以下顺序解析 Bash：

1. `~/.pi/agent/settings.json` 中的 `shellPath`
2. `%ProgramFiles%\Git\bin\bash.exe` 处的 Git Bash
3. `%ProgramFiles(x86)%\Git\bin\bash.exe` 处的 Git Bash
4. `PATH` 上 `git.exe` 所属 Git for Windows 安装的 Git Bash，无论安装在哪里（Git 2.47 或更新版本）
5. `PATH` 上的 `bash.exe`，包括 Cygwin、MSYS2 或旧版 WSL Bash

启动 Pi 并输入下面的命令验证 shell：

```text
!printf 'Bash is working\n'
```

如果 Pi 找不到 Bash，它会报告检查过的位置。请安装 Git for Windows、把另一个 Bash 可执行文件放进 `PATH`，或配置 `shellPath`。

## 让模型使用 PowerShell [#let-the-model-use-powershell]

可选的 `powershell` 工具优先通过 `pwsh.exe` 运行命令，回退到 Windows PowerShell。它以 `-NoProfile -NonInteractive -ExecutionPolicy Bypass` 启动 PowerShell。管理员强制的执行策略仍可能优先。

PowerShell 的查找按以下顺序检查这些位置：

1. `PATH` 上的 `pwsh.exe`
2. `%ProgramFiles%\PowerShell\7\pwsh.exe`
3. `PATH` 上的 `powershell.exe`
4. `%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`

要用 `powershell` 替换面向模型的 `bash` 工具，请把下面内容加入 `~/.pi/agent/settings.json`：

```json
{
  "defaultTools": ["read", "powershell", "edit", "write"]
}
```

`["-bash", "+powershell"]` 效果相同，同时保留你配置的其他默认工具。

重启 Pi，然后让它执行一条无害的 PowerShell 命令。编辑器的 `!` 和 `!!` 命令仍使用 Bash。`powershell` 工具仅在 Pi 作为原生 Windows 进程运行时可用。

其他工具组合见[设置](settings.md#tools)。

## WSL [#wsl]

Windows 上的 WSL 路径转换和 WSL 中额外的 Git 分支轮询只识别 `/mnt/<drive>`，不识别自定义挂载根。

当从 Windows 使用旧版 WSL `bash.exe` 启动器时，Pi 通过 stdin 发送命令，以避免命令行的引号问题。

## 使用自定义 Bash 可执行文件 [#use-a-custom-bash-executable]

当 Bash 安装在 Pi 无法自动发现的位置时，请设置 `shellPath`：

```json
{
  "shellPath": "C:\\cygwin64\\bin\\bash.exe"
}
```

JSON 使用反斜杠表示转义序列。用反斜杠书写 Windows 路径时，每个反斜杠要写两次，如上所示。

命令前缀、别名以及完整的 shell 解析行为见[配置 shell 命令](shell-aliases.md)。

## 选择终端 [#choose-a-terminal]

Windows 终端通过控制台宿主（conhost）运行 Pi。有些终端自带较新的副本，另一些使用 Windows 内置的旧版本，后者存在影响 Pi 的缺陷。

我们推荐 [Windows Terminal](https://aka.ms/terminal)。它始终附带最新的 conhost，Pi 在它上面测试最充分。

最后更新：2026 年 10 月。

| 终端 | Conhost | 状态 |
|---|---|---|
| [Windows Terminal](https://aka.ms/terminal) | 自带，当前版本 | 推荐 |
| [VS Code](https://code.visualstudio.com)、[Tabby](https://tabby.sh)、[WezTerm](https://wezterm.org) nightly | 自带，当前版本 | 可用 |
| [Alacritty](https://alacritty.org) | 使用内置版本，除非把 Windows Terminal 的 `conpty.dll` 和 `OpenConsole.exe` 放在 `alacritty.exe` 旁边 | 仅在具备这些文件时可用 |
| WezTerm 20240203 及更早 | 自带，旧版本 | [已知问题](#known-issues) |
| 经典控制台（`cmd.exe` 或未用 Windows Terminal 的 PowerShell）、mintty（Git Bash）、ConEmu、Cmder、[Hyper](https://hyper.is)、Windows OpenSSH | 内置 | [已知问题](#known-issues) |

## 配置 Windows Terminal [#configure-windows-terminal]

Windows Terminal 会保留或改写部分带修饰键的按键。配置 `Shift+Enter` 和 `Alt+Enter` 见 [Windows Terminal](terminal-setup.md#windows-terminal)，Pi 的 Windows 与 WSL 默认快捷键见[快捷键](keybindings.md)。

## 已知问题 [#known-issues]

这些问题来自 conhost。微软已在其源码中修复，但尚未说明内置 conhost 何时会获得这些修复。

| 问题 | 影响 | 解决办法 |
|---|---|---|
| 从全屏切换到常规模式，或在全屏下按 `Ctrl+G`，会导致会话崩溃（[#9186](https://github.com/earendil-works/pi/issues/9186)、[microsoft/terminal#17515](https://github.com/microsoft/terminal/issues/17515)） | 内置 conhost | 使用带当前 conhost 的终端，或以 `--tui-mode regular` 启动 Pi |
| 提示符中出现 `;0;rgb:0000/0000/0000` 之类的文本，且 BEL 会打开外部编辑器（[#10256](https://github.com/earendil-works/pi/issues/10256)） | 位于其他终端之后的内置 conhost：mintty、Windows OpenSSH | 使用带当前 conhost 的终端 |
| 提示符中出现 `79` 或 `55` 之类的碎片（[#10717](https://github.com/earendil-works/pi/issues/10717)） | WezTerm 20240203 | 使用 WezTerm nightly |
| 常规模式下每次按键都会在新行重绘输入行（[#6300](https://github.com/earendil-works/pi/issues/6300)） | 内置 conhost、经典控制台 | 使用全屏模式（默认），或带当前 conhost 的终端 |
