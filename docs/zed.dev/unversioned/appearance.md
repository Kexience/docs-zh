---
source_url: https://zed.dev/docs/appearance
source_hash: sha256:18a934cfee023ca710058229253e6c1a8f6de92818f5fc357071e7b912269e8e
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 外观

自定义 Zed 的视觉外观以符合你的偏好。本指南涵盖主题、字体、图标和其他视觉设置。

关于设置系统如何运作的信息，请参见[所有设置](reference/all-settings.md)。

## 5 分钟定制 Zed

下面这些步骤能让 Zed 变得顺手：

1. **选一个主题**：按 <kbd class="keybinding">cmd-k cmd-t&#124;ctrl-k ctrl-t</kbd> 打开主题选择器。用方向键浏览列表可实时预览主题，按 Enter 应用。

2. **快速切换浅色/深色模式**：按 <kbd class="keybinding">cmd-k cmd-shift-t&#124;ctrl-k ctrl-shift-t</kbd>。如果你当前使用的是静态的 `"theme": "..."` 值，第一次切换会把它转换为带默认主题的动态模式设置。

3. **选择图标主题**：从命令面板运行 <code class="hljs">icon theme selector: toggle</code> 来浏览图标主题。

4. **设置字体**：用 <kbd class="keybinding">cmd-,&#124;ctrl-,</kbd> 打开设置编辑器，搜索 `buffer_font_family`，把它设置为你偏好的编程字体。

5. **调整字号**：在同一个设置编辑器中搜索 `buffer_font_size` 和 `ui_font_size`，调整编辑器文本和界面文本的字号。

就这么简单。现在你已经拥有个性化的 Zed 配置了。

## 主题

从扩展页面（<code class="hljs">zed: extensions</code>）安装主题，然后用主题选择器（<kbd class="keybinding">cmd-k cmd-t&#124;ctrl-k ctrl-t</kbd>）在它们之间切换。

Zed 支持为浅色和深色模式分别设置主题，并根据你的系统偏好自动切换：

```json 
{
  "theme": {
    "mode": "system",
    "light": "One Light",
    "dark": "One Dark"
  }
}
```

你也可以覆盖特定的主题属性以实现细粒度控制。

→ [主题文档](./themes.md)

## 图标主题

自定义项目面板和标签页中的文件与文件夹图标。使用图标主题选择器（命令面板中的 <code class="hljs">icon theme selector: toggle</code>）浏览可用的图标主题。

与配色主题一样，图标主题支持独立的浅色和深色变体：

```json 
{
  "icon_theme": {
    "mode": "system",
    "light": "Zed (Default)",
    "dark": "Zed (Default)"
  }
}
```

→ [图标主题文档](./icon-themes.md)

## 字体

Zed 针对不同场景使用三项字体设置及其回退项：

| 设置                   | 用于                  |
| ------------------------- | ------------------------- |
| `buffer_font_family`      | 编辑器文本               |
| `buffer_font_fallbacks`   | 编辑器文本               |
| `ui_font_family`          | 界面元素        |
| `ui_font_fallbacks`       | 界面元素        |
| `terminal.font_family`    | [终端](./terminal.md) |
| `terminal.font_fallbacks` | [终端](./terminal.md) |

配置示例：

```json 
{
  "buffer_font_family": "JetBrains Mono",
  "buffer_font_fallbacks": ["Nerd Font"],
  "buffer_font_size": 14,
  "ui_font_family": "Inter",
  "ui_font_fallbacks": ["Nerd Font"],
  "ui_font_size": 16,
  "terminal": {
    "font_family": "JetBrains Mono",
    "font_fallbacks": ["Nerd Font"],
    "font_size": 14
  }
}
```

### 字体连字

要禁用字体连字：

```json 
{
  "buffer_font_features": {
    "calt": false
  }
}
```

### 行高

使用 `buffer_line_height` 调整行间距：

- `"comfortable"` — 1.618 倍（默认）
- `"standard"` — 1.3 倍
- `{ "custom": 1.5 }` — 自定义倍数

## 界面元素

Zed 对界面元素提供了广泛的控制，包括：

- **标签栏** — 显示/隐藏、导航按钮、文件图标、git 状态
- **状态栏** — 语言选择器、光标位置、行尾符
- **滚动条** — 可见性、git 差异指示器、搜索结果
- **缩略图** — 代码总览显示
- **装订线** — 行号、折叠指示器、断点
- **面板** — 项目面板、终端、智能体面板的尺寸与停靠

→ 所有界面元素设置见[视觉定制文档](./visual-customization.md)

## 接下来

- [所有设置](reference/all-settings.md) — 完整的设置参考
- [快捷键](./key-bindings.md) — 自定义键盘快捷键
- [Vim 模式](./vim.md) — 启用模态编辑
