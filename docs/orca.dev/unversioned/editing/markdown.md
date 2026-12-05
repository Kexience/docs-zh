---
source_url: https://orca.dev/docs/editing/markdown
source_hash: sha256:89712a1dbccc6266cb15274214c9ecafb95b3b74b36f79af98bdd8af0efd8ce3
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 富文本 Markdown 编辑器

Markdown 文件默认在富文本编辑器中打开——斜杠菜单、工具栏、图片和代码的内联预览、内部链接自动补全。在 Settings 中选择你默认的 Markdown 视图，或右键视图切换器来设置。随时可以用 `Cmd-Shift-M` 切到原始 Monaco。

Orca 在 macOS、Windows 和 Linux 上把 Markdown 文件注册为可用的 **Open With** 应用，但不会接管你现有的默认编辑器。当你想在富文本编辑器中打开某个文件时，从操作系统的文件关联菜单中选择 Orca。

![富文本 Markdown 编辑器——斜杠菜单、内联预览、内部链接自动补全](https://orca.dev/whats-new/posters/orca-markdown-editor.jpg)

富文本 Markdown 编辑器——斜杠菜单、内联预览、内部链接自动补全

对于超过 600 KB 的文件，Orca 会先打开原始编辑器，以保持输入响应。当你想对那个文件使用富文本编辑器时，在回退横幅中选择 **Open anyway**；该选择持续到该标签页关闭。使用了富文本编辑器无法安全保留的 Markdown 结构的文件，仍会留在原始编辑器中。

## 斜杠菜单

在空行输入 `/` 打开斜杠菜单：标题、列表、代码块、提示块、图片、mermaid 示意图和折叠块。

用 `/toggle-text` 做可折叠笔记，或用 `/toggle-h1` … `/toggle-h5`，让折叠摘要读起来像某个标题级别。嵌套的折叠块可以就地编辑。Orca 把折叠块保存为可移植的 `<details>` / `<summary>` markdown，所以文件在 Orca 之外也能正常预览。

## 提示块

GitHub 风格的 alert 会渲染成带标题的彩色框。首行为 `> [!NOTE]`、`> [!TIP]`、`> [!IMPORTANT]`、`> [!WARNING]` 或 `> [!CAUTION]` 的引用块会显示对应的图标和标题，而不是留下一段带着标记文本的普通引用。凡是 Orca 只读渲染 Markdown 的地方都适用，包括预览。

## 内部链接

输入 `[[` 开始一个 wiki 风格链接。Orca 会在工作区内自动补全文件路径，并插入相对链接。

## 搜索

编辑器内的 Markdown 搜索针对渲染后的文本，而不是原始 Markdown——所以搜索 "Install" 时，无论它是写成 `# Install` 还是 `<h1>Install</h1>`，都能找到该标题。

## 审查标注

在 Orca 的富文本编辑器中审查 Markdown 时，选中渲染后的文本来添加标注，无需切回原始 Markdown。Orca 会把笔记绑定到所选的源码范围，从而在你继续编辑渲染文档时仍能显示该评论。

**Add Review Note** 是一个可改键的快捷键（默认在 [Settings → Shortcuts](../settings.md) 下为 `Cmd+Shift+A` / `Ctrl+Shift+A`）。

## Front matter

YAML 和 TOML front matter 默认会在富文本编辑器和渲染预览中显示，让文档和静态站点文章不必切到原始 Markdown 就能呈现元数据。打开编辑器的 **More actions**（`…`）菜单并选择 **Hide front matter** 即可只看正文；同一个菜单可以切回 **Show front matter**。该开关按文件生效，所以在一个文档里隐藏它不会影响其他文档。

## 表格

在富文本 Markdown 表格中：

| 按键 | 行为 |
| --- | --- |
| **Tab** / **Shift-Tab** | 下一个 / 上一个单元格；在最后一个单元格按 Tab 会插入一行 |
| **Enter** | 移到下一行的单元格；在最后一行则新增一行 |
| 在完全空的行上按 **Backspace** | 删除该行（如果它是最后一行，则删除整个表格） |
| 在空单元格中按 **Backspace**（该行仍有内容） | 跳到上一个单元格 |

用 **Shift-Tab** 减少列表项或代码块中所选行的缩进。

当光标在表格中时，富文本编辑器工具栏会显示一键的**行和列插入 / 删除**控件。右键表格单元格可以在上下文菜单里找到同样的结构命令（Table 子菜单只在目标是表格单元格时出现）。

## 目录

对于长文档，点击编辑器头部里的 **Table of Contents** 按钮（树形图标），会打开一个固定在编辑器左侧的标题大纲。点击标题即可跳转；折叠和展开控件让深层嵌套的章节保持可读。富文本和预览模式下都可用。

## 作为 artifact 分享

在编辑器头部，**Share as artifact** 会通过你已登录的 Orca 账号把打开的 Markdown 文件发布为公开查看链接。支持最多 **10 MiB** 的文件。需要 **Settings → Artifacts → Allow publishing public artifact links**（默认关闭）。当 Orca 仍保有映射时，重新发布会更新同一个链接；在侧边栏的 **Artifacts** 页面管理或删除链接。智能体和脚本可以使用 `orca artifacts share|update|list|delete`——参见 [CLI 参考 → Artifacts](../cli/reference.md#artifact)。
