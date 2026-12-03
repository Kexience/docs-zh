---
source_url: https://zed.dev/docs/installation
source_hash: sha256:ad85c41bf2b46d8a09fc1fe31609ea343efb48a9fbe93705251bcedabc9b47a8
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 安装 Zed

## 下载 Zed

### macOS

通过[下载页面](https://zed.dev/download)获取最新的稳定版。如果你想下载预览版，可以在其[发布页面](https://zed.dev/releases/preview)找到。首次手动安装之后，Zed 会定期检查安装更新。

你也可以通过 Homebrew 安装 Zed 稳定版：

```sh
brew install --cask zed
```

以及 Zed 预览版：

```sh
brew install --cask zed@preview
```

### Windows

通过[下载页面](https://zed.dev/download)获取最新的稳定版。如果你想下载预览版，可以在其[发布页面](https://zed.dev/releases/preview)找到。首次手动安装之后，Zed 会定期检查安装更新。

此外，你还可以用 winget 安装 Zed：

```sh
winget install -e --id ZedIndustries.Zed
```

### Linux

对大多数 Linux 用户来说，安装 Zed 最简单的方式是使用我们的安装脚本：

```sh
curl -f https://zed.dev/install.sh | sh
```

现在你还可以通过 `ZED_VERSION` 环境变量可选地指定要安装的 Zed **版本**：

```sh
# Install the latest stable version (default)
curl -f https://zed.dev/install.sh | sh

# Install a specific version
curl -f https://zed.dev/install.sh | ZED_VERSION=0.216.0 sh
```

要安装预览版（其更新比稳定版提前约一周）：

```sh
curl -f https://zed.dev/install.sh | ZED_CHANNEL=preview sh
```

该脚本支持 `x86_64` 与 `AArch64`，以及常见的 Linux 发行版：Ubuntu、Arch、Debian、RedHat、CentOS、Fedora 等。

如果 Zed 是通过该安装脚本安装的，随时可以运行 shell 命令 `zed --uninstall` 将其卸载。随后 shell 会询问你希望保留还是删除首选项。做出选择后，你应该会看到 Zed 已成功卸载的提示。

如果该脚本不足以满足你的使用场景，或者你在运行 Zed 时遇到问题，或者卸载 Zed 时报错，请参阅[Linux 专属文档](./linux.md)。

## 系统要求

### macOS

Zed 需要 macOS 12.0（Monterey）或更高版本。

| 版本               | 代号        | Apple 支持状态 | Zed 支持状态   |
| ------------------ | ----------- | -------------- | ------------------- |
| macOS 27.x         | Golden Gate | 支持           | 支持                |
| macOS 26.x         | Tahoe       | 支持           | 支持                |
| macOS 15.x         | Sequoia     | 支持           | 支持                |
| macOS 14.x         | Sonoma      | EOL 2026-09-14 | 支持                |
| macOS 13.x         | Ventura     | EOL 2025-09-15 | 支持                |
| macOS 12.x (12.3+) | Monterey    | EOL 2024-09-16 | 支持                |
| macOS 12.0–12.2    | Monterey    | EOL 2024-09-16 | 部分支持            |

标为“部分支持”的 macOS 版本（Monterey 12.0–12.2）不支持通过 Zed 协作进行屏幕共享。
屏幕共享使用 [ScreenCaptureKit.framework](https://developer.apple.com/documentation/screencapturekit/)，该框架自 macOS 12.3 起可用。

Apple 支持状态与 EOL 日期来自 [endoflife.date](https://endoflife.date/macos)。

#### Mac 硬件

Zed 支持采用 Intel（x86_64）或 Apple（aarch64）处理器且满足上述 macOS 要求的机器：

- MacBook Pro（2015 年初及更新）
- MacBook Air（2015 年初及更新）
- MacBook（2016 年初及更新）
- Mac Mini（2014 年末及更新）
- Mac Pro（2013 年末或更新）
- iMac（2015 年末及更新）
- iMac Pro（所有型号）
- Mac Studio（所有型号）

### Linux

Zed 支持 64 位 Intel/AMD（x86_64）与 64 位 Arm（aarch64）处理器。

Zed 需要 Vulkan 1.3 驱动以及以下桌面门户：

- `org.freedesktop.portal.FileChooser`
- `org.freedesktop.portal.OpenURI`
- `org.freedesktop.portal.Secret` 或 `org.freedesktop.Secrets`

### Windows

Zed 支持以下 Windows 版本：
| 版本 | Zed 支持状态 |
| ------------------------- | ------------------- |
| Windows 11，版本 22H2 及更高 | 支持 |
| Windows 10，版本 1903 及更高 | 支持 |

运行 Zed 需要 64 位操作系统。

#### Windows 硬件

Zed 支持采用 x64（Intel、AMD）或 Arm64（Qualcomm）处理器且满足以下要求的机器：

- 图形：支持 DirectX 11 的 GPU（2012 年之后的大多数 PC）。
- 驱动：最新的 NVIDIA/AMD/Intel/Qualcomm 驱动（而非 Microsoft Basic Display Adapter）。

### FreeBSD

尚未提供官方下载。可以[从源码构建](development/freebsd.md)。

### Web

目前不支持。请参阅我们的[平台支持 issue](https://github.com/zed-industries/zed/issues/5391)。
