---
source_url: https://opencode.ai/docs/cli/
source_hash: sha256:96ff91e7cb7a3ac5fe88d5f0bb285e16cab69335836bf224a29c437b56617404
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# CLI 简介

在项目中运行 CLI 以打开全屏终端界面：

```bash
opencode
```

传入目录以在其他项目中工作：

```bash
opencode ~/code/my-project
```

推荐的终端：

- [Ghostty](https://ghostty.org)
- [WezTerm](https://wezterm.org)
- [Alacritty](https://alacritty.org)
- [Kitty](https://sw.kovidgoyal.net/kitty/)

真彩色支持能让主题呈现最准确的颜色；不支持真彩色的终端会使用可用调色板的近似颜色。

## 自动化

使用 `opencode run` 在不打开交互界面的情况下提交提示词。它专为脚本、CI 任务以及其他需要直接在终端中获取模型输出的工作流而设计。

```bash
opencode run "Explain this repository"
```

## Mini

使用 `opencode mini` 启动 OpenCode 的最小交互界面，而不是全屏 TUI。

```bash
opencode mini
```

运行 `opencode mini --help` 查看其会话、模型、agent、提示词和重放选项。

## 后台服务

默认情况下，OpenCode 会为你的用户账户发现或启动一个共享后台服务器。每个本地 OpenCode 客户端都会连接到该服务器，由它负责会话、配置、集成、权限和工具执行。

使用 `--standalone` 以私有服务器运行，或使用 `--server` 连接到特定的服务器 URL：

```bash
opencode --standalone
opencode --server http://localhost:4096
```

要将私有服务器设为 CLI 命令的默认值，而不是启动共享服务，请禁用共享服务：

```bash
opencode service set disabled true
opencode
```

这会停止正在运行的后台服务。`--server` 仍会连接到显式选择的服务器；`opencode service start` 仍可显式启动共享服务。要恢复为自动使用服务，请运行 `opencode service unset disabled`。配对需要共享服务，并且在共享服务禁用期间不可用。

有关共享服务诊断，请参阅[故障排除](../troubleshooting/index.md)；有关服务器端点，请参阅 [API 参考](../build/api/index.md)。

## 路径

打印特定的本地路径，以供其他工具使用：

```bash
opencode debug paths db
sqlite3 "$(opencode debug paths db)"
```

可选选择器接受 `db`、`home`、`data`、`config`、`cache`、`state`、`tmp`、`bin`、`log` 或 `repos`，并且只打印路径和换行符。数据库路径遵循发布通道和 `OPENCODE_DB`；相对数据库覆盖项会在数据目录下解析，`:memory:` 按原样打印。此命令不会启动服务器或打开数据库。

省略选择器可显示所有带标签的路径：

```bash
opencode debug paths
```

## 卸载

预览将要移除的文件和安装内容：

```bash
opencode uninstall --dry-run
```

运行 `opencode uninstall` 以确认移除。OpenCode 会在移除全局缓存目录之前停止已注册的后台服务和持久终端，该目录由 OpenCode 各版本和通道共享。会话数据、配置和状态永远不会被移除。

- `--force`（`-f`）跳过确认；用于非交互式移除。
- 包管理器安装会使用检测到的包管理器。Curl 安装会打印最终命令，以便手动移除可执行文件。
