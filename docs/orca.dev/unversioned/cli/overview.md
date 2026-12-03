---
source_url: https://orca.dev/docs/cli/overview
source_hash: sha256:b0c2e0103a20cc89ee00c3d5fe9896482c7af73d34e8b1fea758f262b5bfa0a7
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# Orca CLI 概览

用 Orca CLI 从终端脚本化 Orca、管理工作区、控制智能体终端、自动化内置浏览器，并安装智能体技能。

Orca CLI 是 `orca` 命令行接口，让你从任意 shell 脚本化一个正在运行的 Orca 编辑器。用它创建和查看工作区、驱动智能体终端、打开文件和 diff、自动化内置浏览器、运行定时自动化、共享 HTML / Markdown artifact，并从脚本或 AI 智能体控制 Orca 原生工具。

它随桌面应用一起发布；在 [Settings → General → Orca CLI](../settings.md) 下注册。即使某个 shell 启动文件添加了旧的全局安装，Orca 也会在终端的 `PATH` 中把自己的 `orca` 命令放在最前面，所以脚本和智能体调用的 CLI 始终与正在运行的应用匹配。

智能体可以通过下面的命令安装匹配的 Orca CLI 技能：

```
npx skills add https://github.com/stablyai/orca --skill orca-cli
# headless / no Settings UI:
orca skills install --skill orca-cli
```

所有可安装的 Orca 技能（包括 `orca skills install` / `orca skills update`）见 [技能注册表与 MCP](skills.md)。

![Orca CLI——从任意 shell 驱动工作区、终端和内置浏览器](https://orca.dev/whats-new/posters/orca-cli-demo.jpg)

Orca CLI——从任意 shell 驱动工作区、终端和内置浏览器

## 安装与验证

```
command -v orca
orca status --json
```

## 工作区命令

```
orca worktree ps --json
orca worktree create --repo id:<repoId> --name my-task --issue 123 --json
orca worktree create --repo id:<repoId> --name review-pr-123 --pr 123 --json
orca worktree current --json
orca worktree set --worktree active --comment "reproduced bug" --json
orca worktree set --worktree active --gitlab-issue 42 --gitlab-mr 77 --json
orca worktree rm --worktree id:<id> --force --json
```

选择器、配置标志、父子工作区以及更完整的命令地图见 [Orca CLI 参考](reference.md)。

## 终端命令

```
orca terminal list --json
orca terminal read --json
orca terminal send --text "continue" --enter --json
orca terminal wait --for tui-idle --timeout-ms 30000 --json
orca terminal create --worktree path:/projects/app --command "npm test" --json
orca terminal split --direction vertical --command "npm run dev" --json
```

对于需要跟踪的多智能体工作，请使用 [编排](orchestration.md)，而不是普通的终端提示。

## 文件命令

从 shell 在当前 Orca 工作区中打开文件和 diff：

```
orca file open src/App.tsx
orca file diff src/App.tsx --staged
orca file open-changed --mode both
```

当 shell 的当前目录不在目标工作区内时，使用 `--worktree <selector>`。

## 浏览器配置档

浏览器配置档隔离标签页的会话状态，所以脚本或智能体可以用不同的 cookie、local storage 和登录身份做测试。CLI 在 `orca tab profile` 下暴露配置档命令；先从 `orca tab profile list --json` 开始，然后按需使用 `create`、`set`、`clone` 或 `use-default`。

## 定时自动化

用 `orca automations` 从 shell 创建、查看、运行和移除定时 Orca 任务。当你想要一段循环提示词针对某个仓库或已有工作区运行时，从 [定时自动化](automations.md) 开始。

## Artifact

通过已登录的 Orca 账号把 HTML 或 Markdown 共享为公开查看链接（`orca artifacts share|update|list|delete`）。发布在 Settings → Artifacts 下是**选择性加入**的。命令细节见 [CLI 参考 → Artifacts](cli/reference.mdartifact)。

## 浏览器自动化

CLI 还会驱动内置浏览器，采用"快照—交互—再快照"的循环：

```
orca goto --url https://example.com --json
orca snapshot --json     # returns refs like @e1, @e3
orca click --element @e3 --json
orca fill --element @e1 --value "[email protected]" --json
orca screenshot --json
```

对于响应式浏览器检查，把活动标签页切换到某个具名设备配置档：

```
orca set device --name "iPhone 12" --json
orca screenshot --json
```

## 移动端模拟器

CLI 还可以通过 Orca 的移动端模拟器桥驱动 iOS Simulator。它的作用域是当前工作区，所以智能体和脚本可以从 `orca emulator list` 附加模拟器、点击归一化坐标、输入文本、发送手势、旋转设备并关闭它，全程不离开 Orca。

```
orca emulator list --json
orca emulator attach "<device-name-or-udid>" --json
orca emulator tap 0.5 0.7 --json
orca emulator type "hello" --json
orca emulator gesture '[{"type":"begin","x":0.5,"y":0.8},{"type":"move","x":0.5,"y":0.4},{"type":"end","x":0.5,"y":0.2}]' --json
orca emulator rotate landscape_left --json
orca emulator kill --json
```

当脚本需要明确指定目标时，使用 `--worktree <selector>`、`--device <udid-or-name>` 或 `--emulator <id>`。

> 包括标签页、等待、cookie 和 frame 在内的完整命令面见 [Orca CLI 参考](reference.md)，然后安装 Orca CLI 技能（见 [技能注册表](skills.md)）并让你的智能体指向它。
