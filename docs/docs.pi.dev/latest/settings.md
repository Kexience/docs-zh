---
source_url: https://docs.pi.dev/latest/settings
source_hash: sha256:802cb78dca8f38b39ee6ac98fdf53baaba80ae7226476ae453eba63a54fe1d04
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 设置参考 [#settings-reference]

本参考列出用户可配置的设置、其类型、默认值和用途。项目设置覆盖智能体目录设置。资源列表会合并。文件位置与信任行为见[配置](configuration.md)。

把 `"$schema": "https://pi.dev/schemas/settings.schema.json"` 加入 `settings.json` 可获得编辑器校验与补全。

## 模型与思考 [#model-and-thinking]

<a id="model-cycling"></a>

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `defaultProvider` | string | 自动 | 启动时的 AI 提供商。 |
| `defaultModel` | string | 自动 | 启动模型 ID。 |
| `defaultThinkingLevel` | `"off" \| "minimal" \| "low" \| "medium" \| "high" \| "xhigh" \| "max"` | `"medium"` | 启动思考级别。 |
| `modelThinkingLevels` | object | 无 | 按精确的 `provider/modelId` 为各模型设置启动思考级别。 |
| `thinkingBudgets` | object | 内置预算 | `minimal`、`low`、`medium` 和 `high` 思考级别的令牌预算。 |
| `enabledModels` | `string[]` | 所有可用模型 | 用于启动选择和模型循环的模型模式。格式与 `--models` 相同。 |
| `hideThinkingBlock` | boolean | `false` | 在转录中隐藏思考块。 |
| `notices.cacheMisses` | boolean | `false` | 当某次回复重新计费了提示词缓存的很大一部分时显示通知，例如切换模型后或空闲间隔之后。 |
| `notices.cacheWarming` | boolean | `false` | 显示缓存预热请求的费用。 |
| `notices.compactionCosts` | boolean | `false` | 显示压缩和分支摘要的费用。 |
| `notices.reasoningDrops` | boolean | `false` | 当提供商从请求中丢弃推理项时显示通知，例如前缀不匹配后丢弃 OpenAI 推理项，或恢复期间丢弃 Anthropic 思考块。 |
| `cacheWarming` | `"off" \| "streaming" \| "idle"` | `"idle"` | 在活动运行期间保持符合条件的提供商提示词缓存为热，设为 `"idle"` 时还会在两次运行之间最多保持 30 分钟。`"streaming"` 只在活动运行期间预热。仅限全局设置。 |

只有当模型声明了缓存生命周期，且 Pi 估计可避免的缓存未命中费用至少为 $0.05 时，缓存预热才会运行。刷新用量计入会话总计，但不进入模型上下文。`/session` 显示下一次决策；扩展可通过 `cache_warming_decision` 覆盖它。见[提示词缓存生命周期](models.md#prompt-cache-lifetimes)。

模型选择与思考控制见[选择模型](models.md)。

## 交互 [#interaction]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `steeringMode` | `"all" \| "one-at-a-time"` | `"one-at-a-time"` | 排队引导消息的投递方式。 |
| `followUpMode` | `"all" \| "one-at-a-time"` | `"one-at-a-time"` | 排队后续消息的投递方式。 |
| `externalEditor` | string | `$VISUAL`、`$EDITOR`，然后平台默认值 | 外部编辑器快捷键打开的的命令。 |
| `doubleEscapeAction` | `"tree" \| "fork" \| "none"` | `"tree"` | 编辑器为空时连按两次 Escape 的动作。 |
| `treeFilterMode` | `"default" \| "no-tools" \| "user-only" \| "labeled-only" \| "all"` | `"default"` | `/tree` 使用的初始过滤。 |
| `defaultProjectTrust` | `"ask" \| "always" \| "never"` | `"ask"` | 回退的项目信任行为。**只能在智能体目录设置中设置。** |

## 工具 [#tools]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `defaultTools` | `string[]` | `read`、`bash`、`edit`、`write` | 启动时启用的工具。纯名称会替换默认值；`+name` 添加工具，`-name` 移除工具。空数组会禁用所有内置工具，但不会禁用扩展或 SDK 工具。 |
| `codemode.mode` | `"on"` \| `"only"` | `"on"` | `codemode` 工具激活时呈现工具的方式。`on`：已声明的工具会在描述后附加从脚本调用它们的说明，`codemode` 只列出未声明的工具。`only`：`codemode` 列出脚本可调用的每个工具，活动的内置和扩展工具对模型隐藏，因此模型通过 `codemode` 访问它们。 |
| `codemode.inlineBudget` | number | `3000` | `codemode` 工具描述可花在工具声明上的估算令牌数（字符数 / 4）。放不下的工具会被省略，并通过 `searchTools()` 查找。`0` 只列出命名空间。 |

可用的内置工具为 `read`、`bash`、`powershell`、`edit`、`write`、`grep`、`find` 和 `ls`。`defaultTools` 也可指定 `codemode` 和 `tool_search`（由内置扩展以未激活状态注册），以及其他以未激活状态注册的扩展工具。

只包含 `+name` 和 `-name` 的列表会更改继承的选择而不是替换它。例如，下面在默认工具旁启用 `codemode`：

```json
{
  "defaultTools": ["+codemode"]
}
```

下面用 `powershell` 替换 `bash` 并启用 `grep`：`["-bash", "+powershell", "+grep"]`。项目设置应用在用户设置之上：只含 `+name` 和 `-name` 的项目列表会更改用户的选择，含纯名称的项目列表则替换它。在同一列表中，纯名称构成选择，`+name` 和 `-name` 随后按顺序应用。

`/reload` 会启用新增到 `defaultTools` 的工具。它不会禁用已从中移除的工具，也不会重新启用你关闭过的未变更工具。使用纯名称的 `--tools`、`--no-tools` 和 `--no-builtin-tools` 会覆盖 `defaultTools`，重载时同样如此。

CLI 工具选项对单次调用覆盖此设置。只含 `+name` 和 `-name` 的 `--tools` 则更改为解析后的 `defaultTools` 选择，例如 `pi --tools +codemode`。在 `/reload` 时，这些条目也会应用到重载后的设置，因此用 `-name` 移除的工具会保持移除。见[命令行](cli.md#tools)。

## 会话与上下文 [#sessions-and-context]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `sessionDir` | string | 智能体会话目录 | 会话存储目录。相对路径从工作目录解析。`PI_CODING_AGENT_SESSION_DIR` 和 `--session-dir` 覆盖此设置。 |
| `sessionShareDestination` | `"auto" \| "gist" \| "radius"` | `"auto"` | `/share` 使用的目标。`auto` 在已认证时使用 Radius，否则创建 GitHub gist。`gist` 总是使用 gist。`radius` 要求 Radius 认证且从不回退到 gist。 |

### 压缩 [#compaction]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `compaction.enabled` | boolean | `true` | 启用自动压缩。 |
| `compaction.reserveTokens` | number | `16384` | 低于该空闲上下文令牌数时开始自动压缩。 |
| `compaction.keepRecentTokens` | number | `20000` | 不经摘要而保留的最近令牌数。 |
| `compaction.modelOverrides` | object | 无 | 按精确的 `provider/modelId` 设置各模型的令牌配置。 |

<a id="per-model-compaction-overrides"></a>

压缩令牌值必须是非负的安全整数。每个值独立解析：先取匹配的模型覆盖，然后取普通压缩设置，最后取内置默认值。项目和用户对象在查找模型之前合并。

触发、摘要和校验行为见[压缩参考](compaction.md)。

### 分支摘要 [#branch-summaries]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `branchSummary.reserveTokens` | number | `16384` | 摘要分支历史时保留的令牌数。 |
| `branchSummary.skipPrompt` | boolean | `false` | 跳过分支摘要提示，默认为不做摘要。 |

## 终端与显示 [#terminal-and-display]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `theme` | string | `"system"` | 内置或自定义主题名。`system` 从终端主题推导颜色。 |
| `quietStartup` | boolean \| `"header"` | `false` | `true` 隐藏启动头部和已加载资源列表。`"header"` 保留头部（版本和按键提示），但隐藏模型作用域行和已加载资源列表。 |
| `tuiMode` | `"regular" \| "fullscreen"` | `"fullscreen"` | 交互式终端 UI 模式。 |
| `fullscreenExitOutput` | `"transcript" \| "resume-hint"` | `"transcript"` | 全屏模式退出时打印的输出。 |
| `fullscreenScrollbar` | `"auto" \| "always" \| "hidden"` | `"auto"` | 全屏转录滚动条行为。 |
| `fullscreenCopyOnSelect` | boolean | `true` | 在全屏模式下自动复制选中的文本。 |
| `fullscreenWheelScrollLines` | `"auto"` \| number | `"auto"` | 全屏模式下每个鼠标滚轮事件滚动的行数，1 到 100。`"auto"` 在本机 macOS 终端中每个事件移动一行（这些终端本就加速了滚轮和触控板输入）；其他地方及 SSH 下会把快速滚轮旋转加速到每个事件最多 6 行。Alt+滚轮移动五倍距离。 |
| `editorPaddingX` | number | `0` | 编辑器水平内边距，0 到 3 个单元。 |
| `outputPad` | `0 \| 1` | `1` | 消息、工具输出、`!` 命令输出和摘要块的水平转录内边距。 |
| `autocompleteMaxVisible` | number | `5` | 可见的自动补全条目，3 到 20。 |
| `showHardwareCursor` | boolean | `false` | 使用终端光标代替 Pi 绘制的光标。Pi 仍会为输入法定位它。 |
| `terminal.showImages` | boolean | `true` | 在受支持时显示行内图片。 |
| `terminal.imageWidthCells` | number | `60` | 行内图片的首选宽度（终端单元）。 |
| `terminal.clearOnShrink` | boolean | `false` | 渲染内容变少时清除空行。未设置时，`PI_CLEAR_ON_SHRINK=1` 会启用它。 |
| `terminal.showTerminalProgress` | boolean | `false` | 在终端标签页中显示 OSC 9;4 进度。 |
| `terminal.hyperlinks` | `boolean \| "auto"` | `"auto"` | 覆盖 OSC 8 超链接检测。 |
| `terminal.images` | `"kitty" \| "iterm2" \| "auto" \| false` | `"auto"` | 覆盖行内图片协议检测。 |
| `terminal.trueColor` | `boolean \| "auto"` | `"auto"` | 覆盖真彩色检测。 |
| `images.autoResize` | boolean | `true` | 发送给模型前把图片缩放到最大 2000×2000 像素。 |
| `images.blockImages` | boolean | `false` | 阻止图片发送给模型。 |
| `markdown.codeBlockIndent` | string | `"  "` | 用于缩进渲染代码块的前缀。 |
| `markdown.mermaid` | `"off" \| "final" \| "streaming"` | `"streaming"` | Mermaid 渲染模式。 |

格式与平台细节见[主题](themes.md)和[终端配置](terminal-setup.md)。

## 网络与重试 [#network-and-retries]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `transport` | `"auto" \| "sse" \| "websocket" \| "websocket-cached"` | `"auto"` | 对支持多种传输的 AI 提供商使用的首选传输方式。 |
| `httpProxy` | string | 无 | 应用于 Pi 管理的 HTTP 客户端的代理 URL，会设为 `HTTP_PROXY` 和 `HTTPS_PROXY`。**只能在智能体目录设置中设置。** |
| `httpIdleTimeoutMs` | number \| `"disabled"` | `300000` | HTTP 头和主体空闲超时（毫秒）。设为 `0` 或 `"disabled"` 可禁用。 |
| `websocketConnectTimeoutMs` | number \| `"disabled"` | `15000` | WebSocket 连接超时（毫秒）。设为 `0` 或 `"disabled"` 可禁用。 |
| `retry.enabled` | boolean | `true` | 为临时失败启用智能体级自动重试。 |
| `retry.maxRetries` | number | `3` | 智能体级最大重试次数。 |
| `retry.baseDelayMs` | number | `2000` | 初始指数退避延迟（毫秒）。 |
| `retry.maxAgentDelayMs` | number | `60000` | 智能体级最大重试延迟（毫秒）。 |
| `retry.provider.timeoutMs` | number | `httpIdleTimeoutMs` | 提供商请求超时（毫秒）。 |
| `retry.provider.maxRetries` | number | `0` | 提供商级重试次数。 |
| `retry.provider.maxRetryDelayMs` | number | `60000` | 服务器请求的最大延迟（毫秒）。设为 `0` 可禁用该限制。 |

除非确实需要提供商级重试，否则请保持 `retry.provider.maxRetries` 为 `0`。提供商重试可能延迟 Pi 自行处理配额和用量限制错误。

## Shell [#shell]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `shellPath` | string | 平台默认值 | 自定义 shell 可执行文件路径。支持开头的 `~`。 |
| `shellCommandPrefix` | string | 无 | 前置到每条 shell 命令的前缀。 |
| `npmCommand` | `string[]` | `npm` | 用于 npm 包查找和安装的命令及参数。 |
| `selfUpdateCommand` | `string[]` | 无 | `pi update` 用于更新 Pi 自身的命令及参数，支持 `{packageName}`、`{version}` 和 `{installSpec}` 占位符。`PI_SELF_UPDATE_COMMAND` 优先。**只能在智能体目录设置中设置。** 见[自定义更新命令](cli.md#custom-update-command)。 |

shell 相关设置见 [Shell 别名](shell-aliases.md)，包管理器行为见 [Pi 包](packages.md)。

## 资源 [#resources]

用户设置中的资源路径从智能体目录解析。项目设置中的路径从项目 `.pi` 目录解析。支持绝对路径和 `~`。

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `packages` | array | `[]` | npm、git 或本地 Pi 包来源。见 [Pi 包](packages.md)。 |
| `extensions` | `string[]` | `[]` | 扩展文件或目录。 |
| `skills` | `string[]` | `[]` | 技能文件或目录。 |
| `prompts` | `string[]` | `[]` | 提示词模板文件或目录。 |
| `themes` | `string[]` | `[]` | 主题文件或目录。 |
| `enableSkillCommands` | boolean | `true` | 把技能注册为 `/skill:name` 命令。 |

资源数组支持用 `!pattern` 排除 glob、用 `+path` 精确包含、用 `-path` 精确排除。Pi 加载用户级和项目设置中列出的资源。

内置扩展在 `extensions` 中的名称为 `builtin:mcp`、`builtin:llama.cpp`、`builtin:codemode` 和 `builtin:tool-search`。它们默认加载；`-builtin:mcp` 可禁用其中之一。项目设置中的 `+builtin:<name>` 或 `-builtin:<name>` 条目覆盖用户设置。`pi config` 在 Built-in 下列出它们。`--no-extensions` 也会禁用它们，`-e builtin:<name>` 可显式加载其中之一。

## 更新与警告 [#updates-and-warnings]

| 设置 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `collapseChangelog` | boolean | `false` | 更新后显示精简的变更日志。还会把扩展包的变更日志压缩为每个包一行。 |
| `enableAnalytics` | boolean | `false` | 选择加入分析数据共享。目前仅由实验性的首次运行设置使用。 |
| `warnings.anthropicExtraUsage` | boolean | `true` | 当 Anthropic 订阅认证可能使用付费额外用量时警告。 |
