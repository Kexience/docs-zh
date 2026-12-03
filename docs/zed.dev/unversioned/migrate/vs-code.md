---
source_url: https://zed.dev/docs/migrate/vs-code
source_hash: sha256:db48738cf9856f854a7e54ed229ca20f201b7512eb61e869d8a3709f7203427a
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 如何从 VS Code 迁移到 Zed

本指南说明如何从 VS Code 迁移到 Zed，而不必重建你的工作流。

它涵盖哪些设置会自动导入、哪些快捷键可以顺畅映射，以及哪些行为有所不同，以便你快速调整。

## 安装 Zed

Zed 可在 macOS、Windows 和 Linux 上使用。

对于 macOS，你可以从 zed.dev/download 下载，或通过 Homebrew 安装：
`brew install --cask zed`

对大多数 Linux 用户来说，安装 Zed 最简单的方式是使用我们的安装脚本：
`curl -f https://zed.dev/install.sh | sh`

安装完成后，你可以从 Applications 文件夹（macOS）或直接用终端（Linux）启动 Zed：
`zed .`
这会在 Zed 中打开当前目录。

## 从 VS Code 导入设置

在初始设置过程中，你可以选择从 VS Code 导入关键设置。Zed 会导入以下设置：

### 从 VS Code 导入的设置

当你使用 **Import Settings from VS Code** 时，以下 VS Code 设置会被自动导入：

**编辑器**

| VS Code 设置项 | Zed 设置项 |
| ------------------------------------------- | ---------------------------------------------- |
| `editor.fontFamily`                         | `buffer_font_family`                           |
| `editor.fontSize`                           | `buffer_font_size`                             |
| `editor.fontWeight`                         | `buffer_font_weight`                           |
| `editor.tabSize`                            | `tab_size`                                     |
| `editor.insertSpaces`                       | `hard_tabs` (inverted)                         |
| `editor.wordWrap`                           | `soft_wrap`                                    |
| `editor.wordWrapColumn`                     | `preferred_line_length`                        |
| `editor.cursorStyle`                        | `cursor_shape`                                 |
| `editor.cursorBlinking`                     | `cursor_blink`                                 |
| `editor.renderLineHighlight`                | `current_line_highlight`                       |
| `editor.lineNumbers`                        | `gutter.line_numbers`, `relative_line_numbers` |
| `editor.showFoldingControls`                | `gutter.folds`                                 |
| `editor.minimap.enabled`                    | `minimap.show`                                 |
| `editor.minimap.autohide`                   | `minimap.show`                                 |
| `editor.minimap.showSlider`                 | `minimap.thumb`                                |
| `editor.minimap.maxColumn`                  | `minimap.max_width_columns`                    |
| `editor.stickyScroll.enabled`               | `sticky_scroll.enabled`                        |
| `editor.scrollbar.horizontal`               | `scrollbar.axes.horizontal`                    |
| `editor.scrollbar.vertical`                 | `scrollbar.axes.vertical`                      |
| `editor.mouseWheelScrollSensitivity`        | `scroll_sensitivity`                           |
| `editor.fastScrollSensitivity`              | `fast_scroll_sensitivity`                      |
| `editor.cursorSurroundingLines`             | `vertical_scroll_margin`                       |
| `editor.hover.enabled`                      | `hover_popover_enabled`                        |
| `editor.hover.delay`                        | `hover_popover_delay`                          |
| `editor.hover.sticky`                       | `hover_popover_sticky`                         |
| `editor.hover.hidingDelay`                  | `hover_popover_hiding_delay`                   |
| `editor.parameterHints.enabled`             | `auto_signature_help`                          |
| `workbench.editor.languageDetection`        | `language_detection`                           |
| `editor.multiCursorModifier`                | `multi_cursor_modifier`                        |
| `editor.selectionHighlight`                 | `selection_highlight`                          |
| `editor.roundedSelection`                   | `rounded_selection`                            |
| `editor.find.seedSearchStringFromSelection` | `seed_search_query_from_cursor`                |
| `editor.rulers`                             | `wrap_guides`                                  |
| `editor.renderWhitespace`                   | `show_whitespaces`                             |
| `editor.guides.indentation`                 | `indent_guides.enabled`                        |
| `editor.linkedEditing`                      | `linked_edits`                                 |
| `editor.autoSurround`                       | `use_auto_surround`                            |
| `editor.formatOnSave`                       | `format_on_save`                               |
| `editor.formatOnPaste`                      | `auto_indent_on_paste`                         |
| `editor.formatOnType`                       | `use_on_type_format`                           |
| `editor.trimAutoWhitespace`                 | `remove_trailing_whitespace_on_save`           |
| `editor.suggestOnTriggerCharacters`         | `show_completions_on_input`                    |
| `editor.suggest.showWords`                  | `completions.words`                            |
| `editor.inlineSuggest.enabled`              | `show_edit_predictions`                        |

**文件与工作区**

| VS Code 设置项 | Zed 设置项 |
| --------------------------- | ------------------------------ |
| `files.associations`        | `file_types`                   |
| `files.autoSave`            | `autosave`                     |
| `files.autoSaveDelay`       | `autosave.milliseconds`        |
| `files.exclude`             | `file_scan_exclusions`         |
| `files.insertFinalNewline`  | `ensure_final_newline_on_save` |
| `files.readonlyInclude`     | `read_only_files`              |
| `files.simpleDialog.enable` | `use_system_path_prompts`      |
| `search.smartCase`          | `use_smartcase_search`         |
| `search.useIgnoreFiles`     | `search.include_ignored`       |

**终端**

| VS Code 设置项 | Zed 设置项 |
| ------------------------------------- | ----------------------------------- |
| `terminal.integrated.fontFamily`      | `terminal.font_family`              |
| `terminal.integrated.fontSize`        | `terminal.font_size`                |
| `terminal.integrated.lineHeight`      | `terminal.line_height`              |
| `terminal.integrated.cursorStyle`     | `terminal.cursor_shape`             |
| `terminal.integrated.cursorBlinking`  | `terminal.blinking`                 |
| `terminal.integrated.copyOnSelection` | `terminal.copy_on_select`           |
| `terminal.integrated.scrollback`      | `terminal.max_scroll_history_lines` |
| `terminal.integrated.macOptionIsMeta` | `terminal.option_as_meta`           |
| `terminal.integrated.{platform}Exec`  | `terminal.shell`                    |
| `terminal.integrated.env.{platform}`  | `terminal.env`                      |

**标签页与面板**

| VS Code 设置项 | Zed 设置项 |
| -------------------------------------------------- | -------------------------------------------------- |
| `workbench.editor.showTabs`                        | `tab_bar.show`                                     |
| `workbench.editor.showIcons`                       | `tabs.file_icons`                                  |
| `workbench.editor.tabActionLocation`               | `tabs.close_position`                              |
| `workbench.editor.tabActionCloseVisibility`        | `tabs.show_close_button`                           |
| `workbench.editor.focusRecentEditorAfterClose`     | `tabs.activate_on_close`                           |
| `workbench.editor.enablePreview`                   | `preview_tabs.enabled`                             |
| `workbench.editor.enablePreviewFromQuickOpen`      | `preview_tabs.enable_preview_from_file_finder`     |
| `workbench.editor.enablePreviewFromCodeNavigation` | `preview_tabs.enable_preview_from_code_navigation` |
| `workbench.editor.editorActionsLocation`           | `tab_bar.show_tab_bar_buttons`                     |
| `workbench.editor.limit.enabled` / `value`         | `max_tabs`                                         |
| `workbench.editor.restoreViewState`                | `restore_on_file_reopen`                           |
| `workbench.statusBar.visible`                      | `status_bar.show`                                  |

**项目面板（文件资源管理器）**

| VS Code 设置项 | Zed 设置项 |
| ------------------------------ | ----------------------------------- |
| `explorer.compactFolders`      | `project_panel.auto_fold_dirs`      |
| `explorer.autoReveal`          | `project_panel.auto_reveal_entries` |
| `explorer.excludeGitIgnore`    | `project_panel.hide_gitignore`      |
| `problems.decorations.enabled` | `project_panel.show_diagnostics`    |
| `explorer.decorations.badges`  | `project_panel.git_status`          |

**Git**

| VS Code 设置项 | Zed 设置项 |
| ------------------------------------ | ---------------------------------------------- |
| `git.enabled`                        | `git_panel.button`                             |
| `git.defaultBranchName`              | `git_panel.fallback_branch_name`               |
| `git.decorations.enabled`            | `git.inline_blame`, `project_panel.git_status` |
| `git.blame.editorDecoration.enabled` | `git.inline_blame.enabled`                     |

**窗口与行为**

| VS Code 设置项 | Zed 设置项 |
| ------------------------------------------------ | ---------------------------------------- |
| `window.confirmBeforeClose`                      | `confirm_quit`                           |
| `window.nativeTabs`                              | `use_system_window_tabs`                 |
| `window.closeWhenEmpty`                          | `when_closing_with_no_tabs`              |
| `accessibility.dimUnfocused.enabled` / `opacity` | `active_pane_modifiers.inactive_opacity` |

**其他**

| VS Code 设置项 | Zed 设置项 |
| -------------------------- | ------------------------------------------------------------ |
| `http.proxy`               | `proxy`                                                      |
| `npm.packageManager`       | `node.npm_path`                                              |
| `telemetry.telemetryLevel` | `telemetry.metrics`, `telemetry.diagnostics`                 |
| `outline.icons`            | `outline_panel.file_icons`, `outline_panel.folder_indicator` |
| `chat.agent.enabled`       | `agent.enabled`                                              |
| `mcp`                      | `context_servers`                                            |

Zed 不会导入扩展或键绑定，但这次导入能让核心编辑器行为接近你的 VS Code 设置。如果你在初始设置时跳过了这一步，之后仍可通过命令面板手动导入设置：

`Cmd+Shift+P → <code class="hljs">zed: import vs code settings</code>`

## 设置编辑器偏好

你可以在设置编辑器（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中配置大多数设置。对于高级设置，请从命令面板运行 <code class="hljs">zed: open settings file</code>，直接编辑你的设置文件。

常见 VS Code 设置的对应关系如下：

| VS Code             | Zed                | 说明                         |
| ------------------- | ------------------ | ----------------------------- |
| editor.fontFamily   | buffer_font_family | Zed 默认使用 Zed Mono  |
| editor.fontSize     | buffer_font_size   | 以像素为单位                 |
| editor.tabSize      | tab_size           | 可按语言覆盖     |
| editor.insertSpaces | insert_spaces      | 布尔值                       |
| editor.formatOnSave | format_on_save     | 需要启用格式化器  |
| editor.wordWrap     | soft_wrap          | 支持可选的换行列宽 |

Zed 也支持按项目设置。你也可以在设置编辑器中找到它们。

## 打开或创建项目

完成设置后，按 `Cmd+O`（Linux 上为 `Ctrl+O`）打开文件夹。默认情况下，新文件夹会在当前窗口的会话侧栏中打开，让你无需在多个窗口之间切换就能处理多个项目。关于管理多个项目以及在新窗口中打开的细节，见[窗口与项目](../windows-and-projects.md)。

要开始新项目，请用终端或文件管理器创建一个目录，然后在 Zed 中打开它。编辑器会把该文件夹视为项目的根目录。

你也可以在任何文件夹中从终端启动 Zed：
`zed .`

进入项目后，用 `Cmd+P` 快速在文件之间跳转。`Cmd+Shift+P`（Linux 上为 `Ctrl+Shift+P`）打开命令面板，用于运行操作/任务、切换设置或开始协作会话。

打开的缓冲区以标签页形式显示在顶部。项目面板显示文件树和 Git 状态。用 `Cmd+B` 折叠它，获得无干扰的视图。

## 键绑定的差异

如果你在引导过程中选择了 VS Code 键位映射，大多数快捷键应该已经很熟悉。
下面是快捷键在哪些地方一致、哪些地方不同的快速参考。

### 常见共享键绑定（Zed <> VS Code）

| 操作                      | 快捷键               |
| --------------------------- | ---------------------- |
| 查找文件                  | `Cmd + P`              |
| 运行命令                   | `Cmd + Shift + P`      |
| 搜索文本（全项目）  | `Cmd + Shift + F`      |
| 查找符号（全项目） | `Cmd + T`              |
| 查找符号（文件内）    | `Cmd + Shift + O`      |
| 切换左侧停靠区            | `Cmd + B`              |
| 切换底部停靠区          | `Cmd + J`              |
| 打开终端               | `Ctrl + ~`             |
| 打开文件树资源管理器     | `Cmd + Shift + E`      |
| 关闭当前缓冲区        | `Cmd + W`              |
| 关闭整个项目         | `Cmd + Shift + W`      |
| 重构：重命名符号     | `F2`                   |
| 更改主题                | `Cmd + K, Cmd + T`     |
| 自动换行                   | `Opt + Z`              |
| 在打开的标签页间导航    | `Cmd + Opt + Arrow`    |
| 语法折叠 / 展开     | `Cmd + Opt + {` 或 `}` |

### 不同的键绑定（Zed <> VS Code）

| 操作              | VS Code               | Zed                    |
| ------------------- | --------------------- | ---------------------- |
| 打开最近的项目 | `Ctrl + R`            | `Cmd + Opt + O`        |
| 向上/向下移动行  | `Opt + Up/Down`       | `Cmd + Ctrl + Up/Down` |
| 拆分窗格         | `Cmd + \`             | `Cmd + K, Arrow Keys`  |
| 扩展选区    | `Shift + Alt + Right` | `Opt + Up`             |

### Zed 独有

| 操作              | 快捷键                     | 说明                                            |
| ------------------- | ---------------------------- | ------------------------------------------------ |
| 切换右侧停靠区   | `Cmd + R` 或 `Cmd + Alt + B` |                                                  |
| 语法选择 | `Opt + Up/Down`              | 按结构选择代码（例如花括号内）。 |

### 如何自定义键绑定

要编辑你的键绑定：

- 打开命令面板（`Cmd+Shift+P`）
- 运行 <code class="hljs">zed: open keymap</code>

这会打开所有可用绑定的列表。你可以覆盖单个快捷键、消除冲突，或构建更适合你设置的布局。

Zed 也支持像 `Cmd+K Cmd+C` 这样的和弦（多键序列），与 VS Code 相同。

## 用户界面的差异

### 项目与窗口

VS Code 使用专门的 Workspace 概念，支持多根文件夹、`.code-workspace` 文件，并明确区分"窗口"与"工作区"。
Zed 采取不同的方式。

在 Zed 中：

- **一个窗口中的多个项目**：你可以在同一个窗口中打开多个文件夹。每个文件夹都出现在左侧的会话侧栏中，你可以切换它们并保留布局和智能体会话。见[窗口与项目](../windows-and-projects.md)。

- **没有工作区文件格式**：没有与 `.code-workspace` 等价的东西。打开一个文件夹就是你的项目上下文。

- **向项目添加文件夹**：如果你希望同一个项目中有多个文件夹（类似 VS Code 的多根），使用 File > Add Folder to Project。这会为你当前项目的文件树添加另一个根。

- **项目级设置是可选的**：你可以在项目中添加 `.zed/settings.json` 文件来覆盖全局设置。

- **你可以从单个文件或空窗口开始**：Zed 不要求你必须打开文件夹才能开始编辑。

结果是灵活而不复杂：通过侧栏实现每个窗口多个项目，或通过 Add Folder to Project 实现每个项目多个文件夹。

### 在项目中导航

在 VS Code 中，标准的入口是打开一个文件夹。在那里，左侧面板是导航的核心。
Zed 采取不同的方式：

- 你仍然可以打开文件夹，但并非必须。打开单个文件，甚至从空工作区开始，都是有效的。
- [命令面板](../command-palette.md)（`Cmd+Shift+P`）和文件查找器（`Cmd+P`）是主要的导航工具。文件查找器会在整个工作区中搜索文件、符号和命令。
- Zed 鼓励你使用以下方式，而不是常驻面板：
  - 按名称模糊查找文件（`Cmd+P`）
  - 直接跳转到符号（`Cmd+Shift+O`）
  - 用拆分窗格和标签页获取上下文，而不是一直开着大型文件树（不过如果你愿意，也可以用项目面板这样做）。

界面把辅助面板收在一边，让导航始终围绕代码。

### 扩展 vs. 市场

Zed 提供的扩展不如 VS Code 多。可用的扩展专注于语言支持、主题、语法高亮以及其他核心编辑增强。

在 VS Code 中通常需要扩展的若干功能在 Zed 中是内置的：

- 带语音和光标共享的实时协作（无需 Live Share）
- AI 编码辅助（无需 Copilot 扩展）
- 内置终端面板
- 全项目模糊搜索
- 带 JSON 配置的任务运行器
- 通过 LSP 提供的行内诊断和代码操作

你找不到每个 VS Code 扩展的一一替代品，尤其是当你依赖 DevOps、容器或测试运行器工具时。Zed 的扩展目录仍在增长，规模仍然较小。

### Zed 与 VS Code 中的协作

与 VS Code 不同，Zed 不需要扩展就能协作。它是核心体验的一部分。

- 在左侧停靠区打开 Collab Panel。
- 创建一个频道并[邀请你的协作者](https://zed.dev/docs/collaboration#inviting-a-collaborator)加入。
- 直接[共享你的屏幕或代码库](https://zed.dev/docs/collaboration#share-a-project)。

连接后，你们会实时看到彼此的光标、选区和编辑。内置语音通话，因此你可以在工作时交谈。无需单独的工具或第三方登录。

了解 [Zed 如何使用 Zed](https://zed.dev/blog/zed-is-our-office) 来规划工作并协作。

### 在 Zed 中使用 AI

如果你在 VS Code 中习惯于 GitHub Copilot，你在 Zed 中也能做同样的事。你还可以通过 Zed Pro 探索其他智能体，或自带密钥并在无需认证的情况下连接。如果你愿意，也可以完全禁用 AI 功能。

#### 配置 GitHub Copilot

1. 用 `Cmd+,`（macOS）或 `Ctrl+,`（Linux/Windows）打开设置
2. 导航到 **AI → Edit Predictions**
3. 点击 "Configure Providers" 旁边的 **Configure**
4. 在 **GitHub Copilot** 下点击 **Sign in to GitHub**

登录后，直接开始输入即可。Zed 会内联提供建议供你接受。

#### 其他 AI 选项

要在 Zed 中使用其他 AI 模型，你有几种选择：

- 使用 Zed 的托管模型，享受更高的速率限制。需要[认证](../authentication.md)，并通过 [Zed Pro](https://zed.dev/docs/account/zed-hosted-models.html) 获得访问权限。
- 自带 [API 密钥](https://zed.dev/docs/ai/use-api-access.html)，无需认证
- 使用[外部智能体，如 Claude Agent](https://zed.dev/docs/ai/external-agents.html)。

### 高级配置与效率技巧

Zed 为想要精细调整环境的高级用户提供了高级设置。

以下是一些有用的技巧：

**保存时格式化：**

```json
"format_on_save": "on"
```

**启用 direnv 支持：**

```json
"load_direnv": "shell_hook"
```

**自定义任务**：在你的 `tasks.json` 中定义构建或运行命令（通过命令面板访问：<code class="hljs">zed: open tasks</code>）：

```json
[
  {
    "label": "build",
    "command": "cargo build"
  }
]
```

**迁移自定义代码片段**
把你的 VS Code 代码片段 JSON 直接复制到 Zed 的代码片段文件夹（<code class="hljs">snippets: configure snippets</code>）。
