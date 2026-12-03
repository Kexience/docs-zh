---
source_url: https://orca.dev/docs/recipes/remote-worktrees
source_hash: sha256:e6512f63583799f46d5dd524a14e3f5c5525838e1c7581d6e7fd5bbcf806b89b
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 通过 SSH 在远程机器上工作

把 Orca 指向任意 SSH 目标——一台更强的开发机、一台 GPU 主机、一个云沙箱——用起来就像一个本地工作区。同样的编辑器、同样的 diff 视图、同样的智能体，不同的算力。你可以打开远程仓库，*也*可以只打开任意文件夹。本地 / SSH / 服务器 / 临时 VM 各种模式的完整菜单见 [运行 Orca 的几种方式](../ways-to-run.md)。

## 配置

1. 在 [Settings → SSH](../settings.md) 下添加主机。
2. 测试连接。如果你要用仓库工作，确认主机上装了 git。
3. 把仓库添加到 Orca，选择该 SSH 目标作为它的位置——或直接从文件选择器打开任意远程文件夹。

## 运行

1. 创建一个工作区。Orca 会在远程执行 `git worktree add`。
2. 启动智能体——它跑在远程主机上，而不是你的笔记本上。
3. 就地编辑文件——Orca 会把保存流式发送到远端文件系统。
4. 照常从你的笔记本审查 diff、提交并推送。

## 断线

笔记本睡眠、Wi-Fi 掉线——智能体仍在远程继续运行。Orca 会重连并重新挂接终端。什么都不会丢。
