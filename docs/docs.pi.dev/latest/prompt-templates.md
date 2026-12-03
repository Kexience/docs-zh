---
source_url: https://docs.pi.dev/latest/prompt-templates
source_hash: sha256:3ca3033678cd7f762d8bf4fff40e52e6c7fce3e5c6f24716105fa7fcbca60267
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 提示词模板 [#prompt-templates]

提示词模板把 Markdown 文件变成可复用的 `/` 命令。当你希望复用同一段提示词，又不想增加可执行行为或更多配套指令时，就用它。

模板可以接受参数，并出现在命令补全中。Pi 可以从个人配置、项目配置、显式路径或 Pi 包加载模板。项目配置只有在授予项目信任后才会加载。

## 创建模板 [#create-a-template]

创建 `~/.pi/agent/prompts/review.md`：

```markdown
---
description: Review staged git changes
argument-hint: "[focus]"
---
Review the staged changes. Focus on ${1:-correctness, security, and error handling}.
```

文件名即命令名，因此该模板以 `/review` 提供。`description` 会出现在命令补全中；如果省略，Pi 使用第一个非空行。

`argument-hint` 是可选的。用 `<尖括号>` 表示必需参数，用 `[方括号]` 表示可选参数。

在活动会话中添加或修改模板后，运行 `/reload`。

<a id="invoke-a-template"></a>

## 使用模板 [#use-a-template]

在编辑器中输入模板命令：

```text
/review
/review concurrency
```

Pi 会在生成的文本进入智能体之前展开模板。除非存在同名扩展命令处理输入，否则扩展先通过 `input` 事件收到原始输入。

模板支持以下替换：

| 语法 | 结果 |
|---|---|
| `$1`、`$2`、…… | 一个位置参数 |
| `$@` 或 `$ARGUMENTS` | 所有参数以空格连接 |
| `${1:-default}` | 第一个参数，或默认值 |
| `${@:-default}` | 所有参数，或默认值 |
| `${@:N}` | 从位置 `N` 开始的参数 |
| `${@:N:L}` | 从位置 `N` 开始的 `L` 个参数 |

参数遵循类似 shell 的引号规则，因此 `/review "API compatibility"` 提供一个包含空格的参数。引号只在参数开头才开始引用，所以 `doesn't` 等词内的撇号保持为文本，未闭合的引号也保留为文本。在带引号的参数内，同一引号字符前的反斜杠会使其保持为文本，因此 `/review "the \"fast\" path"` 提供 `the "fast" path`；其他反斜杠按原样保留。

<a id="choose-where-it-loads"></a>

## 添加到 Pi [#add-it-to-pi]

把模板放入你的用户或项目提示词目录。常规提示词目录只加载直接位于其下的 `.md` 文件。

设置和包可以选择嵌套的 Markdown 文件；包清单可以用显式路径和 glob 缩小发现范围。这些选项见[设置](settings.md#resources)和 [Pi 包](packages.md)。

授予信任后，项目模板会成为编辑器中的命令。信任不熟悉的项目之前，请先审查其内容。见[安全](security.md#understand-project-trust)。
