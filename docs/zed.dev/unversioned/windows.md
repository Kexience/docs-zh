---
source_url: https://zed.dev/docs/windows
source_hash: sha256:0dfdebd6ffd1c810191b7e17f389ca15319acadad56c38848319cbda3cf6a935
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Windows 上的 Zed

## 安装 Zed

通过[下载页面](https://zed.dev/download)获取最新的稳定版构建。如果你想下载预览版构建，可以在它的[发布页面](https://zed.dev/releases/preview)找到。首次手动安装之后，Zed 会定期检查安装更新。

你也可以从源码构建 Zed，说明请参见[这些文档](development/windows.md)。

### 包管理器

此外，你可以使用 winget 安装 Zed：

```sh
winget install -e --id ZedIndustries.Zed
```

## 卸载

- 通过安装程序安装：使用 `Settings` → `Apps` → `Installed apps`，搜索 Zed，然后点击 Uninstall。
- 从源码构建：删除你创建的构建输出目录（例如 target/install 文件夹）。

你的设置和扩展存放在用户配置档中。卸载时，你可以选择保留或删除它们。

## 远程开发（SSH）

Zed 在 Windows 上通过 SSH 和 WSL 都支持远程开发。你可以通过 SSH 连接到远程服务器，或直接在 Zed 中处理 WSL 发行版内的文件。

关于设置和使用远程开发功能（包括 SSH 配置、WSL 设置和故障排查）的详细说明，请参见[远程开发文档](./remote-development.md)。

## 故障排查

### Zed 无法启动或显示空白窗口

- 检查你的硬件和操作系统版本是否与 Zed 兼容。更多信息请参见我们的[安装指南](./installation.md)。
- 从 GPU 厂商（Intel/AMD/NVIDIA/Qualcomm）更新你的 GPU 驱动。
- 确保 Windows 中的硬件加速已启用，且未被第三方软件阻止。
- 尝试在禁用所有扩展或自定义设置的情况下启动 Zed，以定位冲突。

### 终端问题

如果激活脚本没有运行，请更新到最新版本，并确认你的 shell 配置档文件没有提前退出。对于 Git 操作，请确认 Git Bash 或 PowerShell 可用且在 PATH 中。

### SSH 远程连接问题

当被要求输入凭据时，请使用图形化的 askpass 对话框。如果它没有出现，请检查凭据管理器冲突，以及 GUI 提示是否被你的终端阻止。

### 图形问题

#### Zed 无法打开 / 性能下降

Zed 需要兼容 DirectX 11 的 GPU 才能运行。如果 Zed 无法打开，你的 GPU 可能不满足最低要求。

要检查你的 GPU 是否支持 DirectX 11，请运行以下命令：

```
dxdiag
```

这会打开 DirectX 诊断工具，在 `System` → `System Information` → `DirectX Version` 下显示你的 GPU 支持的 DirectX 版本。

如果你在虚拟机中运行 Zed，它会使用虚拟机提供的模拟适配器。Zed 在此环境中可以工作，但性能可能会下降。
