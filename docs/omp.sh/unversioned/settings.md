---
source_url: https://omp.sh/docs/settings
source_hash: sha256:610fb76f03866762c61250a63b1c4b664808436f1f98053ceff25903c655e41d
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 设置

> 找到某个设置在哪里、在会话里或 shell 里修改它，并弄清哪一层的值获胜。

omp 没有配置文件也能跑。每个设置都有内置默认值，你只需写下改动过的那几个。

有两种改设置的方式：会话里的 `/settings` 面板，和 shell 里的 `omp config` 命令。两者都保存到同一个 YAML 文件 `~/.omp/agent/config.yml`。项目可以用自己的 `.omp/config.yml` 覆盖它。

```sh
omp config set theme.dark catppuccin-macchiato   # change a value
omp config get theme.dark                        # read the value in effect
omp config reset theme.dark                      # go back to the default
```

## 在会话里改设置

运行 `/settings`。面板把设置分到十个标签页：**Appearance**、**Model**、**Interaction**、**Context**、**Memory**、**Files**、**Shell**、**Tools**、**Tasks** 和 **Providers**。开始输入即可按名称跨全部标签页搜索。

改动立刻作用于正在运行的会话，并保存到你的全局配置。每个标签页显示你改过多少个值，改动过的行会显示其默认值。

面板并不列出每个设置。没有预设选项的列表和数字请用 `omp config` 或直接编辑 YAML 文件。

## 从 shell 改设置

在你想包含其项目设置的目录里运行 `omp config`。

| 命令 | 作用 |
|---|---|
| `omp config list` | 打印每个设置及其生效值和类型或可选值。 |
| `omp config list --scope global` | 只打印你的全局文件设置的内容。用 `--scope project` 看项目文件。 |
| `omp config get <key>` | 打印一个设置当前生效的值。 |
| `omp config set <key> <value>` | 把值保存到你的全局配置。 |
| `omp config reset <key>` | 从全局配置移除该键，让默认值或其他层生效。 |
| `omp config path` | 打印存放 `config.yml` 的目录。 |

给 `list`、`get`、`set` 或 `reset` 加 `--json` 可得机器可读输出。不带动作的 `omp config` 等同于 `omp config list`。

键是完整的点路径：`theme.dark`，不是 `theme`。值按设置的类型解析：

| 类型 | 传什么 |
|---|---|
| 开关 | `true`、`false`、`yes`、`no`、`on`、`off`、`1` 或 `0` |
| 数字 | 一个普通数字 |
| 选项 | `omp config list` 为该键显示的某个值 |
| 列表 | JSON 数组，例如 `omp config set disabledProviders '["ollama"]'` |
| 映射 | JSON 对象，例如 `omp config set tools.approval '{"bash":"prompt"}'` |
| 文本 | 该行剩余的内容 |

`set` 和 `reset` 总是写全局文件。当项目文件、覆盖层或环境变量仍提供生效值时，`set` 会告诉你是哪一个。

> **注意：** `omp config list` 会遮蔽已保存的凭据。`omp config get` 会不遮蔽地打印你要的那一个值。

## 设置在哪儿

| 作用域 | 位置 | 由谁写入 |
|---|---|---|
| 全局 | `~/.omp/agent/config.yml` | `/settings`、`omp config set`、`omp config reset` 或你的编辑器 |
| Profile | `~/.omp/profiles/<name>/agent/config.yml` | 同样的命令，在 `omp --profile <name>` 下运行 |
| 项目 | 你启动 omp 所在目录的 `.omp/config.yml` | 你的编辑器 |
| 单次运行 | 通过 `--config <file>` 传入的任何 YAML 文件 | 从不保存 |
| 单次运行 | `--approval-mode`、`--motion` 这类命令行参数 | 从不保存 |

文件是纯 YAML。点号键变成嵌套映射：

```yaml
# ~/.omp/agent/config.yml
theme:
  dark: titanium
tools:
  approvalMode: write
defaultThinkingLevel: medium
```

profile 是一套独立的设置，有自己的配置、登录和会话。它替换全局作用域，不从中继承。把参数放在命令之前查看某个 profile：`omp --profile work config list`。

## 哪个值获胜

从低到高：

1. 内置默认值
2. 全局配置（或当前 profile 的）
3. 项目配置
4. `--config` 覆盖文件，按给出顺序
5. 设置声明的环境变量
6. 本次运行的命令行参数

各层按键合并。列表是例外：更高层的列表会替换低层列表，而不是追加。

```yaml
# ~/.omp/agent/config.yml
tools:
  approvalMode: write
disabledProviders: [anthropic, openai]

# <repo>/.omp/config.yml
tools:
  approval:
    bash: prompt
disabledProviders: [groq]
```

在仓库内部，`tools.approvalMode` 仍是 `write`，bash 会先询问，且只有 `groq` 被禁用。有三个规则列表行为不同：`bash.patterns`、`bashInterceptor.patterns` 和 `toolInterceptor.rules` 里的项目条目会被放在你的全局条目之前，而不是替换它们。

## 多数人会改的设置

下面的默认值是内置值。`omp config get <key>` 显示对你当前生效的值。

### 模型与思考

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `modelRoles` | 未设置 | 把 `default`、`smol`、`slow` 这类角色映射到模型。见[模型与角色](roles.md)。 |
| `defaultThinkingLevel` | `high` | 支持思考的模型用多少推理。 |
| `hideThinkingBlock` | `false` | 在回复里隐藏思考块。 |
| `disabledProviders` | `[]` | 从模型选择里移除的 provider，即使你已登录。 |
| `advisor.enabled` | `false` | 配一个审查每一轮的第二个模型。见 [Advisor](advisor.md)。 |

### 审批与安全

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `tools.approvalMode` | `yolo` | 哪些工具调用不询问就运行：`always-ask`、`always-ask-cached`、`write` 或 `yolo`。见[工具审批](approvals.md)。 |
| `tools.approval` | 空 | 逐工具覆盖，例如 `bash: prompt`。 |
| `secrets.enabled` | `false` | 在到达 provider 之前隐藏配置的密钥和形似凭据的文本。见[凭据与密钥](secrets.md)。 |

### 输入与会话行为

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `steeringMode` | `one-at-a-time` | 你在轮次中发的消息如何投递：`one-at-a-time` 或 `all`。 |
| `followUpMode` | `one-at-a-time` | 轮次结束后排队的跟进如何投递。 |
| `interruptMode` | `immediate` | 引导消息是打断运行中的工具（`immediate`）还是等待（`wait`）。 |
| `doubleEscapeAction` | `rewind` | 连按两次 Escape 做什么：`rewind`、`tree` 或 `none`。 |
| `tui.vimMode` | `false` | 提示词里的 Vim 风格编辑。 |
| `composer.predictions` | `true` | 用幽灵文本建议你的下一条消息。 |
| `completion.notify` | `on` | 轮次结束或计划就绪时通知你。 |
| `autoResume` | `false` | 启动时重开当前目录里最近的会话。 |
| `plan.defaultOnStartup` | `false` | 每个会话都以计划模式启动。 |
| `startup.quiet` | `false` | 跳过欢迎屏和启动消息。 |
| `update.auto` | `false` | 启动时在后台安装更新。 |

### 外观

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `theme.dark` | `titanium` | 深色终端背景上用的主题。 |
| `theme.light` | `light` | 浅色终端背景上用的主题。 |
| `symbolPreset` | `unicode` | 图标集：`unicode`、`nerd` 或 `ascii`。 |
| `statusLine.preset` | `default` | 状态栏布局。见[主题与状态栏](themes.md)。 |
| `tui.screen` | `inline` | `inline` 画在你的 shell 提示符下方；`fullscreen` 接管整个终端。 |
| `display.toolActivity` | `detailed` | 工具调用在对话记录里的显示方式：`detailed`、`concise` 或 `hidden`。 |
| `tui.motion` | `full` | 动画级别：`full`、`reduced` 或 `none`。 |
| `terminal.showImages` | `true` | 在终端里内联渲染图片。 |

### 上下文与记忆

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `compaction.enabled` | `true` | 对话变大时自动压缩。见[上下文与压缩](context.md)。 |
| `compaction.thresholdPercent` | `-1` | 触发压缩的上下文窗口百分比。`-1` 让 omp 决定。 |
| `memory.backend` | `off` | omp 跨会话记忆的存放位置。见[记忆](memory.md)。 |
| `contextFiles.extra` | `[]` | 额外要加载的指令文件名，如 `AGENTS.local.md`。见[上下文文件](context-files.md)。 |

### 工具与智能体

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `edit.mode` | `hashline` | 模型使用哪种编辑工具变体。 |
| `lsp.enabled` | `true` | 语言服务器：写入后的诊断和 `lsp` 工具。 |
| `lsp.formatOnWrite` | `false` | omp 写入文件后格式化。 |
| `web_search.enabled` | `true` | 网页搜索工具。 |
| `github.enabled` | `false` | GitHub 工具。 |
| `computer.enabled` | `false` | 桌面控制。见[桌面控制](computer.md)。 |
| `task.maxRecursionDepth` | `1` | 允许多少代子代理。`0` 关闭子代理。 |

## 找到任何其他设置

上面的表只是清单的一小部分。找其余的：

- 在 `/settings` 里搜索。每行都有说明。
- 运行 `omp config list` 并过滤：`omp config list | grep -i compaction`。
- 想要每个键及其类型和说明时，运行 `omp config list --json`。

功能页面在自己的行为旁边记录各自的设置。键盘快捷键不是设置；见[快捷键](keybindings.md)。

## 在一个项目里用不同的设置

在你启动 omp 的目录里创建 `.omp/config.yml`：

```yaml
# <repo>/.omp/config.yml
modelRoles:
  default: anthropic/claude-sonnet-4-5

tools:
  approvalMode: write

compaction:
  thresholdPercent: 80
```

omp 只从你启动它的目录读取项目设置，不搜索父目录。

不要把凭据放进会被提交的项目文件。改用登录、环境变量或未被跟踪的覆盖层。

想按目录变化一个列表又不想建项目文件，给 `disabledProviders` 或 `enabledModels` 一个带 `path` 的条目：

```yaml
# ~/.omp/agent/config.yml
disabledProviders:
  - ollama                     # everywhere
  - path: ~/clients/acme
    providers: [openai]        # only under this directory
```

## 为单次运行试用设置

用 `--config` 传一个 YAML 文件。它只作用于那次运行，从不保存。

```sh
omp --config ./ci.yml "diagnose this failure"
omp --config ./base.yml --config ./experiment.yml
```

靠后的文件覆盖靠前的。覆盖文件必须存在且是 YAML 映射，否则 omp 会启动即停。脚本可以改设 `PI_CONFIG_FILES` 为路径列表；那些文件在任何 `--config` 文件之前加载。

## 编辑何时生效

正在运行的交互式会话会监视你的全局文件、项目文件和任何覆盖层。编辑器里的修改，或另一个终端里 `omp config set` 的修改，会在短暂延迟后到达会话。如果被改的文件无效，omp 保留该文件最后可用的值并记一条警告。

有些工作只在启动时发生，例如加载扩展。若改完这类设置似乎没效果，请重启 omp。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 项目里的值没生效 | 在包含 `.omp/config.yml` 的目录里启动 omp。然后在那里运行 `omp config get <key>` 查看生效值。 |
| `omp config set` 打印 **Project settings override this value here; edit or remove it there for the saved value to apply.** | 项目文件设置了同一个键。改 `.omp/config.yml`。 |
| `omp config set` 说某个环境变量覆盖了该值 | 取消它指名的变量，或接受它在这个 shell 里获胜。 |
| 全局配置里的列表在项目里消失了 | 项目列表替换了它。把仍想要的条目在项目文件里重写一遍。 |
| `Unknown setting: <key>` | 运行 `omp config list` 并复制完整的点键。 |
| 值被拒绝 | 用该键列出的某个值。列表和映射在命令行上必须是有效 JSON。 |
| omp 启动即停，并报告一个以 `.broken-` 加数字结尾的文件 | 你的 `config.yml` 不是有效 YAML，omp 把它移开了。修好副本并移回 `config.yml`。 |
| `omp config set` 改错了配置 | 它写入当前 profile。运行 `omp config path` 看是哪个目录。 |

## 相关

- [扩展 omp 的方式](extend.md)：设置不够、需要指令、技能或插件时
- [模型与角色](roles.md)：选择每个角色背后的模型
- [工具审批](approvals.md)：决定什么不询问就运行
- [环境变量](env.md)：覆盖或重定位设置的变量
