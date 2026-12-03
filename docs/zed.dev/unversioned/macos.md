---
source_url: https://zed.dev/docs/macos
source_hash: sha256:3a5dbdc2f51d2a251560c10a7fe75ee759b18e499cd22b8b99577549bb7620ee
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# macOS 上的 Zed

Zed 主要在 macOS 上开发，因此它是一等平台，拥有完整的功能支持。

## 安装 Zed

从[下载页面](https://zed.dev/download)下载 Zed。下载的是 `.dmg` 文件——打开它并把 Zed 拖到你的 Applications 文件夹即可。

如果你想要预览版构建（它比稳定版提前大约一周收到更新），请访问[预览版发布页面](https://zed.dev/releases/preview)。

安装后，Zed 会自动检查更新，并在有新版本时提示你。

### Homebrew

你也可以使用 Homebrew 安装 Zed：

```sh
brew install --cask zed
```

预览版：

```sh
brew install --cask zed@preview
```

### 从源码构建

要从源码构建 Zed，请参见 [macOS 开发文档](development/macos.md)。

## 系统要求

- macOS 12.0（Monterey）或更高版本
- Apple Silicon（M1/M2/M3/M4）或 Intel 处理器

Zed 使用 Metal 进行 GPU 加速渲染，所有受支持的 macOS 版本都具备该能力。

## 安装 CLI

Zed 自带一个命令行工具，用于从终端打开文件和项目。安装方法：

1. 打开 Zed
2. 使用 `Cmd+Shift+P` 打开命令面板
3. 运行 <code class="hljs">cli: install cli binary</code>

这会在 `/usr/local/bin` 中创建 `zed` 命令。之后你就可以打开文件和文件夹：

```sh
zed .                    # Open current folder
zed file.txt             # Open a file
zed project/ file.txt    # Open a folder and a file
```

所有可用选项请参见 [CLI 参考](reference/cli.md)。

## 卸载

1. 如果 Zed 正在运行，请退出它
2. 把 Zed 从 Applications 拖到废纸篓
3. 可选：删除你的设置和扩展：

```sh
rm -rf ~/.config/zed
rm -rf ~/Library/Application\ Support/Zed
rm -rf ~/Library/Caches/Zed
rm -rf ~/Library/Logs/Zed
rm -rf ~/Library/Saved\ Application\ State/dev.zed.Zed.savedState
```

如果你安装过 CLI，请用以下命令删除它：

```sh
rm /usr/local/bin/zed
```

## 故障排查

### Zed 无法打开或提示"已损坏"

如果 macOS 报告 Zed 已损坏或无法打开，这很可能是 Gatekeeper 的问题。请尝试：

1. 在 Applications 中右键单击（或按住 Control 单击）Zed
2. 从右键菜单中选择 "Open"
3. 在出现的对话框中点击 "Open"

这会告诉 macOS 信任该应用。

如果这样仍不行，请移除隔离属性：

```sh
xattr -cr /Applications/Zed.app
```

### 找不到 CLI 命令

如果安装后 `zed` 命令不可用：

1. 检查 `/usr/local/bin` 是否在你的 PATH 中
2. 尝试在命令面板中通过 <code class="hljs">cli: install cli binary</code> 重新安装 CLI
3. 打开一个新的终端窗口以重新加载 PATH

### 无法安装 CLI {#cant-install-cli}

<code class="hljs">cli: install cli binary</code> 会向 `/usr/local/bin` 写入一个 `zed` 符号链接，这需要管理员权限。如果你的 macOS 账户不在 `admin` 组中，Zed 就无法创建该符号链接，并会报告无法自动安装 CLI。

替代方案是添加一个别名，指向应用内捆绑的 `cli` 二进制文件。路径取决于 Zed 的安装位置：

```sh
# Default install (Zed in /Applications)
alias zed="/Applications/Zed.app/Contents/MacOS/cli"

# User install (Zed in ~/Applications)
alias zed="$HOME/Applications/Zed.app/Contents/MacOS/cli"

# Preview build (Zed Preview in ~/Applications)
alias zed="$HOME/Applications/Zed Preview.app/Contents/MacOS/cli"
```

把与你的安装方式匹配的那一行添加到 shell 配置文件中。Zsh 使用 `~/.zshrc`（现代 macOS 的默认 shell），Bash 使用 `~/.bashrc`。

重启 shell 后，你就可以在终端中使用 `zed`：

```sh
zed .              # Open current folder
zed file.txt       # Open a file
```

### GPU 或渲染问题

Zed 使用 Metal 进行渲染。如果你遇到图形异常：

1. 确保 macOS 已更新到最新版本
2. 重启 Mac 以重置 GPU 状态
3. 检查活动监视器中其他应用对 GPU 的压力

### 内存或 CPU 占用过高

如果 Zed 使用的资源超出预期：

1. 检查终端输出中是否有失控的语言服务器（<code class="hljs">zed: open log</code>）
2. 逐个禁用扩展以找出冲突
3. 对于大型项目，考虑使用[项目设置](reference/all-settings.md#file-scan-exclusions)把不必要的文件夹排除在索引之外

如需更多帮助，请参见[故障排查指南](./troubleshooting.md)或访问 [Zed Discord](https://discord.gg/zed-community)。
