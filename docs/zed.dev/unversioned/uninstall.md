---
source_url: https://zed.dev/docs/uninstall
source_hash: sha256:758c92ad11a39ed77cd7300fdb70ff7bb03b31ac60330d37fb84cef1e6a0afb6
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 卸载

本指南介绍在不同操作系统上卸载 Zed 的方法。

## macOS

### 标准安装

如果你是通过从网站下载来安装 Zed 的：

1. 如果 Zed 正在运行，请退出
2. 打开 Finder 并前往你的 Applications 文件夹
3. 将 Zed 拖到废纸篓（或右键点击并选择“Move to Trash”）
4. 清空废纸篓

### Homebrew 安装

如果你是用 Homebrew 安装的 Zed，请使用以下命令：

```sh
brew uninstall --cask zed
```

或针对预览版：

```sh
brew uninstall --cask zed@preview
```

### 删除用户数据（可选）

要彻底删除所有 Zed 配置文件和数据的：

1. 打开 Finder
2. 按 `Cmd + Shift + G` 打开“Go to Folder”
3. 如果存在以下目录，将其删除：
   - `~/Library/Application Support/Zed`
   - `~/Library/Saved Application State/dev.zed.Zed.savedState`
   - `~/Library/Logs/Zed`
   - `~/Library/Caches/dev.zed.Zed`
   - `~/Library/Caches/Zed`
   - `~/.config/zed`
   - `~/.local/state/Zed`

## Linux

### 标准卸载

如果 Zed 是使用默认安装脚本安装的，请运行：

```sh
zed --uninstall
```

系统会询问你希望保留还是删除首选项。做出选择后，你应该会看到 Zed 已成功卸载的提示。

如果 `zed` 命令在 PATH 中找不到，请尝试：

```sh
$HOME/.local/bin/zed --uninstall
```

或：

```sh
$HOME/.local/zed.app/bin/zed --uninstall
```

### 包管理器

如果你是通过包管理器（例如 Flatpak、Snap 或发行版专属的包管理器）安装的 Zed，请查阅该包管理器的文档了解卸载方法。

### 手动删除

如果卸载命令失败，或者 Zed 被安装到了自定义位置，你可以手动删除：

- 安装目录：`~/.local/zed.app`（或你的自定义安装路径）
- 二进制符号链接：`~/.local/bin/zed`
- 配置与数据：`~/.config/zed`

## Windows

### 标准安装

1. 如果 Zed 正在运行，请退出
2. 打开设置（Windows key + I）
3. 前往“Apps”>“Installed apps”（Windows 10 上为“Apps & features”）
4. 搜索“Zed”
5. 点击 Zed 旁边的三点菜单并选择“Uninstall”
6. 按提示完成卸载

或者，你也可以：

1. 打开开始菜单
2. 右键点击 Zed
3. 选择“Uninstall”

### 删除用户数据（可选）

要彻底删除所有 Zed 配置文件和数据的：

1. 按 `Windows key + R` 打开运行
2. 输入 `%APPDATA%` 并按回车
3. 如果存在 `Zed` 文件夹，将其删除
4. 再次按 `Windows key + R`，输入 `%LOCALAPPDATA%` 并按回车
5. 如果存在 `Zed` 文件夹，将其删除

## 故障排查

如果你在卸载过程中遇到问题：

- **macOS/Windows**：尝试卸载前请确保 Zed 已完全退出。在活动监视器（macOS）或任务管理器（Windows）中检查是否有正在运行的 Zed 进程。
- **Linux**：如果卸载脚本失败，请查看错误信息，并考虑手动删除上面列出的目录。
- **所有平台**：如果你想保留 Zed 安装但重新开始，可以改为删除配置目录，而不是完全卸载应用。

如需更多帮助，请参阅我们的 [Linux 专属文档](./linux.md)或访问 [Zed 社区](https://zed.dev/community-links)。
