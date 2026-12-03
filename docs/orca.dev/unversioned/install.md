---
source_url: https://orca.dev/docs/install
source_hash: sha256:06e606657cf5a790aaeebb50a8edbd13b1b5c14d982926eff7f30e1b18955e62
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 安装

下载适用于 macOS、Windows 或 Linux 的 Orca，并可选加入 RC 构建通道。

## 下载

- **macOS：** [Apple Silicon](https://github.com/stablyai/orca/releases/latest/download/orca-macos-arm64.dmg) · [Intel](https://github.com/stablyai/orca/releases/latest/download/orca-macos-x64.dmg)
- **Windows：** [x64 安装包](https://github.com/stablyai/orca/releases/latest/download/orca-windows-setup.exe) · [ARM64 安装包](https://github.com/stablyai/orca/releases/latest/download/orca-windows-setup-arm64.exe)
- **Linux：** [AppImage](https://github.com/stablyai/orca/releases/latest/download/orca-linux.AppImage) · [.deb](https://github.com/stablyai/orca/releases) · [.rpm](https://github.com/stablyai/orca/releases)
- 旧版本：[GitHub Releases](https://github.com/stablyai/orca/releases)。

### Homebrew（macOS）

Orca 同时以 Homebrew cask 形式发布，每个稳定版都会自动更新：

```
brew install --cask stablyai/orca/orca
```

`brew upgrade --cask orca` 会拿到新的稳定版构建。这个 cask 只跟随稳定通道——想用 RC 构建，请用上面的 GitHub Releases 链接，或者到应用内的 **Check for Updates** 流程（见 [更新](#更新)）。

## 首次启动

首次启动时，Orca 会：

- 申请访问你的主目录，以便添加仓库。
- 如果发现 `~/.claude`、`~/.codex` 和 Ghostty 终端设置，会询问是否导入。
- 把你放在一个空的落地页上，由你添加第一个仓库。

## 更新

Orca 在 **stable** 通道上检查更新。在 **Settings → General → Orca Updates** 下，可以选择 **Check**（只检查，不自动安装）、**Install**（下载、安装并自动重启），或 **Off**（停止后台检查）。对已有安装来说，Check 是默认值。设为 Off 之后，只要团队策略没有禁用，你仍然可以手动检查；团队强制要求的更新可以覆盖本地设置。自动安装遵循你的检查频率、通道和更新延迟设置。如果安装过程会终止一个正在运行或正在启动的进程内终端、有 WSL 迁移正在进行，或窗口状态无法保存，Orca 会等待。智能体 CLI 的更新检查在 **Settings → Agents** 下有单独的开关。

当智能体需要恢复、或有更新需要处理时，状态栏会显示一个胶囊提示。点开它可以看到智能体恢复操作，以及 Orca、服务器、技能和智能体 CLI 的更新。

稳定版经过审核；**RC（release candidate，候选发布）** 构建会最先拿到新功能，通常每天都有。

RC 通道没有常驻的应用内加入开关。对 **Check for Updates** 进行修饰键点击（[Settings → General → Updates](settings.md)，或应用 / Help 菜单）：

| 修饰键 | 效果 |
| --- | --- |
| **Shift+click** | 包含最新的 **RC** 预发布版 |
| **Cmd+click**（macOS）/ **Ctrl+click**（Windows/Linux） | 最新的 **perf** 标签预发布版 |
| **Option+click**（仅 macOS） | 选一个通过 Orca 兼容性检查的**已验证本地 macOS 构建** |

你仍然可以直接从 [GitHub Releases 页面](https://github.com/stablyai/orca/releases)下载任意构建。

> **不喜欢当前这个更新**
>
> 旧版本始终可以从 [GitHub Releases 页面](https://github.com/stablyai/orca/releases)获取。即使回退，Orca 也不会强制降级你的工作区数据。

## 平台说明

### macOS

Orca 需要 macOS 13.4 或更高版本。更老的 Mac 会通过应用内更新器停留在最后一个兼容版本上；macOS 13.0–13.3 的用户可以先升级 macOS，再升级 Orca。Orca 已签名并公证。首次启动时，macOS 仍可能要求你确认——这对基于 Electron 的应用来说是正常现象。

### Windows

默认 shell 可以在 [Settings → Terminal](settings.md) 下设为 PowerShell 或 CMD。多数用户想要 PowerShell。随附的 `orca` 命令是一个原生程序，因此无需安装 Visual C++ Redistributable 即可运行。

在 Windows on Arm 上，请使用 ARM64 安装包以获得原生构建。它的自动更新也会停留在 ARM64 更新通道。

### Linux

如果你想让 Orca 自己更新，请选择 AppImage。`.deb` 和 `.rpm` 包会提示有可用更新，并给出安装它们所需的包管理器命令；请在运行该命令前退出 Orca。Linux 上的 CLI 名为 `orca-ide`，以免与 GNOME Orca 屏幕阅读器冲突。
