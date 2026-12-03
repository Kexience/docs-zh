---
source_url: https://orca.dev/docs/cli/computer-use
source_hash: sha256:c8e2441ebbbbbbcc6a89de5a115e51afdd2e043c948c34781356b3eda260cb9c
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 计算机操作

通过无障碍树、截图和安全的 UI 动作，让智能体驱动本地桌面应用。

`orca computer` CLI 让智能体检查和操控原生桌面应用——列出运行中的应用、读取无障碍树、点击控件、设置值、输入文本、滚动以及截图。当任务需要操作操作系统或第三方应用（而不是终端或内置浏览器）时使用它。

> **Beta**
>
> 计算机操作为每个平台发布原生辅助程序，并且需要"辅助功能"权限（在 macOS 上还需要"屏幕录制"）。命令面已经稳定到足以让技能在其上构建，但参数名仍可能变化。

## 首次配置

检查运行时和权限：

```
orca status --json
orca computer permissions --json
orca computer capabilities --json
```

如果 `permissions` 报告缺少权限，请在系统设置中为 **Orca Computer Use** 授予"辅助功能"（macOS 上还有"屏幕录制"），然后重新运行 `permissions --json` 确认。

## macOS 上的后台使用

在 macOS 上，计算机操作默认在后台执行，所以你可以在智能体操作另一个应用时继续使用鼠标和键盘。有些动作仍需要应用来到前台。用 `--restore-window` 切到前台模式；在 Chromium 和 Electron 应用中拖动需要它。

## 快照 → 操作 → 快照

每次交互都遵循同一个循环：读取应用的当前状态，对某个元素执行操作，然后重新读取状态以验证结果。

```
orca computer list-apps --json
orca computer get-app-state --app com.spotify.client --json
orca computer click --app com.spotify.client --element-index 42 --json
```

元素索引以最近一次 `get-app-state` 的结果为作用域，且可能是**稀疏的**。在 `--json` 输出中，从 `result.snapshot.treeText` 读取树。不要根据 `elementCount` 臆造索引。在导航、焦点变化、滚动或应用任何重新渲染之后，重新使用索引前请先刷新状态。

## 多窗口应用

```
orca computer list-windows --app com.microsoft.edgemac --json
orca computer get-app-state --app com.microsoft.edgemac --window-id <id> --json
orca computer click --app com.microsoft.edgemac --window-id <id> --element-index 12 --json
```

当列出的 id 不是 `none` 时，优先用稳定的 `--window-id`；否则使用 `--window-index`。

## 选择应用

优先使用 `list-apps` 返回的 bundle ID：

```
orca computer get-app-state --app com.microsoft.edgemac --json
```

应用名在无歧义时也可用（`--app Spotify`）。只有当 bundle ID 和名称都冲突时才使用 `--app pid:<number>`。

## 可用动作

```
orca computer click --app <app> --element-index <i> --json
orca computer set-value --app <app> --element-index <i> --value "text" --json
orca computer type-text --app <app> --text "text" --json
orca computer press-key --app <app> --key Return --json
orca computer hotkey --app <app> --key CmdOrCtrl+A --json
orca computer paste-text --app <app> --text "text" --json
orca computer scroll --app <app> --element-index <i> --direction down --json
orca computer drag --app <app> --from-x 100 --from-y 100 --to-x 300 --to-y 300 --json
orca computer perform-secondary-action --app <app> --element-index <i> --action <name> --json
```

优先使用语义化动作（`click`、`set-value`、`perform-secondary-action`）而不是裸的 `type-text` 或 `press-key`——它们直接定位无障碍元素，并且能承受键盘输入承受不了的焦点变化。

当无障碍定位失败时，谨慎回退到坐标：

```
orca computer click --app com.apple.Safari --x 120 --y 340 --json
orca computer drag --app <app> --from-element-index 3 --to-element-index 9 --json
```

## 敏感输入

通过 stdin 传递密钥，避免它们落进 shell 历史：

```
printf '%s' "$TEXT" | orca computer set-value \
  --app com.apple.Safari --element-index 7 --value-stdin --json
```

`--text-stdin` 对 `type-text` 和 `paste-text` 的作用相同。

## 截图

`get-app-state` 返回一棵无障碍树，默认还会返回一张截图。使用 `--json` 时，图片字节会写入磁盘，路径在 `screenshot.path` 中返回，而不是嵌在响应里。不需要像素时传 `--no-screenshot`（更快、载荷更小）。传 `--restore-window` 可以在截图前把隐藏或最小化的窗口带到视野中。

## 从智能体中使用

随附的 `computer-use` 技能打包了同样的命令面以及安全指引。把它安装到智能体的技能目录：

```
npx skills add https://github.com/stablyai/orca --skill computer-use
```

技能的发现方式见 [技能注册表与 MCP](skills.md)。

## 下一步

- [Orca CLI 概览](overview.md) —— CLI 其余部分（工作区、终端、浏览器）。
- [技能注册表与 MCP](skills.md) —— 把这个 CLI 分发给智能体。
