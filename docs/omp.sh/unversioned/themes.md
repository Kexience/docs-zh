---
source_url: https://omp.sh/docs/themes
source_hash: sha256:977902e8ef165a97d72bc1bf4c9127df5e53726fa5d548536719982d87770961
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 主题与状态栏

> 挑一个配色主题、写自己的调色板、替换单个符号，并选择状态栏显示什么。

主题设置 omp 绘制的一切颜色：文本、边框、Markdown、语法高亮、diff 和状态栏。它还能改变 omp 用于图标和按键提示的符号。状态栏是提示词旁那一行片段，显示模型、路径、git 状态、上下文用量和成本。

## 选择主题

运行 `/settings`，打开 **Appearance**，选择 **Dark Theme** 或 **Light Theme**。在列表中移动即可预览每个主题。按 `Enter` 保留一个，按 `Esc` 回到之前的主题。

omp 保留两个主题槽位，并用与你终端背景匹配的那个。终端在深浅之间切换时，omp 会跟随。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `theme.dark` | `titanium` | 深色终端背景的主题。 |
| `theme.light` | `light` | 浅色终端背景的主题。 |
| `symbolPreset` | `unicode` | 符号集：`unicode`、`nerd`（需要 Nerd Font）或 `ascii`。 |
| `colorBlindMode` | `false` | diff 新增以蓝色而不是绿色显示。 |
| `tui.colorfulMarkdown` | `true` | 用终端调色板给标题、粗体、斜体和行内代码上色。 |

你也可以在 `~/.omp/agent/config.yml` 里设置它们：

```yaml
theme:
  dark: dark-catppuccin
  light: light-solarized
```

omp 自带约一百个主题，包括 `dark-dracula`、`dark-nord`、`dark-gruvbox`、`dark-tokyo-night`、`light-github`，以及使用终端自身颜色的 `dark-terminal`。`/settings` 里的列表就是完整目录。

如果 omp 无法判断你的终端是深还是浅，它使用深色槽位。

## 写自己的主题

自定义主题是 `~/.omp/agent/themes/` 里的一个 JSON 文件。去掉 `.json` 的文件名就是主题名。使用命名 profile 时，文件夹是 `~/.omp/profiles/<name>/agent/themes/`。

把下面内容存为 `~/.omp/agent/themes/ink.json`：

```json
{
  "name": "ink",
  "vars": {
    "fg": "#e6edf3",
    "muted": "#8b949e",
    "dim": "#6e7681",
    "accent": "#79c0ff",
    "green": "#56d364",
    "red": "#ff7b72",
    "yellow": "#e3b341",
    "purple": "#d2a8ff",
    "panel": "#161b22",
    "selected": "#26364a",
    "border": "#30363d"
  },
  "colors": {
    "accent": "accent",
    "border": "border",
    "borderAccent": "accent",
    "borderMuted": "border",
    "success": "green",
    "error": "red",
    "warning": "yellow",
    "muted": "muted",
    "dim": "dim",
    "text": "fg",
    "thinkingText": "muted",

    "selectedBg": "selected",
    "userMessageBg": "panel",
    "customMessageBg": "panel",
    "toolPendingBg": "panel",
    "toolSuccessBg": "#14251a",
    "toolErrorBg": "#2d1719",
    "statusLineBg": "panel",

    "userMessageText": "fg",
    "customMessageText": "fg",
    "customMessageLabel": "accent",
    "toolTitle": "fg",
    "toolOutput": "muted",

    "mdHeading": "accent",
    "mdLink": "accent",
    "mdLinkUrl": "muted",
    "mdCode": "yellow",
    "mdCodeBlock": "fg",
    "mdCodeBlockBorder": "border",
    "mdQuote": "muted",
    "mdQuoteBorder": "border",
    "mdHr": "border",
    "mdListBullet": "accent",

    "toolDiffAdded": "green",
    "toolDiffRemoved": "red",
    "toolDiffContext": "muted",

    "syntaxComment": "muted",
    "syntaxKeyword": "purple",
    "syntaxFunction": "accent",
    "syntaxVariable": "fg",
    "syntaxString": "green",
    "syntaxNumber": "yellow",
    "syntaxType": "accent",
    "syntaxOperator": "red",
    "syntaxPunctuation": "muted",

    "thinkingOff": "dim",
    "thinkingMinimal": "muted",
    "thinkingLow": "accent",
    "thinkingMedium": "green",
    "thinkingHigh": "yellow",
    "thinkingXhigh": "purple",
    "bashMode": "green",
    "pythonMode": "yellow",

    "statusLineSep": "dim",
    "statusLineModel": "purple",
    "statusLinePath": "accent",
    "statusLineGitClean": "green",
    "statusLineGitDirty": "yellow",
    "statusLineContext": "accent",
    "statusLineSpend": "muted",
    "statusLineStaged": "green",
    "statusLineDirty": "yellow",
    "statusLineUntracked": "red",
    "statusLineOutput": "fg",
    "statusLineCost": "yellow",
    "statusLineSubagents": "purple"
  }
}
```

然后打开 `/settings`，在 **Dark Theme** 下选择 `ink`。

自定义主题生效期间，omp 监视它的文件。保存一处有效改动，屏幕就会重绘。如果你保存了损坏的文件，omp 保留最后加载成功的版本。

### 颜色值

上面 `colors` 里的每个键都是必需的。每个值是以下之一：

| 值 | 含义 |
|---|---|
| `"#RRGGBB"` | 一个 RGB 颜色。 |
| `0` 到 `255` 的数字 | 终端 256 色调色板里的颜色。 |
| `vars` 里的名字 | 该变量的值。变量可以指向其他变量。 |
| `""` | 终端的默认前景色或背景色。 |

这些键是可选的：

| 键 | 省略时 |
|---|---|
| `assistantMessageText` | 助手的正文使用终端默认文本色。 |
| `mdExtensionLink` | omp 推导出 `mdLink` 的淡化版本。 |
| `thinkingMax` | 用 `thinkingXhigh`。 |
| `btwMode` | 用 `accent`。 |
| `subagent1` 到 `subagent6` | omp 挑选与主题有对比度的子代理名称颜色。 |

自定义主题不能重用内置主题的名字。内置的获胜。

## 覆盖符号

主题可以选一个符号预设并替换单个符号。在 `colors` 旁加一个 `symbols` 块：

```json
{
  "symbols": {
    "preset": "unicode",
    "overrides": {
      "key.esc": "esc",
      "key.enter": "↵",
      "mention.file": "▪",
      "status.success": "ok"
    },
    "spinnerFrames": [".", "o", "O", "o"]
  }
}
```

| 键组 | 改变什么 |
|---|---|
| `key.*` | 按键提示里的字形：`key.esc`、`key.enter`、`key.tab`、`key.space`、`key.backspace`、`key.delete`、`key.up`、`key.down`、`key.left`、`key.right`、`key.ctrl`、`key.alt`、`key.shift`、`key.super`，以及键之间的 `key.joiner`。 |
| `mention.*` | `@` 提及菜单和提及标签里的图标：`mention.file`、`mention.folder`、`mention.model`、`mention.agent`、`mention.session`、`mention.git`、`mention.diff`、`mention.branch`、`mention.commit`、`mention.tag`、`mention.issue`、`mention.pr`、`mention.mcp`、`mention.ssh`、`mention.peer`。 |
| `status.*`、`nav.*`、`tree.*`、`icon.*`、`tool.*` | 状态标记、光标、树线和图标。 |
| `boxRound.*`、`boxSharp.*` | 边框角、边与交叉点。 |

omp 忽略它不认识的键。你设置 `symbolPreset` 时，它会覆盖主题的 `preset`。

## 配置状态栏

运行 `/settings`，打开 **Appearance**，选择一个 **Status Line Preset**：

| 预设 | 显示 |
|---|---|
| `default` | 模型、路径、git、上下文和成本。 |
| `minimal` | 路径和 git。 |
| `compact` | 模型、git、成本和上下文。 |
| `full` | 每个常见片段，包括 token 计数、用量限额和时间。 |
| `nerd` | 细节最多，带 Nerd Font 图标。 |
| `ascii` | 不使用特殊字符。 |
| `custom` | 你列出的片段。 |

想自己搭建，把预设设为 `custom`，并为两侧列出片段：

```yaml
statusLine:
  preset: custom
  leftSegments: [model, path, git, pr]
  rightSegments: [session_name, usage, cost, context_pct]
  segmentOptions:
    model:
      showProvider: true
    path:
      abbreviate: false
```

可用片段：`pi`、`status`、`model`、`mode`、`path`、`git`、`pr`、`subagents`、`token_in`、`token_out`、`token_total`、`token_rate`、`cost`、`context_pct`、`context_total`、`time_spent`、`time`、`session`、`session_name`、`hostname`、`cache_read`、`cache_write`、`cache_hit`、`cache`、`usage`、`collab`、`stream`、`vim`、`tree`。

有几个片段在 `statusLine.segmentOptions` 下接受选项：

| 选项 | 默认值 | 作用 |
|---|---|---|
| `model.showProvider` | `false` | 在模型前加其 provider，例如 `anthropic/Opus 4.8`。 |
| `model.display` | `name` | `name` 显示展示名，`id` 显示确切模型 ID，`full` 两者都显示。 |
| `model.maxLength` | 无 | 在此列数处截断更长的模型标签。 |
| `path.abbreviate` | `true` | 把家目录缩短为 `~`。 |
| `usage.showResetCredits` | `true` | 在用量限额旁显示已存重置徽标。 |
| `pi.showProfile` | `true` | 在 omp 标记上标注当前 profile 名。 |

其他状态栏设置：

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `statusLine.separator` | `powerline-thin` | 片段之间的分隔符：`powerline`、`powerline-thin`、`slash`、`pipe`、`block`、`none` 或 `ascii`。powerline 样式需要 Nerd Font。 |
| `statusLine.sessionAccent` | `true` | 用会话颜色给提示词边框和状态栏着色。 |
| `statusLine.transparent` | `false` | 用终端背景而不是主题的 `statusLineBg`。 |
| `statusLine.compactThinkingLevel` | `true` | 把思考级别显示为模型名上的图标而不是文字。 |
| `statusLine.showHookStatus` | `true` | 在状态栏下方显示来自扩展的状态消息。 |
| `composer.shape` | `band` | 提示词与状态栏的布局。在 `/settings` 的 **Composer Shape** 下挑一个。 |

## 主题加载失败时

如果选中的主题缺失或无效，omp 使用内置 `dark` 主题并显示带原因的警告：

**Theme "ink" could not load; using "dark".** 后接错误。

修好文件，或在 `/settings` 里另选主题。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 你的主题不在列表里 | 把文件直接放进 `~/.omp/agent/themes/` 并以 `.json` 结尾，然后关闭再打开 `/settings`。omp 不读项目文件夹里的主题。 |
| 显示的主题与你选的不同 | 你设置了终端未在用的槽位。请同时设置 **Dark Theme** 和 **Light Theme**。 |
| 警告列出缺失的颜色 | 把上面示例里所有必需的键都加上。 |
| 警告报告颜色或变量有问题 | 用 `#RRGGBB`、`0` 到 `255` 的数字、`""`，或 `vars` 里定义的名字。检查是否有变量互相指向。 |
| 保存文件不重绘 | 先选中该主题。omp 只监视当前生效的自定义主题。 |
| 分隔符或图标显示成方框 | 你的字体缺少这些字形。把 `symbolPreset` 设为 `unicode` 或 `ascii`，把 `statusLine.separator` 设为 `slash` 或 `pipe`。 |

## 相关

- [设置](settings.md)：`config.yml` 在哪里以及如何编辑。
- [使用 omp](using.md)：主题上色的提示词与对话记录。
- [快捷键](keybindings.md)：修改 `key.*` 符号所标注的按键。
