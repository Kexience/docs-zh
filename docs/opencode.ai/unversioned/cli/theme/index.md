---
source_url: https://opencode.ai/docs/cli/theme/
source_hash: sha256:bb46a7a93e8a7d0cd0eb11403a4dc3bbdf7f5b7a78a40d8e6e217f79b2a6dabb
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# CLI 主题

OpenCode 内置了许多适用于浅色和深色模式的主题。你可以在设置中选择一个，也可以调配自己的颜色。

## 选择主题

按 `Ctrl+P`，选择 **Open settings**，然后打开 **Theme**。默认主题是 `opencode`。之前的默认主题仍以 `opencode-classic` 提供。

你也可以在全局 [CLI 设置](../config/index.md) 中设置主题和模式：

```json title="~/.config/opencode/cli.json"
{
  "$schema": "https://opencode.ai/v2/cli.json",
  "theme": {
    "name": "tokyonight",
    "mode": "dark"
  }
}
```

运行 `/themes` 可在不打开设置的情况下更改主题。

## 系统颜色

当 OpenCode 能读取终端调色板时，主题选择器会包含 `system` 主题。它会从终端的前景色、背景色和 ANSI 调色板派生颜色。

主题名 `system` 选择从终端派生的颜色。模式 `system` 跟随终端的浅色或深色外观。

## 模式

使用 `system` 跟随终端外观，或将主题锁定为浅色或深色模式：

| 模式 | 行为 |
| --- | --- |
| `system` | 跟随终端检测到的浅色或深色外观。 |
| `dark` | 始终使用主题的深色配色。 |
| `light` | 始终使用主题的浅色配色。 |

这映射到 CLI 配置中 `theme` 内的 `mode` 字段。如果自定义主题只提供一种模式，那么当请求另一种模式时，OpenCode 会使用该模式。

## 添加主题

要添加下载或从他人处获得的主题，请将其 JSON 文件复制到全局主题目录：

```bash
cp theme.json ~/.config/opencode/themes/
```

你也可以将主题放入项目的 `.opencode/themes` 目录，使其仅在该项目中可用。

文件名会成为主题名。例如，`my-theme.json` 显示为 `my-theme`。添加文件后重启 OpenCode，然后运行 `/themes` 选择它。

OpenCode 仅读取 `.json` 文件。越靠近当前目录的主题会替换同名的全局主题或父级主题。

## 在插件中使用主题

[TUI 插件](../../build/plugins/cli/index.md) 通过 `context.theme` 读取解析后的颜色，并通过 `context.themeMode` 读取当前活动模式。使用语义令牌，使插件遵循所选主题：

```tsx title="Inside a TUI plugin component"
import { usePlugin } from "@opencode/plugin/tui"

function Status() {
  const context = usePlugin()
  return <text fg={context.theme.text.base}>Ready</text>
}
```

公共 TUI 插件 API 不注册主题。请通过上述目录中的 JSON 文件添加自定义主题定义。

## 创建主题

使用我们的 [主题工具](https://opencode.ai/theme/) 创建或编辑主题。该工具可让你轻松理解结构、修改结构并定义自定义颜色。以下说明仅供参考。

主题将共享语义令牌与各模式专用的调色板分开：

| 部分 | 用途 |
| --- | --- |
| `base` | 由每种模式共享的完整令牌树。 |
| `light`, `dark` | 该模式的完整色相调色板以及可选的令牌覆盖。 |

每个主题都提供完整的 `base`，并至少定义 `light` 或 `dark` 之一。模式会继承文件中的 `base`；它们不会继承内置 OpenCode 主题，也不会相互继承。

以下示例仅展示与各概念相关的部分。自定义之前，请使用主题编辑器生成完整文件。

### 结构

将两种模式都会使用的颜色放入 `base`，然后按需在 `light` 或 `dark` 中覆盖它们：

```json title="theme.json (excerpt)"
{
  "$schema": "https://opencode.ai/theme.json",
  "base": {
    "text": {
      "base": "$hue.neutral.200",
      "muted": "$hue.neutral.400"
    }
  },
  "light": {
    "hue": {}
  },
  "dark": {
    "hue": {},
    "text": {
      "muted": "$hue.neutral.300"
    }
  }
}
```

完整的 `base` 提供每个语义令牌。每种模式提供每个必需的色相，并可覆盖基础令牌树的任意部分。

### 颜色与引用

颜色可以是十六进制值、`"transparent"`，或对另一个主题颜色的引用：

```json title="Inside base or a mode"
{
  "text": {
    "base": "#eeeeee",
    "muted": "$hue.neutral.400"
  },
  "border": {
    "base": "$text.muted"
  }
}
```

### 色相

色相是九级色阶。每种模式定义八个基础色相和三个别名：

| 类型 | 值 |
| --- | --- |
| 基础 | `gray`, `red`, `orange`, `yellow`, `green`, `cyan`, `blue`, `purple` |
| 别名 | `accent`, `interactive`, `neutral` |
| 级别 | `100`, `200`, `300`, `400`, `500`, `600`, `700`, `800`, `900` |

为基础色相定义全部九个级别，或将一个色相设为另一个色相的别名：

```json title="Inside light or dark"
{
  "hue": {
    "purple": {
      "100": "#b38ff4",
      "200": "#9d7cd8",
      "300": "#8869bd",
      "400": "#7357a2",
      "500": "#5f4688",
      "600": "#4b356f",
      "700": "#392557",
      "800": "#271640",
      "900": "#17072b"
    },
    "accent": "$hue.purple"
  }
}
```

色相级别遵循该模式的对比度方向。浅色主题从 `100` 的深色到 `900` 的浅色；深色主题从 `100` 的浅色到 `900` 的深色。

`base` 中的 `categorical` 数组设置用于区分 agent 和其他重复项的有序色相：

```json title="Inside base"
{
  "categorical": ["accent", "purple", "green", "blue"]
}
```

### 语义令牌

语义令牌将颜色分配给 UI 角色。组件使用这些角色，而不是直接选择颜色。

| 分组 | 用途 |
| --- | --- |
| `text` | 基础、弱化、淡化、选中、操作、表单字段和反馈文本。`faint` 默认为 `muted`。 |
| `background` | 基础、选中、抬升表面、操作、表单字段和反馈填充。 |
| `border`, `scrollbar` | 边框和滚动条颜色。 |
| `diff` | 新增、删除、上下文、高亮和行号颜色。 |
| `syntax` | 源代码高亮。 |
| `markdown` | Markdown 元素。 |

例如，`text.muted` 控制次要文本，而 `background.raised` 定义逐级抬升的表面：

```json title="Inside base"
{
  "text": {
    "base": "$hue.neutral.200",
    "muted": "$hue.neutral.400"
  },
  "background": {
    "base": "$hue.neutral.800",
    "raised": {
      "base": "$hue.neutral.700",
      "high": "$hue.neutral.600",
      "max": "$hue.neutral.500"
    }
  }
}
```

`text.selection` 和 `background.selection` 为你用鼠标或键盘选中的文本着色。它们默认取聚焦的主操作，即 `background.action.primary.$focused` 上的 `text.action.primary.$focused`。

语法键为 `comment`、`keyword`、`function`、`variable`、`string`、`number`、`type`、`operator` 和 `punctuation`。

Markdown 键为 `text`、`heading`、`link`、`linkText`、`code`、`blockQuote`、`emphasis`、`strong`、`horizontalRule`、`listItem`、`listEnumeration`、`image`、`imageText` 和 `codeBlock`。

### 操作与状态

操作有 `primary`、`secondary` 和 `destructive` 变体。操作和表单字段使用 `base` 以及可选的交互状态：

```json title="Inside base or a mode"
{
  "text": {
    "action": {
      "primary": {
        "base": "$hue.interactive.400",
        "$hovered": "$hue.interactive.300",
        "$disabled": "$hue.neutral.600"
      }
    }
  }
}
```

状态键为 `$hovered`、`$focused`、`$pressed`、`$selected` 和 `$disabled`。未指定的状态使用该操作或表单字段的 `base` 颜色。

### 对话框表面

面板、对话框、菜单和 toast 会从 `background.raised` 中选择其深度。对话框还可以通过 `@dialog` 额外覆盖语义令牌：

```json title="Inside base or a mode"
{
  "@dialog": {
    "background": {
      "base": "$background.raised.base",
      "action": {
        "primary": {
          "$hovered": "$background.raised.high"
        }
      }
    }
  }
}
```

应用 `@dialog` 后，TUI 会再次解析引用，因此引用 `$background.base` 的令牌会跟随对话框背景。上下文操作的 `base` 会成为其未指定状态的兜底值；显式状态覆盖仍然优先。
