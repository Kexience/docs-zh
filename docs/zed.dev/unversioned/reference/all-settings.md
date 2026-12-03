---
source_url: https://zed.dev/docs/reference/all-settings
source_hash: sha256:cd359dfd13c25925e7ca7f4ff33202868cbbaf0e8c371d569abb5729d01b163b
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 全部设置

这是所有 Zed 设置的完整参考。

你可能还想更改你的[主题](../themes.md)、配置你的[键绑定](../key-bindings.md)、设置[任务](../tasks.md)，或安装[扩展](../extensions.md)。

# 设置

下面各节记录 Zed 支持的设置。
用 <code class="hljs">zed: open settings</code> 打开设置编辑器并搜索某个设置项，或把 JSON 配置添加到你的 `settings.json` 中。
此处显示的默认值是顶层默认值；语言、平台和发布通道的覆盖可能会改变它们。

## 无障碍模式 {#accessible-mode}

> **警告：** 无障碍模式是实验性的且不完整，可能无法按预期工作。

- 说明：针对辅助技术优化界面，包括让应用程序菜单保持展开并可单独访问。
- 设置项：`accessible_mode`
- 默认值：`false`

**选项**

`boolean` 值

## 活动窗格修饰

- 说明：应用于活动窗格的样式设置。
- 设置项：`active_pane_modifiers`
- 默认值：

```json 
{
  "active_pane_modifiers": {
    "border_size": 0.0,
    "inactive_opacity": 1.0
  }
}
```

### 边框大小

- 说明：活动窗格周围边框的大小。设为 0 时，活动窗格没有边框。边框绘制在内侧。
- 设置项：`border_size`
- 默认值：`0.0`

**选项**

非负 `float` 值

### 非活动不透明度

- 说明：非活动面板的不透明度。设为 1.0 时，非活动窗格与活动窗格的不透明度相同。设为 0 时，非活动窗格的内容不可见。取值会被限制在 [0.0, 1.0] 范围内。
- 设置项：`inactive_opacity`
- 默认值：`1.0`

**选项**

`float` 值

## 缩放时的内边距 {#zoomed-padding}

- 说明：在缩放后的中间窗格周围以及缩放后停靠面板的内边缘添加内边距。
- 设置项：`zoomed_padding`
- 默认值：`true`

**选项**

`boolean` 值

## 底部停靠区布局

- 说明：控制底部停靠区相对于左右停靠区的布局。
- 设置项：`bottom_dock_layout`
- 默认值：`"contained"`

**选项**

1. 把底部停靠区包含在内，把窗口的完整高度让给左右停靠区。

```json 
{
  "bottom_dock_layout": "contained"
}
```

2. 让底部停靠区占满窗口宽度，截断左右停靠区。

```json 
{
  "bottom_dock_layout": "full"
}
```

3. 让底部停靠区左对齐，截断左侧停靠区，并把窗口的完整高度让给右侧停靠区。

```json 
{
  "bottom_dock_layout": "left_aligned"
}
```

4. 让底部停靠区右对齐，把窗口的完整高度让给左侧停靠区，并截断右侧停靠区。

```json 
{
  "bottom_dock_layout": "right_aligned"
}
```

## 智能体面板 {#agent-panel}

要配置面板尺寸，请打开设置编辑器并搜索 "Agent Panel Default Width" 或 "Agent Panel Flexible Sizing"。

### 默认宽度 {#agent-panel-default-width}

- 说明：当智能体面板停靠在左侧或右侧且 `agent.flexible` 为 `false` 时，默认的固定像素宽度。
- 设置项：`agent.default_width`
- 默认值：`640`

### 弹性尺寸 {#agent-panel-flexible-sizing}

- 说明：智能体面板停靠在左侧或右侧时是否使用弹性（按比例）尺寸。启用后，`agent.default_width` 不再控制面板宽度，双击面板外侧的调整大小手柄会恢复默认比例。
- 设置项：`agent.flexible`
- 默认值：`true`

**选项**

`boolean` 值

要使用固定的重置宽度，请在设置编辑器中禁用弹性尺寸。或者把以下内容添加到你的 settings.json：

```json 
{
  "agent": {
    "default_width": 640,
    "flexible": false
  }
}
```

关于其他面板外观设置，见[智能体面板视觉自定义](../visual-customization.md#agent-panel)。

### 会话侧栏位置 {#agent-threads-sidebar-position}

- 说明：窗口的哪一侧显示[会话侧栏](../ai/parallel-agents.md#threads-sidebar)。
- 设置项：`agent.threads_sidebar.position`
- 默认值：`"left"`

**选项**

`"left"` 或 `"right"`。

打开设置编辑器并搜索 "Threads Sidebar Position"。或者把以下内容添加到你的 `settings.json`：

```json 
{
  "agent": {
    "threads_sidebar": {
      "position": "right"
    }
  }
}
```

### 会话侧栏默认宽度 {#agent-threads-sidebar-default-width}

- 说明：[会话侧栏](../ai/parallel-agents.md#threads-sidebar)的默认像素宽度。
- 设置项：`agent.threads_sidebar.default_width`
- 默认值：`300`

**选项**

`200` 到 `800` 像素（含）之间的数字。超出此范围的值会被限制到最近的边界。

打开设置编辑器并搜索 "Threads Sidebar Default Width"。或者把以下内容添加到你的 `settings.json`：

```json 
{
  "agent": {
    "threads_sidebar": {
      "default_width": 360
    }
  }
}
```

更改此设置会立即更新侧栏宽度，即使你之前手动调整过它。你也可以双击分隔条，把侧栏重置为所配置的宽度。

如果旧版本 Zed 保存的宽度与之前的默认值 300 像素不同，则保留该宽度。保存的宽度为 300 像素时会改用此设置。

### 会话侧栏自动打开 {#agent-threads-sidebar-auto-open}

- 说明：在已有窗口中打开文件夹时是否自动打开[会话侧栏](../ai/parallel-agents.md#threads-sidebar)。
- 设置项：`agent.threads_sidebar.auto_open`
- 默认值：`true`

**选项**

`true` 或 `false`。

这适用于文件夹在已有窗口（而不是新窗口）中打开的情况，也就是 `default_open_behavior` 或 `cli_default_open_behavior` 设为 `existing_window` 时。设为 `false` 时，文件夹仍会在该窗口中打开，但侧栏会保持关闭，直到你用 <code class="hljs">multi workspace: toggle workspace sidebar</code> 打开它。

打开设置编辑器并搜索 "Threads Sidebar Auto Open"。或者把以下内容添加到你的 `settings.json`：

```json 
{
  "agent": {
    "threads_sidebar": {
      "auto_open": false
    }
  }
}
```

## 智能体界面字体系列 {#agent-ui-font-family}

- 说明：智能体面板中智能体响应的字体系列。
- 设置项：`agent_ui_font_family`
- 默认值：`null`（继承 `ui_font_family`）

**选项**

一个字体系列名称，或不设置以继承所配置的 `ui_font_family`。

## 智能体缓冲区字体系列 {#agent-buffer-font-family}

- 说明：智能体面板的消息编辑器、用户消息和代码所用的字体系列。
- 设置项：`agent_buffer_font_family`
- 默认值：`null`（继承 `buffer_font_family`）

**选项**

一个字体系列名称，或不设置以继承所配置的 `buffer_font_family`。

## 智能体缓冲区字号 {#agent-buffer-font-size}

- 说明：智能体面板的消息编辑器、用户消息和代码的字号，以像素为单位。
- 设置项：`agent_buffer_font_size`
- 默认值：`12`

**选项**

`6` 到 `100` 像素（含）之间的数字。

## 智能体界面字号

- 说明：智能体面板中文本的字号。未设置时继承界面字号。
- 设置项：`agent_ui_font_size`
- 默认值：`null`

**选项**

`6` 到 `100` 像素（含）之间的 `integer` 值

## 允许重新换行

- 说明：控制当前语言作用域中允许在何处执行 <code class="hljs">editor: rewrap</code> 操作
- 设置项：`allow_rewrap`
- 默认值：`"in_comments"`

**选项**

1. 只在注释中允许重新换行：

```json 
{
  "allow_rewrap": "in_comments"
}
```

2. 只在选区中允许重新换行：

```json 
{
  "allow_rewrap": "in_selections"
}
```

3. 在任何位置都允许重新换行：

```json 
{
  "allow_rewrap": "anywhere"
}
```

> 注意：此设置在 [Vim 模式](../vim.md)中无效，因为那里已经允许在任何位置重新换行。

## 自动缩进

- 说明：控制输入时的自动缩进行为。可以按语言分别指定。
- 设置项：`auto_indent`
- 默认值：`syntax_aware`

**选项**

1. `syntax_aware`，根据语法上下文调整缩进，使用 Tree-sitter 分析代码结构：

```json 
{
  "auto_indent": "syntax_aware"
}
```

2. `preserve_indent`，开始新行时保持当前行的缩进，不按语法调整：

```json 
{
  "auto_indent": "preserve_indent"
}
```

3. `none`，禁用自动缩进，新行从第 0 列开始：

```json 
{
  "auto_indent": "none"
}
```

## 粘贴时自动缩进

- 说明：是否根据上下文调整粘贴内容的缩进
- 设置项：`auto_indent_on_paste`
- 默认值：`true`

**选项**

`boolean` 值

## 自动安装扩展

- 说明：定义要自动安装或永不安装的扩展。
- 设置项：`auto_install_extensions`
- 默认值：`{ "html": true }`

**选项**

你可以通过列出[扩展安装位置](../extensions/installing-extensions.md#installation-location)下的子文件夹，找到当前已安装扩展的名称：

在 macOS 上：

```sh
ls ~/Library/Application\ Support/Zed/extensions/installed/
```

在 Linux 上：

```sh
ls ~/.local/share/zed/extensions/installed
```

在 Windows 上：

```pwsh
Get-ChildItem "$env:LOCALAPPDATA\Zed\extensions\installed" -Name
```

定义应安装（`true`）或永不安装（`false`）的扩展。

```json 
{
  "auto_install_extensions": {
    "html": true,
    "dockerfile": true,
    "docker-compose": false
  }
}
```

## 建议扩展

- 说明：是否根据你打开的文件建议安装扩展。
- 设置项：`suggest_extensions`
- 默认值：`true`

**选项**

`boolean` 值

```json 
{
  "suggest_extensions": false
}
```

## 自动更新扩展

- 说明：为特定扩展禁用自动更新。
- 设置项：`auto_update_extensions`
- 默认值：`{}`

**选项**

默认情况下，每个已安装的扩展都会在 Zed 启动时自动更新。
在此处添加某个扩展并设为 `false`，可以把它固定为当前已安装的版本。

```json 
{
  "auto_update_extensions": {
    "html": false
  }
}
```

在扩展页面（<code class="hljs">zed: extensions</code>）中，从某个扩展的 `⋯` 菜单中选择 **Install Another Version…** 会自动完成这一操作。

## 已授予的扩展能力 {#granted-extension-capabilities}

- 说明：限制扩展允许做的事情：运行进程、下载文件和安装 npm 包。
- 设置项：`granted_extension_capabilities`
- 默认值：

```json 
{
  "granted_extension_capabilities": [
    { "kind": "process:exec", "command": "*", "args": ["**"] },
    { "kind": "download_file", "host": "*", "path": ["**"] },
    { "kind": "npm:install", "package": "*" }
  ]
}
```

默认情况下，对扩展不施加任何限制。

> **警告：** 此设置是实验性的，可能会以向后不兼容的方式变化。
> 限制会同时作用于所有扩展。请预期需要被撤销能力的扩展会停止工作。

这些模式不是 glob：`*` 精确匹配一个完整的值，例如命令、主机、包、参数或路径段，而作为最后一个元素的 `**` 匹配所有剩余的值。
示例见[限制能力](../extensions/capabilities.md#restricting-capabilities)。

## 音频 {#audio}

- 说明：为通话选择音频设备。
- 设置项：`audio`
- 默认值：

```json 
{
  "audio": {
    "experimental.output_audio_device": null,
    "experimental.input_audio_device": null
  }
}
```

在设置编辑器中选择设备，它会把设备 ID 存储在这些字段中。
使用 `null` 表示系统默认值。
不可用的设备会回退到系统默认值。
点号是字面属性名称的一部分，而不是嵌套对象。
更多信息见[音频设置](../collaboration/overview.md#audio-settings)。

## 自动保存

- 说明：何时自动保存被编辑的缓冲区。
- 设置项：`autosave`
- 默认值：`off`

**选项**

1. 要禁用自动保存，把它设为 `off`：

```json 
{
  "autosave": "off"
}
```

2. 要在焦点变化时自动保存，使用 `on_focus_change`：

```json 
{
  "autosave": "on_focus_change"
}
```

3. 要在活动窗口变化时自动保存，使用 `on_window_change`：

```json 
{
  "autosave": "on_window_change"
}
```

4. 要在不活动一段时间后自动保存，使用 `after_delay`：

```json 
{
  "autosave": {
    "after_delay": {
      "milliseconds": 1000
    }
  }
}
```

请注意，关闭未保存的标签页时会触发保存，即使这早于所配置的不活动时长。

## 点击时自动滚动

- 说明：在可见文本区域边缘附近点击时是否滚动。
- 设置项：`autoscroll_on_clicks`
- 默认值：`false`

**选项**

`boolean` 值

## 自动签名帮助

- 说明：当光标位于括号内时在编辑器中显示方法签名。
- 设置项：`auto_signature_help`
- 默认值：`false`

**选项**

`boolean` 值

### 编辑后显示签名帮助

- 说明：是否在补全或插入括号对之后显示签名帮助。如果启用了 `auto_signature_help`，此设置也会被视为已启用。
- 设置项：`show_signature_help_after_edits`
- 默认值：`false`

**选项**

`boolean` 值

## 自动更新

- 说明：是否自动检查更新。
- 设置项：`auto_update`
- 默认值：`true`

**选项**

`boolean` 值

## 基础键位映射

- 说明：基础键绑定方案。基础键位映射可以被用户键位映射覆盖。
- 设置项：`base_keymap`
- 默认值：`Zed`

**选项**

1. Zed

```json 
{
  "base_keymap": "Zed"
}
```

2. VS Code

```json 
{
  "base_keymap": "VSCode"
}
```

3. Atom

```json 
{
  "base_keymap": "Atom"
}
```

4. JetBrains

```json 
{
  "base_keymap": "JetBrains"
}
```

5. Sublime Text

```json 
{
  "base_keymap": "SublimeText"
}
```

6. TextMate

```json 
{
  "base_keymap": "TextMate"
}
```

7. Emacs

```json 
{
  "base_keymap": "Emacs"
}
```

8. Cursor

```json 
{
  "base_keymap": "Cursor"
}
```

9. 无

```json 
{
  "base_keymap": "None"
}
```

## 缓冲区字体系列

- 说明：用于在编辑器中渲染文本的字体名称。
- 设置项：`buffer_font_family`
- 默认值：`.ZedMono`。它目前是[Lilex](https://lilex.myrt.co) 的别名。

**选项**

用户系统上安装的任意字体系列名称，或 `".ZedMono"`。

## 缓冲区字体特性

- 说明：为编辑器中的文本启用的 OpenType 特性。
- 设置项：`buffer_font_features`
- 默认值：`null`
- 平台：macOS 和 Windows。

**选项**

Zed 支持可为给定缓冲区或终端字体启用或禁用的所有 OpenType 特性，也支持为字体特性设置值。

例如，要禁用字体连字，请把以下内容添加到你的设置中：

```json 
{
  "buffer_font_features": {
    "calt": false
  }
}
```

你也可以设置其他 OpenType 特性，例如把 `cv01` 设为 `7`：

```json 
{
  "buffer_font_features": {
    "cv01": 7
  }
}
```

## 缓冲区字体后备

- 说明：设置缓冲区文本的字体后备，它会与平台默认的后备字体合并。
- 设置项：`buffer_font_fallbacks`
- 默认值：`null`
- 平台：macOS 和 Windows。

**选项**

例如，要把 `Nerd Font` 用作后备字体，请把以下内容添加到你的设置中：

```json 
{
  "buffer_font_fallbacks": ["Nerd Font"]
}
```

## 缓冲区字号

- 说明：编辑器中文本的默认字号。
- 设置项：`buffer_font_size`
- 默认值：`15`

**选项**

`6` 到 `100` 像素（含）之间的字号

## 缓冲区字重

- 说明：编辑器中文本的默认字重。
- 设置项：`buffer_font_weight`
- 默认值：`400`

**选项**

`100` 到 `900` 之间的 `integer` 值

## 缓冲区行高

- 说明：编辑器中文本的默认行高。
- 设置项：`buffer_line_height`
- 默认值：`"comfortable"`

**选项**

`"standard"`、`"comfortable"` 或 `{ "custom": float }`（`1` 为紧凑，`2` 为宽松）

## 居中布局

- 说明：居中布局模式的配置。
- 设置项：`centered_layout`
- 默认值：

```json 
{
  "centered_layout": {
    "left_padding": 0.2,
    "right_padding": 0.2
  }
}
```

**选项**

`left_padding` 和 `right_padding` 选项定义居中布局模式激活时，中间窗格的左右内边距相对于工作区的宽度比例。有效取值范围是 `0` 到 `0.4`。

## 文件删除时关闭

- 说明：当编辑器标签页对应的文件从磁盘删除时，是否自动关闭这些标签页。
- 设置项：`close_on_file_delete`
- 默认值：`false`

**选项**

`boolean` 值

启用后，此设置会自动关闭已从文件系统删除的文件的标签页。这对涉及经常创建和删除的临时或草稿文件的工作流特别有用。禁用时（默认），已删除的文件保持打开，并在其标签页标题上显示删除线。

> 注意：脏文件（有未保存更改的文件）即使启用此设置也不会被自动关闭，以确保你不会丢失未保存的工作。

## 切换时关闭面板

- 说明：当面板已获得焦点时再次调用该面板的 `ToggleFocus` 操作，是否关闭面板，而不是仅仅把焦点移回编辑器。这只适用于面板的焦点切换操作，不适用于其常规的可见性切换操作。
- 设置项：`close_panel_on_toggle`
- 默认值：`false`

**选项**

`boolean` 值

## 代码透镜

- 说明：是否以及如何显示来自语言服务器的代码透镜。代码透镜显示上下文信息，例如引用数量、实现以及语言服务器提供的其他元数据。
- 设置项：`code_lens`
- 默认值：`off`

**选项**

1. `off`：不查询也不显示代码透镜。
2. `on`：在代码元素上方显示来自语言服务器的代码透镜。
3. `menu`：在代码操作菜单中显示代码透镜。

```json 
{
  "code_lens": "on"
}
```

## 命令面板

### 使用命令历史

- 说明：在命令面板中排序时是否使用命令历史排名。
- 设置项：`command_palette.use_command_history`
- 默认值：`true`

禁用此设置不会清除历史。

```json 
{
  "command_palette": {
    "use_command_history": false
  }
}
```

## 命令别名 {#command-aliases}

- 说明：把精确的命令面板查询映射到替代查询或操作名称。
- 设置项：`command_aliases`
- 默认值：`{}`

例如：

```json 
{
  "command_aliases": {
    "W": "workspace::Save"
  }
}
```

见[命令助记符](../vim.md#command-mnemonics)。

## 补全菜单 {#completion-menu}

这些顶层设置控制补全菜单。

| 设置项 | 默认值 | 说明 |
| ----------------------------- | --------- | ----------------------------------------------------------------------------------------- |
| `completion_menu_scrollbar`   | `"never"` | 滚动条可见性：`"auto"`、`"system"`、`"always"` 或 `"never"`。 |
| `completion_detail_alignment` | `"left"`  | 补全详情的对齐方式：`"left"` 或 `"right"`。 |
| `completion_menu_item_kind`   | `"off"`   | 使用 `"symbol"` 显示按语法着色的单字母类型徽标，或用 `"off"` 隐藏它们。 |

见[编辑器补全设置](../visual-customization.md#editor-lsp)。

## 确认退出

- 说明：关闭应用程序前是否提示用户确认。
- 设置项：`confirm_quit`
- 默认值：`false`

**选项**

`boolean` 值

## Copilot {#copilot}

- 说明：共享的 Copilot Chat 和编辑预测设置。
- 设置项：`copilot`
- 默认值：

```json 
{
  "copilot": {
    "enterprise_uri": null
  }
}
```

把 `enterprise_uri` 设为你的企业实例 URL。
预测专用的设置属于 `edit_predictions.copilot` 下的设置。
见 [Copilot Enterprise](../ai/use-an-existing-subscription.md#copilot-enterprise)。

## 诊断最高严重级别

- 说明：使用哪个级别来过滤编辑器中显示的诊断
- 设置项：`diagnostics_max_severity`
- 默认值：`all`

**选项**

1. 允许所有诊断（默认）：

```json 
{
  "diagnostics_max_severity": "all"
}
```

2. 只显示错误：

```json 
{
  "diagnostics_max_severity": "error"
}
```

3. 显示错误和警告：

```json 
{
  "diagnostics_max_severity": "warning"
}
```

4. 显示错误、警告和信息：

```json 
{
  "diagnostics_max_severity": "info"
}
```

5. 显示所有内容，包括提示：

```json 
{
  "diagnostics_max_severity": "hint"
}
```

## 差异视图样式

- 说明：如何在编辑器中显示差异。
- 设置项：`diff_view_style`
- 默认值：`"split"`

**选项**

- `"unified"`：把新增和删除的行垂直堆叠，内联显示更改
- `"split"`：在两个独立窗格中并排显示旧版本和新版本（默认）

更多细节见 [Git 文档](../git.md#diff-view-styles)。

## 拆分差异最小宽度 {#minimum-split-diff-width}

- 说明：拆分差异切换到统一视图之前的最小编辑器宽度，以 em 宽度为单位。
- 设置项：`minimum_split_diff_width`
- 默认值：`100`

**选项**

非负数字。
`0` 会禁用自动回退到统一视图。
见[差异视图样式](../git.md#diff-view-styles)。

## 启用词级差异 {#word-diff-enabled}

- 说明：在修改过的行内高亮发生变化的词。
- 设置项：`word_diff_enabled`
- 默认值：`true`

**选项**

`boolean` 值

见[词级差异高亮](../git.md#word-diff-highlighting)。

## 禁用 AI

- 说明：是否禁用 Zed 中的所有 AI 功能
- 设置项：`disable_ai`
- 默认值：`false`

**选项**

`boolean` 值

## Direnv 集成

- 说明：[direnv](https://direnv.net/) 集成的设置。需要安装 `direnv`。
  `direnv` 集成使得可以用 `direnv` 配置设置的环境变量在 `$PATH` 中检测某些语言服务器，而不是安装它们。
  它还允许这些环境变量在任务中使用。
- 设置项：`load_direnv`
- 默认值：`"direct"`

**选项**

有三种选项可选：

1. `shell_hook`：使用 shell 钩子加载 direnv。这依赖 direnv 在进入目录时激活。支持 POSIX shell 和 fish。
2. `direct`：使用 `direnv export json` 加载 direnv。这会直接加载 direnv 而不依赖 shell 钩子，可能会造成一些不一致。它让 direnv 能与任何 shell 配合工作。
3. `disabled`：不自动加载任何 shell 环境；必须手动调用 direnv（例如用 `direnv exec`）才能使用它。

## 多缓冲区中双击

- 说明：在某些摘录（单例缓冲区的片段）中双击多缓冲区时该做什么
- 设置项：`double_click_in_multibuffer`
- 默认值：`"select"`

**选项**

1. 像普通缓冲区一样行为，选中整个单词（默认）：

```json 
{
  "double_click_in_multibuffer": "select"
}
```

2. 在新标签页中把被点击的摘录作为新缓冲区打开：

```json 
{
  "double_click_in_multibuffer": "open"
}
```

对于 "open" 的情况，双击时按住 `alt` 可以获得常规的选择行为。

## 拖放目标大小

- 说明：编辑器中拖放目标的相对大小，把拖入的文件作为拆分窗格打开（0-0.5）。例如，0.25 表示如果把文件拖到窗格的上/下四分之一区域，会使用新的垂直拆分；如果拖到窗格的左/右四分之一区域，会使用新的水平拆分。
- 设置项：`drop_target_size`
- 默认值：`0.2`

**选项**

`0` 到 `0.5` 之间的 `float` 值

## 编辑预测

- 说明：编辑预测的设置。
- 设置项：`edit_predictions`
- 默认值：

```json 
{
  "edit_predictions": {
    "disabled_globs": [
      "**/.env*",
      "**/*.pem",
      "**/*.key",
      "**/*.cert",
      "**/*.crt",
      "**/.dev.vars",
      "**/secrets.yml",
      "**/.zed/settings.json",
      "/**/zed/settings.json",
      "/**/zed/keymap.json"
    ]
  }
}
```

**选项**

### 编辑预测提供方

- 说明：使用哪个编辑预测提供方
- 设置项：`provider`
- 默认值：`"zed"`

**选项**

1. 使用 Zeta 作为编辑预测提供方：

```json 
{
  "edit_predictions": {
    "provider": "zed"
  }
}
```

2. 使用 Copilot 作为编辑预测提供方：

```json 
{
  "edit_predictions": {
    "provider": "copilot"
  }
}
```

3. 在所有提供方中关闭编辑预测

```json 
{
  "edit_predictions": {
    "provider": "none"
  }
}
```

其他提供方取值为 `"codestral"`、`"ollama"`、`"open_ai_compatible_api"` 和 `"mercury"`。
设置方法见[其他提供方](../ai/edit-prediction.md#other-providers)。

### 显示与数据收集 {#edit-prediction-display-and-data-collection}

这些设置属于 `edit_predictions` 对象内部。

| 设置项 | 默认值 | 说明 |
| ----------------------- | ----------- | --------------------------------------------------------------------------------------------------- |
| `mode`                  | `"eager"`   | 使用 `"eager"` 内联显示预测，或在支持的情况下用 `"subtle"` 按修饰键预览。 |
| `allow_data_collection` | `"default"` | Zed 编辑预测的训练数据偏好：`"default"`、`"yes"` 或 `"no"`。 |

`"default"` 使用从状态栏保存的偏好，如果没有保存则禁用。
`"yes"` 选择加入，`"no"` 选择退出，但受账户和组织政策约束。
只有开源项目符合条件。
其他提供方的数据政策不受影响。
见[切换模式](../ai/edit-prediction.md#switching-modes) 和[编辑预测训练数据](../ai/ai-improvement.md#edit-predictions)。

### Copilot 预测 {#edit-predictions-copilot}

- 说明：编辑预测的 GitHub Copilot 设置。
- 设置项：`copilot`
- 默认值：

```json 
{
  "edit_predictions": {
    "copilot": {
      "proxy": null,
      "proxy_no_verify": null,
      "enable_next_edit_suggestions": true
    }
  }
}
```

**选项**

- `proxy`：Copilot 语言服务器的 HTTP 或 HTTPS 代理 URL。
- `proxy_no_verify`：为 `true` 时跳过代理的证书校验；不推荐。
- `enable_next_edit_suggestions`：启用 Copilot Next Edit Suggestions。

### Codestral 预测 {#edit-predictions-codestral}

- 说明：编辑预测的 Codestral 设置。
- 设置项：`codestral`
- 默认值：

```json 
{
  "edit_predictions": {
    "codestral": {
      "api_url": "https://codestral.mistral.ai",
      "model": "codestral-latest",
      "max_tokens": 150
    }
  }
}
```

**选项**

- `api_url`：Codestral API URL。
- `model`：用于补全的模型。
- `max_tokens`：每次补全生成的最大 token 数。

### Ollama 预测 {#edit-predictions-ollama}

- 说明：编辑预测的 Ollama 设置。
- 设置项：`ollama`
- 默认值：

```json 
{
  "edit_predictions": {
    "ollama": {
      "api_url": "http://localhost:11434",
      "model": "qwen2.5-coder:7b-base",
      "prompt_format": "infer",
      "max_output_tokens": 64
    }
  }
}
```

**选项**

- `api_url`：你的 Ollama 服务器的 URL。
- `model`：用于预测的 Ollama 模型。
- `prompt_format`：模型的提示词格式；`"infer"` 会从模型名称中选择一种。
- `max_output_tokens`：生成的最大 token 数。

### OpenAI 兼容 API 预测 {#edit-predictions-open-ai-compatible-api}

- 说明：来自自托管的 OpenAI 兼容服务器的编辑预测设置。
- 设置项：`open_ai_compatible_api`
- 默认值：

```json 
{
  "edit_predictions": {
    "open_ai_compatible_api": {
      "api_url": "",
      "model": "",
      "prompt_format": "infer",
      "max_output_tokens": 64
    }
  }
}
```

**选项**

- `api_url`：你服务器的补全端点；必填。
- `model`：发送给服务器的模型标识符；必填。
- `prompt_format`：模型的提示词格式；`"infer"` 会从模型名称中选择一种。
- `max_output_tokens`：生成的最大 token 数。

[本地和自托管模型](../ai/edit-prediction.md#local-and-self-hosted-models)指南列出了支持的提示词格式，并提供了完整的 Ollama 和 OpenAI 兼容示例。

### 已禁用的 glob

- 说明：对匹配这些 glob 模式的文件禁用编辑预测。
- 设置项：`disabled_globs`
- 默认值：`["**/.env*", "**/*.pem", "**/*.key", "**/*.cert", "**/*.crt", "**/.dev.vars", "**/secrets.yml", "**/.zed/settings.json", "/**/zed/settings.json", "/**/zed/keymap.json"]`

**选项**

`string` 值列表。

使用 `"..."` 可以在不重复 Zed 默认值的情况下添加模式。在项目设置中，它会扩展用户或父级配置值。省略 `"..."` 则会替换所继承的列表。

```json 
{
  "edit_predictions": {
    "disabled_globs": ["**/build/**", "..."]
  }
}
```

继承的模式会插入到 `"..."` 处，重复项保留第一次出现的位置。

设为 `[]` 可清空继承的列表。省略此设置则原样继承它。

相对模式会与相对于工作树根的路径匹配。绝对模式会与绝对路径匹配。开头的 `~` 会展开为你的主文件夹。

### 预测防抖

- 说明：Zed 在你停止输入后等待多久才自动请求编辑预测。
- 设置项：`edit_predictions.<provider>.prediction_debounce`
- 默认值：GitHub Copilot 为 `75`，Codestral 为 `150`，Zed、Mercury、Ollama 和 OpenAI 兼容 API 为 `0`。

**选项**

表示毫秒的非负整数值。把它设为 `0` 可禁用额外延迟。请在所选提供方的设置对象下配置该值：

```json 
{
  "edit_predictions": {
    "provider": "open_ai_compatible_api",
    "open_ai_compatible_api": {
      "prediction_debounce": 500
    }
  }
}
```

更多信息见[配置预测防抖](../ai/edit-prediction.md#configuring-the-prediction-debounce)。

### 编辑预测按钮

- 说明：是否在状态栏中显示编辑预测按钮。隐藏按钮不会禁用编辑预测。
- 设置项：`edit_predictions.button`
- 默认值：`true`

**选项**

`boolean` 值

## 在这些作用域禁用编辑预测

- 设置项：`edit_predictions_disabled_in`
- 说明：在这些语言作用域中禁用编辑预测，例如 "comment" 和 "string"。
- 默认值：

```json 
{
  "edit_predictions_disabled_in": []
}
```

使用 `"..."` 可以在不重复继承列表的情况下添加作用域。在项目设置中，它会扩展用户或父级配置值。在语言专用设置中，它会扩展该语言继承的作用域。省略 `"..."` 则会替换所继承的列表。

```json 
{
  "edit_predictions_disabled_in": ["comment"],
  "languages": {
    "Go": {
      "edit_predictions_disabled_in": ["string", "..."]
    }
  }
}
```

继承的作用域会插入到 `"..."` 处，重复项保留第一次出现的位置。

设为 `[]` 可清空继承的列表。省略此设置则原样继承它。

## 当前行高亮

- 说明：如何高亮编辑器中的当前行。
- 设置项：`current_line_highlight`
- 默认值：`all`

**选项**

1. 不高亮当前行：

```json 
{
  "current_line_highlight": "none"
}
```

2. 高亮行号槽区域：

```json 
{
  "current_line_highlight": "gutter"
}
```

3. 高亮编辑器区域：

```json 
{
  "current_line_highlight": "line"
}
```

4. 高亮整行：

```json 
{
  "current_line_highlight": "all"
}
```

## 选区高亮

- 说明：是否在编辑器中高亮所选文本的所有出现位置。
- 设置项：`selection_highlight`
- 默认值：`true`

## 圆角选区

- 说明：文本选区是否应有圆角。
- 设置项：`rounded_selection`
- 默认值：`true`

## 高亮的最小对比度 {#minimum-contrast-for-highlights}

- 说明：编辑器文本在高亮背景之上的最小 APCA 感知对比度。
- 设置项：`minimum_contrast_for_highlights`
- 默认值：`45`

**选项**

`0` 到 `106` 之间的数字，其中 `0` 会禁用对比度调整。

## 光标闪烁

- 说明：光标是否闪烁。
- 设置项：`cursor_blink`
- 默认值：`true`

**选项**

`boolean` 值

## 光标形状

- 说明：默认编辑器的光标形状。
- 设置项：`cursor_shape`
- 默认值：`bar`

**选项**

1. 一个竖线：

```json 
{
  "cursor_shape": "bar"
}
```

2. 一个包围后续字符的方块：

```json 
{
  "cursor_shape": "block"
}
```

3. 沿后续字符的下划线 / 底线：

```json 
{
  "cursor_shape": "underline"
}
```

4. 围绕后续字符绘制的方框：

```json 
{
  "cursor_shape": "hollow"
}
```

## 光标动画 {#cursor-animation}

- 说明：为竖线和方块光标的移动添加动画，除非启用了减少动态效果。
- 设置项：`cursor_animation`
- 默认值：

```json 
{
  "cursor_animation": {
    "enabled": false
  }
}
```

## 行号槽

- 说明：编辑器行号槽的设置
- 设置项：`gutter`
- 默认值：

```json 
{
  "gutter": {
    "line_numbers": true,
    "runnables": true,
    "bookmarks": true,
    "breakpoints": true,
    "folds": true,
    "min_line_number_digits": 4,
    "git_gutter_width": "default"
  }
}
```

**选项**

- `line_numbers`：是否在行号槽中显示行号
- `runnables`：是否在行号槽中显示可运行按钮
- `bookmarks`：是否在行号槽中显示书签
- `breakpoints`：是否在行号槽中显示断点
- `folds`：是否在行号槽中显示折叠按钮
- `min_line_number_digits`：为行号在行号槽中预留空间的最小字符数
- `git_gutter_width`：行号槽中 git 差异块指示器的宽度，以像素为单位。为 `default` 时，宽度随缓冲区字号缩放

## 隐藏鼠标

- 说明：决定在响应键盘输入时何时隐藏鼠标光标。
- 默认值：`on_typing_and_action`

**选项**

1. 从不隐藏鼠标光标：

```json 
{
  "hide_mouse": "never"
}
```

2. 只在输入时隐藏：

```json 
{
  "hide_mouse": "on_typing"
}
```

3. 在输入时以及解析为某个操作的键绑定时隐藏：

```json 
{
  "hide_mouse": "on_typing_and_action"
}
```

## 减少动态效果

- 说明：是否以减少非必要动态效果的方式渲染界面（例如加载旋转器和脉动标签），把它们渲染为静态状态。
- 设置项：`reduce_motion`
- 默认值：`off`

**选项**

1. 始终减少动态效果：

```json 
{
  "reduce_motion": "on"
}
```

2. 从不减少动态效果：

```json 
{
  "reduce_motion": "off"
}
```

## 代码片段排序

- 说明：决定代码片段相对于其他补全项如何排序。
- 设置项：`snippet_sort_order`
- 默认值：`inline`

**选项**

1. 把代码片段放在补全列表的顶部：

```json 
{
  "snippet_sort_order": "top"
}
```

2. 正常放置代码片段，不做任何偏好：

```json 
{
  "snippet_sort_order": "inline"
}
```

3. 把代码片段放在补全列表的底部：

```json 
{
  "snippet_sort_order": "bottom"
}
```

4. 完全不在补全列表中显示代码片段：

```json 
{
  "snippet_sort_order": "none"
}
```

## 编辑器滚动条

- 说明：是否显示编辑器滚动条及其中的各种元素。
- 设置项：`scrollbar`
- 默认值：

```json 
{
  "scrollbar": {
    "show": "auto",
    "cursors": true,
    "git_diff": true,
    "search_results": true,
    "selected_text": true,
    "selected_symbol": true,
    "diagnostics": "all",
    "axes": {
      "horizontal": true,
      "vertical": true
    }
  }
}
```

### 显示模式

- 说明：何时显示编辑器滚动条。
- 设置项：`show`
- 默认值：`auto`

**选项**

1. 如果存在重要信息则显示滚动条，否则遵循系统配置的行为：

```json 
{
  "scrollbar": {
    "show": "auto"
  }
}
```

2. 匹配系统配置的行为：

```json 
{
  "scrollbar": {
    "show": "system"
  }
}
```

3. 始终显示滚动条：

```json 
{
  "scrollbar": {
    "show": "always"
  }
}
```

4. 从不显示滚动条：

```json 
{
  "scrollbar": {
    "show": "never"
  }
}
```

### 光标指示器

- 说明：是否在滚动条中显示光标位置。
- 设置项：`cursors`
- 默认值：`true`

光标指示器以滚动条上的小标记形式出现，显示其他协作者的光标在文件中的位置。

**选项**

`boolean` 值

### Git 差异指示器

- 说明：是否在滚动条中显示 git 差异指示器。
- 设置项：`git_diff`
- 默认值：`true`

Git 差异指示器以彩色标记显示相对于 git HEAD 被添加、修改或删除的行。

**选项**

`boolean` 值

### 搜索结果指示器

- 说明：是否在滚动条中显示缓冲区搜索结果。
- 设置项：`search_results`
- 默认值：`true`

搜索结果指示器以标记显示文件中当前搜索查询匹配的所有位置。

**选项**

`boolean` 值

### 选中文本指示器

- 说明：是否在滚动条中显示选中文本的出现位置。
- 设置项：`selected_text`
- 默认值：`true`

选中文本指示器以标记显示当前所选文本在整个文件中的所有出现位置。

**选项**

`boolean` 值

### 选中符号指示器

- 说明：是否在滚动条中显示选中符号的出现位置。
- 设置项：`selected_symbol`
- 默认值：`true`

选中符号指示器以标记显示当前所选符号（例如函数或变量名）在整个文件中的所有出现位置。

**选项**

`boolean` 值

### 诊断

- 说明：在滚动条中显示哪些诊断指示器。
- 设置项：`diagnostics`
- 默认值：`all`

诊断指示器以彩色标记显示文件中相应行位置上的错误、警告和其他语言服务器诊断。

**选项**

1. 显示所有诊断：

```json 
{
  "scrollbar": {
    "diagnostics": "all"
  }
}
```

2. 不显示任何诊断：

```json 
{
  "scrollbar": {
    "diagnostics": "none"
  }
}
```

3. 只显示错误：

```json 
{
  "scrollbar": {
    "diagnostics": "error"
  }
}
```

4. 只显示错误和警告：

```json 
{
  "scrollbar": {
    "diagnostics": "warning"
  }
}
```

5. 只显示错误、警告和信息：

```json 
{
  "scrollbar": {
    "diagnostics": "information"
  }
}
```

### 轴向

- 说明：强制启用或禁用每个轴向的滚动条
- 设置项：`axes`
- 默认值：

```json 
{
  "scrollbar": {
    "axes": {
      "horizontal": true,
      "vertical": true
    }
  }
}
```

#### 水平

- 说明：为 false 时强制禁用水平滚动条。否则遵循其他设置。
- 设置项：`horizontal`
- 默认值：`true`

**选项**

`boolean` 值

#### 垂直

- 说明：为 false 时强制禁用垂直滚动条。否则遵循其他设置。
- 设置项：`vertical`
- 默认值：`true`

**选项**

`boolean` 值

## 缩略图

- 说明：与编辑器缩略图相关的设置，它提供文档的概览。
- 设置项：`minimap`
- 默认值：

```json 
{
  "minimap": {
    "show": "never",
    "display_in": "active_editor",
    "max_width_columns": 80,
    "thumb": "always",
    "thumb_border": "left_open",
    "current_line_highlight": null
  }
}
```

### 显示模式

- 说明：何时在编辑器中显示缩略图。
- 设置项：`show`
- 默认值：`never`

**选项**

1. 始终显示缩略图：

```json 
{
  "minimap": {
    "show": "always"
  }
}
```

2. 如果编辑器的滚动条可见则显示缩略图：

```json 
{
  "minimap": {
    "show": "auto"
  }
}
```

3. 从不显示缩略图：

```json 
{
  "minimap": {
    "show": "never"
  }
}
```

### 显示于 {#minimap-display-in}

- 说明：缩略图启用时哪些编辑器显示它。
- 设置项：`display_in`
- 默认值：`"active_editor"`

**选项**

`"active_editor"` 表示活动窗格中的活动编辑器，`"all_editors"` 表示所有已打开的编辑器。

### 最大宽度列数 {#minimap-max-width-columns}

- 说明：缩略图中显示的最大列数。
- 设置项：`max_width_columns`
- 默认值：`80`

**选项**

正的 `integer` 值

### 滑块显示

- 说明：何时在缩略图中显示缩略图滑块（可见的编辑器区域）。
- 设置项：`thumb`
- 默认值：`always`

**选项**

1. 悬停在缩略图上时显示缩略图滑块：

```json 
{
  "minimap": {
    "thumb": "hover"
  }
}
```

2. 始终显示缩略图滑块：

```json 
{
  "minimap": {
    "thumb": "always"
  }
}
```

### 滑块边框

- 说明：缩略图滑块的边框外观。
- 设置项：`thumb_border`
- 默认值：`left_open`

**选项**

1. 在滑块四边都显示边框：

```json 
{
  "minimap": {
    "thumb_border": "full"
  }
}
```

2. 除左侧外，在各边显示边框：

```json 
{
  "minimap": {
    "thumb_border": "left_open"
  }
}
```

3. 除右侧外，在各边显示边框：

```json 
{
  "minimap": {
    "thumb_border": "right_open"
  }
}
```

4. 只在左侧显示边框：

```json 
{
  "minimap": {
    "thumb_border": "left_only"
  }
}
```

5. 显示不带任何边框的滑块：

```json 
{
  "minimap": {
    "thumb_border": "none"
  }
}
```

### 当前行高亮

- 说明：如何在缩略图中高亮当前行。
- 设置项：`current_line_highlight`
- 默认值：`null`

**选项**

1. 继承编辑器的当前行高亮设置：

```json 
{
  "minimap": {
    "current_line_highlight": null
  }
}
```

2. 在缩略图中高亮当前行：

```json 
{
  "minimap": {
    "current_line_highlight": "line"
  }
}
```

或

```json 
{
  "minimap": {
    "current_line_highlight": "all"
  }
}
```

3. 不在缩略图中高亮当前行：

```json 
{
  "minimap": {
    "current_line_highlight": "gutter"
  }
}
```

或

```json 
{
  "minimap": {
    "current_line_highlight": "none"
  }
}
```

## 编辑器标签栏

- 说明：与编辑器标签栏相关的设置。
- 设置项：`tab_bar`
- 默认值：

```json 
{
  "tab_bar": {
    "show": true,
    "show_nav_history_buttons": true,
    "show_tab_bar_buttons": true,
    "show_pinned_tabs_in_separate_row": false
  }
}
```

### 显示

- 说明：是否在编辑器中显示标签栏。
- 设置项：`show`
- 默认值：`true`

**选项**

`boolean` 值

### 导航历史按钮

- 说明：是否显示导航历史按钮。
- 设置项：`show_nav_history_buttons`
- 默认值：`true`

**选项**

`boolean` 值

### 标签栏按钮

- 说明：是否显示标签栏按钮。
- 设置项：`show_tab_bar_buttons`
- 默认值：`true`

**选项**

`boolean` 值

### 在独立行中显示固定标签页 {#tab-bar-pinned-tabs}

- 说明：把固定的标签页显示在顶行、未固定的标签页显示在底行，而不是把所有标签页放在一行中。
- 设置项：`show_pinned_tabs_in_separate_row`
- 默认值：`false`

**选项**

`boolean` 值

## 标签页切换器 {#tab-switcher}

- 说明：在标签页切换器中循环时是否预览文件。
- 设置项：`tab_switcher`
- 默认值：

```json 
{
  "tab_switcher": {
    "show_file_preview": true
  }
}
```

把 `show_file_preview` 设为 `false`，可在显示文件之前先确认选择。
见[标签页切换器](../tab-switcher.md)。

## 编辑器标签页

- 说明：编辑器标签页的配置。
- 设置项：`tabs`
- 默认值：

```json 
{
  "tabs": {
    "close_position": "right",
    "file_icons": false,
    "git_status": false,
    "activate_on_close": "history",
    "show_close_button": "hover",
    "show_diagnostics": "off"
  }
}
```

### 关闭位置

- 说明：在标签页中显示关闭按钮的位置。
- 设置项：`close_position`
- 默认值：`right`

**选项**

1. 在右侧显示关闭按钮：

```json 
{
  "tabs": {
    "close_position": "right"
  }
}
```

2. 在左侧显示关闭按钮：

```json 
{
  "tabs": {
    "close_position": "left"
  }
}
```

### 文件图标

- 说明：是否显示标签页的文件图标。
- 设置项：`file_icons`
- 默认值：`false`

### Git 状态

- 说明：是否在标签页中显示 Git 文件状态。
- 设置项：`git_status`
- 默认值：`false`

### 关闭时激活

- 说明：关闭当前标签页后该做什么。
- 设置项：`activate_on_close`
- 默认值：`history`

**选项**

1.  激活之前打开的标签页：

```json 
{
  "tabs": {
    "activate_on_close": "history"
  }
}
```

2. 如果存在右侧的相邻标签页，则激活它：

```json 
{
  "tabs": {
    "activate_on_close": "neighbour"
  }
}
```

3. 如果存在左侧的相邻标签页，则激活它：

```json 
{
  "tabs": {
    "activate_on_close": "left_neighbour"
  }
}
```

### 显示关闭按钮

- 说明：控制标签页关闭按钮的显示行为。
- 设置项：`show_close_button`
- 默认值：`hover`

**选项**

1.  只在悬停标签页时显示它：

```json 
{
  "tabs": {
    "show_close_button": "hover"
  }
}
```

2. 持续显示它：

```json 
{
  "tabs": {
    "show_close_button": "always"
  }
}
```

3. 从不显示它，即使悬停在上面：

```json 
{
  "tabs": {
    "show_close_button": "hidden"
  }
}
```

### 显示诊断

- 说明：是否在标签页中显示诊断指示器。此设置只在文件图标处于活动状态时生效，并控制标记哪些有诊断问题的文件。
- 设置项：`show_diagnostics`
- 默认值：`off`

**选项**

1. 不标记任何文件：

```json 
{
  "tabs": {
    "show_diagnostics": "off"
  }
}
```

2. 只标记有错误的文件：

```json 
{
  "tabs": {
    "show_diagnostics": "errors"
  }
}
```

3. 标记有错误和警告的文件：

```json 
{
  "tabs": {
    "show_diagnostics": "all"
  }
}
```

### 显示行内代码操作

- 说明：是否在缓冲区行首显示代码操作按钮。
- 设置项：`inline_code_actions`
- 默认值：`true`

**选项**

`boolean` 值

### 会话

- 说明：控制与 Zed 生命周期相关的行为。
- 设置项：`session`
- 默认值：

```json
{
  "session": {
    "restore_unsaved_buffers": true,
    "trust_all_worktrees": false
  }
}
```

**选项**

1.  重启时是否恢复未保存的缓冲区：

```json 
{
  "session": {
    "restore_unsaved_buffers": true
  }
}
```

如果此项为 true，用户关闭应用程序时不会被提示保存/丢弃脏文件。

2. 是否跳过工作树和工作区信任检查：

```json 
{
  "session": {
    "trust_all_worktrees": false
  }
}
```

被信任后，项目设置会自动同步，语言服务器和 MCP 服务器会自动下载并启动。

### 拖放选区

- 说明：是否允许在缓冲区中拖放选中文本。`delay` 是允许拖放之前必须经过的毫秒数。否则会创建新的文本选区。
- 设置项：`drag_and_drop_selection`
- 默认值：

```json 
{
  "drag_and_drop_selection": {
    "enabled": true,
    "delay": 300
  }
}
```

## 编辑器工具栏

- 说明：是否在编辑器工具栏中显示各种元素。
- 设置项：`toolbar`
- 默认值：

```json 
{
  "toolbar": {
    "breadcrumbs": true,
    "quick_actions": true,
    "selections_menu": true,
    "agent_review": true,
    "code_actions": false
  }
}
```

**选项**

每个选项控制某个工具栏元素的显示。如果所有元素都被隐藏，编辑器工具栏就不会显示。

## 使用系统标签页

- 说明：是否允许窗口根据用户的标签页偏好合并为标签（仅 macOS）。
- 设置项：`use_system_window_tabs`
- 默认值：`false`

**选项**

此设置启用与 macOS 原生窗口标签功能的集成。设为 `true` 时，Zed 窗口可以按照用户设置的系统级标签偏好（例如 "Always"、"In Full Screen" 或 "Never"）在一个 macOS 窗口中分组为标签页。此设置仅在 macOS 上可用。

## 全屏模式

- 说明：`zed::ToggleFullScreen` 操作进入哪种全屏模式（仅 macOS）。
- 设置项：`fullscreen_mode`
- 默认值：`native`

**选项**

1. 使用 macOS 的原生全屏，它会把窗口移入其独立的 Mission Control 空间：

```json
{
  "fullscreen_mode": "native"
}
```

2. 调整窗口大小以覆盖整个屏幕，包括菜单栏，以及在有刘海的显示器上刘海周围的区域：

```json
{
  "fullscreen_mode": "simple"
}
```

## 启用语言服务器

- 说明：是否使用语言服务器提供代码智能。
- 设置项：`enable_language_server`
- 默认值：`true`

**选项**

`boolean` 值

## 保存时确保最终换行

- 说明：移除文件末尾任何只含空白的行，并确保末尾只有一个换行。
- 设置项：`ensure_final_newline_on_save`
- 默认值：`true`

**选项**

`boolean` 值

## 行尾符

- 说明：新文件以及格式化和保存时如何处理行尾符。可以按语言分别指定。
- 设置项：`line_ending`
- 默认值：`detect`

**选项**

1. 要检测已有的行尾符，否则使用平台默认值（Unix 上为 `lf`，Windows 上为 `crlf`），把它设为 `detect`：

```json 
{
  "line_ending": "detect"
}
```

2. 要让新文件以及没有已有行尾符的文件优先使用 LF（`\n`），使用 `prefer_lf`：

```json 
{
  "line_ending": "prefer_lf"
}
```

3. 要让新文件以及没有已有行尾符的文件优先使用 CRLF（`\r\n`），使用 `prefer_crlf`：

```json 
{
  "line_ending": "prefer_crlf"
}
```

4. 要在格式化和保存时强制使用 LF（`\n`），使用 `enforce_lf`：

```json 
{
  "line_ending": "enforce_lf"
}
```

5. 要在格式化和保存时强制使用 CRLF（`\r\n`），使用 `enforce_crlf`：

```json 
{
  "line_ending": "enforce_crlf"
}
```

[`.editorconfig`](https://editorconfig.org) 的 `end_of_line` 属性会覆盖此设置，其行为类似 `enforce_lf` 或 `enforce_crlf`。

## 展开摘录行数

- 说明：在多缓冲区中展开摘录时的默认行数
- 设置项：`expand_excerpt_lines`
- 默认值：`5`

**选项**

正的 `integer` 值

## 摘录上下文行数

- 说明：在多缓冲区中显示摘录时提供的上下文行数。
- 设置项：`excerpt_context_lines`
- 默认值：`2`

**选项**

1 到 32 之间的正 `integer` 值。超出此范围的值会被限制到此范围内。

## 换行时延伸注释

- 说明：当上一行也是注释时，是否以注释开始新的一行。
- 设置项：`extend_comment_on_newline`
- 默认值：`true`

**选项**

`boolean` 值

## 换行时延伸列表 {#extend-list-on-newline}

- 说明：在定义了列表语法的语言中，在列表项末尾按 Enter 时继续该列表。
- 设置项：`extend_list_on_newline`
- 默认值：`true`

**选项**

`boolean` 值

Markdown 是唯一定义了列表语法的内置语言；扩展语言可以定义自己的语法。
与其他语言设置一样，这可以按语言设置：

```json 
{
  "languages": {
    "Markdown": {
      "extend_list_on_newline": false
    }
  }
}
```

[Markdown 列表续写](../languages/markdown.md#list-continuation)一节列出了支持的列表类型。

## Tab 时缩进列表 {#indent-list-on-tab}

- 说明：在定义了列表语法的语言中，在只包含列表标记的行上按 Tab 时缩进列表项。
- 设置项：`indent_list_on_tab`
- 默认值：`true`

**选项**

`boolean` 值

与 `extend_list_on_newline` 一样，这可以在 `languages` 下按语言设置。

## 状态栏

- 说明：控制状态栏中的各种元素。请注意，状态栏中的某些项目在别处有自己的设置。
- 设置项：`status_bar`
- 默认值：

```json 
{
  "status_bar": {
    "show_active_file": false,
    "active_language_button": true,
    "cursor_position_button": true,
    "line_endings_button": false,
    "active_encoding_button": "non_utf8",
    "pending_keystrokes_indicator": true
  }
}
```

**选项**

- `show_active_file`：是否在状态栏中显示活动文件的名称
- `active_language_button`：是否显示活动语言按钮（点击它打开语言选择器）
- `cursor_position_button`：是否显示光标位置按钮（点击它打开跳转到行/列的输入框）
- `line_endings_button`：是否显示活动行尾符按钮（点击它打开行尾符选择器）
- `active_encoding_button`：何时显示活动编码按钮：`"enabled"`、`"disabled"` 或 `"non_utf8"`（仅对 UTF-8 无 BOM 之外的编码）
- `pending_keystrokes_indicator`：在多击键输入待定时是否显示指示器。如果输入有超时，会显示倒计时，悬停该指示器会暂停它。启用 which-key 弹出框时，其绑定预览弹出框会被禁用（见[键绑定](../key-bindings.md#precedence)）

有一个实验性设置可以完全隐藏状态栏。这会导致严重的可用性问题（你将无法使用 Zed 的许多功能），但它提供给那些把屏幕空间看得高于一切的人。

```json
"status_bar": {
  "experimental.show": false
}
```

## LSP

- 说明：语言服务器的配置。
- 设置项：`lsp`
- 默认值：`null`

**选项**

以下设置可以针对特定语言服务器覆盖：

- `initialization_options`
- `settings`

要覆盖某个语言服务器的配置，请把该语言服务器的名称作为条目添加到 `lsp` 值中。

有些选项通过 `initialization_options` 传递给语言服务器。这些是必须在语言服务器启动时指定、并且在更改后需要重启语言服务器的选项。

例如，要把 `check` 选项传递给 `rust-analyzer`，使用以下配置：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "check": {
          "command": "clippy" // rust-analyzer.check.command (default: "check")
        }
      }
    }
  }
}
```

而其他选项可以在运行时更改，应放在 `settings` 下：

```json 
{
  "lsp": {
    "yaml-language-server": {
      "settings": {
        "yaml": {
          "keyOrdering": true // Enforces alphabetical ordering of keys in maps
        }
      }
    }
  }
}
```

## 全局 LSP 设置

- 说明：适用于所有语言服务器的全局 LSP 设置配置
- 设置项：`global_lsp_settings`
- 默认值：

```json 
{
  "global_lsp_settings": {
    "button": true,
    "request_timeout": 120,
    "max_buffer_line_length": 20000,
    "notifications": {
      // Timeout in milliseconds for automatically dismissing language server notifications.
      // Set to 0 to disable auto-dismiss.
      "dismiss_timeout_ms": 5000
    },
    "semantic_token_rules": []
  }
}
```

**选项**

- `button`：是否在状态栏中显示 LSP 状态按钮
- `request_timeout`：等待语言服务器响应的最长时间，以秒为单位。值为 `0` 时不会应用超时（导致所有 LSP 响应无限等待直到完成）。默认值：`120`
- `max_buffer_line_length`：在 Zed 禁用该整个缓冲区的所有语言服务器功能之前，缓冲区可以包含的最大行长。如果有任何行超过此值，Zed 不会用语言服务器打开该缓冲区，也不会向它们发送该缓冲区专用的请求。默认值：`20000`
- `notifications`：与通知相关的设置。
  - `dismiss_timeout_ms`：自动关闭语言服务器通知的超时时间，以毫秒为单位。设为 0 可禁用自动关闭。

### 语义标记规则 {#global-lsp-semantic-token-rules}

- 说明：用优先级高于内置规则的规则自定义语义标记高亮。
- 设置项：`semantic_token_rules`
- 默认值：`[]`

每条规则可以匹配一个 `token_type` 以及一组必须全部存在的 `token_modifiers`。
匹配的规则会合并它们的样式属性，对于每个属性，较靠前的规则优先。
用 `style` 按偏好顺序列出语法主题样式，并用 `foreground_color`、`background_color`、`underline`、`strikethrough`、`font_weight` 或 `font_style` 覆盖它们。
颜色使用十六进制字符串；`underline` 和 `strikethrough` 也接受布尔值。
字重为 `"normal"` 或 `"bold"`，字体样式为 `"normal"` 或 `"italic"`。

```json 
{
  "global_lsp_settings": {
    "semantic_token_rules": [
      {
        "token_type": "unresolvedReference",
        "foreground_color": "#c93f3f",
        "font_weight": "bold"
      }
    ]
  }
}
```

要启用语义高亮，见[语义标记](#semantic-tokens)。

## LSP 结果位置 {#lsp-results-location}

- 说明：在何处显示语言服务器导航结果。
- 设置项：`lsp_results_location`
- 默认值：`"multi_buffer"`

**选项**

- `"multi_buffer"`：在多缓冲区中显示结果。
- `"picker"`：在可过滤的选择器中显示结果。

操作的 `open_results_in` 参数会覆盖此设置。

## LSP 高亮防抖

- 说明：根据当前光标位置向语言服务器查询高亮之前的防抖延迟，以毫秒为单位。
- 设置项：`lsp_highlight_debounce`
- 默认值：`75`

**选项**

表示毫秒的 `integer` 值

## 焦点跟随鼠标

- 说明：获得焦点的面板是否跟随鼠标位置。
- 设置项：`focus_follows_mouse`
- 默认值：

```json 
{
  "focus_follows_mouse": {
    "enabled": false,
    "debounce_ms": 250
  }
}
```

### 启用

- 说明：悬停在停靠区或窗格上时是否把焦点移到那里。
- 设置项：`enabled`
- 默认值：`false`

**选项**

`boolean` 值

### 防抖

- 说明：鼠标必须在面板上悬停多久才会让它获得焦点，以毫秒为单位。
- 设置项：`debounce_ms`
- 默认值：`250`

**选项**

非负 `integer` 值

## 保存时格式化 {#format-on-save}

- 说明：保存之前是否对缓冲区执行格式化。
- 设置项：`format_on_save`
- 默认值：`off`

Zed 为 Astro、Dart、EEx、Elixir、Elm、Go、GraphQL、HEEx、Kotlin、Rust、Starlark 和 Zig 提供了 `"format_on_save": "on"` 作为按语言的默认值。其他所有语言使用上面的顶层默认值。使用 [`languages`](#languages) 可以按语言分别配置。

**选项**

1. `on`，在遵循 `formatter` 设置的前提下启用保存时格式化：

```json 
{
  "format_on_save": "on"
}
```

2. `off`，禁用保存时格式化：

```json 
{
  "format_on_save": "off"
}
```

3. `modifications`，只格式化有未暂存更改的行：

```json 
{
  "format_on_save": "modifications"
}
```

此模式需要源代码管理和 LSP 范围格式化支持。如果没有可用的 git 差异，或者 LSP 不支持范围格式化，就会跳过格式化。当你希望避免在无关代码中产生格式化更改时，这对编辑遗留代码库很有用。

4. `modifications_if_available`，只格式化修改过的行，并回退到整文件格式化：

```json 
{
  "format_on_save": "modifications_if_available"
}
```

与 `modifications` 类似，但在无法应用范围格式化时行为像 `on`：没有可用的 git 差异时（例如源代码管理不可用时），或语言服务器不支持范围格式化时。当有可用的 git 差异但其中没有未暂存的更改时，不格式化任何内容。

## 格式化器

- 说明：如何执行缓冲区格式化。
- 设置项：`formatter`
- 默认值：`auto`

**选项**

1. 要使用当前语言服务器，使用 `"language_server"`：

```json 
{
  "formatter": "language_server"
}
```

2. 或者要使用外部命令，使用 `"external"`。指定要运行的格式化程序名称，以及传给该程序的参数数组。缓冲区的文本会通过 stdin 传给该程序，格式化后的输出应写到 stdout。例如，以下命令会用 [`sed(1)`](https://linux.die.net/man/1/sed) 去除行尾空格：

```json 
{
  "formatter": {
    "external": {
      "command": "sed",
      "arguments": ["-e", "s/ *$//"]
    }
  }
}
```

重写磁盘文件而不是把格式化后的内容打印到 stdout 的工具（例如 `cargo fmt`）与 `"external"` 不兼容：由于 Zed 从 stdout 读取格式化后的缓冲区，在那里不输出任何内容的格式化程序不会更新缓冲区。对于 Rust，请使用 `"formatter": "language_server"`，或直接调用 `rustfmt`（它通过 `--emit stdout` 支持 stdin/stdout），而不是 `cargo fmt`。

3. 外部格式化程序可以选择包含一个 `{buffer_path}` 占位符，运行时它会包含正在被格式化的缓冲区的路径。格式化程序通过标准输入接收文件内容、重新格式化后再输出到标准输出，因此通常不知道它正在格式化的文件名。像 Prettier 这样的工具支持通过命令行参数接收文件路径，从而影响格式化决策。

> **警告：** 不应使用 `{buffer_path}` 指示格式化程序从文件名读取。你的格式化程序应只从标准输入读取，不应直接读取或写入文件。

```json 
  "formatter": {
    "external": {
      "command": "prettier",
      "arguments": ["--stdin-filepath", "{buffer_path}"]
    }
  }
```

4. 或者要使用已连接语言服务器提供的代码操作，使用 `"code_actions"`：

```json 
{
  "formatter": [
    // Use ESLint's --fix:
    { "code_action": "source.fixAll.eslint" },
    // Organize imports on save:
    { "code_action": "source.organizeImports" }
  ]
}
```

5. 或者要连续使用多个格式化程序，使用格式化程序数组：

```json 
{
  "formatter": [
    { "language_server": { "name": "rust-analyzer" } },
    {
      "external": {
        "command": "sed",
        "arguments": ["-e", "s/ *$//"]
      }
    }
  ]
}
```

这里会先使用 `rust-analyzer` 格式化代码，然后调用 sed。
如果其中任何一个格式化程序失败，后续的仍会被执行。

6. 要禁用格式化程序，使用 `"none"`。此设置会禁用所配置的格式化程序，但 `code_actions_on_format` 中的任何操作仍会被执行：

```json 
{
  "formatter": "none"
}
```

## 格式化时的代码操作 {#code-actions-on-format}

- 说明：在格式化之前运行的语言服务器代码操作，手动和保存时都会运行。
- 设置项：`code_actions_on_format`
- 默认值：`{}`

把代码操作种类映射为布尔值：

```json 
{
  "code_actions_on_format": {
    "source.organizeImports": true
  }
}
```

Go 和 Python 通过它们的 `languages` 设置默认启用导入整理。
`format_on_save: "off"` 会抑制保存时的这些操作，但 `formatter: "none"` 不会禁用它们。

## Prettier {#prettier}

- 说明：配置 Zed 内置的 Prettier 集成。
- 设置项：`prettier`
- 默认值：

```json 
{
  "prettier": {
    "allowed": false,
    "plugins": [],
    "parser": ""
  }
}
```

**选项**

- `allowed`：自动格式化程序选择是否可以使用 Prettier。
- `plugins`：要使用的 Prettier 插件。
- `parser`：解析器偏好，或空字符串以保持未指定。

默认的 `languages` 设置会为 JavaScript、TypeScript、CSS、JSON 和 Markdown 等语言启用 Prettier。
当 Zed 使用自带的 Prettier 安装而不是项目中安装的 Prettier 时，此对象中的其他键会作为选项传给 Prettier。
除非在此处设置，`tabWidth`、`printWidth` 和 `useTabs` 会跟随 `tab_size`、`preferred_line_length` 和 `hard_tabs`。

## 自动闭合

- 说明：在输入左圆括号、方括号、花括号、单引号或双引号字符时，是否自动添加匹配的闭合字符。
- 设置项：`use_autoclose`
- 默认值：`true`

**选项**

`boolean` 值

## 始终把括号视为已自动闭合

- 说明：控制编辑器如何处理已自动闭合的字符。
- 设置项：`always_treat_brackets_as_autoclosed`
- 默认值：`false`

**选项**

`boolean` 值

**示例**

如果该设置被设为 `true`：

1. 在编辑器中输入：`)))`
2. 把光标移到开头：`^)))`
3. 再次输入：`)))`

结果仍然是 `)))`，而不是默认情况下会得到的 `))))))`。

## 文件扫描排除项

- 设置项：`file_scan_exclusions`
- 说明：从文件扫描、文件搜索和项目文件树中排除匹配这些 glob 模式的文件。优先于 `file_scan_inclusions`。
- 默认值：

```json 
{
  "file_scan_exclusions": [
    "**/.git",
    "**/.svn",
    "**/.hg",
    "**/.jj",
    "**/.sl",
    "**/.repo",
    "**/CVS",
    "**/.DS_Store",
    "**/Thumbs.db",
    "**/.classpath",
    "**/.settings"
  ]
}
```

使用 `"..."` 可以在不重复 Zed 默认值的情况下添加模式。在项目设置中，它会扩展用户或父级配置值。省略 `"..."` 则会替换所继承的列表。

```json 
{
  "file_scan_exclusions": ["**/node_modules", "..."]
}
```

继承的模式会插入到 `"..."` 处，重复项保留第一次出现的位置。

## 文件扫描包含项

- 设置项：`file_scan_inclusions`
- 说明：扫描时包含匹配这些 glob 模式的文件，即使它们被 Git 忽略。请注意，宽泛的模式可能拖慢文件扫描。`file_scan_exclusions` 优先。
- 默认值：

```json 
{
  "file_scan_inclusions": [".env*"]
}
```

使用 `"..."` 可以在不重复 Zed 默认值的情况下添加模式。在项目设置中，它会扩展用户或父级配置值。省略 `"..."` 则会替换所继承的列表。

```json 
{
  "file_scan_inclusions": ["**/build/**", "..."]
}
```

继承的模式会插入到 `"..."` 处，重复项保留第一次出现的位置。

## 文件扫描深度

- 设置项：`file_scan_depth`
- 说明：Zed 在 git 仓库之外主动建立索引的最大目录深度。此深度及更深的目录按需建立索引：在项目面板中展开时，或打开其中某个文件时。尚未建立索引的目录内容对文件查找器和项目搜索不可见。当目录被推迟时，受影响窗口的状态栏会短暂显示 "Partial file index" 消息。设为 `0` 可始终主动索引所有内容并立即激活所有 git 仓库。
- 默认值：`5`

```json 
{
  "file_scan_depth": 0
}
```

限制如何适用，逐种情况如下：

| 情况                                                                    | 行为                                                                                                    |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| 项目根位于某个 git 仓库，或位于其某个子目录         | 完整建立索引，限制从不适用                                                                      |
| git 仓库的根浅于该限制（例如 `~/` 下的仓库） | 其整个子树都会完整建立索引，无论多深                                                      |
| git 仓库的根在该限制处或更深                       | 不会被主动发现；打开其中任何文件会注册它，并从那时起为整个子树建立索引  |
| 非 git 树浅于该限制                                                    | 完整建立索引，无变化                                                                              |
| 非 git 树深于该限制（例如 `~/`、`/`、大型数据集）     | 索引到该限制，其余按需索引；未索引的内容对文件查找器和搜索不可见 |
| 被 gitignore 的目录                                                  | 无论此设置如何都按需建立索引，与以往一样                                                     |
| 匹配 `file_scan_inclusions`                                          | 始终建立索引，无论深度                                                                         |
| 匹配 `file_scan_exclusions`                                          | 永不建立索引，无论深度                                                                          |

按需加载的目录会保持已索引状态，但在重启后，或在设置更改触发工作树重新扫描后，会再次被推迟。

`file_scan_depth` 限定可以发现 git 仓库的范围；[仓库激活](../git.md#repository-activation)决定被发现仓库的开销。
请注意，任何非零值都会对不直接位于项目根文件夹内的仓库推迟 git 激活，无论该值多大；提高限制会主动索引更多目录，但不会更早激活更深的仓库。
在多文件夹项目中，深度分别从每个根文件夹开始计算。

## 扫描符号链接

- 说明：何时扫描链接目录的内容。
- 设置项：`scan_symlinks`
- 默认值：`expanded`

**选项**

1. 只在工作区中展开过符号链接目录时才扫描它们（默认）：

```json 
{
  "scan_symlinks": "expanded"
}
```

2. 始终扫描符号链接目录：

```json 
{
  "scan_symlinks": "always"
}
```

设为 `expanded` 时，只在你于项目面板中显式展开符号链接之后才扫描它们。设为 `always` 时，Zed 会跟随所有符号链接并在索引项目时扫描其内容，除非它们匹配 gitignore 规则。`always` 选项可能对拥有大量或深层嵌套符号链接的项目产生性能影响。
## 文件类型

- 设置项：`file_types`
- 描述：配置 Zed 如何根据文件名或扩展名为文件选择语言。支持 glob 条目。
- 默认值：

```json 
{
  "file_types": {
    "JSONC": [
      "**/.zed/*.json",
      "**/.vscode/**/*.json",
      "**/{zed,Zed}/{settings,keymap,tasks,debug}.json",
      "tsconfig*.json"
    ],
    "Markdown": [".rules", ".cursorrules", ".windsurfrules", ".clinerules"],
    "Env": [".env.*"]
  }
}
```

**示例**

要把所有 `.c` 文件当作 C++、把名为 `MyLockFile` 的文件当作 TOML、把以 `Dockerfile` 开头的文件当作 Dockerfile：

```json 
{
  "file_types": {
    "C++": ["c"],
    "TOML": ["MyLockFile"],
    "Dockerfile": ["Dockerfile*"]
  }
}
```

## 诊断

- 描述：诊断相关功能的配置。
- 设置项：`diagnostics`
- 默认值：

```json 
{
  "diagnostics": {
    "button": true,
    "include_warnings": true,
    "lsp_pull_diagnostics": {
      "enabled": true,
      "debounce_ms": 50
    },
    "inline": {
      "enabled": false
    }
  }
}
```

**选项**

- `button`：是否在状态栏显示项目诊断按钮
- `include_warnings`：默认是否显示警告

### LSP 拉取诊断 {#lsp-pull-diagnostics}

- 描述：配置向支持拉取诊断的语言服务器发出的请求。
- 设置项：`lsp_pull_diagnostics`

| 设置项        | 默认值  | 描述                                                                                   |
| ------------- | ------- | -------------------------------------------------------------------------------------- |
| `enabled`     | `true`  | 是否请求拉取诊断。                                                                     |
| `debounce_ms` | `50`    | 请求诊断前的最小延迟，单位为毫秒；`0` 表示禁用防抖。                                    |

### 行内诊断

- 描述：是否在行内显示诊断信息。
- 设置项：`inline`
- 默认值：

```json 
{
  "diagnostics": {
    "inline": {
      "enabled": false,
      "update_debounce_ms": 150,
      "padding": 4,
      "min_column": 0,
      "max_severity": null
    }
  }
}
```

**选项**

1. 启用在行内显示诊断信息。

```json 
{
  "diagnostics": {
    "inline": {
      "enabled": true
    }
  }
}
```

2. 把诊断更新延迟到最近一次诊断更新之后的一段时间。

```json 
{
  "diagnostics": {
    "inline": {
      "enabled": true,
      "update_debounce_ms": 150
    }
  }
}
```

3. 设置源代码行末尾与诊断起始位置之间的内边距。

```json 
{
  "diagnostics": {
    "inline": {
      "enabled": true,
      "padding": 4
    }
  }
}
```

4. 在给定的列上水平对齐行内诊断。

```json 
{
  "diagnostics": {
    "inline": {
      "enabled": true,
      "min_column": 80
    }
  }
}
```

5. 只显示警告和错误级别的诊断。

```json 
{
  "diagnostics": {
    "inline": {
      "enabled": true,
      "max_severity": "warning"
    }
  }
}
```

## Git

- 描述：git 相关功能的配置。
- 设置项：`git`
- 默认值：

```json 
{
  "git": {
    "git_gutter": "tracked_files",
    "inline_blame": {
      "enabled": true
    },
    "branch_picker": {
      "show_author_name": true
    },
    "hunk_style": "staged_hollow"
  }
}
```

### Git 集成与显示 {#git-integration-and-display}

这些设置项属于 `git` 对象。

| 设置项                       | 默认值              | 描述                                                                   |
| ---------------------------- | ------------------- | ---------------------------------------------------------------------- |
| `disable_git`                | `false`             | 禁用所有 Git 集成，覆盖各个单独开关。                                   |
| `enable_status`              | `true`              | 启用 Git 状态跟踪。                                                     |
| `enable_diff`                | `true`              | 启用 Git 差异显示。                                                     |
| `blame.show_avatar`          | `true`              | 在 blame 信息中显示提交作者的头像。                                     |
| `file_diff.show_full_file`   | `true`              | 打开文件差异时显示整个文件，而不是只显示改动。                          |
| `path_style`                 | `"file_name_first"` | 在 Git 视图中使用 `"file_name_first"` 或 `"file_path_first"`。          |
| `show_stage_restore_buttons` | `true`              | 在差异块上显示暂存和恢复按钮。                                          |

### Git 日期

在设置编辑器中打开 **Version Control**，设置 **Date Format** 以及每个视图的
**Date Style**。Git 面板的日期样式位于 **Panels** 下。

`git.date_format` 控制 Git 各视图中的绝对日期：

- `"locale"`（默认）：保持每个视图现有的日期格式。
- `"iso"`：`YYYY-MM-DD HH:MM`。
- 一个 [strftime 格式](https://man7.org/linux/man-pages/man3/strftime.3.html)，例如
  `"%Y-%m-%d %H:%M:%S %z"`。

日期使用你的本地时区。空格式或无效格式会回退到 `"locale"`。
悬停、工具提示和提交视图始终以此格式显示绝对日期。

每个视图都有自己的 `date_style`，取值为 `"relative"` 或 `"absolute"`。对于 blame、
行内 blame（包括状态栏）、分支与贮藏选择器以及 Git 面板历史，默认值是
`"relative"`。Git Graph 的行默认使用 `"absolute"`。

或者把以下内容添加到你的 settings.json：

```json 
{
  "git": {
    "date_format": "%Y-%m-%d %H:%M",
    "blame": { "date_style": "relative" },
    "inline_blame": { "date_style": "relative" },
    "branch_picker": { "date_style": "relative" },
    "stash_picker": { "date_style": "relative" }
  },
  "git_panel": { "date_style": "relative" },
  "git_graph": { "date_style": "absolute" }
}
```

### Git 装订线

- 描述：是否显示 git 装订线。
- 设置项：`git_gutter`
- 默认值：`tracked_files`

**选项**

1. 在已跟踪文件中显示 git 装订线

```json 
{
  "git": {
    "git_gutter": "tracked_files"
  }
}
```

2. 隐藏 git 装订线

```json 
{
  "git": {
    "git_gutter": "hide"
  }
}
```

### 装订线防抖

- 描述：设置装订线防抖阈值（毫秒），超过该阈值后改动才会反映到 git 装订线中。
- 设置项：`gutter_debounce`
- 默认值：`0`

**选项**

表示毫秒数的 `integer` 值

示例：

```json 
{
  "git": {
    "gutter_debounce": 100
  }
}
```

### 行内 Git Blame

- 描述：是否在当前聚焦行上以行内方式显示 git blame 信息。
- 设置项：`inline_blame`
- 默认值：

```json 
{
  "git": {
    "inline_blame": {
      "enabled": true,
      "location": "inline"
    }
  }
}
```

**选项**

1. 禁用行内 git blame：

```json 
{
  "git": {
    "inline_blame": {
      "enabled": false
    }
  }
}
```

2. 只在延迟之后（从光标停止移动开始计时）显示行内 git blame：

```json 
{
  "git": {
    "inline_blame": {
      "delay_ms": 500
    }
  }
}
```

3. 在窗口底部的状态栏中显示 git blame：

```json 
{
  "git": {
    "inline_blame": {
      "location": "status_bar"
    }
  }
}
```

4. 在提交日期和作者旁显示提交摘要：

```json 
{
  "git": {
    "inline_blame": {
      "show_commit_summary": true
    }
  }
}
```

5. 把该值作为显示行内 blame 信息的最小列：

```json 
{
  "git": {
    "inline_blame": {
      "min_column": 80
    }
  }
}
```

6. 设置行末与行内 blame 提示之间的内边距，单位为 em：

```json 
{
  "git": {
    "inline_blame": {
      "padding": 10
    }
  }
}
```

### 分支选择器

- 描述：与分支选择器相关的配置。
- 设置项：`branch_picker`
- 默认值：

```json 
{
  "git": {
    "branch_picker": {
      "show_author_name": true
    }
  }
}
```

**选项**

1. 在分支选择器中隐藏作者名：

```json 
{
  "git": {
    "branch_picker": {
      "show_author_name": false
    }
  }
}
```

### 差异块样式

- 描述：差异块应使用什么样式。
- 设置项：`hunk_style`
- 默认值：

```json 
{
  "git": {
    "hunk_style": "staged_hollow"
  }
}
```

**选项**

1. 把已暂存的差异块淡出显示并加上边框：

```json 
{
  "git": {
    "hunk_style": "staged_hollow"
  }
}
```

2. 把未暂存的差异块淡出显示并加上边框：

```json 
{
  "git": {
    "hunk_style": "unstaged_hollow"
  }
}
```

### 差异基准

- 描述：git 功能是相对 HEAD（未提交的改动）还是相对默认分支（当前分支上的所有改动）显示改动。在编辑器控件菜单中也以 "Diff Against Default Branch" 提供。
- 设置项：`diff_base`
- 默认值：

```json 
{
  "git": {
    "diff_base": "head"
  }
}
```

**选项**

1. 相对 HEAD 显示工作区改动：

```json 
{
  "git": {
    "diff_base": "head"
  }
}
```

2. 相对与仓库默认分支的合并基点显示分支上的所有改动：

```json 
{
  "git": {
    "diff_base": "default_branch"
  }
}
```

### 自动获取

- 描述：是否在后台自动获取默认分支的远程仓库和当前分支上游远程仓库，以及多久获取一次。如果默认分支是本地分支，则使用其上游远程仓库。如果两者指向同一个远程仓库，则只获取一次。其他远程仓库不会被获取。自动获取从不提示输入凭据，因此它依赖无需交互即可提供的凭据，例如 SSH agent，或从钥匙串应答的凭据助手。对于你尚未信任的工作树中的仓库，该功能同样被禁用。
- 设置项：`auto_fetch`
- 默认值：

```json 
{
  "git": {
    "auto_fetch": {
      "enabled": false,
      "interval_secs": 60
    }
  }
}
```

**选项**

- `enabled`：是否在后台自动获取。禁用它只会停止之后的获取，不会中断已经排队或正在运行的获取。
- `interval_secs`：两次自动获取之间等待的时间，单位为秒，从上一次获取完成后开始计时。仅在 `enabled` 为 `true` 时生效。小于 15 的值会被夹取为 15。

在远程开发中，自动获取运行在拥有该检出的主机上，
并把仓库更新发送到你本地的 Zed 窗口。你的用户设置会被转发
到 SSH 服务器；服务器设置会覆盖它们。在共享项目中，主机的
设置控制所有协作者的自动获取。请在用户设置或服务器设置中配置 `git.auto_fetch`；
Git 设置不会从项目的 `.zed/settings.json` 文件中读取。

## Git 提交缓冲区字号 {#git-commit-buffer-font-size}

- 描述：Git 面板和提交模态框中提交消息的字号，单位为像素。
- 设置项：`git_commit_buffer_font_size`
- 默认值：`12`

**选项**

从 `6` 到 `100` 像素（含端点）的数字。

## 跳转到定义的回退行为

- 描述：当 <code class="hljs">editor: go to definition</code> 操作未能找到定义时该怎么做
- 设置项：`go_to_definition_fallback`
- 默认值：`"find_all_references"`

**选项**

1. 什么也不做：

```json 
{
  "go_to_definition_fallback": "none"
}
```

2. 查找同一符号的引用（默认）：

```json 
{
  "go_to_definition_fallback": "find_all_references"
}
```

## 跳转到定义时的滚动策略

- 描述：在跳转到定义或引用（例如 <code class="hljs">editor: go to definition</code>、<code class="hljs">editor: go to type definition</code>、<code class="hljs">editor: find all references</code>）时，如何把目标滚动到可见区域。
- 设置项：`go_to_definition_scroll_strategy`
- 默认值：`"center"`

**选项**

1. 在视口中把目标垂直居中（默认）：

```json 
{
  "go_to_definition_scroll_strategy": "center"
}
```

2. 滚动使目标可见所需的最小距离：

```json 
{
  "go_to_definition_scroll_strategy": "minimum"
}
```

3. 滚动到让目标出现在视口顶部附近：

```json 
{
  "go_to_definition_scroll_strategy": "top"
}
```

4. 保持光标在视口中的垂直位置，当光标不在视口内时回退到
   `center`。

```json 
{
  "go_to_definition_scroll_strategy": "preserve"
}
```

## 硬制表符

- 描述：是使用制表符还是多个空格来缩进行。
- 设置项：`hard_tabs`
- 默认值：`false`

**选项**

`boolean` 值

## Helix 模式

- 描述：是否启用 Helix 模式。启用 `helix_mode` 也会启用 `vim_mode`。更多细节请参见 [Helix 文档](../helix.md)。
- 设置项：`helix_mode`
- 默认值：`false`

**选项**

`boolean` 值

## 隐藏文件 {#hidden-files}

- 设置项：`hidden_files`
- 描述：把匹配这些 glob 模式的文件和文件夹（包括匹配文件夹内的文件）视为隐藏。要[隐藏这些条目](../project-panel.md#hiding-files)，请从命令面板运行 `project panel: toggle hide hidden`，或把 `project_panel.hide_hidden` 设为 `true`。
- 默认值：

```json 
{
  "hidden_files": ["**/.*"]
}
```

使用 `"..."` 可以在不重复 Zed 默认值的前提下添加模式。在项目设置中，它会扩展用户或父级配置值。省略 `"..."` 则会替换继承来的列表。

```json 
{
  "hidden_files": ["**/*.log", "..."],
  "project_panel": {
    "hide_hidden": true
  }
}
```

继承来的模式会插入到 `"..."` 的位置，重复项只保留第一次出现的那一条。

## 缩进参考线

- 描述：与缩进参考线相关的配置。缩进参考线可以按语言分别配置。
- 设置项：`indent_guides`
- 默认值：

```json 
{
  "indent_guides": {
    "enabled": true,
    "line_width": 1,
    "active_line_width": 1,
    "coloring": "fixed",
    "background_coloring": "disabled"
  }
}
```

**选项**

1. 禁用缩进参考线

```json 
{
  "indent_guides": {
    "enabled": false
  }
}
```

2. 为特定语言启用缩进参考线。

```json 
{
  "languages": {
    "Python": {
      "indent_guides": {
        "enabled": true
      }
    }
  }
}
```

3. 启用感知缩进层级的着色（"彩虹缩进"）。
   不同缩进层级使用的颜色在主题中定义（主题键：`accents`）。可以通过主题覆盖来自定义它们。

```json 
{
  "indent_guides": {
    "enabled": true,
    "coloring": "indent_aware"
  }
}
```

4. 启用感知缩进层级的背景着色（"彩虹缩进"）。
   不同缩进层级使用的颜色在主题中定义（主题键：`accents`）。可以通过主题覆盖来自定义它们。

```json 
{
  "indent_guides": {
    "enabled": true,
    "coloring": "indent_aware",
    "background_coloring": "indent_aware"
  }
}
```

## 启用悬停弹窗

- 描述：当鼠标移到编辑器中符号上时是否显示信息性悬停框。
- 设置项：`hover_popover_enabled`
- 默认值：`true`

**选项**

`boolean` 值

## 悬停弹窗延迟

- 描述：显示信息性悬停框前等待的时间，单位为毫秒。当启用 `auto_signature_help` 时，该延迟同样适用于自动签名帮助。
- 设置项：`hover_popover_delay`
- 默认值：`300`

**选项**

表示毫秒数的 `integer` 值

## 悬停弹窗粘性

- 描述：当鼠标移向悬停弹窗时它是否保持不消失，从而允许在其消失前与其中内容交互。
- 设置项：`hover_popover_sticky`
- 默认值：`true`

**选项**

`boolean` 值

## 悬停弹窗隐藏延迟

- 描述：鼠标离开悬停目标后，隐藏悬停弹窗前等待的时间，单位为毫秒。仅在启用 `hover_popover_sticky` 时生效。
- 设置项：`hover_popover_hiding_delay`
- 默认值：`300`

**选项**

表示毫秒数的 `integer` 值

## 图标主题

- 描述：图标主题设置可以用两种形式指定——图标主题的名称，或一个包含 Zed 内文件/文件夹的 `mode`、`dark` 和 `light` 图标主题的对象。
- 设置项：`icon_theme`
- 默认值：`Zed (Default)`

### 图标主题对象

- 描述：通过一个包含 `mode`、`dark` 和 `light` 的对象来指定图标主题。
- 设置项：`icon_theme`
- 默认值：

```json 
{
  "icon_theme": {
    "mode": "system",
    "dark": "Zed (Default)",
    "light": "Zed (Default)"
  }
}
```

### 模式

- 描述：指定图标主题模式。
- 设置项：`mode`
- 默认值：`system`

**选项**

1. 把图标主题设为深色模式

```json 
{
  "icon_theme": {
    "mode": "dark",
    "dark": "Zed (Default)",
    "light": "Zed (Default)"
  }
}
```

2. 把图标主题设为浅色模式

```json 
{
  "icon_theme": {
    "mode": "light",
    "dark": "Zed (Default)",
    "light": "Zed (Default)"
  }
}
```

3. 把图标主题设为跟随系统模式

```json 
{
  "icon_theme": {
    "mode": "system",
    "dark": "Zed (Default)",
    "light": "Zed (Default)"
  }
}
```

### 深色

- 描述：深色图标主题的名称。
- 设置项：`dark`
- 默认值：`Zed (Default)`

**选项**

在命令面板中运行 <code class="hljs">icon theme selector: toggle</code> 操作，查看当前有效的图标主题名称列表。

### 浅色

- 描述：浅色图标主题的名称。
- 设置项：`light`
- 默认值：`Zed (Default)`

**选项**

在命令面板中运行 <code class="hljs">icon theme selector: toggle</code> 操作，查看当前有效的图标主题名称列表。

## 图片查看器

- 描述：图片查看器功能的设置
- 设置项：`image_viewer`
- 默认值：

```json 
{
  "image_viewer": {
    "unit": "binary"
  }
}
```

**选项**

### 单位

- 描述：图片文件大小的单位
- 设置项：`unit`
- 默认值：`"binary"`

**选项**

1. 使用二进制单位（KiB、MiB）：

```json 
{
  "image_viewer": {
    "unit": "binary"
  }
}
```

2. 使用十进制单位（KB、MB）：

```json 
{
  "image_viewer": {
    "unit": "decimal"
  }
}
```

## 内联提示

- 描述：在编辑器中显示带提示的额外文本的配置。
- 设置项：`inlay_hints`
- 默认值：

```json 
{
  "inlay_hints": {
    "enabled": false,
    "show_type_hints": true,
    "show_parameter_hints": true,
    "show_value_hints": true,
    "show_other_hints": true,
    "show_background": false,
    "edit_debounce_ms": 700,
    "scroll_debounce_ms": 50,
    "toggle_on_modifiers_press": null
  }
}
```

**选项**

`show_value_hints` 控制是否显示值提示。

内联提示的查询由两部分组成：编辑器（客户端）和 LSP 服务器。
当上面的内联设置被改为启用提示时，编辑器会开始查询特定类型的提示，并对服务器发来的 LSP 提示刷新请求作出响应。
此时服务器可能返回也可能不返回提示，这取决于其实现，可能还需要进一步配置，请参阅相应 LSP 服务器的文档。

Zed 为以下语言预配置了内联提示：

- [Go](../languages/go.md)
- [Rust](../languages/rust.md)
- [Svelte](../languages/svelte.md)
- [TypeScript](../languages/typescript.md)

使用 `lsp` 部分进行服务器配置。相应语言的文档中提供了示例。

Zed 不会立即查询提示，而是使用两种防抖，任一都可以设为 0 以禁用。
与设置相关的提示更新不做防抖。

`toggle_on_modifiers_press` 的所有可能配置取值为：

```json 
{
  "inlay_hints": {
    "toggle_on_modifiers_press": {
      "control": true,
      "shift": true,
      "alt": true,
      "platform": true,
      "function": true
    }
  }
}
```

未指定的值都按 `false` 处理；如果所有修饰键都是 `false`，或者没有按下所有修饰键，提示都不会被切换。

## 手记

- 描述：手记的配置。
- 设置项：`journal`
- 默认值：

```json 
{
  "journal": {
    "path": "~",
    "hour_format": "hour12"
  }
}
```

### 路径

- 描述：存放手记条目的目录路径。如果指定的路径无效，手记会回退到 `~`（主目录）。
- 设置项：`path`
- 默认值：`~`

**选项**

`string` 值

### 小时格式

- 描述：手记中显示小时所用的格式。
- 设置项：`hour_format`
- 默认值：`hour12`

**选项**

1. 12 小时制：

```json 
{
  "journal": {
    "hour_format": "hour12"
  }
}
```

2. 24 小时制：

```json 
{
  "journal": {
    "hour_format": "hour24"
  }
}
```

## JSX 标签自动闭合

- 描述：是否自动闭合 JSX 标签
- 设置项：`jsx_tag_auto_close`
- 默认值：

```json 
{
  "jsx_tag_auto_close": {
    "enabled": true
  }
}
```

**选项**

- `enabled`：是否启用 JSX 标签自动闭合

## 语言检测

- 描述：是否根据未命名缓冲区的内容自动检测其语言。从语言选择器中显式选择的语言不会被改变。
- 设置项：`language_detection`
- 默认值：`true`

**选项**

`boolean` 值

## 语言

- 描述：针对特定语言的配置。
- 设置项：`languages`
- 默认值：`null`

**选项**

要为某种语言覆盖设置，请在 `languages` 值中添加该语言名称对应的条目。示例：

```json 
{
  "languages": {
    "C": {
      "format_on_save": "off",
      "preferred_line_length": 64,
      "soft_wrap": "bounded"
    },
    "JSON": {
      "tab_size": 4
    }
  }
}
```

可以针对每种语言覆盖以下设置项：

- [`enable_language_server`](#enable-language-server)
- [`ensure_final_newline_on_save`](#ensure-final-newline-on-save)
- [`line_ending`](#line-ending)
- [`format_on_save`](#format-on-save)
- [`formatter`](#formatter)
- [`hard_tabs`](#hard-tabs)
- [`preferred_line_length`](#preferred-line-length)
- [`remove_trailing_whitespace_on_save`](#remove-trailing-whitespace-on-save)
- [`semantic_tokens`](#semantic-tokens)
- [`show_edit_predictions`](#show-edit-predictions)
- [`show_whitespaces`](#show-whitespaces)
- [`whitespace_map`](#whitespace-map)
- [`soft_wrap`](#soft-wrap)
- [`soft_wrap_indent`](#soft-wrap-indent)
- [`tab_size`](#tab-size)
- [`use_autoclose`](#auto-close)
- [`always_treat_brackets_as_autoclosed`](#always-treat-brackets-as-autoclosed)

这些值接受与同名根级设置项相同的选项。

### 文档符号

- 描述：控制用于大纲和面包屑的文档符号来源。
- 设置项：`document_symbols`
- 默认值：`off`

**选项**

- `"off"`：使用 tree-sitter 查询来计算文档符号（默认）
- `"on"`：使用语言服务器的 `textDocument/documentSymbol` LSP 响应。启用后，文档符号不再使用 tree-sitter

对于 tree-sitter 可能处理不好的复杂语言特性（例如泛型、宏、装饰器），LSP 文档符号可以提供更准确的符号。当你的语言服务器提供的符号信息优于 tree-sitter 语法时，请使用它。

示例：

```json 
{
  "languages": {
    "TypeScript": {
      "document_symbols": "on"
    }
  }
}
```

## 语言服务器 {#language-servers}

- 描述：选择和排序语言服务器，通常位于 `languages.<Language>` 中。
- 设置项：`language_servers`
- 默认值：`["..."]`

**选项**

一个有序的服务器 ID 列表。
在服务器 ID 前加 `!` 可禁用它，或使用 `"..."` 包含其余符合条件的服务器。
需要选择性启用的服务器必须显式列出名称。
参见[选择语言服务器](../configuring-languages.md#choosing-language-servers)。

## 语言模型

- 描述：语言模型提供方的配置
- 设置项：`language_models`
- 默认值：

```json 
{
  "language_models": {
    "anthropic": {
      "api_url": "https://api.anthropic.com"
    },
    "anthropic_compatible": {},
    "bedrock": {},
    "google": {
      "api_url": "https://generativelanguage.googleapis.com"
    },
    "ollama": {
      "api_url": "http://localhost:11434"
    },
    "llama.cpp": {
      "api_url": "http://localhost:8080"
    },
    "openai": {
      "api_url": "https://api.openai.com/v1"
    },
    "openai_compatible": {},
    "opencode": {
      "api_url": "https://opencode.ai/zen"
    },
    "open_router": {
      "api_url": "https://openrouter.ai/api/v1"
    },
    "lmstudio": {
      "api_url": "http://localhost:1234/api/v0"
    },
    "deepseek": {
      "api_url": "https://api.deepseek.com/v1"
    },
    "mistral": {
      "api_url": "https://api.mistral.ai/v1"
    },
    "vercel_ai_gateway": {
      "api_url": "https://ai-gateway.vercel.sh/v1"
    },
    "x_ai": {
      "api_url": "https://api.x.ai/v1"
    },
    "zed.dev": {}
  }
}
```

**选项**

各种 AI 模型提供方的配置，包括 API URL 和身份验证设置。
关于访问方式、提供方配置和自定义模型目录，请参见 [LLM 提供方](../ai/llm-providers.md#choose-a-model-access-path)。
编辑预测提供方在 `edit_predictions` 下单独配置。

## 行指示器格式

- 描述：状态栏中行指示器的格式
- 设置项：`line_indicator_format`
- 默认值：`"long"`

**选项**

1. 短格式：

```json 
{
  "line_indicator_format": "short"
}
```

2. 长格式：

```json 
{
  "line_indicator_format": "long"
}
```

## 关联编辑

- 描述：如果语言服务器支持，是否对相关联的范围执行关联编辑。例如，编辑开始标签 `<html>` 时，结束标签 `</html>` 的内容也会被一并编辑。
- 设置项：`linked_edits`
- 默认值：`true`

**选项**

`boolean` 值

## LSP 文档颜色

- 描述：如何在编辑器中渲染 LSP `textDocument/documentColor` 颜色
- 设置项：`lsp_document_colors`
- 默认值：`inlay`

**选项**

1. `inlay`：把文档颜色渲染为颜色文本附近的内联提示。
2. `background`：在颜色文本后面绘制背景。
3. `border`：在颜色文本周围绘制边框。
4. `none`：不查询也不渲染文档颜色。

## LSP 文档链接

- 描述：是否在编辑器中查询并显示 LSP `textDocument/documentLink` 链接
- 设置项：`lsp_document_links`
- 默认值：`true`

**选项**

`boolean` 值

## 日志 {#log}

- 描述：修改 Zed 针对应用特定部分写入日志的详细程度。
- 设置项：`log`
- 默认值：`{}`

用它可以在排查某个功能时获得更多细节，或者让 Zed 日志（<code class="hljs">zed: open log</code>）中嘈杂的消息安静下来。
默认情况下，Zed 记录 `info` 级别及以上的消息。

**选项**

键是日志作用域，通常是 crate 名称，例如 `client` 或 `project`。
如需更精细的控制，请使用以 `::` 分隔的模块路径，例如 `project::lsp_store`。
取值为 `"off"`、`"error"`、`"warn"`、`"info"`、`"debug"` 或 `"trace"`。
改动无需重启 Zed 即可生效。

```json 
{
  "log": {
    "client": "warn",
    "project::lsp_store": "debug"
  }
}
```

## Markdown 预览 {#markdown-preview}

- 描述：Markdown 预览的外观和打开行为。
- 设置项：`markdown_preview`
- 默认值：

```json 
{
  "markdown_preview": {
    "font_size": null,
    "font_family": null,
    "code_font_family": null,
    "heading_font_weight": 600,
    "open_markdown_files_in_preview": false,
    "limit_content_width": true,
    "max_width": 800
  }
}
```

**选项**

- `font_size`：字号，单位为像素，取值 `6` 到 `100`，或 `null` 表示使用配置的 `ui_font_size`。
- `font_family`：预览文本的字体族，或 `null` 表示使用 `ui_font_family`。
- `code_font_family`：代码块和行内代码的字体族，或 `null` 表示使用 `buffer_font_family`。
- `heading_font_weight`：标题的字重，单位为 CSS 单位，取值 `100` 到 `900`。
- `open_markdown_files_in_preview`：是否自动在渲染后的预览中打开 Markdown 文件。
- `limit_content_width`：是否使用 `max_width` 约束并居中预览内容。
- `max_width`：启用 `limit_content_width` 时的最大内容宽度，单位为像素。

## Mermaid 字体族 {#mermaid-font-family}

- 描述：在智能体面板和 Markdown 预览中渲染的 Mermaid 图表文本所使用的字体族。
- 设置项：`mermaid_font_family`
- 默认值：`null`（继承 `ui_font_family`）

**选项**

一个字体族名称；如果留空，则继承配置的 `ui_font_family`。

## 最大标签页数

- 描述：标签栏中最多显示的标签页数量
- 设置项：`max_tabs`
- 默认值：`null`

**选项**

正的 `integer` 值，或 `null` 表示标签页数量不限

## 中键粘贴（仅 Linux）

- 描述：在 Linux 上启用中键粘贴
- 设置项：`middle_click_paste`
- 默认值：`true`

**选项**

`boolean` 值

## 模式行行数

- 描述：在文件开头和结尾搜索[模式行](../modelines.md)的行数
- 设置项：`modeline_lines`
- 默认值：`5`

**选项**

正的 `integer` 值，或 `0` 表示禁用模式行解析

## 多光标修饰键

- 描述：决定用鼠标添加多个光标时要使用的修饰键。悬停链接的鼠标手势会相应调整，以免与多光标修饰键冲突。
- 设置项：`multi_cursor_modifier`
- 默认值：`alt`

**选项**

1. 在 Linux 和 Windows 上映射为 `Alt`，在 macOS 上映射为 `Option`：

```json 
{
  "multi_cursor_modifier": "alt"
}
```

2. 在 Linux 和 Windows 上映射为 `Control`，在 macOS 上映射为 `Command`：

```json 
{
  "multi_cursor_modifier": "cmd_or_ctrl" // alias: "cmd", "ctrl"
}
```

## Node

- 描述：Node.js 集成的配置
- 设置项：`node`
- 默认值：

```json 
{
  "node": {
    "ignore_system_version": false,
    "path": null,
    "npm_path": null
  }
}
```

**选项**

- `ignore_system_version`：是否忽略系统的 Node.js 版本
- `path`：Node.js 二进制文件的自定义路径
- `npm_path`：npm 二进制文件的自定义路径

## 网络代理

- 描述：为 Zed 配置网络代理。
- 设置项：`proxy`
- 默认值：`null`

**选项**

代理设置必须包含指向代理的 URL。

支持以下 URI 协议：

- `http`
- `https`
- `socks4` - 使用本地 DNS 的 SOCKS4 代理
- `socks4a` - 使用远程 DNS 的 SOCKS4 代理
- `socks5` - 使用本地 DNS 的 SOCKS5 代理
- `socks5h` - 使用远程 DNS 的 SOCKS5 代理

未指定协议时使用 `http`。

默认不使用代理，或者 Zed 会尝试从 `http_proxy`、`HTTP_PROXY`、`https_proxy`、`HTTPS_PROXY`、`all_proxy`、`ALL_PROXY`、`no_proxy` 和 `NO_PROXY` 等环境变量中获取代理设置。

例如，要设置 `http` 代理，请把以下内容添加到你的设置中：

```json 
{
  "proxy": "http://127.0.0.1:10809"
}
```

或者设置 `socks5` 代理：

```json 
{
  "proxy": "socks5h://localhost:10808"
}
```

如果你希望某些主机不走代理，请设置 `NO_PROXY` 环境变量。它接受一个以逗号分隔的列表，包含不应走代理的主机名、主机后缀、IPv4/IPv6 地址或地址块。例如，如果你的环境包含 `NO_PROXY="google.com, 192.168.1.0/24"`，那么 `192.168.1.*`、`google.com` 和 `*.google.com` 中的所有主机都会绕过代理。更多信息请参见 [reqwest NoProxy 文档](https://docs.rs/reqwest/latest/reqwest/struct.NoProxy.html#method.from_string)。

## 服务器 URL {#server-url}

- 描述：Zed 服务的 URL。
- 设置项：`server_url`
- 默认值：`"https://zed.dev"`

`ZED_SERVER_URL` 环境变量优先于该设置。

## 默认打开行为 {#default-open-behavior}

- 描述：通过界面或外部打开请求打开项目时的默认行为。
- 设置项：`default_open_behavior`
- 默认值：`"existing_window"`

**选项**

- `"existing_window"`：在当前窗口中打开项目。
- `"new_window"`：优先使用新窗口。

对于匹配的子路径，外部请求仍然可以复用已有的项目。
参见[窗口与项目](../windows-and-projects.md#via-settings)。

## CLI 默认打开行为 {#cli-default-open-behavior}

- 描述：在没有显式打开标志时，从 CLI 打开路径的默认行为。
- 设置项：`cli_default_open_behavior`
- 默认值：`"existing_window"`

**选项**

- `"existing_window"`：在当前窗口中打开项目。
- `"new_window"`：优先使用新窗口，但对匹配的子路径复用已有项目。

参见 [CLI 参考](./cli.md)。

## 最后一个窗口关闭时

- 描述：最后一个窗口关闭时该怎么做
- 设置项：`on_last_window_closed`
- 默认值：`"platform_default"`

**选项**

1. 使用平台默认行为：

```json 
{
  "on_last_window_closed": "platform_default"
}
```

2. 总是退出应用：

```json 
{
  "on_last_window_closed": "quit_app"
}
```

## 打开新窗口时

- 描述：打开新窗口时显示什么。
- 设置项：`on_new_window`
- 默认值：`"launchpad"`

在设置编辑器中搜索 `On New Window` 并选择一个选项。

**选项**

1. 显示一个空的未命名缓冲区：

```json 
{
  "on_new_window": "empty_tab"
}
```

2. 显示带最近项目的启动台：

```json 
{
  "on_new_window": "launchpad"
}
```

3. 当新建或重新打开的项目没有打开的条目时打开 README：

在设置编辑器中把 `On New Window` 设为 `Readme`。

或者把以下内容添加到你的 settings.json：

```json 
{
  "on_new_window": "readme"
}
```

Zed 会从第一个有匹配项的根目录中打开一个 README。
Zed 会依次检查 `README.md`、`readme.md`、`Readme.md`、`README`、`readme`、`Readme`、`README.txt`、`readme.txt` 和 `Readme.txt`。
这些是直接的根级文件检查，而不是目录扫描。
其他写法不会匹配，即使在不区分大小写的文件系统上也是如此。
文件索引排除项不会影响 README 的发现。
向已打开的项目中添加文件夹不会打开 README。
打开项目时传入的文件以及恢复的标签页优先。
当 `preview_tabs.enabled` 为 `true` 时，README 会在临时的[预览标签页](#preview-tabs)中打开，否则在普通标签页中打开。
Zed 使用你现有的文件打开程序设置，不会强制使用渲染后的 Markdown 预览。
如果没有匹配的 README，Zed 会让项目的窗格保持为空。

## 插桩

- 描述：面向开发者的插桩工具（性能分析器、追踪器等）的配置，可在运行时开启或关闭。
- 设置项：`instrumentation`
- 默认值：

```json
{
  "instrumentation": {
    "performance_profiler": {
      "enabled": false
    }
  }
}
```

### 性能分析器

- 描述：收集前台和后台执行器任务的耗时数据，以便通过 <code class="hljs">zed: open performance profiler</code> 操作查看。启用它可能增加内存占用，因此在常规构建中默认禁用。
- 设置项：`instrumentation.performance_profiler.enabled`
- 默认值：`false`

**选项**

`boolean` 值

## 配置档

- 描述：可以临时叠加在现有设置或 Zed 默认值之上的配置档。
- 设置项：`profiles`
- 默认值：`{}`

**选项**

每个配置档都是一个带有以下可选字段的对象：

- `base`：应用配置档的覆盖之前从哪些设置开始。
  - `"user"`（默认）：叠加在你当前的用户设置之上。
  - `"default"`：叠加在 Zed 的默认设置之上，忽略用户自定义。
- `settings`：该配置档的设置覆盖项。

示例：

```json 
{
  "profiles": {
    "Presentation": {
      "settings": {
        "buffer_font_size": 20,
        "ui_font_size": 18,
        "theme": "One Light"
      }
    },
    "Clean Slate": {
      "base": "default",
      "settings": {
        "theme": "Ayu Dark"
      }
    }
  }
}
```

## 预览标签页

- 描述：
  预览标签页让你以预览模式打开文件。一个窗格同时最多只有一个预览标签页，因此以预览模式打开另一个文件会占用该位置。切换到已打开的文件不会关闭预览标签页。这对于快速查看文件而又不让工作区变得杂乱很有用。预览标签页的文件名以斜体显示。\
  有几种方式可以把预览标签页转换为普通标签页：

  - 双击该文件
  - 双击标签页标题
  - 使用 <code class="hljs">project panel: open permanent</code> 操作
  - 编辑该文件
  - 把文件拖到其他窗格
  - 使用 <code class="hljs">pane: toggle pin tab</code> 操作固定该标签页
  - 使用 <code class="hljs">pane: toggle preview tab</code> 操作

- 设置项：`preview_tabs`
- 默认值：

```json 
{
  "preview_tabs": {
    "enabled": true,
    "enable_preview_from_project_panel": true,
    "enable_preview_from_file_finder": false,
    "enable_preview_from_multibuffer": true,
    "enable_preview_multibuffer_from_code_navigation": false,
    "enable_preview_file_from_code_navigation": true,
    "enable_keep_preview_on_code_navigation": false
  }
}
```

### 从项目面板启用预览

- 描述：决定从项目面板单击或使用 <code class="hljs">project panel: open</code> 操作（<kbd class="keybinding">space&#124;space</kbd>）打开文件时，是否以预览模式打开。
- 设置项：`enable_preview_from_project_panel`
- 默认值：`true`

**选项**

`boolean` 值

### 从文件查找器启用预览

- 描述：决定从文件查找器中选择文件时，是否以预览模式打开。
- 设置项：`enable_preview_from_file_finder`
- 默认值：`false`

**选项**

`boolean` 值

### 从多重缓冲区启用预览

- 描述：决定从多重缓冲区打开文件时，是否以预览模式打开。
- 设置项：`enable_preview_from_multibuffer`
- 默认值：`true`

**选项**

`boolean` 值

### 从代码导航启用多重缓冲区预览

- 描述：决定通过代码导航打开多重缓冲区时，是否以预览模式打开标签页。
- 设置项：`enable_preview_multibuffer_from_code_navigation`
- 默认值：`false`

**选项**

`boolean` 值

### 从代码导航启用文件预览

- 描述：决定通过代码导航打开单个文件时，是否以预览模式打开标签页。
- 设置项：`enable_preview_file_from_code_navigation`
- 默认值：`true`

**选项**

`boolean` 值

### 在代码导航时保留预览

- 描述：决定通过代码导航离开某个标签页时，是否让标签页保持预览模式。如果 `enable_preview_file_from_code_navigation` 或 `enable_preview_multibuffer_from_code_navigation` 也为 true，新标签页可能会替换已有的标签页。
- 设置项：`enable_keep_preview_on_code_navigation`
- 默认值：`false`

**选项**

`boolean` 值

## 调用层级

这些设置项属于 `call_hierarchy` 对象。

### 模态框最大宽度

- 描述：调用层级模态框的最大宽度。可取值为：`small`、`medium`、`large`、`xlarge` 和 `full`。
- 设置项：`modal_max_width`
- 默认值：`medium`

## 文件查找器

这些设置项属于 `file_finder` 对象。

### 文件图标

- 描述：是否在文件查找器中显示文件图标。
- 设置项：`file_icons`
- 默认值：`true`

### 模态框最大宽度

- 描述：文件查找器模态框的最大宽度。可取值为：`small`、`medium`、`large`、`xlarge` 和 `full`。
- 设置项：`modal_max_width`
- 默认值：`small`

### 跳过聚焦搜索结果中的活动文件

- 描述：决定文件查找器是否应跳过聚焦搜索结果中的活动文件。
- 设置项：`skip_focus_for_active_in_search`
- 默认值：`true`

### 包含被忽略的文件 {#file-finder-include-ignored}

- 描述：文件查找器结果中包含哪些被忽略的文件。
- 设置项：`include_ignored`
- 默认值：`"smart"`

**选项**

- `"all"`：包含已建立索引的被忽略文件。
- `"indexed"`：排除被忽略文件，除非显式包含（例如通过 `file_scan_inclusions`）。
- `"smart"`：对根目录本身被忽略的每个被搜索工作树，包含其中的被忽略文件。

### 包含频道 {#file-finder-include-channels}

- 描述：在文件查找器结果中包含文本频道。
- 设置项：`include_channels`
- 默认值：`false`

**选项**

`boolean` 值

### 从选中内容预填查询 {#file-finder-prefill-query-from-selection}

- 描述：用聚焦条目（例如编辑器或终端）中选中的文本预填文件查找器的查询。
- 设置项：`prefill_query_from_selection`
- 默认值：`false`

**选项**

`boolean` 值

## 窗格水平拆分方向

- 描述：你希望水平拆分窗格的方向
- 设置项：`pane_split_direction_horizontal`
- 默认值：`"down"`

**选项**

1. 向上拆分：

```json 
{
  "pane_split_direction_horizontal": "up"
}
```

2. 向下拆分：

```json 
{
  "pane_split_direction_horizontal": "down"
}
```

## 窗格垂直拆分方向

- 描述：你希望垂直拆分窗格的方向
- 设置项：`pane_split_direction_vertical`
- 默认值：`"right"`

**选项**

1. 向左拆分：

```json 
{
  "pane_split_direction_vertical": "left"
}
```

2. 向右拆分：

```json 
{
  "pane_split_direction_vertical": "right"
}
```

## 首选行宽

- 描述：对启用了软换行的缓冲区，软换行的目标列。无论是否启用软换行，<code class="hljs">editor: rewrap</code> 操作默认也按该列换行。
- 设置项：`preferred_line_length`
- 默认值：`80`

**选项**

`integer` 值

## 私有文件

- 描述：与文件路径匹配以判断文件是否为私有文件的 glob
- 设置项：`private_files`
- 默认值：`["**/.env*", "**/*.pem", "**/*.key", "**/*.cert", "**/*.crt", "**/secrets.yml"]`

**选项**

`string` glob 模式列表

## 只读文件 {#read-only-files}

- 设置项：`read_only_files`
- 描述：打开匹配这些 glob 模式的文件时把它们视为只读。你可以查看但不能编辑它们，这对构建产物、外部依赖或生成的文件很有用。
- 默认值：

```json 
{
  "read_only_files": []
}
```

使用 `"..."` 可以在不重复 Zed 默认值的前提下添加模式。在项目设置中，它会扩展用户或父级配置值。省略 `"..."` 则会替换继承来的列表。

```json 
{
  "read_only_files": ["**/build/**", "..."]
}
```

继承来的模式会插入到 `"..."` 的位置，重复项只保留第一次出现的那一条。

## SSH 连接 {#ssh-connections}

- 描述：在远程项目对话框（<kbd class="keybinding">ctrl-cmd-shift-o&#124;alt-ctrl-shift-o</kbd>）中显示的 SSH 服务器及其项目。
- 设置项：`ssh_connections`
- 默认值：`[]`

当你从该对话框连接到新服务器时，Zed 会添加一个条目，你也可以直接编辑这些条目：

```json 
{
  "ssh_connections": [
    {
      "host": "192.168.1.10",
      "username": "me",
      "nickname": "dev-box",
      "projects": [{ "paths": ["~/code/zed/zed"] }]
    }
  ]
}
```

每个条目都需要 `host`。
可选字段包括 `username`、`port`、`args`、`nickname`、`projects`、`upload_binary_over_ssh`、`port_forwards` 以及以秒为单位的 `connection_timeout`，这些都在[远程开发配置](../remote-development.md#configuration)中有说明。

## 读取 SSH 配置

- 描述：是否读取 SSH 配置文件
- 设置项：`read_ssh_config`
- 默认值：`true`

**选项**

`boolean` 值

## 遮盖私有值

- 描述：在私有文件中隐藏变量值的可视化显示
- 设置项：`redact_private_values`
- 默认值：`false`

**选项**

`boolean` 值

## 相对行号

- 描述：是否在装订线中显示相对行号
- 设置项：`relative_line_numbers`
- 默认值：`"disabled"`

**选项**

1. 在装订线中显示相对行号，同时把换行后的行算作一行：

```json 
{
  "relative_line_numbers": "enabled"
}
```

2. 在装订线中显示相对行号，并把换行后的行也计入行数：

```json 
{
  "relative_line_numbers": "wrapped"
}
```

2. 不使用相对行号：

```json 
{
  "relative_line_numbers": "disabled"
}
```

## 保存时移除行尾空白

- 描述：在保存缓冲区之前是否移除各行末尾的空白。
- 设置项：`remove_trailing_whitespace_on_save`
- 默认值：`true`

**选项**

`boolean` 值

## 调整停靠区中的所有面板

- 描述：调整停靠区大小时是否调整其中所有面板的大小。可以是 "left"、"right" 和 "bottom" 的组合。
- 设置项：`resize_all_panels_in_dock`
- 默认值：`["left"]`

**选项**

由以下任意组合构成的字符串列表：

- `"left"`：同时调整左侧停靠区面板
- `"right"`：同时调整右侧停靠区面板
- `"bottom"`：同时调整底部停靠区面板

## 已打开时显示 {#reveal-if-open}

- 描述：把已打开的文件在其现有窗格中显示出来，而不是在当前活动窗格中打开它，除非该操作显式指定了目标窗格。
- 设置项：`reveal_if_open`
- 默认值：`false`

**选项**

`boolean` 值

## 文件重新打开时恢复

- 描述：再次打开文件时是否尝试恢复它之前的状态。状态按窗格分别存储。
- 设置项：`restore_on_file_reopen`
- 默认值：`true`

**选项**

`boolean` 值

## 启动时恢复

- 描述：控制启动时的会话恢复行为。
- 设置项：`restore_on_startup`
- 默认值：`last_session`

**选项**

1. 恢复退出 Zed 时打开的所有工作区：

```json 
{
  "restore_on_startup": "last_session"
}
```

2. 恢复最后关闭的那个工作区：

```json 
{
  "restore_on_startup": "last_workspace"
}
```

3. 总是以空编辑器启动：

```json 
{
  "restore_on_startup": "empty_tab"
}
```

4. 总是以欢迎启动台启动：

```json 
{
  "restore_on_startup": "launchpad"
}
```

## 滚动超过最后一行

- 描述：编辑器是否允许滚动超过最后一行
- 设置项：`scroll_beyond_last_line`
- 默认值：`"one_page"`

**选项**

1. 在最后一行之后还可以滚动一页：

```json 
{
  "scroll_beyond_last_line": "one_page"
}
```

2. 编辑器在最后一行之后可以滚动的行数与 `vertical_scroll_margin` 相同：

```json 
{
  "scroll_beyond_last_line": "vertical_scroll_margin"
}
```

3. 编辑器不允许滚动超过最后一行：

```json 
{
  "scroll_beyond_last_line": "off"
}
```

**选项**

`boolean` 值

## 滚动灵敏度

- 描述：滚动灵敏度倍数。滚动时该倍数会同时应用于水平和垂直的增量值。
- 设置项：`scroll_sensitivity`
- 默认值：`1.0`

**选项**

正的 `float` 值

### 鼠标滚轮缩放

- 描述：是否在按住主修饰键（macOS 上为 Cmd，其他平台上为 Ctrl）时用鼠标滚轮缩放编辑器字号。
- 设置项：`mouse_wheel_zoom`
- 默认值：`false`

**选项**

`boolean` 值

### 快速滚动灵敏度

- 描述：快速滚动的灵敏度倍数。滚动时该倍数会同时应用于水平和垂直的增量值。当用户按住 alt 或 option 键滚动时即触发快速滚动。
- 设置项：`fast_scroll_sensitivity`
- 默认值：`4.0`

**选项**

正的 `float` 值

### 水平滚动边距

- 描述：用鼠标滚动时在两侧保留的字符数
- 设置项：`horizontal_scroll_margin`
- 默认值：`5`

**选项**

非负的 `integer` 值

### 垂直滚动边距

- 描述：用键盘滚动时在光标上方/下方保留的行数
- 设置项：`vertical_scroll_margin`
- 默认值：`3`

**选项**

非负的 `integer` 值

## 粘性滚动 {#sticky-scroll}

- 描述：滚动时把外层作用域保持在编辑器顶部可见。
- 设置项：`sticky_scroll`
- 默认值：

```json 
{
  "sticky_scroll": {
    "enabled": false
  }
}
```

这与 `project_panel.sticky_scroll` 是两回事，后者控制项目面板中的粘性文件夹。

## 搜索

- 描述：打开新的项目和缓冲区搜索时默认启用的搜索选项。
- 设置项：`search`
- 默认值：

```json 
{
  "search": {
    "button": true,
    "whole_word": false,
    "case_sensitive": false,
    "include_ignored": false,
    "regex": false,
    "center_on_match": false,
    "search_on_type": true
  }
}
```

### 按钮

- 描述：是否在状态栏显示项目搜索按钮。
- 设置项：`button`
- 默认值：`true`

### 全字匹配

- 描述：是否只匹配完整的单词。
- 设置项：`whole_word`
- 默认值：`false`

### 区分大小写

- 描述：是否区分大小写进行匹配。该设置项同时影响
  搜索以及诸如 "Select Next Occurrence"、"Select Previous
  Occurrence" 和 "Select All Occurrences" 之类的编辑器操作。
- 设置项：`case_sensitive`
- 默认值：`false`

### 包含被忽略的文件

- 描述：是否在搜索结果中包含被 gitignore 忽略的文件。
- 设置项：`include_ignored`
- 默认值：`false`

### 正则

- 描述：是否把搜索查询解释为正则表达式。
- 设置项：`regex`
- 默认值：`false`

### 匹配项居中

- 描述：导航时是否在每个搜索匹配项上把光标居中。
- 设置项：`center_on_match`
- 默认值：`false`

### 输入时搜索

- 描述：在项目搜索中随输入即开始搜索，无需按下 Enter。
- 设置项：`search_on_type`
- 默认值：`true`

## 搜索环绕

- 描述：如果禁用 `search_wrap`，搜索结果不会绕回文件开头
- 设置项：`search_wrap`
- 默认值：`true`

## 从光标预填搜索查询

- 描述：何时根据光标下的文本填充新的搜索查询。
- 设置项：`seed_search_query_from_cursor`
- 默认值：`always`

**选项**

1. `always` 总是用光标下的单词填充搜索查询
2. `selection` 只在有选中文本时填充搜索查询
3. `never` 从不填充搜索查询

## 语义标记

- 描述：控制如何使用来自语言服务器的[语义标记](../semantic-tokens.md)进行语法高亮。
- 设置项：`semantic_tokens`
- 默认值：`off`

**选项**

1. `off`：不向语言服务器请求语义标记。
2. `combined`：把 LSP 语义标记与 tree-sitter 高亮结合使用。
3. `full`：只使用 LSP 语义标记，替换 tree-sitter 高亮。

要在全局启用语义标记：

```json 
{
  "semantic_tokens": "combined"
}
```

要为特定语言启用语义标记：

```json 
{
  "languages": {
    "Rust": {
      "semantic_tokens": "full"
    }
  }
}
```

可能需要重启语言服务器才能正确应用。

## LSP 折叠范围

- 描述：控制是否使用来自语言服务器的折叠范围，而不是 tree-sitter 和基于缩进的折叠。tree-sitter 和基于缩进的折叠是默认行为；当没有返回 LSP 折叠数据或关闭该设置项时，会把它作为回退。
- 设置项：`document_folding_ranges`
- 默认值：`off`

**选项**

1. `off`：使用 tree-sitter 和基于缩进的折叠。
2. `on`：尽可能使用 LSP 折叠，当服务器没有返回结果时回退到 tree-sitter 和基于缩进的折叠。

要在全局启用 LSP 折叠范围：

```json 
{
  "document_folding_ranges": "on"
}
```

要为特定语言启用 LSP 折叠范围：

```json 
{
  "languages": {
    "Rust": {
      "document_folding_ranges": "on"
    }
  }
}
```

## LSP 文档符号

- 描述：控制用于大纲和面包屑的文档符号来源。这是一个 LSP 功能——启用后，文档符号不再使用 tree-sitter，而是使用语言服务器的 `textDocument/documentSymbol` 响应。
- 设置项：`document_symbols`
- 默认值：`off`

**选项**

1. `off`：使用 tree-sitter 查询来计算文档符号。
2. `on`：使用语言服务器的 `textDocument/documentSymbol` LSP 响应。启用后，文档符号不再使用 tree-sitter。

要在全局启用 LSP 文档符号：

```json 
{
  "document_symbols": "on"
}
```

要为特定语言启用 LSP 文档符号：

```json 
{
  "languages": {
    "Rust": {
      "document_symbols": "on"
    }
  }
}
```

## 使用智能大小写搜索

- 描述：启用后，会根据你的查询自动调整搜索的大小写敏感性。如果搜索查询包含任何大写字母，搜索就区分大小写；如果只包含小写字母，搜索就不区分大小写。\
  这同时适用于文件内搜索和全项目搜索。
- 设置项：`use_smartcase_search`
- 默认值：`false`

**选项**

`boolean` 值

示例：

- 搜索 "function" 会匹配 "function"、"Function"、"FUNCTION" 等。
- 搜索 "Function" 只会匹配 "Function"，不会匹配 "function" 或 "FUNCTION"

## 显示通话状态图标

- 描述：是否在状态栏显示通话状态图标。
- 设置项：`show_call_status_icon`
- 默认值：`true`

**选项**

`boolean` 值

## 补全

- 描述：控制该语言的补全如何被处理。
- 设置项：`completions`
- 默认值：

```json 
{
  "completions": {
    "words": "fallback",
    "words_min_length": 3,
    "lsp": true,
    "lsp_fetch_timeout_ms": 0,
    "lsp_insert_mode": "replace_suffix"
  }
}
```

### 单词

- 描述：控制单词补全的方式。对于大型文档，可能不会为补全获取所有单词。
- 设置项：`words`
- 默认值：`fallback`

**选项**

1. `enabled` - 总是把文档中的单词与 LSP 补全一起获取用于补全
2. `fallback` - 仅在 LSP 响应出错或超时时，使用文档中的单词显示补全
3. `disabled` - 从不为补全获取或补全文档中的单词（基于单词的补全仍可通过单独的操作查询）

### 单词查询最小长度

- 描述：自动触发基于单词的补全所需的最少字符数。
  未达到该值时，仍可用相应的编辑器命令手动触发基于单词的补全。
- 设置项：`words_min_length`
- 默认值：`3`

**选项**

正整数值

### LSP

- 描述：是否获取 LSP 补全。
- 设置项：`lsp`
- 默认值：`true`

**选项**

`boolean` 值

### LSP 获取超时（毫秒）

- 描述：获取 LSP 补全时，等待特定服务器响应的时间。设为 0 表示无限等待。
- 设置项：`lsp_fetch_timeout_ms`
- 默认值：`0`

**选项**

表示毫秒数的 `integer` 值

### LSP 插入模式

- 描述：接受 LSP 补全时控制替换哪个范围。
- 设置项：`lsp_insert_mode`
- 默认值：`replace_suffix`

**选项**

1. `insert` - 替换光标前的文本，使用 LSP 规范中描述的 `insert` 范围
2. `replace` - 替换光标前后的文本，使用 LSP 规范中描述的 `replace` 范围
3. `replace_subsequence` - 如果将被替换的文本是补全文本的子序列，则行为同 `"replace"`，否则同 `"insert"`
4. `replace_suffix` - 如果光标后的文本是补全内容的后缀，则行为同 `"replace"`，否则同 `"insert"`

## 输入时显示补全

- 描述：是否在输入时显示补全。
- 设置项：`show_completions_on_input`
- 默认值：`true`

**选项**

`boolean` 值

## 显示补全文档

- 描述：是否在补全菜单中行内并排显示条目的文档。
- 设置项：`show_completion_documentation`
- 默认值：`true`

**选项**

`boolean` 值

## 显示编辑预测

- 描述：是随输入显示编辑预测，还是通过触发 `editor::ShowEditPrediction` 手动显示。
- 设置项：`show_edit_predictions`
- 默认值：`true`

**选项**

`boolean` 值

## 显示空白字符

- 描述：是否在编辑器中渲染空白字符。
- 设置项：`show_whitespaces`
- 默认值：`selection`

**选项**

1. `all`
2. `selection`
3. `none`
4. `boundary`

## 空白字符映射

- 描述：指定启用 show_whitespaces 时用于渲染空白字符的字符。
- 设置项：`whitespace_map`
- 默认值：

```json 
{
  "whitespace_map": {
    "space": "•",
    "tab": "→"
  }
}
```

## 软换行

- 描述：是否自动换行以适配编辑器宽度/首选宽度。
- 设置项：`soft_wrap`
- 默认值：`none`

**选项**

1. `none` 一般不换行，除非行太长
2. `prefer_line`（已弃用，等同 `none`）
3. `editor_width` 对超出编辑器宽度的行换行
4. `bounded` 按 `editor_width` 与 `preferred_line_length` 中的较小值换行

## 软换行缩进

- 描述：如何缩进软换行后的续行。
- 设置项：`soft_wrap_indent`
- 默认值：`same`

**选项**

1. `none` 让续行从第 0 列开始
2. `same` 与原始行的缩进一致
3. `extra_one` 在原始行缩进基础上再加 1 级缩进
4. `extra_two` 在原始行缩进基础上再加 2 级缩进

## 显示换行参考线

- 描述：是否在编辑器中显示换行参考线（垂直标尺）。设为 true 时，如果 'soft_wrap' 设为 'preferred_line_length'，会在 'preferred_line_length' 值处显示一条参考线，并按 'wrap_guides' 设置显示任何额外的参考线。
- 设置项：`show_wrap_guides`
- 默认值：`true`

**选项**

`boolean` 值

## 使用输入时格式化

- 描述：是否在每次输入由 LSP 服务器能力定义的"触发"符号后，使用额外的 LSP 查询来格式化（并修正）代码
- 设置项：`use_on_type_format`
- 默认值：`true`

**选项**

`boolean` 值

## 使用自动包围

- 描述：输入左圆括号、方括号、花括号、单引号或双引号字符时，是否自动包围选中的文本。例如，当你选中文本并输入 '(' 时，Zed 会用 () 包围该文本。
- 设置项：`use_auto_surround`
- 默认值：`true`

**选项**

`boolean` 值

## 使用系统路径提示框

- 描述：是否使用系统提供的打开和另存为对话框。设为 false 时，Zed 会使用内置的键盘优先选择器。
- 设置项：`use_system_path_prompts`
- 默认值：`true`

**选项**

`boolean` 值

## 使用系统提示框

- 描述：是否对提示（例如确认提示）使用系统提供的对话框。设为 false 时，Zed 会使用其内置提示框。注意，在 Linux 上该选项会被忽略，Zed 始终使用内置提示框。
- 设置项：`use_system_prompts`
- 默认值：`true`

**选项**

`boolean` 值

## 换行参考线（垂直标尺）

- 描述：在哪里显示作为换行参考线的垂直标尺。把 `show_wrap_guides` 设为 `false` 可禁用。
- 设置项：`wrap_guides`
- 默认值：[]

**选项**

`integer` 列号列表

## 制表符宽度

- 描述：每个制表符使用多少个空格。
- 设置项：`tab_size`
- 默认值：`4`

**选项**

`integer` 值

## 任务

- 描述：可在 Zed 中运行的任务的配置
- 设置项：`tasks`
- 默认值：

```json 
{
  "tasks": {
    "variables": {},
    "enabled": true,
    "prefer_lsp": true
  }
}
```

**选项**

- `variables`：任务配置的自定义变量
- `enabled`：是否启用任务
- `prefer_lsp`：是否优先使用 LSP 提供的任务而不是 Zed 语言扩展提供的任务

## 遥测

- 描述：控制 Zed 收集哪些信息。
- 设置项：`telemetry`
- 默认值：

```json 
{
  "telemetry": {
    "diagnostics": true,
    "metrics": true,
    "anthropic_retention": false
  }
}
```

**选项**

### 诊断

- 描述：发送调试相关数据（例如崩溃报告）的设置。
- 设置项：`diagnostics`
- 默认值：`true`

**选项**

`boolean` 值

### 指标

- 描述：发送匿名使用数据（例如你在用 Zed 处理哪些语言）的设置。
- 设置项：`metrics`
- 默认值：`true`

**选项**

`boolean` 值

### Anthropic 保留 {#telemetry-anthropic-retention}

- 描述：允许向无法以零数据保留方式提供的 Anthropic 模型发起请求。
- 设置项：`anthropic_retention`
- 默认值：`false`

**选项**

`boolean` 值

## 终端

- 描述：终端的配置。
- 设置项：`terminal`
- 默认值：

```json 
{
  "terminal": {
    "alternate_scroll": "on",
    "blinking": "terminal_controlled",
    "copy_on_select": false,
    "keep_selection_on_copy": true,
    "open_links_in_mouse_mode": true,
    "dock": "bottom",
    "starts_open": false,
    "default_width": 640,
    "default_height": 320,
    "detect_venv": {
      "on": {
        "directories": [".env", "env", ".venv", "venv"],
        "activate_script": "default",
        "conda_manager": "auto"
      }
    },
    "env": {},
    "font_family": null,
    "font_features": null,
    "font_size": null,
    "line_height": "standard",
    "minimum_contrast": 45,
    "option_as_meta": false,
    "button": true,
    "shell": "system",
    "scroll_multiplier": 1.0,
    "toolbar": {
      "breadcrumbs": false
    },
    "working_directory": "current_project_directory",
    "scrollbar": {
      "show": null
    }
  }
}
```

### 终端：尺寸与行为 {#terminal-sizing-and-behavior}

这些设置项属于 `terminal` 对象。

| 设置项                     | 默认值  | 描述                                                                                                                                |
| -------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `flexible`                 | `true`  | 停靠到左侧或右侧时使用弹性的比例宽度。                                                                                              |
| `default_width`            | `640`   | 停靠到左侧或右侧且使用固定尺寸时的默认宽度，单位为像素。                                                                            |
| `default_height`           | `320`   | 停靠到底部时的默认高度，单位为像素。                                                                                                |
| `font_weight`              | `400`   | 字重，单位为 CSS 单位，取值 `100` 到 `900`。                                                                                        |
| `max_scroll_history_lines` | `10000` | 非任务终端的回滚行数上限，最大 `100000`；`0` 表示禁用回滚。改动应用于新建的终端。                                                  |
| `show_count_badge`         | `false` | 在面板图标上显示已打开终端的数量。                                                                                                  |
| `bell`                     | `"off"` | 使用 `"system"` 可为终端响铃播放操作系统提示音，使用 `"off"` 则静音。                                                                |

### 终端：停靠

- 描述：控制停靠区的位置
- 设置项：`dock`
- 默认值：`bottom`

**选项**

`"bottom"`、`"left"` 或 `"right"`

### 终端：启动时打开

- 描述：终端面板是否应在启动时打开。
- 设置项：`starts_open`
- 默认值：`false`

**选项**

`boolean` 值

```json 
{
  "terminal": {
    "starts_open": true
  }
}
```

### 终端：备用滚动

- 描述：设置默认是否启用备用滚动模式（DECSET 代码：`?1007`）。备用滚动模式在备用屏幕中（例如运行 vim 或 less 之类的应用时）会把鼠标滚轮事件转换为上/下方向键。终端仍然可以用 ANSI 转义码设置和取消该模式。
- 设置项：`alternate_scroll`
- 默认值：`on`

**选项**

1. 默认关闭备用滚动模式

```json 
{
  "terminal": {
    "alternate_scroll": "off"
  }
}
```

2. 默认开启备用滚动模式

```json 
{
  "terminal": {
    "alternate_scroll": "on"
  }
}
```

### 终端：光标闪烁

- 描述：设置终端中光标闪烁的行为
- 设置项：`blinking`
- 默认值：`terminal_controlled`

**选项**

1. 从不闪烁光标，忽略终端模式

```json 
{
  "terminal": {
    "blinking": "off"
  }
}
```

2. 默认关闭光标闪烁，但允许终端开启闪烁

```json 
{
  "terminal": {
    "blinking": "terminal_controlled"
  }
}
```

3. 总是闪烁光标，忽略终端模式

```json 
{
  "terminal": {
    "blinking": "on"
  }
}
```

### 终端：选中即复制

- 描述：在终端中选中文本时是否自动复制到系统剪贴板。
- 设置项：`copy_on_select`
- 默认值：`false`

**选项**

`boolean` 值

**示例**

```json 
{
  "terminal": {
    "copy_on_select": true
  }
}
```

### 终端：光标形状

- 描述：控制终端中光标的视觉形状。
- 设置项：`cursor_shape`
- 默认值：`block`

**选项**

1. 包围后一个字符的方块

```json 
{
  "terminal": {
    "cursor_shape": "block"
  }
}
```

2. 竖条

```json 
{
  "terminal": {
    "cursor_shape": "bar"
  }
}
```

3. 沿后一个字符的下划线

```json 
{
  "terminal": {
    "cursor_shape": "underline"
  }
}
```

4. 围绕后一个字符绘制的方框

```json 
{
  "terminal": {
    "cursor_shape": "hollow"
  }
}
```

### 终端：复制后保留选中内容

- 描述：复制文本后是否在终端中保留选中内容。
- 设置项：`keep_selection_on_copy`
- 默认值：`true`

**选项**

`boolean` 值

**示例**

```json 
{
  "terminal": {
    "keep_selection_on_copy": false
  }
}
```

### 终端：鼠标模式下打开链接

- 描述：cmd 单击（Linux 和 Windows 上为 ctrl 单击）是否在终端应用启用了鼠标报告（例如 `mouse=a` 的 vim、htop）时也能打开超链接。为 `false` 时，这些点击会被转发给应用，仍可用 shift-cmd 单击（shift-ctrl 单击）打开超链接。
- 设置项：`open_links_in_mouse_mode`
- 默认值：`true`

**选项**

`boolean` 值

**示例**

```json 
{
  "terminal": {
    "open_links_in_mouse_mode": false
  }
}
```

### 终端：环境变量

- 描述：添加到该对象中的任何键值对都会加入终端的环境变量。键必须唯一，在单个变量中可用 `:` 分隔多个值
- 设置项：`env`
- 默认值：`{}`

**示例**

```json 
{
  "terminal": {
    "env": {
      "ZED": "1",
      "KEY": "value1:value2"
    }
  }
}
```

### 终端：字号

- 描述：终端使用什么字号。未设置时默认与编辑器字号保持一致
- 设置项：`font_size`
- 默认值：`null`

**选项**

`integer` 值

```json 
{
  "terminal": {
    "font_size": 15
  }
}
```

### 终端：字体族

- 描述：终端使用什么字体。未设置时默认与编辑器字体保持一致。
- 设置项：`font_family`
- 默认值：`null`

**选项**

用户系统上已安装的任何字体族的名称

```json 
{
  "terminal": {
    "font_family": "Berkeley Mono"
  }
}
```

### 终端：字体回退

- 描述：终端文本使用的字体回退项。未设置时使用缓冲区的字体回退项。
- 设置项：`"font_fallbacks"`
- 默认值：`null`

**选项**

例如，要使用 Nerd Font 作为回退项，请把以下内容添加到你的设置中：

```json 
{
  "terminal": {
    "font_fallbacks": ["Nerd Font"]
  }
}
```

### 终端：字体特性

- 描述：终端使用什么字体特性。未设置时默认与编辑器字体特性保持一致。
- 设置项：`font_features`
- 默认值：`null`
- 平台：macOS 和 Windows。

**选项**

参见缓冲区字体特性

```json 
{
  "terminal": {
    "font_features": {
      "calt": false
      // See Buffer Font Features for more features
    }
  }
}
```

### 终端：行高

- 描述：设置终端的行高。
- 设置项：`line_height`
- 默认值：`standard`

**选项**

1. 使用适合阅读的 `comfortable` 行高，1.618。

```json 
{
  "terminal": {
    "line_height": "comfortable"
  }
}
```

2. 使用 `standard` 行高，1.3。该选项对 TUI 很有用，尤其是使用了制表框字符的程序。（默认）

```json 
{
  "terminal": {
    "line_height": "standard"
  }
}
```

3.  使用自定义行高。

```json 
{
  "terminal": {
    "line_height": {
      "custom": 2
    }
  }
}
```

### 终端：最小对比度

- 描述：控制终端中前景色和背景色之间的最小对比度。使用 APCA（Accessible Perceptual Contrast Algorithm）进行颜色调整。把该项设为 0 可禁用该功能。
- 设置项：`minimum_contrast`
- 默认值：`45`

**选项**

从 0 到 106 的 `integer` 值。常用推荐值：

- `0`：不做对比度调整
- `45`：大号流畅文本的最低值（默认）
- `60`：其他内容文本的最低值
- `75`：正文的最低值
- `90`：正文的推荐值

```json 
{
  "terminal": {
    "minimum_contrast": 45
  }
}
```

### 终端：将 Option 作为 Meta

- 描述：把 option 键重新解释为类似 'meta' 键，就像在 Emacs 中那样。
- 设置项：`option_as_meta`
- 默认值：`false`

**选项**

`boolean` 值

```json 
{
  "terminal": {
    "option_as_meta": true
  }
}
```

### 终端：Shell

- 描述：启动终端时使用什么 shell。
- 设置项：`shell`
- 默认值：`system`

**选项**

1. 使用系统的默认终端配置（通常是 `/etc/passwd` 文件）。

```json 
{
  "terminal": {
    "shell": "system"
  }
}
```

2. 要启动的程序：

```json 
{
  "terminal": {
    "shell": {
      "program": "sh"
    }
  }
}
```

3. 带参数的程序：

```json 
{
  "terminal": {
    "shell": {
      "with_arguments": {
        "program": "/bin/bash",
        "args": ["--login"]
      }
    }
  }
}
```
## 终端：检测虚拟环境 {#terminal-detect_venv}

- 说明：如果终端的（由 `working_directory` 设置解析出的）工作目录中存在 [Python 虚拟环境](https://docs.python.org/3/library/venv.html)，则自动激活该虚拟环境。
- 设置项：`detect_venv`
- 默认值：

```json 
{
  "terminal": {
    "detect_venv": {
      "on": {
        // Default directories to search for virtual environments, relative
        // to the current working directory. We recommend overriding this
        // in your project's settings, rather than globally.
        "directories": [".env", "env", ".venv", "venv"],
        // Can also be `csh`, `fish`, and `nushell`
        "activate_script": "default"
      }
    }
  }
}
```

禁用它：

```json 
{
  "terminal": {
    "detect_venv": "off"
  }
}
```

`detect_venv.on.conda_manager` 选择 Conda 管理器：`"auto"`（默认）、`"conda"`、`"mamba"` 或 `"micromamba"`。

### 终端：滚动倍率

- 说明：使用鼠标滚轮或触摸板时终端滚动速度的倍率。
- 设置项：`scroll_multiplier`
- 默认值：`1.0`

**选项**

正的浮点值。小于或等于 0 的值会被限制为最小值 0.01。

**Example**

```json
{
  "terminal": {
    "scroll_multiplier": 5.0
  }
}
```

## 终端：工具栏

- 说明：是否在终端工具栏中显示各种元素。
- 设置项：`toolbar`
- 默认值：

```json 
{
  "terminal": {
    "toolbar": {
      "breadcrumbs": false
    }
  }
}
```

**选项**

目前只有 `breadcrumbs` 选项可用，它控制终端标题的显示，该标题可以通过 `PROMPT_COMMAND` 更改。

如果终端标题为空，面包屑不会显示。

终端中运行的 shell 需要配置为输出该标题。

设置标题的示例命令：`echo -e "\e]2;New Title\007";`

### 终端：按钮

- 说明：控制是否在状态栏显示终端按钮
- 设置项：`button`
- 默认值：`true`

**选项**

`boolean` 值

```json 
{
  "terminal": {
    "button": false
  }
}
```

### 终端：工作目录

- 说明：启动终端时使用哪个工作目录。
- 设置项：`working_directory`
- 默认值：`"current_project_directory"`

**选项**

1. 使用当前文件所在目录，回退到项目目录，再回退到工作区中的第一个项目。

```json 
{
  "terminal": {
    "working_directory": "current_file_directory"
  }
}
```

2. 使用当前文件所属的项目目录。如果不成功，回退到第一个项目目录策略。

```json 
{
  "terminal": {
    "working_directory": "current_project_directory"
  }
}
```

3. 使用此工作区中第一个项目的目录。回退到使用本平台的主目录。

```json 
{
  "terminal": {
    "working_directory": "first_project_directory"
  }
}
```

4. 如果能找到本平台的主目录，始终使用它。

```json 
{
  "terminal": {
    "working_directory": "always_home"
  }
}
```

5. 始终使用指定目录。该值会经过 shell 展开。如果此路径不是有效目录，终端将默认使用本平台的主目录。

```json 
{
  "terminal": {
    "working_directory": {
      "always": {
        "directory": "~/zed/projects/"
      }
    }
  }
}
```

### 终端：路径超链接正则

- 设置项：`path_hyperlink_regexes`
- 说明：用于识别可超链接导航路径的正则。
- 默认值：

```json 
{
  "terminal": {
    "path_hyperlink_regexes": [
      // Python-style diagnostics
      "File \"(?<path>[^\"]+)\", line (?<line>[0-9]+)",
      // Common path syntax with optional line, column, description, trailing punctuation, or
      // surrounding symbols or quotes
      [
        "(?x)",
        "(?<path>",
        "    (",
        "        # multi-char path: first char (not opening delimiter, space, or box drawing char)",
        "        [^({\\[<\"'`\\ \\u2500-\\u257F]",
        "        # middle chars: non-space, and colon/paren only if not followed by digit/paren/space",
        "        ([^\\ :(]|[:(][^0-9()\\ ])*",
        "        # last char: not closing delimiter or colon",
        "        [^()}\\]>\"'`.,;:\\ ]",
        "    |",
        "        # single-char path: not delimiter, punctuation, space, or box drawing char",
        "        [^(){}\\[\\]<>\"'`.,;:\\ \\u2500-\\u257F]",
        "    )",
        "    # optional line/column suffix (included in path for PathWithPosition::parse_str)",
        "    (:+[0-9]+(:[0-9]+)?|:?\\([0-9]+([,:]?[0-9]+)?\\))?",
        ")"
      ]
    ]
  }
}
```

使用 `"..."` 可以在不重复 Zed 默认正则的情况下添加正则。在项目设置中，它会扩展用户或父级配置的值。省略 `"..."` 则替换继承来的列表。设为 `[]` 可清空它。省略此设置项则保留继承的列表。

```json 
{
  "terminal": {
    "path_hyperlink_regexes": [
      "\\s+(-->|:::|at) (?<link>(?<path>.+?))(:$|$)",
      "\\s+(Compiling|Checking|Documenting) [^(]+\\((?<link>(?<path>.+))\\)",
      "..."
    ]
  }
}
```

继承的正则会被插入到 `"..."` 处，重复项保留其首次出现。把多行条目用换行连接后文本完全相同的正则即视为重复。

每个正则可以是单个字符串，也可以是用换行连接的字符串数组。该标记只在作为顶层字符串时才被识别。如果你想用 `...` 作为匹配三个字符的正则，请把 `["..."]` 写为一个条目。多行条目内部的 `"..."` 行始终是正则文本。

可选命名捕获 `path` 选择超链接目标。没有它时，整个匹配就是目标。有 `path` 时，`line` 和 `column` 指定位置。如果没有捕获到 `line`，内置的后缀处理会解析 `line:column` 和 `(line,column)` 变体。可选捕获 `link` 选择可点击文本，否则整个匹配都可点击。

处理会在第一个匹配终端行的正则处停止，即使光标位于其可点击文本之外。请把更具体的正则放在更宽泛的正则之前。正则使用 Rust 的 `regex` 语法。无效的正则会被记录并忽略。`path_hyperlink_timeout_ms` 设置控制发现超时。把它设为 `0` 会禁用路径超链接。

### 终端：路径超链接超时（毫秒）

- 说明：搜索路径超链接的最长时间。设为 0 时，路径超链接被禁用。
- 设置项：`path_hyperlink_timeout_ms`
- 默认值：`1`

## Jupyter {#jupyter}

> **注意：** REPL 及其 Jupyter 内核集成是实验性的。

- 说明：启用经由 Jupyter 内核运行代码的 [REPL](../repl.md)，并选择首选内核。
- 设置项：`jupyter`
- 默认值：

```json 
{
  "jupyter": {
    "enabled": true,
    "kernel_selections": {}
  }
}
```

把 `enabled` 设为 `false` 可禁用 REPL 命令。
在 `kernel_selections` 中把语言代码围栏名（例如 `python`）映射到已安装的内核名称。
你在 UI 中选择的内核以及匹配的 Python 环境优先于这些偏好，如[更改内核](../repl.md#changing-kernels)中所述。

## REPL

- 说明：Repl 设置。
- 设置项：`repl`
- 默认值：

```json 
{
  "repl": {
    // Maximum number of columns to keep in REPL's scrollback buffer.
    // Clamped with [20, 512] range.
    "max_columns": 128,
    // Maximum number of lines to keep in REPL's scrollback buffer.
    // Clamped with [4, 256] range.
    "max_lines": 32,
    "output_max_height_lines": 0
  }
}
```

**选项**

- `output_max_height_lines`：滚动前可见输出行的最大数量，`0` 表示不限制高度。

默认设置文件还会列出 `output_max_width_columns`，但 Zed 会忽略它。
图像输出宽度遵循 `max_columns`。

## 文本渲染模式 {#text-rendering-mode}

- 说明：用于文本渲染的抗锯齿模式。
- 设置项：`text_rendering_mode`
- 默认值：`"platform_default"`

**选项**

`"platform_default"`、`"subpixel"` 或 `"grayscale"`。

次像素渲染只在不透明窗口中使用。
它在 macOS 上不可用，在 Linux 上需要支持双源混合的 GPU。
在次像素渲染不可用的地方，Zed 以灰度渲染文本。

## 使用 Display P3 {#use-display-p3}

- 说明：在 macOS 上为新打开的窗口使用 Display P3 色彩空间。
- 设置项：`use_display_p3`
- 默认值：`false`

**选项**

`boolean` 值

## 主题

- 说明：主题设置可以用两种形式指定——可以是主题名称，也可以是包含 Zed UI 的 `mode`、`dark` 和 `light` 主题的对象。
- 设置项：`theme`
- 默认值：

```json 
{
  "theme": {
    "mode": "system",
    "light": "One Light",
    "dark": "One Dark"
  }
}
```

### 主题对象

- 说明：使用包含 `mode`、`dark` 和 `light` 主题的对象来指定主题。
- 设置项：`theme`
- 默认值：

```json 
{
  "theme": {
    "mode": "system",
    "dark": "One Dark",
    "light": "One Light"
  }
}
```

### 模式

- 说明：指定主题模式。
- 设置项：`mode`
- 默认值：`system`

**选项**

1. 把主题设为深色模式

```json 
{
  "theme": {
    "mode": "dark",
    "dark": "One Dark",
    "light": "One Light"
  }
}
```

2. 把主题设为浅色模式

```json 
{
  "theme": {
    "mode": "light",
    "dark": "One Dark",
    "light": "One Light"
  }
}
```

3. 把主题设为跟随系统模式

```json 
{
  "theme": {
    "mode": "system",
    "dark": "One Dark",
    "light": "One Light"
  }
}
```

### 深色

- 说明：用于 UI 的深色 Zed 主题名称。
- 设置项：`dark`
- 默认值：`One Dark`

**选项**

在命令面板中运行 <code class="hljs">theme selector: toggle</code> 操作，可查看当前有效主题名称的列表。

### 浅色

- 说明：用于 UI 的浅色 Zed 主题名称。
- 设置项：`light`
- 默认值：`One Light`

**选项**

在命令面板中运行 <code class="hljs">theme selector: toggle</code> 操作，可查看当前有效主题名称的列表。

## 标题栏

- 说明：是否在标题栏中显示各种元素
- 设置项：`title_bar`
- 默认值：

```json 
{
  "title_bar": {
    "show": "always",
    "show_branch_status_icon": false,
    "show_branch_name": true,
    "show_worktree_name": true,
    "show_project_items": true,
    "show_onboarding_banner": true,
    "show_user_picture": true,
    "show_user_menu": true,
    "show_sign_in": true,
    "show_menus": false,
    "open_menus_on_hover": false,
    "button_layout": "platform_default"
  }
}
```

**选项**

- `show`：何时显示标题栏：`"always"`（默认）、`"never"` 或 `"hide_in_full_screen"`。
- `show_branch_status_icon`：是否在标题栏的分支图标上显示 git 状态指示器
- `show_branch_name`：是否在标题栏显示分支名称按钮
- `show_worktree_name`：是否在标题栏显示工作树名称按钮
- `show_project_items`：是否在标题栏显示项目主机和名称
- `show_onboarding_banner`：是否在标题栏显示引导横幅
- `show_user_picture`：是否在标题栏显示用户头像
- `show_user_menu`：是否在标题栏显示用户菜单按钮（即默认显示你的头像、包含 Settings、Keymap、Themes 等选项的那个按钮）
- `show_sign_in`：是否在标题栏显示登录按钮
- `show_menus`：是否在标题栏显示菜单
- `open_menus_on_hover`：是否在悬停时打开标题栏菜单。一旦某个菜单已打开，悬停时会始终在菜单之间切换。
- `button_layout`：标题栏中窗口控制按钮的布局（仅 Linux）。可以设为 `"platform_default"` 以跟随系统设置，设为 `"standard"` 以使用 Zed 内置布局，或使用 `"close:minimize,maximize"` 这样的自定义格式

## 窗口标题格式

- 说明：窗口标题的模板。使用 `${separator}` 插入一个分隔符，当相邻变量为空时该分隔符会被省略。协作
  指示器（如果存在）会附加在渲染后的模板之后。如果
  模板渲染为空（例如在 Git 仓库之外使用 `${branch}`），则改用默认模板。
- 设置项：`window_title_format`
- 默认值：`"${projectName}${separator}${fileName}"`

可用变量：

| 变量           | 说明                                          |
| -------------- | --------------------------------------------- |
| `projectName`  | 当前项目的名称                                |
| `fileName`     | 活动文件的名称（例如 `main.rs`）              |
| `filePath`     | 活动文件的绝对路径                            |
| `relativePath` | 活动文件相对于其工作树根的路径                |
| `fileStem`     | 不含扩展名的文件名（例如 `main`）             |
| `remoteName`   | 远程连接的显示名称（如果有）                  |
| `remoteHost`   | 远程连接的主机（如果有）                      |
| `appName`      | Zed 发布渠道名称（例如 `Zed`、`Zed Nightly`） |
| `branch`       | 活动仓库中检出的 Git 分支                     |
| `separator`    | 分隔符字符串，相邻变量为空时被省略            |

```json 
{
  "window_title_format": "${projectName}${separator}${fileName}"
}
```

## 窗口标题分隔符

- 说明：在窗口标题格式中替换 `${separator}` 的字符串。请把
  周围的空白也包含在该值中。
- 设置项：`window_title_separator`
- 默认值：`" — "`

```json 
{
  "window_title_separator": " — "
}
```

## 窗口装饰

- 说明：控制由 Zed 还是由窗口管理器或合成器绘制窗口装饰。
- 设置项：`window_decorations`
- 默认值：`"client"`

**选项**

1. 要让 Zed 绘制自己的窗口装饰，使用 `"client"`：

```json 
{
  "window_decorations": "client"
}
```

2. 要让窗口管理器或合成器绘制窗口装饰，使用 `"server"`：

```json 
{
  "window_decorations": "server"
}
```

> 注意：此设置只影响 Linux。GNOME Wayland 不支持服务端装饰。更改只对新创建的窗口生效。请重启 Zed 以把该设置应用到所有窗口。

## Vim

- 说明：是否启用 vim 模式。
- 设置项：`vim_mode`
- 默认值：`false`

### Vim 设置 {#vim-settings}

- 说明：独立于 `vim_mode` 开关配置 Vim 行为。
- 设置项：`vim`
- 默认值：

```json 
{
  "vim": {
    "default_mode": "normal",
    "toggle_relative_line_numbers": false,
    "use_system_clipboard": "always",
    "use_smartcase_find": false,
    "use_regex_search": true,
    "gdefault": false,
    "highlight_on_yank_duration": 200,
    "custom_digraphs": {},
    "show_edit_predictions_in_normal_mode": false,
    "cursor_shape": {
      "normal": "block",
      "replace": "underline",
      "visual": "block",
      "insert": "inherit"
    }
  }
}
```

`default_mode` 接受 `"normal"` 或 `"insert"`。
`show_edit_predictions_in_normal_mode` 会在插入模式和替换模式之外，也在普通模式下启用编辑预测。
每个 `cursor_shape` 接受 `"block"`、`"bar"`、`"underline"` 或 `"hollow"`；插入模式还接受 `"inherit"` 以使用编辑器的 `cursor_shape`。
更全面的概览见[更改 Vim 模式设置](../vim.md#changing-vim-mode-settings)。

## Which-key 菜单

- 说明：在多键绑定等待输入时显示匹配的绑定。
- 设置项：`which_key`
- 默认值：

```json 
{
  "which_key": {
    "enabled": false,
    "delay_ms": 1000
  }
}
```

**选项**

- `enabled`：是否显示 which-key 菜单。启用后，待输入按键指示器仍然可见，但其绑定预览浮层被禁用。
- `delay_ms`：Zed 显示菜单前等待的时间，以毫秒计。

## 无标签页时关闭

- 说明：在没有标签页的窗口上使用 “close active item” 时，是否应关闭该窗口
- 设置项：`when_closing_with_no_tabs`
- 默认值：`"platform_default"`

**选项**

1. 使用平台默认行为：

```json 
{
  "when_closing_with_no_tabs": "platform_default"
}
```

2. 始终关闭窗口：

```json 
{
  "when_closing_with_no_tabs": "close_window"
}
```

3. 永不关闭窗口：

```json 
{
  "when_closing_with_no_tabs": "keep_window_open"
}
```

## 项目面板

- 说明：自定义项目面板
- 设置项：`project_panel`
- 默认值：

```json 
{
  "project_panel": {
    "button": true,
    "default_width": 240,
    "dock": "right",
    "entry_spacing": "comfortable",
    "file_icons": true,
    "folder_indicator": "icon",
    "git_status": true,
    "indent_size": 20,
    "auto_reveal_entries": true,
    "auto_fold_dirs": true,
    "bold_folder_labels": false,
    "drag_and_drop": true,
    "scrollbar": {
      "show": null,
      "horizontal_scroll": true
    },
    "sticky_scroll": true,
    "show_diagnostics": "all",
    "indent_guides": {
      "show": "always"
    },
    "sort_mode": "directories_first",
    "sort_order": "default",
    "hide_gitignore": false,
    "title_tooltip_delay": "default",
    "diagnostic_badges": false,
    "git_status_indicator": false,
    "hide_root": false,
    "hide_hidden": false,
    "starts_open": true,
    "auto_open": {
      "on_create": true,
      "on_paste": true,
      "on_drop": true
    }
  }
}
```

### 可见性与指示器 {#project-panel-visibility-and-indicators}

这些设置属于 `project_panel` 对象内部。

| 设置项                 | 默认值      | 说明                                                                                                                 |
| ---------------------- | ----------- | -------------------------------------------------------------------------------------------------------------------- |
| `hide_gitignore`       | `false`     | 隐藏被 Git 忽略的条目。                                                                                              |
| `title_tooltip_delay`  | `"default"` | 标题工具提示延迟：`"default"` 为 1500 毫秒，`"disabled"` 为禁用，或 `{"custom": 500}` 表示以毫秒计的自定义延迟。     |
| `diagnostic_badges`    | `false`     | 在文件名旁显示错误和警告数量徽标。                                                                                   |
| `git_status_indicator` | `false`     | 在文件名旁显示 Git 状态指示器。                                                                                      |

### 停靠区

- 说明：控制停靠区的位置
- 设置项：`dock`
- 默认值：`right`

**选项**

1. 默认停靠位置为左侧

```json 
{
  "project_panel": {
    "dock": "left"
  }
}
```

2. 默认停靠位置为右侧

```json 
{
  "project_panel": {
    "dock": "right"
  }
}
```

### 条目间距

- 说明：工作树条目之间的间距
- 设置项：`entry_spacing`
- 默认值：`comfortable`

**选项**

1. 舒适的条目间距

```json 
{
  "project_panel": {
    "entry_spacing": "comfortable"
  }
}
```

2. 标准条目间距

```json 
{
  "project_panel": {
    "entry_spacing": "standard"
  }
}
```

### Git 状态

- 说明：指示新建和更新的文件
- 设置项：`git_status`
- 默认值：`true`

**选项**

1. 默认启用 git 状态

```json 
{
  "project_panel": {
    "git_status": true
  }
}
```

2. 默认禁用 git 状态

```json 
{
  "project_panel": {
    "git_status": false
  }
}
```

### 默认宽度

- 说明：自定义项目面板占用的默认宽度
- 设置项：`default_width`
- 默认值：`240`

**选项**

`float` 值

### 自动显示条目

- 说明：当对应的项目条目变为活动状态时，是否自动在项目面板中显示它。被 gitignore 忽略的条目从不自动显示。
- 设置项：`auto_reveal_entries`
- 默认值：`true`

**选项**

1. 启用自动显示条目

```json 
{
  "project_panel": {
    "auto_reveal_entries": true
  }
}
```

2. 禁用自动显示条目

```json 
{
  "project_panel": {
    "auto_reveal_entries": false
  }
}
```

### 自动折叠目录

- 说明：当目录中只有一个目录时，是否自动折叠这些目录。
- 设置项：`auto_fold_dirs`
- 默认值：`true`

**选项**

1. 启用自动折叠目录

```json 
{
  "project_panel": {
    "auto_fold_dirs": true
  }
}
```

2. 禁用自动折叠目录

```json 
{
  "project_panel": {
    "auto_fold_dirs": false
  }
}
```

### 粗体文件夹标签

- 说明：是否在项目面板中以粗体文本显示文件夹名称。
- 设置项：`bold_folder_labels`
- 默认值：`false`

**选项**

1. 启用粗体文件夹标签

```json 
{
  "project_panel": {
    "bold_folder_labels": true
  }
}
```

2. 禁用粗体文件夹标签

```json 
{
  "project_panel": {
    "bold_folder_labels": false
  }
}
```

### 缩进大小

- 说明：嵌套条目的缩进量（以像素计）。
- 设置项：`indent_size`
- 默认值：`20`

### 缩进参考线：显示

- 说明：是否在项目面板中显示缩进参考线。
- 设置项：`indent_guides`
- 默认值：

```json 
{
  "project_panel": {
    "indent_guides": {
      "show": "always"
    }
  }
}
```

**选项**

1. 在项目面板中显示缩进参考线

```json 
{
  "project_panel": {
    "indent_guides": {
      "show": "always"
    }
  }
}
```

2. 在项目面板中隐藏缩进参考线

```json 
{
  "project_panel": {
    "indent_guides": {
      "show": "never"
    }
  }
}
```

### 滚动条

- 说明：项目面板的滚动条相关设置。
- 设置项：`scrollbar`
- 默认值：

```json 
{
  "project_panel": {
    "scrollbar": {
      "show": null,
      "horizontal_scroll": true
    }
  }
}
```

**选项**

- `show`：是否在项目面板中显示滚动条。可选值：null、"auto"、"system"、"always"、"never"。缺省时继承编辑器设置，更多细节见其说明。
- `horizontal_scroll`：是否允许在项目面板中水平滚动。为 `false` 时，视图被锁定在最左侧位置，长文件名会被裁剪。

### 排序模式

- 说明：项目面板中条目的排序顺序
- 设置项：`sort_mode`
- 默认值：`directories_first`

**选项**

1. 先显示目录，再显示文件

```json 
{
  "project_panel": {
    "sort_mode": "directories_first"
  }
}
```

2. 把目录和文件混合在一起

```json 
{
  "project_panel": {
    "sort_mode": "mixed"
  }
}
```

3. 先显示文件，再显示目录

```json 
{
  "project_panel": {
    "sort_mode": "files_first"
  }
}
```

### 排序次序

- 说明：是否在项目面板中对文件和文件夹名称区分大小写排序。此设置与 `sort_mode` 配合使用。`sort_mode` 控制文件和目录如何分组（例如目录在前），而此设置控制在这些分组内如何比较名称。
- 设置项：`sort_order`
- 默认值：`default`

**选项**

1. 不区分大小写的自然排序，平局时小写优先。文件名中的数字按其数值比较（例如 `file2` 排在 `file10` 之前）。仅大小写不同的名称排序时小写在前（例如 `apple` 在 `Apple` 之前）。

```json 
{
  "project_panel": {
    "sort_order": "default"
  }
}
```

2. 大写名称分组在小写名称之前，每组内不区分大小写地自然排序。以点前缀的名称（例如 `.gitignore`）排在两组之前。像 `É` 这样的带重音大写字母被当作大写。

```json 
{
  "project_panel": {
    "sort_order": "upper"
  }
}
```

3. 小写名称分组在大写名称之前，每组内不区分大小写地自然排序。以点前缀的名称排在两组之前。

```json 
{
  "project_panel": {
    "sort_order": "lower"
  }
}
```

4. 纯 Unicode 码点比较。不做大小写折叠，也不做自然数字排序。大写 ASCII 字母（`A`–`Z`）排在小写（`a`–`z`）之前，这是其码点值的自然结果。像 `É`（U+00C9）这样的带重音字符排在所有 ASCII 字母之后。数字按字典序比较（`file10` 排在 `file2` 之前）。

```json 
{
  "project_panel": {
    "sort_order": "unicode"
  }
}
```

5. 文件按最后一个扩展名（不区分大小写）升序分组，无扩展名的文件（包括 `.gitignore` 这类点文件）排在前面。带有进一步后缀的点文件，例如 `.config.json`，会保留该扩展名。扩展名相同的文件按名称使用自然排序，目录则按 `sort_mode` 放置。

```json 
{
  "project_panel": {
    "sort_order": "extension"
  }
}
```

### 自动打开

- 说明：控制项目面板中不同创建流程之后是否自动打开文件。
- 设置项：`auto_open`
- 默认值：

```json 
{
  "project_panel": {
    "auto_open": {
      "on_create": true,
      "on_paste": true,
      "on_drop": true
    }
  }
}
```

**选项**

- `on_create`：是否在编辑器中自动打开新建的文件。
- `on_paste`：是否在粘贴或复制文件后自动打开它们。
- `on_drop`：是否自动打开从外部来源拖入的文件。

## 智能体

请访问 AI 部分的 [AI 快速上手](../ai/quick-start.md)了解 AI 设置的更多内容。

这些设置属于 `agent` 对象内部。
宽度、弹性尺寸和会话侧栏设置见[智能体面板](#agent-panel)。

| 设置项                                 | 默认值                                          | 说明                                                                                                  |
| -------------------------------------- | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `enabled`                              | `true`                                          | 启用智能体面板，除非启用了 `disable_ai`。                                                             |
| `button`                               | `true`                                          | 在状态栏显示智能体面板按钮。                                                                          |
| `dock`                                 | `"left"`                                        | 停靠在 `"left"`、`"right"` 或 `"bottom"`。                                                            |
| `default_height`                       | `320`                                           | 停靠在底部时的默认高度（像素）。                                                                      |
| `max_idle_retained_threads`            | `5`                                             | 内存中保留的符合条件且可重载的空闲会话的最大数量；`0` 表示卸载所有符合条件的空闲会话。                |
| `limit_content_width`                  | `true`                                          | 使用 `max_content_width` 约束并居中面板内容。                                                         |
| `max_content_width`                    | `850`                                           | 启用 `limit_content_width` 时的内容宽度限制（像素）。                                                 |
| `default_model.provider`               | `"zed.dev"`                                     | 新会话默认模型的提供方。                                                                              |
| `default_model.model`                  | `"claude-sonnet-4"`                             | 新会话的默认模型。                                                                                    |
| `default_model.enable_thinking`        | `false`                                         | 为默认模型启用思考。                                                                                  |
| `model_parameters`                     | `[]`                                            | 温度覆盖，可带可选的提供方/模型过滤条件；最后一个匹配的条目生效。                                     |
| `tool_permissions.default`             | `"confirm"`                                     | 兜底工具权限：`"allow"`、`"deny"` 或 `"confirm"`。                                                    |
| `tool_permissions.tools`               | `{}`                                            | 按工具的权限和输入匹配规则。                                                                          |
| `default_profile`                      | `"write"`                                       | 默认的 Zed 智能体配置档。                                                                             |
| `profiles`                             | 内置的 `write`、`ask` 和 `minimal` 配置档       | 控制模型和可用工具的命名配置档。                                                                      |
| `single_file_review`                   | `false`                                         | 在单个文件中以及审阅多重缓冲区中都显示编辑审阅控件。                                                  |
| `auto_compact.enabled`                 | `true`                                          | 在配置的上下文阈值处自动总结较早的消息。                                                              |
| `auto_compact.threshold`               | `"90%"`                                         | 上下文容量的百分比、正的已用 token 计数，或负的剩余 token 计数。                                      |
| `enable_feedback`                      | `true`                                          | 在受支持且组织策略允许的地方显示反馈控件。                                                            |
| `inline_assistant_use_streaming_tools` | `true`                                          | 在所选模型支持时，为行内助手使用流式工具。                                                            |
| `commit_message_include_project_rules` | `true`                                          | 生成 Git 提交信息时包含项目指令文件。                                                                  |
| `notify_when_agent_waiting`            | `"primary_screen"`                              | 通知显示方式：`"primary_screen"`、`"all_screens"` 或 `"never"`。                                      |
| `play_sound_when_agent_done`           | `"never"`                                       | 完成和需要输入时的提示音：`"never"`、`"when_hidden"` 或 `"always"`。                                  |
| `expand_edit_card`                     | `true`                                          | 展开新的编辑卡片以显示差异。                                                                          |
| `expand_terminal_card`                 | `true`                                          | 展开新的终端卡片以显示输出。                                                                          |
| `terminal_init_command`                | `""`                                            | 创建或重建终端会话 shell 时运行的命令，空字符串表示禁用。                                             |
| `thinking_display`                     | `"auto"`                                        | 思考块的呈现方式：`"auto"`、`"preview"`、`"always_expanded"` 或 `"always_collapsed"`。                |
| `cancel_generation_on_terminal_stop`   | `true`                                          | 点击终端工具的 Stop 按钮时取消生成。                                                                  |
| `use_modifier_to_send`                 | `false`                                         | 要求同时按平台的为主修饰键和 Enter 才发送消息。                                                       |
| `message_editor_min_lines`             | `4`                                             | 消息编辑器的最小高度（行）。                                                                          |
| `show_turn_stats`                      | `false`                                         | 显示生成时间和已完成轮次的耗时。                                                                      |
| `show_merge_conflict_indicator`        | `true`                                          | 显示状态栏的合并冲突指示器，用于智能体辅助解决冲突。                                                  |

其中若干设置各有带完整示例的文档：[模型温度](../ai/agent-settings.md#model-temperature)、[自动压缩](../ai/agent-settings.md#automatic-compaction)、[智能体配置档](../ai/agent-profiles.md#settings)、[工具权限](../ai/tool-permissions.md#configuration)、[通知](../ai/agent-panel.md#get-notified)和[终端会话初始化](../ai/terminal-threads.md#terminal-thread-init-command)。

### 防止空闲休眠

- 说明：在智能体会话运行期间是否阻止系统空闲休眠。见[让系统保持唤醒](../ai/agent-panel.md#prevent-idle-sleep)。
- 设置项：`agent.prevent_idle_sleep`
- 默认值：`true`

**选项**

`boolean` 值

### 子智能体模型 {#agent-subagent-model}

- 说明：新建 Zed 智能体子智能体所使用的模型、推理和速度设置。此设置不配置外部智能体。见[子智能体模型](../ai/agent-settings.md#subagent-models)。
- 设置项：`agent.subagent_model`

## 上下文服务器 {#context-servers}

- 说明：可供智能体使用的模型上下文协议（MCP）服务器，以服务器 ID 为键。
- 设置项：`context_servers`
- 默认值：`{}`

从 **Settings → AI → MCP Servers** 添加服务器会在此处写入一个条目。
本地服务器使用 `command`、`args` 和 `env`；远程服务器使用 `url` 和可选的 `headers`：

```json 
{
  "context_servers": {
    "local-mcp-server": {
      "command": "some-command",
      "args": ["arg-1", "arg-2"],
      "env": {}
    },
    "remote-mcp-server": {
      "url": "https://example.com/mcp",
      "headers": { "Authorization": "Bearer <token>" }
    }
  }
}
```

对于从扩展安装的服务器，安装后 Zed 显示的配置表单会把该扩展的选项存入条目的 `settings` 对象。
任何服务器都可以用 `"enabled": false` 关闭。
[MCP 文档](../ai/mcp.md#as-custom-servers)涵盖认证和其他选项。

## 上下文服务器超时 {#context-server-timeout}

- 说明：MCP 请求（包括工具调用）的默认超时，以秒计。
- 设置项：`context_server_timeout`
- 默认值：`60`

Stdio 和 HTTP 服务器可以用自己的 `timeout` 覆盖它。
超时上限为 `600` 秒。

## 智能体服务器 {#agent-servers}

- 说明：智能体面板中可用的[外部智能体](../ai/external-agents.md)，以智能体 ID 为键。
- 设置项：`agent_servers`
- 默认值：`{}`

从智能体设置中的 **External Agents** 页面添加自定义智能体会在此处写入一个条目。
自定义智能体运行一个使用 Agent Client Protocol（ACP）通信的命令：

```json 
{
  "agent_servers": {
    "my-agent": {
      "type": "custom",
      "command": "node",
      "args": ["~/projects/agent/index.js", "--acp"],
      "env": {}
    }
  }
}
```

从 ACP Registry 安装的智能体使用 `"type": "registry"`，并且只接受 `env` 覆盖，而不接受 `command` 和 `args`。
两种类型都还接受：

- `default_mode`：新会话启动时使用的模式，适用于支持模式的智能体。
- `default_config_options`：智能体会话选项的默认值，以选项 ID 为键。
- `favorite_config_option_values`：智能体会话选项的收藏值，以选项 ID 为键。

## 协作面板

- 说明：协作面板的自定义项。
- 设置项：`collaboration_panel`
- 默认值：

```json 
{
  "collaboration_panel": {
    "button": true,
    "dock": "right",
    "default_width": 240
  }
}
```

**选项**

- `button`：是否在状态栏显示协作面板按钮
- `dock`：协作面板停靠的位置。可以是 `left` 或 `right`
- `default_width`：协作面板的默认宽度

## 调试器 {#debuggers}

- 说明：用于自动生成的调试场景的首选调试适配器。
- 设置项：`debuggers`
- 默认值：`[]`

使用一个适配器名称列表，通常放在 `languages.<Language>` 中。
Zed 使用列出的第一个适配器。
当列表为空时，Zed 回退到该语言的首选适配器。
见[自动创建场景](../debugger.md#automatic-scenario-creation)。

## 调试适配器配置 {#debug-adapter-configuration}

- 说明：按适配器名称覆盖调试适配器的启动命令、参数和环境变量。
- 设置项：`dap`
- 默认值：

```json 
{
  "dap": {
    "CodeLLDB": {
      "env": {
        "RUST_LOG": "info"
      }
    }
  }
}
```

每个适配器接受可选的 `binary`、`args` 和 `env` 字段，用于自定义 Zed 启动它的方式，如[自定义调试适配器](../debugger.md#customizing-debug-adapters)中所述。

## 调试器面板

- 说明：调试器面板和设置的配置
- 设置项：`debugger`
- 默认值：

```json 
{
  "debugger": {
    "stepping_granularity": "line",
    "save_breakpoints": true,
    "timeout": 2000,
    "log_dap_communications": true,
    "format_dap_log_messages": true,
    "dock": "bottom",
    "button": true
  }
}
```

**选项**

- `timeout`：与调试适配器建立 TCP 连接的超时，以毫秒计。
- `log_dap_communications`：是否记录 Zed 与活动调试适配器之间的消息。
- `format_dap_log_messages`：是否格式化调试适配器日志中的消息。

关于 Zed 内调试支持的更多信息，见[调试器页面](../debugger.md)。

## Git 面板

- 说明：自定义 git 面板行为的设置。
- 设置项：`git_panel`
- 默认值：

```json 
{
  "git_panel": {
    "button": true,
    "dock": "right",
    "default_width": 360,
    "status_style": "icon",
    "file_icons": false,
    "folder_indicator": "icon",
    "fallback_branch_name": "main",
    "sort_by": "path",
    "group_by": "status",
    "collapse_untracked_diff": false,
    "tree_view": false,
    "scrollbar": {
      "show": null
    },
    "starts_open": false,
    "show_count_badge": false,
    "diff_stats": true,
    "commit_title_max_length": 0,
    "entry_primary_click_action": "project_diff",
    "commit_editor": "expanded"
  }
}
```

**选项**

- `button`：是否在状态栏显示 git 面板按钮
- `dock`：git 面板停靠的位置。可以是 `left` 或 `right`
- `default_width`：git 面板的默认宽度
- `status_style`：如何显示 git 状态。可以是 `label_color` 或 `icon`
- `file_icons`：是否在 git 面板中显示文件图标
- `folder_indicator`：在 git 面板中为目录显示什么。可以是 `icon`、`chevron` 或 `both`
- `fallback_branch_name`：未设置 `init.defaultBranch` 时使用哪个分支名
- `sort_by`：git 面板中条目的排序方式。可以是 `path` 或 `name`
- `group_by`：git 面板中条目的分组方式。可以是 `none` 或 `status`
- `collapse_untracked_diff`：是否在差异面板中折叠未跟踪的文件
- `tree_view`：面板中的条目以树形还是扁平视图显示
- `scrollbar`：何时在 git 面板中显示滚动条
- `starts_open`：git 面板是否应在启动时打开
- `commit_editor`：是否默认在 git 面板中显示提交信息编辑器。可以是 `expanded` 或 `collapsed`
- `show_count_badge`：是否在 git 面板图标上显示未提交更改数量的徽标
- `diff_stats`：是否在 git 面板中每个文件旁显示新增/删除的更改数量
- `commit_title_max_length`：显示警告前提交信息标题的最大长度。设为 `0` 可禁用
- `entry_primary_click_action`：在 git 面板中点击已更改文件时的默认操作。可以是 `project_diff`、`file_diff` 或 `view_file`

## Git 工作树目录

- 说明：创建 git 工作树的目录，相对于仓库工作目录。
- 设置项：`git.worktree_directory`
- 默认值：`"../worktrees"`

当解析出的目录位于项目根目录之外时，会自动附加项目的目录名，以免同级仓库相互冲突。例如，使用默认的 `"../worktrees"` 且项目位于 `~/code/zed` 时，工作树会创建在 `~/code/worktrees/zed/` 下。

当解析出的目录位于项目根目录之内时，不会再添加额外部分（它已经是项目范围内的）。

**Examples**：

- `"../worktrees"` — `~/code/worktrees/<project>/`（默认）
- `".git/zed-worktrees"` — `<project>/.git/zed-worktrees/`
- `"my-worktrees"` — `<project>/my-worktrees/`

末尾斜杠会被忽略。

```json 
{
  "git": {
    "worktree_directory": "../worktrees"
  }
}
```

## Git 托管提供方

- 说明：注册自托管的 GitHub、GitLab 或 Bitbucket 实例，让提交哈希、issue 引用和永久链接解析到正确的主机。
- 设置项：`git_hosting_providers`
- 默认值：`[]`

**选项**

每个条目接受：

- `provider`：`github`、`gitlab` 或 `bitbucket` 之一
- `name`：该实例的显示名称
- `base_url`：基础 URL，例如 `https://git.example.corp`

你可以在用户设置或项目设置中定义这些内容；项目设置会合并到用户设置之上。

```json 
{
  "git_hosting_providers": [
    {
      "provider": "github",
      "name": "BigCorp GitHub",
      "base_url": "https://git.example.corp"
    }
  ]
}
```

## 大纲面板

- 说明：自定义大纲面板
- 设置项：`outline_panel`
- 默认值：

```json 
{
  "outline_panel": {
    "button": true,
    "default_width": 300,
    "dock": "right",
    "file_icons": true,
    "folder_indicator": "icon",
    "git_status": true,
    "indent_size": 20,
    "auto_reveal_entries": true,
    "auto_fold_dirs": true,
    "indent_guides": {
      "show": "always"
    },
    "scrollbar": {
      "show": null
    },
    "multi_buffer_hide_symbols": false,
    "expand_outlines_with_depth": 100
  }
}
```

**选项**

- `expand_outlines_with_depth`：折叠该深度及更深层级的带子项大纲条目；`0` 表示全部折叠。

## 通话

- 说明：自定义参与通话时的行为
- 设置项：`calls`
- 默认值：

```json 
{
  "calls": {
    // Join calls with the microphone live by default
    "mute_on_join": false,
    // Share your project when you are the first to join a channel
    "share_on_join": false
  }
}
```

## 括号着色

- 说明：是否使用 tree-sitter 括号查询来检测并着色编辑器中的括号（也称作“彩虹括号”）。
- 设置项：`colorize_brackets`
- 默认值：`false`

**选项**

`boolean` 值

用于不同缩进层级的颜色在主题中定义（主题键：`accents`）。可以通过主题覆盖来自定义它们。

## 无用代码淡化

- 说明：未使用代码淡出多少。
- 设置项：`unnecessary_code_fade`
- 默认值：`0.3`

**选项**

介于 `0.0` 和 `0.9` 之间的浮点值，其中：

- `0.0` 表示不淡化（未使用代码看起来与已使用代码相同）
- `0.9` 表示最大淡化（未使用代码非常淡但仍然可见）

**Example**

```json 
{
  "unnecessary_code_fade": 0.5
}
```

## UI 字体族

- 说明：用于 UI 文本的字体名称。
- 设置项：`ui_font_family`
- 默认值：`.ZedSans`。它目前指向 [IBM Plex](https://www.ibm.com/plex/)。

**选项**

系统上已安装的任意字体族名称、`".ZedSans"` 表示使用 Zed 提供的默认字体，或 `".SystemUIFont"` 表示使用系统的默认 UI 字体（在 macOS 和 Windows 上）。

## UI 字体特性

- 说明：为 UI 文本启用的 OpenType 特性。
- 设置项：`ui_font_features`
- 默认值：

```json 
{
  "ui_font_features": {
    "calt": false
  }
}
```

- 平台：macOS 和 Windows。

**选项**

Zed 支持可为给定 UI 字体启用或禁用的所有 OpenType 特性，也支持为字体特性设置取值。

例如，要禁用字体连字，请把以下内容添加到你的设置：

```json 
{
  "ui_font_features": {
    "calt": false
  }
}
```

你也可以设置其他 OpenType 特性，例如把 `cv01` 设为 `7`：

```json 
{
  "ui_font_features": {
    "cv01": 7
  }
}
```

## UI 字体回退

- 说明：为 UI 文本使用的字体回退。
- 设置项：`ui_font_fallbacks`
- 默认值：`null`
- 平台：macOS 和 Windows。

**选项**

例如，要把 `Nerd Font` 用作回退字体，请把以下内容添加到你的设置：

```json 
{
  "ui_font_fallbacks": ["Nerd Font"]
}
```

## UI 字号

- 说明：UI 文本的默认字号。
- 设置项：`ui_font_size`
- 默认值：`16`

**选项**

`6` 到 `100` 像素（含端点）的 `integer` 值

## UI 字重

- 说明：UI 文本的默认字重。
- 设置项：`ui_font_weight`
- 默认值：`400`

**选项**

介于 `100` 和 `900` 之间的 `integer` 值

## 设置配置档

- 说明：配置任意数量的设置配置档，从 <code class="hljs">settings profile selector: toggle</code> 中选择时会临时应用它们。
- 设置项：`profiles`
- 默认值：`{}`

在你的 `settings.json` 文件中添加 `profiles` 对象。
该对象中的每个键都是设置配置档的名称。每个配置档有一个可选的 `base` 字段（`"user"` 或 `"default"`）和一个包含任意 Zed 设置的 `settings` 对象。

示例：

```json 
{
  "profiles": {
    "Presenting (Dark)": {
      "settings": {
        "agent_buffer_font_size": 18.0,
        "buffer_font_size": 18.0,
        "theme": "One Dark",
        "ui_font_size": 18.0
      }
    },
    "Presenting (Light)": {
      "settings": {
        "agent_buffer_font_size": 18.0,
        "buffer_font_size": 18.0,
        "theme": "One Light",
        "ui_font_size": 18.0
      }
    },
    "Writing": {
      "settings": {
        "agent_buffer_font_size": 15.0,
        "buffer_font_size": 15.0,
        "theme": "Catppuccin Frappé - No Italics",
        "ui_font_size": 15.0,
        "tab_bar": { "show": false },
        "toolbar": { "breadcrumbs": false }
      }
    }
  }
}
```

要预览并启用某个设置配置档，通过 <kbd class="keybinding">cmd-shift-p&#124;ctrl-shift-p</kbd> 打开命令面板并搜索 <code class="hljs">settings profile selector: toggle</code>。

## 平台与发布渠道覆盖 {#platform-and-release-channel-overrides}

在你用户设置中的以下键下嵌套设置，即可只在特定操作系统或发布渠道上应用它们：

- `stable` 或 `preview`：只应用于该发布渠道。
- `linux`、`macos` 或 `windows`：只应用于该操作系统。

当同一设置在多个位置被设置时，Zed 按以下顺序应用它们，后者的层级优先：

1. 顶层用户设置
2. 当前发布渠道的块
3. 当前操作系统的块

例如，以下设置在 Preview 上使用 One Light，并在 Linux 上禁用中键粘贴：

```json 
{
  "preview": {
    "theme": "One Light"
  },
  "linux": {
    "middle_click_paste": false
  }
}
```

[按发布渠道覆盖](https://zed.dev/docs/configuring-zed#per-release-channel-overrides)一节有一个更长的示例。

## 一个配置示例：

```json 
// ~/.config/zed/settings.json
{
  "theme": "cave-light",
  "tab_size": 2,
  "preferred_line_length": 80,
  "soft_wrap": "none",

  "buffer_font_size": 18,
  "buffer_font_family": ".ZedMono",

  "autosave": "on_focus_change",
  "format_on_save": "off",
  "vim_mode": false,
  "terminal": {
    "font_family": "FiraCode Nerd Font Mono",
    "blinking": "off"
  },
  "languages": {
    "C": {
      "format_on_save": "on",
      "formatter": "language_server",
      "preferred_line_length": 64,
      "soft_wrap": "bounded"
    }
  }
}
```
