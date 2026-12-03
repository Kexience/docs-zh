---
source_url: https://omp.sh/docs/ttsr
source_hash: sha256:89209a8f29f536a3565d9aaead2dab8d7fec054c0da9905871ae6f0b1dd58418
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 流规则

> 在模型正写下某个具体错误时抓住它，把纠正交给它，并让它重来。

流规则监视模型写出的内容（回复和工具调用参数），寻找你定义的模式。模式出现时，omp 停止输出，把你的纠正交给模型，让它从那里继续。坏编辑在到达你的文件之前就被拦下。

用流规则处理你能靠文本识别的失误：被禁的函数、危险的 shell 参数、模型反复使用的某个说法。规则在触发之前不占上下文。适用于所有任务的指导，请改用[上下文文件](context-files.md)。

设置和命令行把这个功能叫 TTSR，是 time-traveling stream rules 的缩写。

## 写第一条规则

在项目里创建 `.omp/rules/no-force-push.md`：

```md
---
description: Block force pushes
condition: 'git push.*--force(?!-with-lease)'
scope: tool:bash
---

Do not force-push. If the remote has diverged, stop and tell the user what
differs. Use `--force-with-lease` only when the user asks for it.
```

文件名就是规则名。frontmatter 说明规则何时触发：`condition` 是正则表达式，`scope` 把它限制在 `bash` 工具上。正文是模型收到的纠正。保持简短，并说明该改做什么。

运行 `/new` 加载规则。下次模型开始执行 `git push --force` 命令时，omp 在该调用运行前阻止它，模型带着你的指令重试。

### 让 omp 写规则

当模型刚做了某件你想永久拦住的事，描述它：

```text
/omfg stop adding "as any" casts to make type errors go away
```

omp 根据你的抱怨起草一条规则，对照最近的对话检查它，并询问保存到哪里：**This project (.omp/rules)** 或 **Global — all projects (~/.omp/agent/rules)**。你看到 **Saved TTSR rule to** 和路径时，规则已生效。

## 规则放在哪儿

| 作用域 | 位置 |
|---|---|
| 项目 | 你启动 omp 所在目录的 `.omp/rules/<name>.md` |
| 用户 | `~/.omp/agent/rules/<name>.md` |

文件可以以 `.md` 或 `.mdc` 结尾。omp 也会读你项目和家目录里的 `.agents/rules/` 与 `.agent/rules/`，插件也可以捆绑规则。

两条规则同名时，项目规则优先于用户规则。规则在会话开始时读取，在 `/new` 和 `/clear` 时再读。

## 测试一条规则

依赖规则之前先在 shell 里检查：

```sh
omp ttsr test --rule .omp/rules/no-force-push.md \
  --source tool --tool bash 'git push origin main --force'
```

规则应显示为已触发。`--source`、`--tool` 和 `--path` 描述文本会出现在哪里，因为 `scope` 依赖它们。

| 命令 | 作用 |
|---|---|
| `omp ttsr list` | 列出每条生效规则的触发器、作用域和来源文件。 |
| `omp ttsr test '<text>'` | 报告文本触发了哪些规则。加 `--verbose` 看其余规则为什么没触发。 |
| `omp ttsr test <file>` | 把文件内容当成模型正在写来测试。 |
| `omp ttsr scan [dir]` | 找出已经匹配你规则的现有文件。加 `--rule <file>` 只扫描一条规则。 |

## 规则触发时会发生什么

默认匹配会立刻打断模型。

1. omp 停止响应。匹配到的工具调用不会运行。
2. 对话记录显示 **Injecting rule:** 和规则名。
3. 部分输出被丢弃，规则正文交给模型。
4. 模型带着纠正写一份新回复。

规则本身不替换任何东西。它告诉模型哪里不对，由模型来做重写。请把正文写成指令，而不是 diff。

## 规则何时被检查

触发方式决定 omp 何时检查、能否打断。

| 触发器 | 检查时机 | 能否打断 |
|---|---|---|
| `condition`，正则表达式 | 文本流式输出期间，回复和工具调用参数 | 能 |
| `astCondition`，代码结构模式 | 编辑或写入调用完成时、运行之前 | 能，通过阻止该调用 |
| `question`，是/否问题 | 回复、推理块或工具调用完成之后 | 不能 |

因为触发器或 `interruptMode` 而无法打断的规则，会在输出结束时检查一次，而不是在期间检查。omp 仍会送达其纠正：

- 对工具调用，调用会运行，纠正随工具结果一起到达。
- 对回复文本，回复会写完，纠正作为一条隐藏消息跟在后面，模型会对此作答。

omp 还会在每条回复、推理块和工具调用结束时做最后一次检查，因此跨多行的模式不会被漏掉。

## 选择规则监视什么

没有 `scope` 时，规则监视回复文本和所有工具调用，但不监视模型的推理。设置 `scope` 收窄：

| 作用域 | 监视 |
|---|---|
| `text` | 回复文本。 |
| `thinking` | 模型的推理，当 provider 显示它时。 |
| `tool` | 每个工具调用。 |
| `tool:bash` | 按名称指定一个工具。 |
| `tool:edit(*.ts)` | 一个工具，只对匹配该 glob 的文件。 |

列出多个时用 YAML 列表或逗号分隔字符串：

```yaml
scope: "tool:edit(*.rs), tool:write(*.rs)"
```

对编辑和写入工具，omp 匹配正在添加的代码，而不是工具的原始参数。文件中已有且调用里没有重复的代码对规则不可见。

窄作用域很重要。监视一切的规则会在讨论、日志和无关代码上触发。

## 打断还是只提醒

`interruptMode` 决定匹配是否停止模型。放进规则的 frontmatter，或用 `ttsr.interruptMode` 为所有规则设置。

| 取值 | 行为 |
|---|---|
| `always` | 任何匹配都停止。这是默认。 |
| `prose-only` | 在回复文本和推理上停止。让工具调用完成，然后提醒。 |
| `tool-only` | 停止工具调用。让回复文本写完，然后提醒。 |
| `never` | 从不停。输出结束后送达纠正。 |

对写完编辑也无妨的风格规则用 `never`。对绝不能运行的操作用它是不合适的。

## 让规则可以触发多次

默认每条规则每个会话触发一次，续接会话不会重新布置。用 frontmatter 里的 `repeatMode` 为单条规则修改，或用 `ttsr.repeatMode` 设置修改所有规则。

| 取值 | 行为 |
|---|---|
| `once` | 每个会话触发一次。这是默认。 |
| `after-gap` | 经过 `ttsr.repeatGap` 个完成的轮次后再次触发。 |
| `always` | 每轮最多触发一次。只能在规则的 frontmatter 里用。 |

## 用提问代替文本匹配

有些失误没有固定措辞。带 `question` 的规则由模型判断：

```md
---
description: Catch unverified claims that tests pass
question: "Does the reply claim tests pass without showing that they were run?"
scope: text
---

Do not say tests pass unless you ran them in this session. Run them, or say
that they have not been run.
```

每条在作用域内的回复或工具调用之后，omp 把该问题发给 `judge` 角色里的模型。回答是，就作为警告送达该规则。被判断的规则从不打断。

判断每次输出要花一次模型调用，所以由 `ttsr.judge` 设置控制。默认 `auto` 时，只有当 `judge` 角色指向一个专用判定模型时 omp 才判断。设为 `on` 则用该角色解析到的任何模型判断，`off` 则禁用被判断的规则。角色见[模型与角色](roles.md)。

给被判断的规则加一个 `condition`，即可只在模式先匹配时才提问。

## 更多示例

匹配代码结构而不是文本。`astCondition` 接受 ast-grep 模式，在编辑和写入调用上运行：

```md
---
description: Do not cast to any
astCondition:
  - "$VALUE as any"
scope: "tool:edit(*.ts), tool:write(*.ts)"
---

Keep the real type. Narrow it or model it instead of casting to `any`.
```

每次都提醒但不打断：

```md
---
description: No filler openers
condition: "(?im)^(great question|you're absolutely right)"
scope: text
interruptMode: never
repeatMode: always
---

Start with the answer. Do not open with praise or agreement.
```

只对主会话应用规则，这样不会打断子代理。在 `agents` 里，`main` 是顶层会话；其他名字都是子代理，例如 `scout`：

```md
---
description: Do not leave TODO comments in code
condition: "TODO"
scope: "tool:edit, tool:write"
agents: main
---

Finish the work instead of leaving a TODO. If something is out of scope, say so
in your reply.
```

## 内置规则

omp 自带一组针对 Go、Rust 和 TypeScript 代码常见失误的规则。它们的名字以 `go-`、`rs-` 和 `ts-` 开头。它们全都只提醒、不打断。运行 `omp ttsr list` 查看。

按名字关闭一条，或关闭整组：

```sh
omp config set ttsr.disabledRules '["ts-no-any"]'
omp config set ttsr.builtinRules false
```

`ttsr.disabledRules` 对你自己的规则同样有效。

## 规则 frontmatter

| 字段 | 作用 |
|---|---|
| `description` | 一行摘要，列出规则时显示。 |
| `condition` | 一个正则或列表。任一匹配即可触发。JavaScript 语法；开头的 `(?i)`、`(?m)` 或 `(?s)` 设置标志。 |
| `astCondition` | 一个 ast-grep 模式或列表。在扩展名已知的文件的编辑和写入调用上运行。 |
| `question` | 给判定模型的是一/否问题。 |
| `scope` | 规则监视的位置。见上表。 |
| `globs` | 文件模式。规则只在工具调用触及匹配文件时适用。 |
| `interruptMode` | 此规则的 `always`、`prose-only`、`tool-only` 或 `never`。 |
| `repeatMode` | 此规则的 `once`、`after-gap` 或 `always`。 |
| `agents` | 规则适用的智能体名或模式。省略则处处适用。 |

一条规则至少需要 `condition`、`astCondition` 或 `question` 之一，才算流规则。三者都没有的规则文件行为不同：带 `alwaysApply: true` 时其正文在每次请求时发送；只有 `description` 时，模型看到名称和描述，并在看起来相关时读取正文。

## 设置

在 `/settings` 的 **Context** 下 **Rules (TTSR)** 里找到它们。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `ttsr.enabled` | `true` | 开关流规则。 |
| `ttsr.interruptMode` | `always` | 匹配何时停止模型。规则自己的 `interruptMode` 优先。 |
| `ttsr.contextMode` | `discard` | `discard` 在重试前丢弃被打断的输出。`keep` 把它留在对话里。 |
| `ttsr.repeatMode` | `once` | `once` 或 `after-gap`。 |
| `ttsr.repeatGap` | `10` | `after-gap` 模式下规则可再次触发前需完成的轮次数。 |
| `ttsr.judge` | `auto` | `question` 规则何时被判断：`auto`、`on` 或 `off`。 |
| `ttsr.builtinRules` | `true` | 加载随 omp 分发的规则。 |
| `ttsr.disabledRules` | `[]` | 要忽略的规则名。 |

## 限制

- 规则是反应，不是预防。模式出现之前它帮不上忙。
- 匹配无法撤销已经完成的工具调用。必须阻止某个动作的规则，需要可打断的模式和该工具上的作用域。
- `astCondition` 只看调用添加的代码，且只在文件扩展名能识别语言时。
- 规则触发时其正文会发给模型。不要在里面放密钥。

对于必须运行代码、或无论模型写什么都不容让步的检查，请用[扩展](extension-authoring.md)里的钩子。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| `omp ttsr list` 不显示该规则 | 检查文件在你运行目录的 `.omp/rules/` 里，首行以 `---` 开头，且有 `condition`、`astCondition` 或 `question`。检查名字不在 `ttsr.disabledRules` 里。 |
| `omp ttsr test` 不触发 | 加 `--verbose`。传入实际调用会有的相同 `--source`、`--tool` 和 `--path`。`astCondition` 需要 `--source tool` 和带文件扩展名的 `--path`。 |
| 测试触发，但实际会话不触发 | 该规则本会话已经触发过，或会话在你保存文件之前就开始了。运行 `/new`。 |
| `question` 规则从不触发 | `ttsr.judge` 是 `auto` 且没设判定模型。把 `ttsr.judge` 设为 `on`。`omp ttsr test` 从不调用判定模型，因此把这些规则报告为未触发。 |
| 规则触发太频繁 | 收紧 `condition`，加工具和文件 `scope`，或加 `globs`。修改期间把它的名字加进 `ttsr.disabledRules`。 |
| 被打断的文本留在对话里 | 把 `ttsr.contextMode` 设回 `discard`。 |
| 正则被忽略 | 它没编译通过。用 JavaScript 语法，并在 YAML 里用单引号引用该值，让反斜杠保留。 |

## 相关

- [上下文文件](context-files.md)：在任何错误发生之前就生效的指导
- [技能](skills.md)：为某类任务加载的操作手册
- [编写扩展](extension-authoring.md)：在工具调用前后运行代码的钩子
- [工具审批](approvals.md)：决定哪些工具调用需要你的同意
