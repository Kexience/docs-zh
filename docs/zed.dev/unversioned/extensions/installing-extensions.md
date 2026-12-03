---
source_url: https://zed.dev/docs/extensions/installing-extensions
source_hash: sha256:99b9f07fd814dfe23746ff5cc698e438fc9e30d9f305da9f0125fea3c0a2109c
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 安装扩展 {#installing-extensions}

扩展为 Zed 增加功能，包括语言、主题和 AI 工具。你可以在扩展库中浏览并安装它们。

用 <kbd class="keybinding">cmd-shift-x&#124;ctrl-shift-x</kbd> 打开扩展库，或从菜单栏选择 "Zed > Extensions"。

## 安装位置

- 在 macOS 上，扩展安装在 `~/Library/Application Support/Zed/extensions`。
- 在 Linux 上，它们安装在 `$XDG_DATA_HOME/zed/extensions` 或 `~/.local/share/zed/extensions`。
- 在 Windows 上，目录是 `%LOCALAPPDATA%\Zed\extensions`。

该目录包含两个子目录：

- `installed`，包含每个扩展的源代码。
- `work`，包含扩展自身创建的文件，例如下载的语言服务器。

## 自动安装

要自动化扩展的安装/卸载，见 [auto_install_extensions](../reference/all-settings.md#auto-install-extensions) 文档。
