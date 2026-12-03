---
source_url: https://omp.sh/docs/prompt-templates
source_hash: sha256:c9fcac9bf0c29230806d1af3a58a9f458f498ba198fae87fcdeaf705a63fa2cc
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 提示词模板与关键词

> 把复用的提示词保存成斜杠命令，并用一个词打开内置模式。

提示词模板是一个会变成斜杠命令的 Markdown 文件。输入该命令会把文件文本作为你的消息发送，并填入参数。用它来处理你会重复的请求：一份审查清单、一份发布摘要、一份测试计划。

魔法关键词是内置的单词，例如 `ultrathink`，它改变 omp 处理包含它的那条消息的方式。你不用定义关键词，直接输入它们。

两者都只在你输入时起作用。想让模型自己判断该用的指令，请写[技能](skills.md)。

## 创建模板

在项目里创建 `.omp/prompts/review-change.md`：

```md
---
description: Review one area of the project for correctness
---

Review the code related to $1.

Focus on: $@[2:]

List concrete findings first, with file and line references. Then list
remaining risks and missing tests. Do not change files.
```

在该项目里开一个新会话并输入：

```text
/review-change authentication "error handling" tests
```

文件名变成命令 `/review-change`。omp 把 `$1` 替换为 `authentication`，把 `$@[2:]` 替换为 `error handling tests`，然后把结果作为你的消息发送。你输入 `/` 时，命令旁会显示 `description`。

## 模板放在哪儿

| 作用域 | 位置 |
|---|---|
| 项目 | 你启动 omp 所在目录的 `.omp/prompts/` |
| 用户 | `~/.omp/agent/prompts/` |

这些文件夹或其子文件夹里的任何 `.md` 文件都会变成命令。只算文件名：`prompts/frontend/review.md` 和 `prompts/backend/review.md` 都定义 `/review`，所以请给每个文件唯一的名字。

文件没有 `description` 时，omp 改为显示正文第一行。

模板在会话开始时加载。添加或编辑一个之后，开一个新会话。

## 传递参数

命令名之后的文本按空格切成参数。引号把词连在一起，引号本身被移除。

对 `/review-change payments "retry behavior" tests`：

| 占位符 | 变成 |
|---|---|
| `$1`、`$2`、`$3` | `payments`、`retry behavior`、`tests` |
| `$@` 或 `$ARGUMENTS` | `payments retry behavior tests` |
| `$@[2:]` | 从第二个参数起的全部：`retry behavior tests` |
| `$@[2:1]` | 从第二个开始的一个参数：`retry behavior` |

位置从 1 开始。没有对应参数的占位符变成空。

如果模板完全没有参数占位符，omp 会把你输入在命令之后的内容，隔一个空行追加到提示词末尾。一个只写着 `Summarize the requested part of this project.` 的模板，在你运行 `/summarize src/auth` 时仍会收到 `src/auth`。

单词内部的撇号（如 `don't`）按输入保留。没有反斜杠转义；要传含某一种引号的参数，用另一种引号把它包起来。

## 添加默认值与条件

除了简单替换，模板还支持 Jinja 风格的标签。以下值可用：

| 值 | 内容 |
|---|---|
| `args` | 参数列表。`args[0]` 是第一个。 |
| `arguments` | 所有参数以空格连接。`ARGUMENTS` 相同。 |

```md
---
description: Draft a test plan for a feature
---

Draft a test plan for {{ args[0] | default("the current change") }}.

{% if args %}
Cover these areas:
{% for area in args %}
- {{ area }}
{% endfor %}
{% endif %}
```

| 语法 | 作用 |
|---|---|
| `{{ value }}` | 插入一个值。 |
| `{{ value \| default("text") }}` | 值缺失或为空时插入该文本。 |
| `{{ args \| join(", ") }}` | 用分隔符连接列表。 |
| `{{ args \| length }}` | 统计列表项数。 |
| `{% if args %}`、`{% else %}`、`{% endif %}` | 条件成立时才包含某段。 |
| `{% for a in args %}`、`{% endfor %}` | 为每一项重复某段。 |
| `{# note #}` | 注释，不进入提示词。 |

注意两套编号：`$1` 是第一个参数，`args[0]` 也是。

模板曾经使用 Handlebars 语法。`{{#if args}}` 这类块不再工作，并会让命令报错停止。请改写：

| 旧 | 新 |
|---|---|
| `{{#if a}}` ... `{{else}}` ... `{{/if}}` | `{% if a %}` ... `{% else %}` ... `{% endif %}` |
| `{{#unless a}}` ... `{{/unless}}` | `{% if not a %}` ... `{% endif %}` |
| `{{#each xs}}` ... `{{/each}}` | `{% for x in xs %}` ... `{% endfor %}` |
| `{{arg 1}}` | `{{ args[0] }}` 或 `$1` |

## 也可以改用 commands 文件夹

omp 也会把 `commands` 文件夹里的 Markdown 文件变成斜杠命令。它们使用相同的占位符和标签。想要以下任一特性时，选这个文件夹：

| 特性 | `prompts/` | `commands/` |
|---|---|---|
| 位置 | `.omp/prompts/`、`~/.omp/agent/prompts/` | `.omp/commands/`、`~/.omp/agent/commands/` |
| 子文件夹 | 扫描 | 不扫描 |
| 项目与用户文件夹同名 | 用户文件获胜 | 项目文件获胜 |
| 命令名后显示的提示 | 无 | frontmatter 里的 `argument-hint` |
| 作为侧问运行 | 无 | frontmatter 里的 `side: true` |
| 不新开会话就拾取新文件 | 不能 | 能，配 `/reload-plugins` |

omp 也读取其他智能体使用的命令文件：你启动 omp 目录里的 `.claude/commands/` 和 `.opencode/commands/`，以及项目或家目录里的 `.agents/commands/`。插件也可以捆绑命令。

带 `side: true` 的命令作为侧问回答。答案不进入对话记录，且你可以在轮次进行中运行该命令而不引导它。用它做关于会话的只读提问：

```md
---
description: Situation report for this session
argument-hint: "[focus]"
side: true
---

Give a situation report. Focus on $ARGUMENTS if given, otherwise the whole session.
```

当多个东西共用同一个命令名时，omp 按这个顺序挑选：内置命令、扩展添加的命令、`commands` 里的文件，然后 `prompts` 里的文件。

## 魔法关键词

在提示词任何位置输入这些词之一。omp 为该消息添加隐藏指令，而该词在你发送的内容里仍然可见。

| 关键词 | 作用 |
|---|---|
| `ultrathink` | 要求仔细、逐步的推理。开启自动思考时，还会把该轮提升到模型支持的最高级别。 |
| `chillax` | 要求简短的推理。在接受逐消息思考级别的模型上，还会降到模型支持的最低级别。 |
| `orchestrate` | 让 omp 界定整个任务，把独立部分并行交给子代理，检查每个阶段，并持续推进直到请求完成。 |
| `workflowz` | 让 omp 用代码脚本化多智能体工作流。适合大范围调研、审查和迁移。 |
| `jevify` | 让 omp 用一个固定问题批量分类长列表，然后只读被标记的条目。适合提交审计和日志分诊。 |

```text
ultrathink about the failure modes before changing this API
chillax, the fix is a one-line config change
orchestrate the migration described in docs/plan.md
workflowz an adversarial review of the authentication changes
jevify the last 200 commits for changes unrelated to the refactor
```

提示词编辑器会在你输入时给关键词加动画，让你知道它被识别了。

关键词只作用于包含它的那条消息，之后不再生效。有一个例外：如果你设了固定的思考级别，`chillax` 会把它降低，直到你再次修改。若同一条消息里同时用 `ultrathink` 和 `chillax`，由 `chillax` 决定思考级别。

### 关键词何时算数

匹配是严格的，以免代码和文件名意外触发关键词。

- 使用确切的小写拼写。`Ultrathink` 不算。
- 该词必须独立成词。标点和引号可以紧贴它：`orchestrate,` 算。`orchestrated`、`orchestrate.ts` 和 `orchestrate()` 不算。
- 行内代码、围栏代码块或 HTML 标签里的关键词被忽略。
- 提示词模板里的关键词算数，因为 omp 检查展开后的提示词。
- `orchestrate` 需要子代理，`jevify` 需要 eval 工具，`workflowz` 两者都需要。所需工具关闭时关键词不生效。

### 关闭关键词

打开 `/settings` 进入 **Interaction**，然后 **Magic Keywords**。或者用 shell：

```sh
omp config set magicKeywords.enabled false      # all keywords
omp config set magicKeywords.ultrathink false   # one keyword
```

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `magicKeywords.enabled` | `true` | 开关所有关键词。 |
| `magicKeywords.ultrathink` | `true` | 开关 `ultrathink`。 |
| `magicKeywords.chillax` | `true` | 开关 `chillax`。 |
| `magicKeywords.orchestrate` | `true` | 开关 `orchestrate`。 |
| `magicKeywords.workflow` | `true` | 开关 `workflowz`。注意该键没有 `z`。 |
| `magicKeywords.jevify` | `true` | 开关 `jevify`。 |

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 输入 `/` 时模板没有出现 | 检查文件以 `.md` 结尾，且位于你启动 omp 目录的 `.omp/prompts/` 或 `~/.omp/agent/prompts/`。然后开新会话。 |
| 模板被另一个命令遮住 | 某个内置命令、扩展命令或 `commands` 文件同名。重命名该模板。 |
| 项目模板没有覆盖你的用户模板 | 在 `prompts/` 里用户文件获胜。重命名其一，或把项目文件移到 `.omp/commands/`，那里项目文件获胜。 |
| 运行模板以 **Handlebars syntax is no longer supported** 失败 | 用上表里的 Jinja 风格形式替换块标签。 |
| 带空格的参数被拆开 | 用引号包起来：`/review-change auth "error handling"`。 |
| `$@` 重复了第一个参数 | `$@` 是每个参数。其余的用 `$@[2:]`。 |
| 关键词没有效果 | 检查拼写以及它是否独立成词。检查 `magicKeywords.enabled` 和该关键词自己的设置为 `true`。 |

## 相关

- [技能](skills.md)：模型自己加载的操作手册
- [斜杠命令](slash.md)：内置命令
- [编写扩展](extension-authoring.md)：运行代码而不是发送提示词的命令
- [子代理](subagents.md)：`orchestrate` 委派给谁
