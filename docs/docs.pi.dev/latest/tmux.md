---
source_url: https://docs.pi.dev/latest/tmux
source_hash: sha256:cba8048064e0f3322d5b693b5e7b50a0d17c2e0af2aabc59285eb6024775b7d4
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 在 tmux 中运行 Pi [#run-pi-in-tmux]

Pi 可以在 tmux 内工作，但 tmux 可能把 `Shift+Enter`、`Ctrl+Enter` 和普通的 `Enter` 报告为同一个键。启用扩展按键，Pi 才能区分它们。

## 检查 tmux 版本 [#check-your-tmux-version]

```bash
tmux -V
```

tmux 3.5 或更新版本请使用下面推荐的 CSI-u 配置。tmux 3.2 至 3.4 请使用旧版配置。

## 在 tmux 3.5 或更新版本中启用扩展按键 [#enable-extended-keys-in-tmux-35-or-newer]

把下面几行加入 `~/.tmux.conf`：

```tmux
set -g extended-keys on
set -g extended-keys-format csi-u
```

当终端不直接提供 Kitty 键盘协议时，Pi 会请求扩展按键报告。CSI-u 是让带修饰键的按键穿过 tmux 最可靠的格式。

## 重启 tmux [#restart-tmux]

该配置作用于 tmux 服务器。为确保生效，请关闭现有 tmux 会话并启动一个新服务器。

如果选择从命令行停止服务器，请先保存工作。下面的命令会终止该服务器管理的每个会话：

```bash
tmux kill-server
tmux
```

## 验证带修饰键的按键 [#verify-modified-keys]

在新的 tmux 会话中启动 Pi，确认：

1. `Shift+Enter` 在编辑器中插入新行。
2. `Enter` 提交提示词。
3. 在 macOS 和 Linux 上，`Alt+Enter` 排队一条后续消息。Windows 和 WSL 默认使用 `Ctrl+Q`。

如果这些键仍表现得像普通的 `Enter`，请确认 tmux 之外的终端能报告带修饰键的按键。见[配置你的终端](terminal-setup.md)。

## 使用 tmux 3.2 至 3.4 [#use-tmux-32-through-34]

这些版本支持扩展按键，但不支持 `extended-keys-format csi-u`。只添加：

```tmux
set -g extended-keys on
```

Pi 支持这些版本使用的 xterm `modifyOtherKeys` 格式。重启 tmux 并重复验证步骤。

更旧的版本请升级 tmux，或在 tmux 之外使用 Pi，而不要依赖带修饰键的 Enter 快捷键。

## 已知问题 [#known-issues]

| 问题 | 影响版本 | 解决办法 |
|---|---|---|
| 启动时编辑器中显示 `c0c/0c0c/0c0c` 之类的文本（[tmux#4749](https://github.com/tmux/tmux/issues/4749)） | tmux 3.6 | 升级 tmux。更换 Pi 主题无济于事。 |
