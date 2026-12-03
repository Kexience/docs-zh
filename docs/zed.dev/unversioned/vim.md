---
source_url: https://zed.dev/docs/vim
source_hash: sha256:57ff10f23619ba37616c3672b1f747a96eea2a5ae4dab800edc5cfb5caef040b
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Vim 模式

Zed 包含一个 Vim 模拟层。本页介绍如何启用和禁用 vim 模式、快捷键、Zed 特有功能以及配置选项。

## Zed 的 vim 模式设计

vim 模式在合理之处复刻移动和命令的行为，在 Zed 的做法更好之处则使用 Zed 特有的功能。目标是提供一种熟悉的体验，无需配置即可开箱使用。

这包括对语义导航、多光标，以及诸如包围文本之类通常由插件提供的功能的支持。

因此，Zed 的 vim 模式并不与 Vim 一一对应，而是把 Vim 的模态设计与 Zed 的现代功能结合起来，提供更流畅的体验。它同样可配置，你可以添加自己的快捷键或覆盖默认值。

### 核心差异

vim 模式中有四类功能使用 Zed 的核心能力，因此行为上存在一些差异：

1. **移动**：vim 模式使用 Zed 的语义解析来按语言调整移动行为。例如在 Rust 中，用 `%` 跳到匹配的括号对可作用于竖线字符 `|`。在 JavaScript 中，`w` 会把 `$` 视为单词字符。
2. **可视块选择**：vim 模式使用 Zed 的多光标来模拟可视块选择，使块选择灵活得多。例如，你在块选择之后插入的任何内容都会实时更新到每一行，而且你可以随时添加或移除光标。
3. **宏**：vim 模式使用 Zed 的录制系统来实现 vim 宏。因此你可以捕获并回放更复杂的操作，比如自动补全。
4. **搜索与替换**：vim 模式使用 Zed 的搜索系统，因此正则表达式的语法与 Vim 略有不同。[查看正则差异一节](#regex-differences)了解详情。

> **注意：** Zed 的 vim 模式基础已经能覆盖许多使用场景，我们也一直在改进它。如果你发现工作流中依赖的功能缺失，请[在 GitHub 上提交 issue](https://github.com/zed-industries/zed/issues)。

## 启用与禁用 vim 模式

第一次打开 Zed 时，欢迎页上会有一个复选框，让你启用 vim 模式。

如果你错过了它，可以随时打开命令面板并使用工作区命令 <code class="hljs">workspace: toggle vim mode</code> 来开启或关闭 vim 模式。

> **注意**：该命令会切换你用户设置中的
> [`vim_mode` 设置](reference/all-settings.md#vim)：
>
> ```json 
> {
>   "vim_mode": true
> }
> ```

## Zed 特有功能

Zed 构建在现代化的基础之上，它（除其他外）使用 Tree-sitter 和语言服务器来理解你正在编辑的文件内容，并开箱支持多光标。

vim 模式提供了若干"Zed 核心"快捷键，帮助你充分利用 Zed 特有的功能集。

### 语言服务器

以下命令使用语言服务器帮助你导航和重构代码。

| 命令                                 | 默认快捷键 |
| ---------------------------------------- | ---------------- |
| 跳转到定义                               | `g d`            |
| 跳转到声明                               | `g D`            |
| 跳转到类型定义                           | `g y`            |
| 跳转到实现                               | `g I`            |
| 重命名（修改定义）                       | `c d`            |
| 跳转到当前单词的所有引用                 | `g A`            |
| 在当前文件中查找符号                     | `g s`            |
| 在整个项目中查找符号                     | `g S`            |
| 跳转到下一个诊断                         | `g ]` 或 `] d`   |
| 跳转到上一个诊断                         | `g [` 或 `[ d`   |
| 显示行内错误（悬停）                     | `g h`            |
| 打开代码操作菜单                         | `g .`            |

### Git

| 命令                            | 默认快捷键 |
| ------------------------------- | ---------------- |
| 跳转到下一个 git 变更           | `] c`            |
| 跳转到上一个 git 变更           | `[ c`            |
| 展开 diff 块                    | `d o`            |
| 切换暂存状态                    | `d O`            |
| 暂存并跳到下一个（在 diff 视图中） | `d u`         |
| 取消暂存并跳到下一个（在 diff 视图中） | `d U`      |
| 恢复变更                        | `d p`            |

### Tree-sitter

Tree-sitter 是 Zed 用来理解代码结构的解析器。Zed 提供改变当前光标位置的移动，以及可作为操作目标的文本对象。

| 命令                            | 默认快捷键                  |
| ------------------------------- | --------------------------- |
| 跳转到下一个/上一个方法         | `] m` / `[ m`               |
| 跳转到下一个/上一个方法结尾     | `] M` / `[ M`               |
| 跳转到下一个/上一个分节         | `] ]` / `[ [`               |
| 跳转到下一个/上一个分节结尾     | `] [` / `[ ]`               |
| 跳转到下一个/上一个注释         | `] /`、`] *` / `[ /`、`[ *` |
| 选中更大的语法节点              | `[ x`                       |
| 选中更小的语法节点              | `] x`                       |

| 文本对象                                                   | 默认快捷键 |
| ---------------------------------------------------------- | ---------------- |
| 类、定义等的外围                                           | `a c`            |
| 类、定义等的内部                                           | `i c`            |
| 函数、方法等的外围                                         | `a f`            |
| 函数、方法等的内部                                         | `i f`            |
| 一个注释                                                   | `g c`            |
| 一个参数或列表项等                                         | `i a`            |
| 一个参数或列表项等（包含结尾逗号）                         | `a a`            |
| 类 HTML 标签的外围                                         | `a t`            |
| 类 HTML 标签的内部                                         | `i t`            |
| 当前缩进层级，以及前后各一行                               | `a I`            |
| 当前缩进层级，以及前一行                                   | `a i`            |
| 当前缩进层级                                               | `i i`            |

注意，`[m` 系列移动的目标定义与 `af` 定义的边界相同。`[[` 的目标与 `ac` 定义的相同，不过如果没有类，则也会使用函数。类似地 `gc` 用于查找 `[ /`。`g c`

函数、类和注释的定义依赖于语言，可以通过添加 [`textobjects.scm`] 为扩展增加支持。参数和标签的定义在 Tree-sitter 层面运作，但在解析树中查找特定模式，目前不能按语言配置。

### 多光标

这些命令帮助你管理 Zed 中的多个光标。

| 命令                                                                           | 默认快捷键 |
| --------------------------------------------------------------------------------- | ---------------- |
| 添加一个光标并选中当前单词的下一个出现位置                                         | `g l`            |
| 添加一个光标并选中当前单词的上一个出现位置                                         | `g L`            |
| 在当前可视选区的每一行行尾添加一个光标                                             | `g A`            |
| 在当前可视选区的每一行第一个字符处添加一个光标                                     | `g I`            |
| 为当前单词的每个出现位置添加一个可视选区                                           | `g a`            |
| 跳过最近一次的单词选中，并添加下一个                                               | `g >`            |
| 跳过最近一次的单词选中，并添加上一个                                               | `g <`            |

### 窗格管理

这些命令会打开新窗格或跳到特定窗格。

| 命令                                        | 默认快捷键         |
| ------------------------------------------- | ------------------ |
| 打开项目范围内的搜索                        | `g /`              |
| 打开当前的搜索摘录                          | `g <space>`        |
| 在分屏中打开当前的搜索摘录                  | `<ctrl-w> <space>` |
| 在分屏中跳转到定义                          | `<ctrl-w> g d`     |
| 在分屏中跳转到类型定义                      | `<ctrl-w> g D`     |

### 在插入模式中

以下命令帮助你在不离开插入模式的情况下调出 Zed 的补全菜单、向 GitHub Copilot 请求建议，或打开行内 AI 助手。

| 命令                                                                         | 默认快捷键 |
| ---------------------------------------------------------------------------- | ---------------- |
| 打开补全菜单                                                                 | `ctrl-x ctrl-o`  |
| 请求 GitHub Copilot 建议（需要已配置 GitHub Copilot）                        | `ctrl-x ctrl-c`  |
| 打开行内 AI 助手（需要已配置助手）                                           | `ctrl-x ctrl-a`  |
| 打开代码操作菜单                                                             | `ctrl-x ctrl-l`  |
| 隐藏所有建议                                                                 | `ctrl-x ctrl-z`  |

### 支持的插件

Zed 的 vim 模式包含 Vim 生态中通常由插件提供的功能：

- 你可以用 `ys`（yank surround）包围文本对象，用 `cs` 更改外围，用 `ds` 删除外围。
- 你可以在可视模式下用 `gc`、在普通模式下用 `gcc` 来注释和取消注释选区。
- 项目面板支持许多参照 Vim 插件 `netrw` 的快捷键：用 `hjkl` 导航、用 `o` 打开文件、用 `t` 在新标签页中打开文件等。
- 你可以在键位映射中添加快捷键来导航 "camelCase" 名称。[查看下面的可选快捷键](#optional-key-bindings)一节了解如何操作。
- 你可以用 `gR` 实现 [ReplaceWithRegister](https://github.com/vim-scripts/ReplaceWithRegister)。
- 你可以用 `cx` 获得 [vim-exchange](https://github.com/tommcdo/vim-exchange) 的功能。注意它在可视模式下没有默认绑定，但你可以在键位映射中添加一个（参见[可选快捷键](#optional-key-bindings)一节）。
- 你可以用 [indent wise](https://github.com/jeetsukumaran/vim-indentwise) 插件的 `[-`、`]-`、`[+`、`]+`、`[=`、`]=` 跳到相对于光标的不同缩进深度。
- 你可以用 AnyQuotes 文本对象选中被引号包围的文本，用 AnyBrackets 文本对象选中被括号包围的文本。Zed 还提供 MiniQuotes 和 MiniBrackets，它们基于 Neovim 插件 [mini.ai](https://github.com/echasnovski/mini.nvim/blob/main/readmes/mini-ai.md) 提供另一种选择行为。这些文本对象默认没有绑定；如何配置见下面的 [Any Bracket 功能](#any-bracket-functionality)一节。

### Any Bracket 功能

Zed 提供两种不同的策略，用于选中被任意引号或任意括号包围的文本。这些文本对象**默认未启用**，必须在键位映射中配置后才能使用。

#### 包含的字符

每种文本对象类型适用于特定的字符：

| 文本对象                 | 字符                                                       |
| ------------------------ | ---------------------------------------------------------- |
| AnyQuotes/MiniQuotes     | 单引号（`'`）、双引号（`"`）、反引号（`` ` ``）            |
| AnyBrackets/MiniBrackets | 圆括号（`()`）、方括号（`[]`）、花括号（`{}`）、尖括号（`<>`） |

"Any" 和 "Mini" 两个变体使用相同的字符集，但选择策略不同。

#### AnyQuotes 与 AnyBrackets（传统 Vim 行为）

这些文本对象实现传统的 Vim 行为：

- **选择优先级**：先找到最内层（最近）的引号或括号
- **回退机制**：如果都没找到，回退到当前行
- **基于字符的匹配**：只关注开闭字符，不考虑语法
- **与原版 Vim 的相似性**：AnyBrackets 与原版 Vim 中 `ci<`、`ci(` 等命令的行为一致，包括潜在的边界情况（例如把 `=>` 中的 `>` 视为闭合分隔符）

#### MiniQuotes 与 MiniBrackets（mini.ai 行为）

这些文本对象实现 Neovim 插件 [mini.ai](https://github.com/echasnovski/mini.nvim/blob/main/readmes/mini-ai.md) 的行为：

- **选择优先级**：先搜索当前行，再向外扩展
- **Tree-sitter 集成**：使用 Tree-sitter 查询实现更感知上下文的选择
- **语法感知匹配**：能区分真正的括号与其他上下文中的相似字符（例如 `=>` 中的 `>`）

#### 在两种方案之间选择

- 如果你符合以下情况，请使用 **AnyQuotes/AnyBrackets**：

  - 偏好传统 Vim 行为
  - 想要一致的、基于字符的、优先最内层分隔符的选择
  - 需要与原版 Vim 的文本对象高度一致的行为

- 如果你符合以下情况，请使用 **MiniQuotes/MiniBrackets**：
  - 偏好 mini.ai 插件的行为
  - 想要使用 Tree-sitter 的更感知上下文的选择
  - 搜索时偏好当前行优先

#### 示例配置

要使用这些文本对象，你需要在键位映射中添加绑定。下面的示例配置让它们在使用文本对象操作符（`i` 和 `a`）或更换外围（`cs`）时可用：

```json 
{
  "context": "vim_operator == a || vim_operator == i || vim_operator == cs",
  "bindings": {
    // Traditional Vim behavior
    "q": "vim::AnyQuotes",
    "b": "vim::AnyBrackets",

    // mini.ai plugin behavior
    "Q": "vim::MiniQuotes",
    "B": "vim::MiniBrackets"
  }
}
```

使用这个配置，你可以使用如下命令：

- `cib` - 使用 AnyBrackets 行为更改括号内部
- `ciB` - 使用 MiniBrackets 行为更改括号内部
- `ciq` - 使用 AnyQuotes 行为更改引号内部
- `ciQ` - 使用 MiniQuotes 行为更改引号内部

## 命令面板

vim 模式允许你用 `:` 打开 Zed 的命令面板。然后你可以输入任何常规的 Zed 命令。此外，vim 模式为常用的 Vim 命令添加了别名，确保你的肌肉记忆能迁移到 Zed。例如，你可以输入 `:w` 或 `:write` 来保存文件。

下面是一些表格，列出你可以在命令面板中使用的命令。可选的字符放在方括号中，表示可以省略。

> **注意**：我们尚未模拟 Vim 命令行的全部能力。特别是，命令目前不支持参数。如果你发现命令面板中缺失的功能，请[在 GitHub 上提交 issue](https://github.com/zed-industries/zed)。

### 文件与窗口管理

这个表格列出用于管理窗口、标签页和窗格的命令。由于命令目前不支持参数，你在保存或新建文件时无法指定文件名。

| 命令            | 说明                                                 |
| --------------- | ---------------------------------------------------- |
| `:w[rite][!]`   | 保存当前文件                                         |
| `:wq[!]`        | 保存文件并关闭缓冲区                                 |
| `:q[uit][!]`    | 关闭缓冲区                                           |
| `:wa[ll][!]`    | 保存所有已打开的文件                                 |
| `:wqa[ll][!]`   | 保存所有已打开的文件并关闭所有缓冲区                 |
| `:qa[ll][!]`    | 关闭所有缓冲区                                       |
| `:[e]x[it][!]`  | 关闭缓冲区                                           |
| `:up[date]`     | 保存当前文件                                         |
| `:cq`           | 完全退出（关闭所有正在运行的 Zed 实例）              |
| `:bd[elete][!]` | 在所有窗格中关闭当前文件                             |
| `:vs[plit]`     | 垂直拆分窗格                                         |
| `:sp[lit]`      | 水平拆分窗格                                         |
| `:new`          | 在水平分屏中新建文件                                 |
| `:vne[w]`       | 在垂直分屏中新建文件                                 |
| `:tabedit`      | 在新标签页中新建文件                                 |
| `:tabnew`       | 在新标签页中新建文件                                 |
| `:tabn[ext]`    | 跳到下一个标签页                                     |
| `:tabp[rev]`    | 跳到上一个标签页                                     |
| `:tabc[lose]`   | 关闭当前标签页                                       |
| `:ls`           | 显示所有缓冲区                                       |

> **注意：** `!` 字符用于强制执行命令，不保存改动，也不在覆盖文件前提示。

### Ex 命令

这些 ex 命令会打开 Zed 的各种面板和窗口。

| 命令                         | 默认快捷键       |
| ---------------------------- | ---------------- |
| 打开项目面板                 | `:E[xplore]`     |
| 打开协作面板                 | `:C[ollab]`      |
| 打开聊天面板                 | `:Ch[at]`        |
| 打开 AI 面板                 | `:A[I]`          |
| 打开 git 面板                | `:G[it]`         |
| 打开调试面板                 | `:D[ebug]`       |
| 打开通知面板                 | `:No[tif]`       |
| 打开反馈窗口                 | `:fe[edback]`    |
| 打开诊断窗口                 | `:cl[ist]`       |
| 打开终端                     | `:te[rm]`        |
| 打开扩展窗口                 | `:Ext[ensions]`  |

### 导航诊断

这些命令用于在诊断之间导航。

| 命令                     | 说明                   |
| ------------------------ | ---------------------- |
| `:cn[ext]` 或 `:ln[ext]` | 跳转到下一个诊断       |
| `:cp[rev]` 或 `:lp[rev]` | 跳转到上一个诊断       |
| `:cc` 或 `:ll`           | 打开错误页面           |

### Git

这些命令与版本控制系统 git 交互。

| 命令            | 说明                                                  |
| --------------- | ----------------------------------------------------- |
| `:dif[fupdate]` | 查看光标下的 diff（普通模式下 `d o`）                 |
| `:rev[ert]`     | 还原光标下的 diff（普通模式下 `d p`）                 |

### 跳转

这些命令会跳到文件中的特定位置。

| 命令                | 说明                                |
| ------------------- | ----------------------------------- |
| `:<number>`         | 跳转到某个行号                      |
| `:$`                | 跳转到文件末尾                      |
| `:/foo` 和 `:?foo`  | 跳转到匹配 foo 的下一个/上一个行    |

### 替换

该命令用于替换文本。它模拟 vim 中的 substitute 命令。substitute 命令使用正则表达式，而 Zed 的语法与 vim 略有不同。你可以在下面[正则差异一节](#regex-differences)了解 Zed 的语法。Zed 只会替换当前行中搜索模式的第一个匹配。要替换所有匹配，请附加 `g` 标志。

| 命令                    | 说明                             |
| ----------------------- | --------------------------------- |
| `:[range]s/foo/bar/[g]` | 把 foo 的实例替换为 bar           |

### 编辑

这些命令帮助你编辑文本。

| 命令               | 说明                                                    |
| ------------------ | ------------------------------------------------------- |
| `:j[oin]`          | 合并当前行                                              |
| `:d[elete][l][p]`  | 删除当前行                                              |
| `:s[ort] [i]`      | 对当前选区排序（带 i 时不区分大小写）                   |
| `:y[ank]`          | 复制（yank）当前选区或当前行                            |

### Set

这些命令会为当前缓冲区局部修改编辑器选项。

| 命令                            | 说明                                                                                          |
| ------------------------------- | --------------------------------------------------------------------------------------------- |
| `:se[t] [no]wrap`               | 超出窗口宽度的行会折行，在下一行继续显示                                                      |
| `:se[t] [no]nu[mber]`           | 在每行前面显示行号                                                                            |
| `:se[t] [no]r[elative]nu[mber]` | 把显示的行号改为相对于光标                                                                    |
| `:se[t] [no]i[gnore]c[ase]`     | 控制缓冲区搜索和项目搜索是否使用区分大小写的匹配                                              |

### 命令助记符

Zed 默认不附带任何命令助记符，但你可以用设置文件中的 `command_aliases` 设置项为 Zed 命令定义短别名。当你在命令面板中输入该映射里的某个别名时，它会解析为映射到的命令。

#### 示例配置

要配置命令助记符，请把 `command_aliases` 键添加到设置文件中。下面是一个带有实用助记符的示例配置：

```json 
{
  "command_aliases": {
    "zlog": "zed::OpenLog",
    "newf": "workspace::NewFile",
    "diffs": "editor::ToggleSelectedDiffHunks",
    "crp": "workspace::CopyRelativePath",
    "cpp": "workspace::CopyPath",
    "reveal": "editor::RevealInFileManager",
    "clank": "editor::CancelLanguageServerWork"
  }
}
```

使用这个配置，你可以使用如下命令：

- `:zlog` - 打开 Zed 日志
- `:newf` - 新建文件
- `:diffs` - 切换选中的 diff 块
- `:crp` - 复制当前文件的相对路径
- `:cpp` - 复制当前文件的完整路径
- `:reveal` - 在文件管理器中显示当前文件
- `:clank` - 取消语言服务器的工作

## 自定义快捷键

### 选择正确的上下文

Zed 的[快捷键](./key-bindings.md)只有在 `"context"` 属性与你所在的位置匹配时才生效。例如，如果你把快捷键加到 `"Editor"` 上下文中，它们只在你编辑文件时生效。如果你把快捷键加到 `"Workspace"` 上下文中，它们在 Zed 中处处生效。下面是一个在编辑文件时保存的快捷键示例：

```json 
{
  "context": "Editor",
  "bindings": {
    "ctrl-s": "workspace::Save"
  }
}
```

上下文是嵌套的，因此当你编辑文件时，上下文是 `"Editor"`，它在 `"Pane"` 上下文之内，而 `"Pane"` 又在 `"Workspace"` 上下文之内。这就是为什么你加到 `"Workspace"` 上下文的任何快捷键在编辑文件时也会生效。示例：

```json 
// This key binding will work when you're editing a file. It comes built into Zed by default as the workspace: save command.
{
  "context": "Workspace",
  "bindings": {
    "ctrl-s": "workspace::Save"
  }
}
```

上下文是表达式。它们支持 `&&`（与）和 `||`（或）这样的布尔运算符。例如，你可以使用上下文 `"Editor && vim_mode == normal"` 创建只在编辑文件*且*处于 vim 普通模式时才生效的快捷键。

vim 模式向 `"Editor"` 上下文添加了若干上下文：

| 操作符               | 说明                                                                                                                                                                              |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| VimControl           | 表示 vim 快捷键应生效。目前是 `vim_mode == normal \|\| vim_mode == visual \|\| vim_mode == operator` 的别名，但该定义可能随时间变化                                              |
| vim_mode == normal   | 普通模式                                                                                                                                                                          |
| vim_mode == visual   | 可视模式                                                                                                                                                                          |
| vim_mode == insert   | 插入模式                                                                                                                                                                          |
| vim_mode == replace  | 替换模式                                                                                                                                                                          |
| vim_mode == waiting  | 等待任意按键（例如输入 `f` 或 `t` 之后）                                                                                                                                          |
| vim_mode == operator | 等待另一个绑定触发（例如输入 `c` 或 `d` 之后）                                                                                                                                    |
| vim_operator         | 除非 `vim_mode == operator`，否则为 `none`；在该情况下它会被设为当前操作符的默认快捷键（例如输入 `d` 之后，`vim_operator == d`）                                                 |
| helix_mode           | 当当前模式是 Helix 模式（`helix_normal` 或 `helix_select`）时设置，包括操作符待定且 `vim_mode` 报告 `operator` 或 `waiting` 时                                                        |

> **注意**：上下文一次只在一个层级上匹配。因此可以使用表达式 `"Editor && vim_mode == normal"`，但 `"Workspace && vim_mode == normal"` 永远不会匹配，因为我们把 vim 上下文设在 `"Editor"` 层级。

### vim 模式快捷键的实用上下文

下面是一个带有实用 vim 模式上下文的模板，帮助你自定义 vim 模式快捷键。你可以复制它并整合到你的用户键位映射中。

```json 
[
  {
    "context": "VimControl && !menu",
    "bindings": {
      // Put key bindings here if you want them to work in normal & visual mode.
    }
  },
  {
    "context": "vim_mode == normal && !menu",
    "bindings": {
      // "shift-y": ["workspace::SendKeystrokes", "y $"] // Use neovim's yank behavior: yank to end of line.
    }
  },
  {
    "context": "vim_mode == insert",
    "bindings": {
      // "j k": "vim::NormalBefore" // In insert mode, make jk escape to normal mode.
    }
  },
  {
    "context": "EmptyPane || SharedScreen",
    "bindings": {
      // Put key bindings here (in addition to the context above) if you want them to
      // work when no editor exists.
      // "space f": "file_finder::Toggle"
    }
  }
]
```

> **注意**：如果你想模拟 Vim 的 `map` 系列命令（`nmap` 等），可以在正确的上下文中使用 `workspace::SendKeystrokes` 操作。

### 可选快捷键

默认情况下，你可以用 `ctrl+w` 加上 `hjkl` 之一（分别表示向左、向下、向上、向右）这样的快捷键，在编辑器中打开的多个文件之间导航。

但你无法用相同的快捷键在所有编辑器停靠区（终端、项目面板、智能体面板……）之间移动。如果你想用相同的快捷键导航到停靠区，可以把以下快捷键加入你的用户键位映射。

```json 
{
  "context": "Dock",
  "bindings": {
    "ctrl-w h": "workspace::ActivatePaneLeft",
    "ctrl-w l": "workspace::ActivatePaneRight",
    "ctrl-w k": "workspace::ActivatePaneUp",
    "ctrl-w j": "workspace::ActivatePaneDown"
    // ... or other keybindings
  }
}
```

子词移动（允许你在 `camelCase` 或 `snake_case` 中导航并选中单个单词）默认未启用。要启用它，请把这些绑定加入你的键位映射。

```json 
{
  "context": "VimControl && !menu && vim_mode != operator",
  "bindings": {
    "w": "vim::NextSubwordStart",
    "b": "vim::PreviousSubwordStart",
    "e": "vim::NextSubwordEnd",
    "g e": "vim::PreviousSubwordEnd"
  }
}
```

> 注意：诸如 `dw` 的操作不受影响。如果你希望操作也使用子词移动，
> 请从 `context` 中移除 `vim_mode != operator`。

vim 模式自带在普通模式下包围选区（`ys`）的快捷键，但没有在可视模式下添加外围的快捷键。默认情况下 `shift-s` 会替换选区（删除文本并进入插入模式）。要在可视模式下用 `shift-s` 添加外围，你可以把以下对象加入键位映射。

```json 
{
  "context": "vim_mode == visual",
  "bindings": {
    "shift-s": "vim::PushAddSurrounds"
  }
}
```

在非模态文本编辑器中，光标导航通常在越过行尾时会折返。然而 Zed 默认完全像 Vim 一样处理这种行为：光标停在行的边界。如果你希望光标在行之间折返，请覆盖这些快捷键：

```json 
// In VimScript, this would look like this:
// set whichwrap+=<,>,[,],h,l
{
  "context": "VimControl && !menu",
  "bindings": {
    "left": "vim::WrappingLeft",
    "right": "vim::WrappingRight",
    "h": "vim::WrappingLeft",
    "l": "vim::WrappingRight"
  }
}
```

[Sneak 移动](https://github.com/justinmk/vim-sneak)功能可以快速跳到文本中任意两字符序列。你可以通过向键位映射添加以下快捷键来启用它。默认情况下 `s` 键被映射到 `vim::Substitute`。添加这些绑定会覆盖该行为，因此请确保这一改动符合你的工作流偏好。

```json 
{
  "context": "vim_mode == normal || vim_mode == visual",
  "bindings": {
    "s": "vim::PushSneak",
    "shift-s": "vim::PushSneakBackward"
  }
}
```

Helix 风格的跳到单词操作会在可见的单词起始处显示跳转标签。它在 Vim 模式下没有默认绑定，但你可以通过向键位映射添加一个快捷键来启用。下面的示例使用 `g w`，与 Helix 的默认绑定一致，但会覆盖 Vim 模式默认的重新折行绑定。

```json 
{
  "context": "vim_mode == normal || vim_mode == visual",
  "bindings": {
    "g w": "vim::HelixJumpToWord"
  }
}
```

[vim-exchange](https://github.com/tommcdo/vim-exchange) 功能在可视模式下没有默认绑定，因为 `shift-x` 与可视模式默认的 `shift-x` 绑定（`vim::VisualDeleteLine`）冲突。要指定 vim-exchange 的默认绑定，请把以下快捷键加入键位映射：

```json 
{
  "context": "vim_mode == visual",
  "bindings": {
    "shift-x": "vim::Exchange"
  }
}
```

### 恢复常用的文本编辑与 Zed 快捷键

如果你在 Linux 或 Windows 上使用 vim 模式，可能会发现它覆盖了你离不开的快捷键：用 `ctrl+v` 粘贴、用 `ctrl+f` 搜索等。你可以把这段数据复制到键位映射中来恢复它们：

```json 
{
  "context": "Editor && !menu",
  "bindings": {
    "ctrl-f": "buffer_search::Deploy",      // vim default: page down
    "ctrl-c": "editor::Copy",               // vim default: return to normal mode
    "ctrl-x": "editor::Cut",                // vim default: decrement
    "ctrl-v": "editor::Paste",              // vim default: visual block mode
    "ctrl-a": "editor::SelectAll",          // vim default: increment
    "ctrl-y": "editor::Undo",               // vim default: line up
    "ctrl-t": "project_symbols::Toggle",    // vim default: go to older tag
    "ctrl-o": "workspace::Open",            // vim default: go back
    "ctrl-s": "workspace::Save",            // vim default: show signature
    "ctrl-b": "workspace::ToggleLeftDock"   // vim default: down
  }
},
```

## 更改 vim 模式设置

你可以更改以下设置项来修改 vim 模式的行为：

| 属性                         | 说明                                                                                                                                                                                          | 默认值        |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| default_mode                 | 启动时的默认模式。取值为 "normal"、"insert"、"replace"、"visual"、"visual_line"、"visual_block"、"helix_normal" 之一。                                                                         | "normal"      |
| use_system_clipboard         | 决定如何使用系统剪贴板：<br><ul><li>"always"：用于所有操作</li><li>"never"：仅在显式指定时使用</li><li>"on_yank"：用于复制（yank）操作</li></ul>                                                | "always"      |
| use_multiline_find           | 已废弃                                                                                                                                                                                        |               |
| use_smartcase_find           | 如果为 `true`，当目标字母为小写时，`f` 和 `t` 移动不区分大小写。                                                                                                                               | false         |
| use_regex_search             | 如果为 `true`，则 vim 搜索将使用正则模式                                                                                                                                                      | true          |
| gdefault                     | 如果为 `true`，`:substitute` 命令默认替换一行中的所有匹配（如同给了 `g` 标志）。此时 `g` 标志会反转该行为，只替换第一个匹配。                                                                | false         |
| toggle_relative_line_numbers | 如果为 `true`，普通模式下行号是相对行号，插入模式下是绝对行号，兼顾两种方案的好处。                                                                                                           | false         |
| custom_digraphs              | 一个允许你添加自定义二合字母（digraph）的对象。示例见下文。                                                                                                                                   | {}            |
| highlight_on_yank_duration   | 高亮动画的时长（毫秒）。设为 `0` 可禁用                                                                                                                                                       | 200           |

下面是为僵尸 emoji 添加二合字母的示例。这样你可以输入 `ctrl-k f z` 来插入僵尸 emoji。你可以添加任意数量的二合字母。

```json 
{
  "vim": {
    "custom_digraphs": {
      "fz": "🧟‍♀️"
    }
  }
}
```

下面是修改了这些设置项的示例：

```json 
{
  "vim": {
    "default_mode": "insert",
    "use_system_clipboard": "never",
    "use_smartcase_find": true,
    "use_regex_search": true,
    "gdefault": true,
    "toggle_relative_line_numbers": true,
    "highlight_on_yank_duration": 50,
    "custom_digraphs": {
      "fz": "🧟‍♀️"
    }
  }
}
```

## vim 模式的实用核心 Zed 设置

以下是几项通用 Zed 设置，可以帮助你微调 Vim 体验：

| 属性                    | 说明                                                                                                                                                          | 默认值               |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- |
| cursor_blink            | 如果为 `true`，光标会闪烁。                                                                                                                                    | `true`               |
| relative_line_numbers   | 如果为 `"enabled"`，左侧装订线中的行号相对于光标。如果为 `"wrapped"`，折行的行也会显示行号。                                                                  | `"disabled"`         |
| scrollbar               | 控制滚动条显示的对象。设为 `{ "show": "never" }` 可隐藏滚动条。                                                                                                | `{ "show": "auto" }` |
| scroll_beyond_last_line | 如果设为 `"one_page"`，允许滚动到最后一屏最多一页之后。设为 `"off"` 可禁止这种行为。                                                                           | `"one_page"`         |
| vertical_scroll_margin  | 滚动时在光标上方或下方保留的行数。设为 `0` 可让光标到达屏幕的上下边缘。                                                                                        | `3`                  |
| gutter.line_numbers     | 控制装订线中行号的显示。把 `"line_numbers"` 属性设为 `false` 可隐藏行号。                                                                                      | `true`               |
| command_aliases         | 为命令面板中的命令定义别名的对象。你可以用它为你常用的命令定义简短名称。示例见下文。                                                                          | `{}`                 |

下面是修改了这些设置项的示例：

```json 
{
  // Disable cursor blink
  "cursor_blink": false,
  // Use relative line numbers
  "relative_line_numbers": "enabled",
  // Hide the scroll bar
  "scrollbar": { "show": "never" },
  // Prevent the buffer from scrolling beyond the last line
  "scroll_beyond_last_line": "off",
  // Allow the cursor to reach the edges of the screen
  "vertical_scroll_margin": 0,
  "gutter": {
    // Disable line numbers completely
    "line_numbers": false
  },
  "command_aliases": {
    "W": "w",
    "Wq": "wq",
    "Q": "q"
  }
}
```

`command_aliases` 属性是一个单一对象，把键或按键序列映射到 vim 模式命令。上面的示例定义了多个别名：`W` 表示 `w`、`Wq` 表示 `wq`、`Q` 表示 `q`。

## 正则差异

Zed 使用的正则表达式引擎与 Vim 不同。这意味着在某些情况下你必须使用不同的语法。以下是常见的差异：

- **捕获组**：Vim 用 `\(` 和 `\)` 表示捕获组，在 Zed 中则是 `(` 和 `)`。反过来，在 Vim 中 `(` 和 `)` 表示字面括号，但在 Zed 中必须转义为 `\(` 和 `\)`。
- **匹配结果**：替换时，Vim 用反斜杠后跟数字表示匹配到的捕获组，例如 `\1`。Zed 改用美元符号。因此在 Vim 中你用 `\0` 表示整个匹配，在 Zed 中语法是 `$0`。带编号的捕获组同理：Vim 的 `\1` 在 Zed 中是 `$1`。
- **全局选项**：默认情况下，Vim 的正则搜索只匹配一行中的第一个出现位置，你在查询末尾附加 `/g` 来查找所有匹配。在 Zed 中，正则搜索默认是全局的。
- **大小写敏感**：Vim 用 `/i` 表示不区分大小写的搜索。在 Zed 中，你可以在模式开头写 `(?i)`，或用快捷键 <kbd class="keybinding">alt-cmd-c&#124;alt-c</kbd> 切换大小写敏感性。

> **注意**：为了帮助过渡，当你编写 Vim 风格的 substitute 命令 `:%s//` 时，命令面板会为你修正括号和替换组。因此 Zed 会把 `%s:/\(a\)(b)/\1/` 转换为搜索 "(a)\(b\)" 并替换为 "$1"。

关于 Zed 正则引擎支持的完整语法，[参见 regex crate 文档](https://docs.rs/regex/latest/regex/#syntax)。
