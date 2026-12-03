---
source_url: https://docs.pi.dev/latest/shell-aliases
source_hash: sha256:1c848606206e42fdc603d0d3f0bbba19919bd88b2ed5df4242b3c2ff562882e6
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 配置 shell 命令 [#configure-shell-commands]

Pi 为每条 Bash 命令启动一个独立的非交互式 shell 进程。非交互式 Bash 默认不展开别名，通常也不会加载与交互式终端相同的启动文件。

用 `shellPath` 选择 Bash 可执行文件，用 `shellCommandPrefix` 在每条命令前运行初始化。

## 了解 Pi 使用哪个 shell [#understand-which-shell-pi-uses]

| 命令来源 | Shell |
|---|---|
| 模型调用内置 `bash` 工具 | Pi 解析出的 Bash 可执行文件 |
| 你输入 `!command` 或 `!!command` | 同一个解析出的 Bash 可执行文件 |
| 模型调用可选的 `powershell` 工具 | PowerShell 7（`pwsh.exe`）或 Windows PowerShell |
| 扩展提供或替换 shell 工具 | 由该扩展实现的操作 |

Pi 通常以 `bash -c` 调用 Bash。在 Unix 系统上，依次使用 `/bin/bash`、`PATH` 上的 `bash`，最后在 Bash 不可用时使用 `sh`。原生 Windows 先检查配置的路径，然后检查 Program Files 下的 Git Bash，再检查 `PATH` 上 `git.exe` 对应的 Git Bash，最后检查 `PATH` 上的 `bash.exe`。

## 选择 Bash 可执行文件 [#choose-a-bash-executable]

当 Pi 应使用特定可执行文件时，在 `~/.pi/agent/settings.json` 中设置 `shellPath`：

```json
{
  "shellPath": "~/.local/bin/bash"
}
```

在 Windows 上使用正斜杠或转义反斜杠：

```json
{
  "shellPath": "C:\\cygwin64\\bin\\bash.exe"
}
```

修改设置后运行 `/reload`。原生 Windows 的默认值见[在 Windows 上运行 Pi](windows.md)。

## 在每条 Bash 命令前运行初始化 [#run-setup-before-every-bash-command]

设置 `shellCommandPrefix`，把 shell 初始化加到内置 `bash` 工具以及用户输入的 `!` 或 `!!` 命令之前：

```json
{
  "shellCommandPrefix": "export CI=1"
}
```

Pi 用换行连接前缀与请求的命令。前缀会为每条命令重新运行，因此应保持快速且不包含交互提示。

## 启用 Bash 别名 [#enable-bash-aliases]

把 Pi 需要的别名存入与 Bash 兼容的文件，而不是解析整个交互式 shell 配置。

创建 `~/.bash_aliases`：

```bash
alias ll='ls -la'
alias gs='git status --short'
```

然后配置 Pi 启用别名展开并加载该文件：

```json
{
  "shellCommandPrefix": "shopt -s expand_aliases\nsource ~/.bash_aliases"
}
```

运行 `/reload`，然后通过 Pi 验证别名：

```text
!ll
```

该命令应产生与 `ls -la` 相同的列表。

别名必须使用与 Bash 兼容的语法。不要把任意 `.zshrc` 引入 Bash，因为 zsh 的选项、函数和插件在那里可能无法解析或行为异常。

## 故障排查 [#troubleshooting]

### 前缀对 `!` 生效，但对扩展工具不生效 [#the-prefix-works-for-but-not-for-an-extension-tool]

`shellCommandPrefix` 配置的是 Pi 内置的 Bash 执行。替换 `bash` 工具或自行提供 shell 操作的扩展，由它自己控制初始化。请查看该扩展的文档。

### 找不到 `shopt` [#shopt-is-not-found]

Pi 已回退到 `sh`，或 `shellPath` 指向了非 Bash 的 shell。在使用 `shopt` 等 Bash 专有初始化之前，请安装 Bash 或把 `shellPath` 设为 Bash 可执行文件。

### 初始化命令等待输入 [#a-setup-command-waits-for-input]

从 `shellCommandPrefix` 中移除交互式命令。前缀会在每条 Bash 命令之前于非交互进程中运行。

完整设置定义见 [Shell 设置](settings.md#shell)。
