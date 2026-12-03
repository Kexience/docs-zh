---
source_url: https://omp.sh/docs/install
source_hash: sha256:0fb0b69b241c023116bac4e5d7feb84058bdabce7590981f35ee927ade0368cc
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 安装与更新

> 在 macOS、Linux 或 Windows 上安装 omp，保持更新，并干净地卸载。

omp 提供独立的预编译二进制，也可通过 Homebrew、Bun、Nix 和 mise 安装。独立二进制是默认安装方式，因为它用 SHA-256 校验和验证下载内容，并用二进制增量补丁自我更新。

## 支持的平台

- **macOS：** Apple Silicon（`arm64`）与 Intel（`x86_64`）
- **Linux：** `x86_64` 与 `arm64`，glibc 和 musl（Alpine）都支持
- **Windows：** `x86_64` 与 `arm64`，需要 Windows PowerShell 5.1 或 PowerShell 7+
- **Bun / 源码安装：** 需要 Bun 1.4.4 或更新版本

**注意：** 在 Alpine Linux 或其他 musl 发行版上，预编译的 musl 二进制会动态链接 `libstdc++` 和 `libgcc`。运行 omp 前请先安装它们：`apk add libstdc++ libgcc`。

## 安装 omp

### 独立二进制（推荐）

macOS 或 Linux：

```sh
curl -fsSL https://omp.sh/install | sh
```

Windows（PowerShell）：

```powershell
irm https://omp.sh/install.ps1 | iex
```

在 macOS 和 Linux 上，安装器把 `omp` 放到 `~/.local/bin/omp`（Windows 上是 `%LOCALAPPDATA%\omp\omp.exe`，并加入你的用户 `PATH`）。设置 `PI_INSTALL_DIR` 可以装到别的目录。

要固定到某个发布 tag：

```sh
# macOS / Linux
curl -fsSL https://omp.sh/install | sh -s -- --binary --ref v19.4.0
```

```powershell
# Windows (PowerShell)
& ([scriptblock]::Create((irm https://omp.sh/install.ps1))) -Binary -Ref v19.4.0
```

若想改用 Bun 从源码安装（需要时会自动安装 Bun，并允许分支或提交引用）：

```sh
curl -fsSL https://omp.sh/install | sh -s -- --source
```

```powershell
& ([scriptblock]::Create((irm https://omp.sh/install.ps1))) -Source
```

### 包管理器

**Homebrew（macOS 与 Linux）：**

```sh
brew install can1357/tap/omp
```

**Bun（全局包）：**

```sh
bun install -g @oh-my-pi/pi-coding-agent
```

**Nix：**

```sh
# Run without installing
nix run github:can1357/oh-my-pi

# Install into your active profile (Nix < 2.30: nix profile install)
nix profile add github:can1357/oh-my-pi
```

使用 Flake 的还可以用 `packages.<system>.omp`、`overlays.default`、`nixosModules.default` 或 `homeManagerModules.default`（后者提供 `programs.omp.enable` 和 `programs.omp.settings`）。

**mise（固定版本）：**

```sh
mise use -g github:can1357/oh-my-pi
```

### 验证安装

```sh
omp --version
```

如果 shell 报告找不到 `omp`，运行安装器打印的那条 `PATH` 命令，打开一个新终端，再运行一次 `omp --version`。

### Shell 补全

omp 直接根据实时的命令元数据生成 `zsh`、`bash` 和 `fish` 补全，其中包括模型目录名称以及供 `--resume` 使用的磁盘会话：

```sh
# zsh — add to ~/.zshrc
eval "$(omp completions zsh)"

# bash — add to ~/.bashrc
eval "$(omp completions bash)"

# fish
omp completions fish > ~/.config/fish/completions/omp.fish
```

## 首次运行设置

在交互式终端里第一次运行 `omp` 会启动六步设置向导：

1. **登录你的 provider** —— 连接一个或多个 OAuth/订阅 provider；如果你用 API key 环境变量，按 `Esc` 跳过。
2. **选择默认模型** —— 确认自动选中的模型，或搜索其他模型。
3. **选择字形模式** —— 根据终端里哪个渲染干净，挑 **Nerd Font**、**Unicode** 或 **ASCII**。
4. **选择输入框样式** —— 挑选提示词与状态栏的布局。
5. **挑一个主题** —— 预览并保存配色主题（**Match terminal**、**Titanium**、**Light**、**Colorblind colors**、**ANSI-safe** 或 **Browse all…**）。
6. **保持 omp 更新** —— 选择 **Update automatically** 或 **Notify me**。

随时可以在 shell 里用 `omp setup`，或在会话里用 `/setup` 重新运行向导。

要安装 Python `eval` 内核或本地语音功能的可选依赖，运行：

```sh
omp setup python
omp setup speech
```

加上 `--check`（或 `--json`）可以只查看依赖状态而不安装。

## 更新 omp

运行 `omp update` 检查并安装最新版本：

```sh
omp update
```

`omp update` 会识别当前可执行文件是如何安装的，并通过同一机制更新：独立二进制走二进制增量补丁，包管理器安装走 `brew`、`mise`、`bun` 或 `npm`。Nix 安装和源码检出则通过 Nix 或 git 更新。

| 命令 | 作用 |
|---|---|
| `omp update` | 在当前通道上安装最新版本 |
| `omp update --check`（`-c`） | 只检查是否有更新版本，不安装 |
| `omp update --force`（`-f`） | 即使已是最新版本也重新安装 |
| `omp update --plugins`（`-l`） | 更新已安装插件（配合 `--check` 可试运行） |
| `omp update --canary` | 切换到 `canary` 通道并更新 |
| `omp update --stable` | 切回 `stable` 通道并更新 |

### 自动更新设置

在 `/settings` 的 **Startup & Updates** 下，或在 `~/.omp/agent/config.yml` 里配置更新行为：

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `startup.checkUpdate` | `true` | 启动时检查 omp 新版本并显示提示 |
| `update.auto` | `false` | 启动时在后台下载并安装更新；下次启动运行新版本 |
| `update.channel` | `stable` | 发布通道（`stable` 或 `canary`） |
| `marketplace.autoUpdate` | `notify` | 启动时的插件更新检查（`off`、`notify` 或 `auto`） |
| `startup.changelogMode` | `summary` | 更新后发布说明的显示方式（`summary`、`expanded` 或 `hidden`） |

## 卸载 omp

带上 `--uninstall`（macOS/Linux）或 `-Uninstall`（Windows）运行安装脚本：

```sh
curl -fsSL https://omp.sh/install | sh -s -- --uninstall
```

```powershell
& ([scriptblock]::Create((irm https://omp.sh/install.ps1))) -Uninstall
```

卸载器会移除独立二进制（`~/.local/bin/omp` 或 `$PI_INSTALL_DIR/omp`；Windows 上是 `%LOCALAPPDATA%\omp\omp.exe` 以及安装器加入用户 `PATH` 的那一项），以及任何全局 Bun 或 npm 安装的 `@oh-my-pi/pi-coding-agent`。如果你是用 Homebrew 装的，运行 `brew uninstall omp`。

omp 把会话、设置、凭据、缓存和创建的工作区存放在 `~/.omp`（或者 `$HOME/$PI_CONFIG_DIR`，如果你运行过 `omp config init-xdg`，还会加上 `$XDG_*_HOME/omp`）。卸载默认保留这些状态：交互式运行会先询问是否删除，而 `curl ... | sh` 从不自行删除状态。加上 `--purge`（PowerShell：`-Purge`）即可卸载并删除全部 omp 状态，不再询问。

## 终端要求

- **颜色：** 任何 24 位色（truecolor）终端都能完整渲染主题。普通终端可以在主题步骤或 `/settings` 里选择 **ANSI-safe**。
- **字体：** Nerd Font 才能显示文件图标和方框字形。字形显示异常时，在 `omp setup` 或 `/settings` 里切换到 **Unicode** 或 **ASCII**。
- **键盘快捷键：** 能转发带修饰键 Enter 的终端（Kitty、Ghostty、WezTerm、iTerm2、Tern）支持用 `Shift+Enter` 换行、用 `Ctrl+Enter` 发送跟进消息和批准。在无法区分这些组合键的终端上，使用以下内置替代方案：
  - 换行：`Ctrl+J` 或 `Alt+Enter`
  - 跟进消息或批准待执行的工具调用（Windows Terminal）：`Ctrl+Q`
  - 从队列中撤销消息（macOS 的 Terminal.app，那里 Option 会组合字符）：`Shift+Up`
  - 在 `Ctrl+V` 被占用的 Windows 上粘贴剪贴板图片：`Alt+V`
- **原生界面特性：** 在 [Tern](tern.md) 里运行 omp 会额外提供实时的子代理与任务卡片、行内计划评论，以及分屏会话分叉。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 安装后提示 `omp: command not found` | 用安装器打印的那行把 `~/.local/bin`（或 `$PI_INSTALL_DIR`）加入 `PATH`，然后打开新的 shell |
| 在 Alpine 上独立二进制因缺少 `libstdc++` 或 `libgcc` 退出 | 运行 `apk add libstdc++ libgcc`，再启动 `omp` |
| `PATH` 上另一个 `omp` 二进制遮住了新安装 | 运行 `which -a omp`（macOS/Linux）或 `where.exe omp`（Windows），删除旧安装，或把 `~/.local/bin` 放到 `PATH` 更前面 |
| `omp update` 提示无法自更新 | 通过拥有这份安装的包管理器更新（`nix`、`brew`，源码检出则用 `git pull`） |

## 相关

- [快速上手](quickstart.md)：登录、挑选模型，并完成第一个任务。
- [Provider](providers.md)：连接 OAuth 账号、API key 和本地模型服务器。
- [快捷键](keybindings.md)：查看全部默认快捷键，并为你的终端重新映射组合键。
- [Tern](tern.md)：使用 omp 的原生终端，获得实时卡片与窗格。
