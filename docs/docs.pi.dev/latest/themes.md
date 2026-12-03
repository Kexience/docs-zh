---
source_url: https://docs.pi.dev/latest/themes
source_hash: sha256:6f11eb43ca6dad4c71bcfa2fc72ac13c013e3cb9383688b88923e0139b2d097c
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 用主题定制 Pi [#customize-pi-with-themes]

主题控制 Pi 在交互模式和 HTML 导出中使用的颜色。Pi 内置 `system`、`dark` 和 `light` 主题。你可以选定一个主题、跟随终端的浅色或深色外观，或创建自己的配色。

## 使用终端的颜色 [#use-your-terminals-colors]

`system` 主题是默认值。它根据终端主题构建 Pi 的配色，因此 Pi 与终端一致，而不自带一套调色板：

- Pi 查询终端的默认前景色、背景色及其 16 种 ANSI 颜色。
- Pi 的每种颜色从某个 ANSI 颜色取色相，例如错误取红色、链接取蓝色。
- Pi 设置每种颜色的明度，使其以最小对比度从背景中突出。正文在背景和每个面板上至少保持 4.5:1 的 WCAG 对比度。
- 终端在浅色与深色之间切换时，Pi 会重新查询颜色并重建主题。

主题会适应终端报告的内容：

| 终端报告 | 结果 |
|---|---|
| 背景色和 ANSI 颜色 | 使用终端调色板的颜色，并针对实际背景排布。 |
| 仅背景色 | 使用 Pi 自己的色相，并针对实际背景排布。 |
| 无 | 使用 ANSI 颜色索引和终端默认颜色，由终端自行渲染。次要文本显示为淡色，面板没有背景色。 |

Pi 启动时向终端查询颜色。终端通常几毫秒内应答，Pi 最多等待 100 ms 再显示启动头部。如果终端未及时应答，Pi 使用 ANSI 颜色回退；若颜色稍后到达（例如慢速 SSH 连接），仍会应用。`system` 是保留名称：同名自定义主题会被忽略。

<a id="selecting-a-theme"></a>

## 选择主题 [#choose-a-theme]

打开 `/settings` 并选择 **Theme**。你可以对所有终端外观使用同一主题，或为浅色和深色终端分别选择主题。

选择会保存为 `theme` [设置](settings.md#terminal-and-display)：

```json
{
  "theme": "dark"
}
```

没有 `theme` 设置时，Pi 使用 `system`。

自动模式先存浅色主题，再存深色主题：

```json
{
  "theme": "light/dark"
}
```

Pi 根据终端报告的背景色和前景色判断终端是浅色还是深色。如果终端未报告背景，Pi 依次使用终端的浅/深通知、`COLORFGBG` 环境变量，最后默认为深色。同一判断既用于选择浅/深主题对中的主题，也用于决定 `system` 的外观。自动模式生效时，终端报告外观变化后 Pi 会切换主题。主题名不能包含 `/`，Pi 把它保留给该设置格式。

使用 `--use-theme` 可以在单次调用中指定初始主题而不修改已保存的设置：

```bash
pi --use-theme light
pi --use-theme light/dark
```

命令行选项见 [CLI 资源](cli.md#resources)。

## 创建自定义主题 [#create-a-custom-theme]

复制一个[内置主题](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/src/modes/interactive/theme)，或新建一个符合 [schema](https://pi.dev/schemas/theme.schema.json) 的 JSON 文件。内置主题使用 OKHSL 颜色，并为多个角色共用的颜色定义变量，因此你可以直接调整色相、饱和度或明度。

1. 把文件保存为 `<agent-dir>/themes/my-theme.json`。智能体目录默认为 `~/.pi/agent`。
2. 把其 `name` 设为 `my-theme`。
3. 修改 `vars` 和 `colors` 中的值。
4. 通过 `/settings` 选择 `my-theme`。

文件名应与主题名一致。Pi 只会热重载来自 `<agent-dir>/themes/<name>.json` 的当前用户主题。从其他来源添加或修改主题后，请运行 `/reload`。

## 理解主题文件 [#understand-the-theme-file]

| 属性 | 必需 | 职责 |
|---|---|---|
| `$schema` | 否 | 启用编辑器中针对 Pi 已发布 schema 的校验与补全。 |
| `name` | 是 | 在选择器和设置中标识主题。必须唯一，不能包含 `/`，也不能是 `system`。 |
| `appearance` | 否 | `"dark"` 或 `"light"`：主题所针对的背景。省略时 Pi 从主题颜色推断。 |
| `vars` | 否 | 定义可复用的颜色值。变量可以引用其他变量。 |
| `colors` | 是 | 为终端 UI 角色分配颜色。schema 标明必需和可选角色。 |
| `export` | 否 | 覆盖 HTML 导出中的页面和面板背景。 |

主题对象是严格模式：只接受文档化的顶层字段和颜色令牌。在 `vars` 下定义可复用的自定义颜色；`colors` 或 `export` 下的自定义键以及额外的顶层元数据都会被拒绝。

颜色可以用六种形式书写：

| 形式 | 示例 | 含义 |
|---|---|---|
| RGB 十六进制 | `"#0af"` 或 `"#00aaff"` | 三位或六位 sRGB 颜色。 |
| OKLCH | `"oklch(62% 0.1 200)"` | 感知明度、色度和色相。 |
| OKHSL | `"okhsl(250 60% 55%)"` | 色相、饱和度和明度。饱和度相对于该色相与明度下 sRGB 色域允许的最大值，因此每个值都在色域内，相同饱和度看起来同样鲜艳。 |
| 256 色索引 | `39` | `0` 到 `255` 的 ANSI 调色板索引。 |
| 变量引用 | `"primary"` | `vars` 中某项的值。 |
| 终端默认色 | `""` | 终端的默认前景色或背景色。 |

终端默认颜色会以终端自身的颜色渲染。当 Pi 需要具体值时（例如 HTML 导出或扩展的颜色计算），它会使用终端报告的默认颜色，或根据主题外观推测的黑或白。

Pi 会解析链式变量引用。缺失变量或循环引用会使主题无效。可用时 Pi 使用真彩色，将 OKLCH 映射到 sRGB 色域，并在 256 色终端上近似颜色。HTML 导出会把 OKHSL 值转换为十六进制，因为 CSS 不支持它们。如果颜色与源值不同，请检查终端的真彩色检测与对比度设置。见[配置你的终端](terminal-setup.md#override-detected-capabilities)。

精确属性、必需颜色和可接受的值类型见[主题 JSON schema](https://pi.dev/schemas/theme.schema.json)。

Pi 会在启动和 `/reload` 时报告无效的主题文件。

## 找到要修改的颜色 [#find-the-color-to-change]

主题颜色描述界面角色，而不是单个组件。可用以下分组在 schema 中找到相关部分：

| 区域 | 颜色名 |
|---|---|
| 通用界面 | `accent`、`border*`、`text`、`muted`、`dim`、`success`、`error`、`warning` |
| 选择与全屏 | `selectedBg`、`searchMatch*`、`scrollbar*` |
| 消息 | `userMessage*`、`customMessage*`、`thinkingText` |
| 工具执行 | `toolPendingBg`、`toolSuccessBg`、`toolErrorBg`、`toolTitle`、`toolOutput` |
| Markdown | `md*` |
| 工具差异 | `toolDiff*` |
| 语法高亮 | `syntax*` |
| 编辑器模式 | `thinking*`、`bashMode` |
| HTML 导出 | `export.pageBg`、`export.cardBg`、`export.infoBg` |

schema 是格式参考。内置主题提供完整取值，可直接复制后调整。

有五种颜色可选，省略时继承另一种颜色：

| 可选颜色 | 回退 |
|---|---|
| `scrollbarTrack` | `muted` |
| `scrollbarThumb` | `text` |
| `searchMatchBg` | `selectedBg` |
| `searchMatchText` | `text` |
| `thinkingMax` | `thinkingXhigh` |

如果省略 `export` 颜色，Pi 从 `userMessageBg` 推导 HTML 页面和面板背景。

## 从项目或包加载主题 [#load-a-theme-from-a-project-or-package]

把项目主题放入 `.pi/themes/`。项目主题只有在授予[项目信任](security.md#understand-project-trust)后才会加载。

也可以通过 `themes` 设置加载主题文件和目录，或在 Pi 包中分发它们。见[配置](configuration.md)、[设置](settings.md#resources)和 [Pi 包](packages.md)。

每个加载的主题必须有唯一名称。Pi 会把重名报告为资源冲突。
