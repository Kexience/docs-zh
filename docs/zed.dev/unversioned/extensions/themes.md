---
source_url: https://zed.dev/docs/extensions/themes
source_hash: sha256:4f4285b46d3b7b1116ed38e5b695fdaa56aed10ba97ab176b864e9ab464d909a
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 主题

扩展中的 `themes` 目录应包含一个或多个主题文件。

每个主题文件都应遵循 [`https://zed.dev/schema/themes/v0.2.0.json`](https://zed.dev/schema/themes/v0.2.0.json) 中指定的 JSON schema。

关于创建主题的更多背景，见[这篇博客文章](https://zed.dev/blog/user-themes-now-in-preview)。

## 主题 JSON 结构

Zed 主题的结构定义在 [Zed 主题 JSON Schema](https://zed.dev/schema/themes/v0.2.0.json) 中。

一个 Zed 主题由一个主题族对象构成，包括：

- `name`：主题族的名称
- `author`：主题族作者的名称
- `themes`：属于该主题族的 Theme 数组

一个 Theme 对象的核心组成部分包括：

1. 主题元数据：

   - `name`：主题的名称
   - `appearance`：取值为 "light" 或 "dark"

2. `style` 下的样式属性，例如：

   - `background`：主背景色
   - `foreground`：主文本颜色
   - `accent`：用于高亮和强调的强调色

3. 语法高亮：

   - `syntax`：一个对象，包含各种语法元素（例如关键字、字符串、注释）的颜色定义

4. 界面元素：

   - 各种界面组件的颜色，例如：
     - `element.background`：界面元素的背景色
     - `border`：不同状态（普通、聚焦、选中）的边框颜色
     - `text`：不同状态（普通、弱化、强调）的文本颜色

5. 编辑器专用颜色：

   - 编辑器相关元素的颜色，例如：
     - `editor.background`：编辑器背景色
     - `editor.gutter`：行号槽颜色
     - `editor.line_number`：行号颜色

6. 终端颜色：
   - 集成终端的 ANSI 颜色定义

## 设计你的主题

你可以使用 [Zed 的主题构建器](https://zed.dev/theme-builder) 基于已有主题设计你自己的自定义主题。

该工具让你微调并预览 Zed 中各个界面的外观。
然后你可以导出 JSON 并在 Zed 的扩展商店中发布它。
