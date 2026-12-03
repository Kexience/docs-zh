---
source_url: https://orca.dev/docs/agents/codex-hot-swap
source_hash: sha256:12f70363d597808cdd19384ed32aa1c6c0089a5746cad532553571517842c15d
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 热切换 Codex 账号

同时运行多个 Codex 账号来最大化 token 用量很常见。Orca 让你一键热切换活动账号，无需重新登录，也无需编辑配置。同样的流程也适用于 Claude Code 账号。

![状态栏中的 Codex 账号切换下拉菜单](https://orca.dev/whats-new/posters/codex-account-switcher.jpg)

状态栏中的 Codex 账号切换下拉菜单

## 添加账号

1. 至少从终端登录每个 Codex 账号一次，让认证落在 `~/.codex` 下。
2. 打开 [Settings → Agents → Codex Accounts](../settings.md)。
3. Orca 会列出所有检测到的账号，以及它们的用量和当前限额。
4. 给每个账号起一个好记的标签——"personal"、"work" 之类。

## 切换账号

点击状态栏中的 Codex 芯片打开账号切换器。选一个账号；此后启动的任何新 Codex 会话都会使用它。已经在运行的会话会保持原来的账号，直到重启。

## 系统默认

**System default** 那一行是你当前宿主机在 `~/.codex` 下的 Codex 登录。托管账号（在 Orca 中添加的）不会改写这个登录；它们在隔离的主目录里运行。当你希望启动行为与 Orca 外部的终端 `codex` 一致时，就选 System default。

## 配置修改似乎被忽略时

对托管的 Codex 账号，Orca 会把你真实的 `~/.codex/config.toml` 设置镜像到活动的运行时主目录。如果该源文件缺失、为空（例如云同步还没下载完）或无法读取，Accounts 会显示一条警告：Codex 会保持**最后一次成功同步**的设置，直到源文件恢复健康。修复警告横幅中指出的路径，然后重启或重新选择该账号。

## 规则与坑

- 切换是即时的——Orca 只是改写活动凭据指针，不会重新认证。
- 已存在的 Codex 进程会保持当前账号，直到重启。
- 状态栏里的用量读数跟随当前活动账号。
- 重启胶囊会保留重启那一刻的活动账号。

## Claude Code 账号

Claude 账号切换器的行为完全相同——只是数据目录不同（`~/.claude`），UX 一样。
