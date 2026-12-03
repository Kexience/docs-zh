---
source_url: https://docs.pi.dev/latest/extensions
source_hash: sha256:5e8bbad9900b17b7a0279263bb240994efcad41d49096e4e0824a8708d51e26a
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

> Pi 可以创建扩展。让它为你的用例构建一个。

# 扩展 [#extensions]

扩展是扩展 Pi 行为的 TypeScript 模块。它们可以订阅生命周期事件、注册 LLM 可调用的自定义工具、添加命令等。

扩展在 Pi 进程内以相同的操作系统权限运行。它可以查看提示词、工具调用、文件、凭据和会话历史，因此只应加载来自你信任来源的扩展。

> **关于 /reload 的位置：** 把扩展放在 `~/.pi/agent/extensions/`（全局）或 `.pi/extensions/`（项目本地）以自动发现。只在快速测试时使用 `pi -e ./path.ts`。自动发现位置中的扩展可以用 `/reload` 热重载。

**主要能力：**
- **自定义工具** - 通过 `pi.registerTool()` 注册 LLM 可调用的工具
- **事件拦截** - 阻止或修改工具调用、注入上下文、自定义压缩
- **用户交互** - 通过 `ctx.ui` 提示用户（select、confirm、input、notify）
- **自定义 UI 组件** - 通过 `ctx.ui.custom()` 实现带键盘输入的完整 TUI 组件，用于复杂交互
- **自定义命令** - 通过 `pi.registerCommand()` 注册 `/mycommand` 之类的命令
- **会话持久化** - 通过 `pi.appendEntry()` 存储可跨重启保留的状态
- **自定义渲染** - 控制工具调用/结果和消息在 TUI 中的显示方式
- **提供商与 MCP 服务器** - 注册模型提供商、虚拟模型和 MCP 服务器

**示例用例：**
- 权限门（在 `rm -rf`、`sudo` 等之前确认）
- Git 检查点（每轮暂存，切换分支时恢复）
- 路径保护（阻止写入 `.env`、`node_modules/`）
- 自定义压缩（按你的方式摘要对话）
- 对话摘要（见 `summarize.ts` 示例）
- 交互式工具（提问、向导、自定义对话框）
- 有状态工具（待办列表、连接池）
- 外部集成（文件监视器、webhook、CI 触发）
- 等待时玩游戏（见 `snake.ts` 示例）

可运行的实现见 [examples/extensions/](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/)。

## 目录 [#table-of-contents]

- [快速开始](#quick-start)
- [扩展位置](#extension-locations)
- [可用导入](#available-imports)
- [编写扩展](#writing-an-extension)
  - [扩展形式](#extension-styles)
- [事件](#events)
  - [生命周期概览](#lifecycle-overview)
  - [处理器组合](#handler-composition)
  - [启动事件](#startup-events)
  - [资源事件](#resource-events)
  - [会话事件](#session-events)
  - [智能体事件](#agent-events)
  - [模型事件](#model-events)
  - [工具事件](#tool-events)
  - [用户 Bash 事件](#user-bash-events)
  - [输入事件](#input-events)
- [ExtensionContext](#extensioncontext)
- [ExtensionCommandContext](#extensioncommandcontext)
- [ExtensionAPI 方法](#extensionapi-methods)
- [状态管理](#state-management)
- [自定义工具](#custom-tools)
  - [工具暴露](#tool-exposure)
  - [调用其他工具](#calling-other-tools)
  - [动态工具加载](#dynamic-tool-loading)
- [MCP 服务器](#mcp-servers)
- [自定义 UI](#custom-ui)
- [错误处理](#error-handling)
- [模式行为](#mode-behavior)
- [示例参考](#examples-reference)

<a id="create-an-extension"></a>

## 快速开始 [#quick-start]

创建 `~/.pi/agent/extensions/my-extension.ts`：

```typescript
import { type ExtensionAPI, isToolCallEventType } from "@earendil-works/pi-coding-agent";
import { Type } from "typebox";

export default function (pi: ExtensionAPI) {
  // React to events
  pi.on("session_start", async (_event, ctx) => {
    ctx.ui.notify("Extension loaded!", "info");
  });

  pi.on("tool_call", async (event, ctx) => {
    if (isToolCallEventType("bash", event) && event.input.command.includes("rm -rf")) {
      const ok = await ctx.ui.confirm("Dangerous!", "Allow rm -rf?");
      if (!ok) return { block: true, reason: "Blocked by user" };
    }
  });

  // Register a custom tool
  pi.registerTool({
    name: "greet",
    label: "Greet",
    description: "Greet someone by name",
    parameters: Type.Object({
      name: Type.String({ description: "Name to greet" }),
    }),
    async execute(toolCallId, params, signal, onUpdate, ctx) {
      return {
        content: [{ type: "text", text: `Hello, ${params.name}!` }],
        details: {},
      };
    },
  });

  // Register a command
  pi.registerCommand("hello", {
    description: "Say hello",
    handler: async (args, ctx) => {
      ctx.ui.notify(`Hello ${args || "world"}!`, "info");
    },
  });
}
```

用 `--extension`（或 `-e`）标志测试：

```bash
pi -e ./my-extension.ts
```

<a id="choose-where-it-loads"></a>

## 扩展位置 [#extension-locations]

> **安全：** 扩展以你的完整系统权限运行，可以执行任意代码。只安装来自你信任来源的扩展。

扩展会从受信任位置自动发现。项目本地的 `.pi/extensions` 条目只有在项目受信任后才会加载。

| 位置 | 作用域 |
|----------|-------|
| `~/.pi/agent/extensions/*.ts` 或 `*.js` | 全局（所有项目） |
| `~/.pi/agent/extensions/*/index.ts` 或 `index.js` | 全局（子目录） |
| `~/.pi/agent/extensions/*/package.json`，带 `pi.extensions` 字段 | 全局（带清单的子目录） |
| `.pi/extensions/...` | 项目本地，布局相同 |

发现只深入一层。较大的包在 `package.json` 清单中声明其入口点。

通过 `settings.json` 添加额外路径：

```json
{
  "packages": [
    "npm:@foo/bar@1.0.0",
    "git:github.com/user/repo@v1"
  ],
  "extensions": [
    "/path/to/local/extension.ts",
    "/path/to/local/extension/dir"
  ]
}
```

设置也接受以 `builtin:<name>` 条目形式的作为内置扩展；见[设置](settings.md#resources)。要通过 npm 或 git 以 Pi 包形式分享扩展，见 [packages.md](packages.md)。

## 可用导入 [#available-imports]

| 包 | 用途 |
|---------|---------|
| `@earendil-works/pi-coding-agent` | 扩展类型（`ExtensionAPI`、`ExtensionContext`、事件）和辅助函数 |
| `@earendil-works/pi-agent-core` | 智能体消息与工具类型 |
| `typebox`、`typebox/compile`、`typebox/value` | 工具参数的 schema 定义 |
| `@earendil-works/pi-ai` | AI 工具（用于字符串枚举的 `StringEnum`、转录辅助函数、模型类型）。在 Pi 内它还导出 TypeBox 的 `Type`、`Static` 和 `TSchema`，而已发布包不再重新导出它们；新代码请从 `typebox` 导入 |
| `@earendil-works/pi-ai/compat`、`/models`、`/oauth`、`/providers/all` | 提供商构建、内置 API 和 OAuth 辅助函数 |
| `@earendil-works/pi-tui` | 用于自定义渲染的 TUI 组件 |

Pi 把这些导入映射到自己的副本，因此扩展共享 Pi 的类和注册表。旧名 `@mariozechner/*` 和 `@sinclair/typebox` 映射到相同模块。

npm 依赖同样有效。在扩展旁（或父目录）添加 `package.json`，运行 `npm install`，来自 `node_modules/` 的导入即可自动解析。

对于用 `pi install`（npm 或 git）安装的分发式 Pi 包，运行时依赖必须在 `dependencies` 中；`devDependencies` 不会被安装。不要在上述 `dependencies` 中列出宿主提供的包。见[声明依赖](packages.md#declare-dependencies)。

### 工具参数 schema 与 TypeBox [#tool-parameter-schemas-and-typebox]

Pi 用 `@earendil-works/pi-schema` 把工具参数作为 JSON Schema 校验，无论 schema 由什么构建；TypeBox schema 就是 JSON Schema，可原样使用。校验之前，松散类型的参数会被转换：数字字符串转为数字，`"true"` 转为 `true`，单值转为一元数组，可选属性中的 `null` 被丢弃。JSON Schema 之外的 TypeBox 特性不适用于工具参数：

- `Type.Refine()` 细化不会运行。请在 `execute()` 中检查此类约束。
- `Type.BigInt()`、`Type.Undefined()` 和 `Type.Void()` 会拒绝任何参数，因为 JSON 没有这些值。编解码器（`Type.Codec()`）不会解码：`execute()` 收到的是 JSON 值。
- 通过 TypeBox 的 `Format.Set()` 注册的格式不会被检查。标准格式会被检查，另加 `url` 和 `json-pointer-uri-fragment`。
- 属性名按名称匹配，而不是按正则表达式，`additionalProperties` 只适用于对象未声明的属性。
- 不指向任何内容的 `$ref` 只拒绝其位置上的参数。

模型看到的校验错误使用 pi-schema 的消息，例如 `- path: missing` 或 `- limit: expected number, got string`。

Node.js 内置模块（`node:fs`、`node:path` 等）也可用。

## 编写扩展 [#writing-an-extension]

扩展导出一个接收 `ExtensionAPI` 的默认工厂函数。工厂函数可以是同步或异步的：

```typescript
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  // Subscribe to events
  pi.on("event_name", async (event, ctx) => {
    // ctx.ui for user interaction
    const ok = await ctx.ui.confirm("Title", "Are you sure?");
    ctx.ui.notify("Done!", "info");
    ctx.ui.setStatus("my-ext", "Processing...");  // Footer status
    ctx.ui.setWidget("my-ext", ["Line 1", "Line 2"]);  // Widget above editor (default)
  });

  // Register tools, commands, shortcuts, flags
  pi.registerTool({ ... });
  pi.registerCommand("name", { ... });
  pi.registerShortcut("ctrl+x", { ... });
  pi.registerFlag("my-flag", { ... });
}
```

扩展通过 [jiti](https://github.com/unjs/jiti) 加载，因此 TypeScript 无需编译即可使用。

如果工厂函数返回 `Promise`，Pi 会在继续启动之前 await 它。这意味着异步初始化会在 `session_start` 之前、`resources_discover` 之前，以及通过 `pi.registerProvider()` 排队的提供商注册被刷新之前完成。

### 异步工厂函数 [#async-factory-functions]

对于拉取远程配置或动态发现可用模型之类的一次性启动工作，使用异步工厂函数。

```typescript
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default async function (pi: ExtensionAPI) {
  const response = await fetch("http://localhost:1234/v1/models");
  const payload = (await response.json()) as {
    data: Array<{
      id: string;
      name?: string;
      context_window?: number;
      max_tokens?: number;
    }>;
  };

  pi.registerProvider("local-openai", {
    baseUrl: "http://localhost:1234/v1",
    apiKey: "$LOCAL_OPENAI_API_KEY",
    api: "openai-completions",
    models: payload.data.map((model) => ({
      id: model.id,
      name: model.name ?? model.id,
      reasoning: false,
      input: ["text"],
      cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 },
      contextWindow: model.context_window ?? 128000,
      maxTokens: model.max_tokens ?? 4096,
    })),
  });
}
```

这种模式使获取到的模型在正常启动期间以及 `pi --list-models` 中可用。对于在 Pi 运行期间会变化的模型列表，请改为实现 `refreshModels`；见 [pi.registerProvider()](#piregisterprovidername-config)。

### 长寿命资源与关闭 [#long-lived-resources-and-shutdown]

扩展工厂函数可能在从不启动会话的调用中运行。不要从工厂函数启动进程、套接字、文件监视器或定时器等后台资源。

把后台资源的启动推迟到 `session_start` 或需要该资源的命令/工具/事件。注册一个幂等的 `session_shutdown` 处理器，以关闭你启动的任何会话作用域资源。

### 扩展形式 [#extension-styles]

**单文件** - 最简单，适合小型扩展：

```
~/.pi/agent/extensions/
└── my-extension.ts
```

**带 index.ts 的目录** - 适合多文件扩展：

```
~/.pi/agent/extensions/
└── my-extension/
    ├── index.ts        # Entry point (exports default function)
    ├── tools.ts        # Helper module
    └── utils.ts        # Helper module
```

**带依赖的包** - 适合需要 npm 包的扩展：

```
~/.pi/agent/extensions/
└── my-extension/
    ├── package.json    # Declares dependencies and entry points
    ├── package-lock.json
    ├── node_modules/   # After npm install
    └── src/
        └── index.ts
```

```json
// package.json
{
  "name": "my-extension",
  "dependencies": {
    "zod": "^3.0.0",
    "chalk": "^5.0.0"
  },
  "pi": {
    "extensions": ["./src/index.ts"]
  }
}
```

在扩展目录中运行 `npm install`，之后来自 `node_modules/` 的导入即可自动工作。

<a id="extension-events"></a>

## 事件 [#events]

<a id="understand-the-lifecycle"></a>

### 生命周期概览 [#lifecycle-overview]

一个提示词启动一次运行。输入处理最先进行：

1. 扩展命令（`/name`）运行其处理器。`input` 事件不会触发。键入和 RPC 提示词总会检查命令；`pi.sendUserMessage()` 仅在 `expandPromptTemplates: true` 时检查。
2. `input` 处理器可以拦截、转换或处理文本。
3. 技能命令（`/skill:name`）和提示词模板（`/template`）展开。
4. `before_agent_start` 运行，然后智能体循环开始。

运行重复执行轮次，然后检查是否有更多工作要启动另一次底层智能体运行：

```mermaid
flowchart TD
    Input["input"] --> Before["before_agent_start"]
    Before --> AgentStart["agent_start"]
    AgentStart --> Turns[["turns"]]
    Turns --> AgentEnd["agent_end"]
    AgentEnd --> MoreRuns{"More work?"}
    MoreRuns -->|yes| AgentStart
    MoreRuns -->|no| BeforeSettle["agent_before_settle"]
    BeforeSettle --> Continue{"Continuation requested?"}
    Continue -->|yes| AgentStart
    Continue -->|no| Settled["agent_settled"]
```

更多工作意味着重试、最后尝试恢复、压缩重试或排队消息。因此 `agent_end` 不是最终空闲信号；请用 `agent_settled`。被中止的运行会跳过 `agent_before_settle`，从 `agent_end` 直接到 `agent_settled`。Pi 在运行启动期间（包括压缩检查和 `before_agent_start`）都算作忙碌，因此此间发送的消息会进入正在启动的运行。

每一轮发送一次模型请求，并执行助手回复中的工具调用：

```mermaid
flowchart TD
    TurnStart["turn_start"] --> Request[["model request"]]
    Request --> ToolDecision{"Tool calls?"}
    ToolDecision -->|yes| Tools[["tool execution"]]
    Tools --> TurnEnd["turn_end"]
    ToolDecision -->|no| TurnEnd
    TurnEnd --> MoreTurns{"Another turn?"}
    MoreTurns -->|yes| TurnStart
    MoreTurns -->|no| AgentEnd(["agent_end"])
```

模型请求按顺序运行这些钩子：

1. `context`（可修改对话消息）
2. `context_with_system`（可修改完整转录）
3. `before_provider_headers`（可修改请求头）
4. `before_provider_request`（可检查或替换载荷）
5. `after_provider_response`（每个 HTTP 响应的状态和头，包括错误和重试的尝试；成功响应在其流被消费之前触发）
6. `provider_stream_event`（原始已解析流事件）以及助手消息的 `message_start` / `message_update` / `message_end`

实际执行的工具调用按顺序运行这些钩子：

1. `tool_execution_start`
2. `tool_call`（可阻止或修改输入）
3. 工具执行期间的 `tool_execution_update`
4. `tool_result`（可修改结果）
5. `tool_execution_end`

未执行的调用会提前结束。未知工具或无效参数会跳过 `tool_call`；被阻止或中止的调用会跳过执行和 `tool_result`。这些情况仍会收到带错误结果的 `tool_execution_end`，因此请用 `tool_execution_end` 观察每个最终确定的调用。

`turn_end` 可以追加条目并请求继续。阈值压缩在自然需要的下一轮之前运行。消息事件也会为其他消息触发，例如用户、工具结果和自定义消息。提供商钩子只在传输层暴露相应阶段时才运行。

会话启动与替换遵循独立的生命周期：

```mermaid
flowchart TD
    Startup["Process startup"] --> Trust["project_trust when needed"]
    Trust --> SessionStart["session_start"]
    Switch["/new or /resume"] --> BeforeSwitch["session_before_switch"]
    Fork["/fork or /clone"] --> BeforeFork["session_before_fork"]
    BeforeSwitch --> Shutdown["session_shutdown"]
    BeforeFork --> Shutdown
    Reload["/reload"] --> Shutdown
    Exit["exit"] --> Shutdown
    Shutdown --> Replacing{"Replacing the runtime?"}
    Replacing -->|yes| ReplacementTrust["project_trust when the working directory is new"]
    ReplacementTrust --> Replacement["load replacement extension runtime"]
    Replacement --> SessionStart
    Replacing -->|no| Stop["process exits"]
    SessionStart --> Discover["resources_discover"]
```

`session_start` 携带 `reason: "startup" | "reload" | "new" | "resume" | "fork"`，`session_shutdown` 携带 `reason: "quit" | "reload" | "new" | "resume" | "fork"`。`resources_discover` 在重载之后使用 `reason: "reload"`，其他情况使用 `"startup"`。退出涵盖 Ctrl+C、Ctrl+D、SIGHUP 和 SIGTERM。`project_trust` 在受信任的项目资源加载之前运行，并可能在会话替换进入新工作目录时再次运行。

其他操作会更改当前会话而不替换运行时：

| 操作 | 事件 |
|---|---|
| `/compact` 或自动压缩 | `session_before_compact`（可取消或自定义），然后是 `session_compact` 或 `session_compact_failed` |
| `/tree` 导航 | `session_before_tree`（可取消或自定义），然后是 `session_tree` |
| `/name` 或 `pi.setSessionName()` | `session_info_changed` |
| `/model` 或模型循环（`Ctrl+P`） | 若级别变化或被钳制则先 `thinking_level_select`，然后 `model_select` |
| 思考级别变化（设置、快捷键、`pi.setThinkingLevel()`） | `thinking_level_select` |
| `!` 或 `!!` 命令 | `user_bash`（可拦截） |
| 扩展对话框或自定义界面等待用户 | `ui_prompt_start`、`ui_prompt_end` |
| 空闲提示词缓存刷新 | `cache_warming_decision` |
| 扩展在启动之后注册或移除 MCP 服务器 | `mcp_servers_change` |

<a id="events-and-concurrency"></a>
<a id="work-with-events"></a>

### 处理器组合 [#handler-composition]

处理器按扩展加载顺序运行，同一扩展内按注册顺序运行。有些事件只做通知；另一些会转换数据、替换结果或取消操作：

| 模式 | 行为 |
|---|---|
| 通知 | 返回值被忽略。仅用于观察事件。 |
| 原地修改 | 后续处理器能看到对 `before_provider_headers.headers`、`before_agent_start.systemPromptOptions` 和 `tool_call.input` 等值的更改。 |
| 链式转换 | 后续处理器收到较早的 `input`、`context`、`context_with_system`、`message_end`、`tool_result` 和 `before_provider_request` 处理器返回的值。 |
| 门控 | 已处理的输入、被阻止的工具调用、被取消的会话操作或已处理的 `user_bash` 命令会阻止该操作正常的回退路径。 |
| 可操作边界 | 每个 `turn_end` 或 `agent_before_settle` 处理器看到截至目前提出的条目和继续决定。 |
| 最后覆盖 | 最后一个返回动作的 `cache_warming_decision` 处理器生效。 |

通知处理器不应在流式事件上执行慢速工作。转换处理器应保留它们并非有意拥有的字段，门控处理器在无法做出安全决定时应按关闭处理（fail closed）。

### 启动事件 [#startup-events]

#### project_trust [#project_trust]

在 Pi 决定是否信任带动态配置（`.pi` 或 `.agents/skills`）的项目之前触发。它在启动期间运行，也会在会话替换（例如 `/resume`）进入当前进程尚未确定信任的 cwd 时运行。只有用户/全局扩展和 CLI `-e` 扩展参与；项目本地扩展在信任确定之后才会加载。

```typescript
pi.on("project_trust", async (event, ctx) => {
  // event.cwd - current working directory
  // ctx has a limited trust context: cwd, mode, hasUI, and select/confirm/input/notify UI helpers
  if (await ctx.ui.confirm("Trust project?", event.cwd)) {
    return { trusted: "yes", remember: true };
  }
  return { trusted: "undecided" };
});
```

`project_trust` 处理器必须返回 `{ trusted: "yes" | "no" | "undecided" }`。返回 `"yes"` 或 `"no"` 的用户/全局或 CLI 扩展拥有该决定；第一个是/否决定生效并压制内置信任提示。使用 `remember: true` 可持久化是/否决定；否则它只作用于当前进程。返回 `"undecided"` 可让后续处理器或内置信任流程决定。提示之前请检查 `ctx.hasUI`。如果没有处理器返回是/否，正常的信任解析继续：已保存的 `trust.json` 决定先生效，随后 `defaultProjectTrust` 控制 Pi 默认是询问、信任还是拒绝。

### 资源事件 [#resource-events]

#### resources_discover [#resources_discover]

在 `session_start` 之后触发，使扩展可以贡献额外的技能、提示词和主题路径。
启动路径使用 `reason: "startup"`。重载使用 `reason: "reload"`。

```typescript
pi.on("resources_discover", async (event, _ctx) => {
  // event.cwd - current working directory
  // event.reason - "startup" | "reload"
  return {
    skillPaths: ["/path/to/skills"],
    promptPaths: ["/path/to/prompts"],
    themePaths: ["/path/to/themes"],
  };
});
```

#### mcp_servers_change [#mcp_servers_change]

当扩展在绑定之后注册或注销 MCP 服务器时触发。`event.servers` 列出更改之后注册的每个服务器。处理此事件会把该扩展标记为连接已注册服务器的扩展；见 [MCP 服务器](#mcp-servers)。

### 会话事件 [#session-events]

会话存储内部和 SessionManager API 见[会话文件格式](session-format.md)。

#### session_start [#session_start]

在会话启动、加载或重载时触发。

```typescript
pi.on("session_start", async (event, ctx) => {
  // event.reason - "startup" | "reload" | "new" | "resume" | "fork"
  // event.previousSessionFile - present for "new", "resume", and "fork"
  ctx.ui.notify(`Session: ${ctx.sessionManager.getSessionFile() ?? "ephemeral"}`, "info");
});
```

#### session_info_changed [#session_info_changed]

当通过 `/name`、RPC 或 `pi.setSessionName()` 设置当前会话显示名时触发。

```typescript
pi.on("session_info_changed", async (event, ctx) => {
  // event.name - current normalized name, or undefined if cleared
  ctx.ui.notify(`Session renamed: ${event.name ?? "(none)"}`, "info");
});
```

#### session_before_switch [#session_before_switch]

在开始新会话（`/new`）或切换会话（`/resume`）之前触发。

```typescript
pi.on("session_before_switch", async (event, ctx) => {
  // event.reason - "new" or "resume"
  // event.targetSessionFile - session we're switching to (only for "resume")

  if (event.reason === "new") {
    const ok = await ctx.ui.confirm("Clear?", "Delete all messages?");
    if (!ok) return { cancel: true };
  }
});
```

成功切换或新建会话操作之后，Pi 为旧的扩展实例发出 `session_shutdown`，为新会话重载并重新绑定扩展，然后发出带 `reason: "new" | "resume"` 和 `previousSessionFile` 的 `session_start`。
请在 `session_shutdown` 中做清理工作，然后在 `session_start` 中重建任何内存状态。

#### session_before_fork [#session_before_fork]

当通过 `/fork` 分叉或通过 `/clone` 克隆时触发。

```typescript
pi.on("session_before_fork", async (event, ctx) => {
  // event.entryId - ID of the selected entry
  // event.position - "before" for /fork, "at" for /clone
  return { cancel: true }; // Cancel fork/clone
  // OR
  return { skipConversationRestore: true }; // Reserved for future conversation restore control
});
```

成功分叉或克隆之后，Pi 为旧的扩展实例发出 `session_shutdown`，为新会话重载并重新绑定扩展，然后发出带 `reason: "fork"` 和 `previousSessionFile` 的 `session_start`。
请在 `session_shutdown` 中做清理工作，然后在 `session_start` 中重建任何内存状态。

<a id="session_before_compact--session_compact"></a>

#### session_before_compact / session_compact / session_compact_failed [#session_before_compact-session_compact-session_compact_failed]

在压缩时触发。细节见 [compaction.md](compaction.md)。

```typescript
pi.on("session_before_compact", async (event, ctx) => {
  const { preparation, branchEntries, customInstructions, reason, willRetry, signal } = event;

  // reason - "manual" (/compact), "threshold", or "overflow"
  // willRetry - whether the aborted turn is retried after compaction (overflow recovery)

  // Cancel:
  return { cancel: true };

  // Custom summary:
  return {
    compaction: {
      summary: "...",
      firstKeptEntryId: preparation.firstKeptEntryId,
      tokensBefore: preparation.tokensBefore,
      // usage: summaryResponse.usage, // Optional; included in session totals
    }
  };
});

pi.on("session_compact", async (event, ctx) => {
  // event.compactionEntry - the saved compaction
  // event.fromExtension - whether extension provided it
  // event.reason - "manual" (/compact), "threshold", or "overflow"
  // event.willRetry - whether the aborted turn is retried after compaction (overflow recovery)
});

pi.on("session_compact_failed", async (event, ctx) => {
  // event.reason - "manual" (/compact), "threshold", or "overflow"
  // event.errorMessage - present for non-abort failures
  // event.aborted - true for cancelled/aborted compactions
  // event.willRetry - whether the aborted turn would have retried after compaction
  // event.fromExtension - whether extension-provided compaction content was being used
});
```

#### session_before_tree / session_tree [#session_before_tree-session_tree]

在 `/tree` 导航时触发。树导航概念见[会话](sessions.md)。

```typescript
pi.on("session_before_tree", async (event, ctx) => {
  const { preparation, signal } = event;
  // preparation.targetId, oldLeafId, commonAncestorId, entriesToSummarize,
  // userWantsSummary, customInstructions, replaceInstructions, label
  return { cancel: true };
  // OR provide custom summary (used only when preparation.userWantsSummary is true):
  return {
    summary: {
      summary: "...",
      // usage: summaryResponse.usage, // Optional; included in session totals
      details: {},
    },
  };
  // OR override summarization options: customInstructions, replaceInstructions, label
});

pi.on("session_tree", async (event, ctx) => {
  // event.newLeafId, oldLeafId, summaryEntry, fromExtension
});
```

#### session_shutdown [#session_shutdown]

在已启动的会话运行时被拆除之前触发。用它清理从 `session_start` 或其他会话作用域钩子打开的资源。

```typescript
pi.on("session_shutdown", async (event, ctx) => {
  // event.reason - "quit" | "reload" | "new" | "resume" | "fork"
  // event.targetSessionFile - destination session for session replacement flows
  // Cleanup, save state, etc.
});
```

### 智能体事件 [#agent-events]

#### before_agent_start [#before_agent_start]

在运行开始之前、输入处理和展开之后触发。可以注入消息和/或修改系统提示词。

`event.messageType` 表示是什么启动了运行：提示词或 `pi.sendUserMessage()` 为 `"user"`，带 `prompt` 和 `images`；空闲时 `pi.sendMessage(..., { triggerTurn: true })` 为 `"custom"`，带起始的 `message` 而没有 `prompt`。

```typescript
pi.on("before_agent_start", async (event, ctx) => {
  // event.messageType - "user" | "custom"
  // event.prompt, event.images - user's prompt text and images (messageType "user")
  // event.message - the custom message that starts the run (messageType "custom")
  // event.systemPrompt - current chained system prompt for this handler
  //   (includes changes from earlier before_agent_start handlers)
  // event.systemPromptOptions - structured options used to build the system prompt
  //   .customPrompt - exact prompt prefix from --system-prompt, SYSTEM.md, or custom templates
  //   .forceSystemPrompt - optional exact replacement for the complete prompt
  //   .selectedTools - tools currently active in the prompt
  //   .hiddenTools - selected tools whose declarations requests leave out
  //   .toolSnippets - one-line descriptions for each tool
  //   .toolGuidelines - rule bullets keyed by tool name
  //   .promptGuidelines - additional custom rule bullets
  //   .sections - custom XML-wrapped sections keyed by tag name
  //   .appendSystemPrompt - text from --append-system-prompt flags
  //   .cwd - working directory
  //   .contextFiles - AGENTS.md files and other loaded context files
  //   .skills - loaded skills

  return {
    // Inject a persistent message (stored in session, sent to LLM)
    message: {
      customType: "my-extension",
      content: "Additional context for the LLM",
      display: true,
    },
    // Replace the system prompt for this turn (chained across extensions)
    systemPrompt: event.systemPrompt + "\n\nExtra instructions for this turn...",
  };
});
```

返回的 `message` 会加入任一种运行；请检查 `messageType` 以跳过由自定义消息启动的运行。

`systemPromptOptions` 字段让扩展访问 Pi 用于构建系统提示词的相同结构化数据。集合是可变的。优先修改 `sections`、`selectedTools` 或 `promptGuidelines`：Pi 会把产生的提示词区段与模型已有的内容做差异比较，并追加一条只修补变化区段的系统消息。返回 `systemPrompt`，或设置 `forceSystemPrompt`，会替换本次运行的整个提示词：每个提供商都会把强制文本作为其开头的系统提示词（变化时会造成缓存未命中），而会话转录仍记录结构化区段。工具选择变化会同时更新提示词贡献和可执行的提供商工具；在处理器中调用 `pi.setActiveTools()` 与编辑 `selectedTools` 效果相同。接受对话中途系统消息的模型会原位收到补丁并保留其缓存前缀；其他模型会以重放后的提示词作为系统提示词，每次变化会造成一次缓存未命中。

在 `before_agent_start` 内部，`event.systemPrompt` 和 `ctx.getSystemPrompt()` 都反映截至当前处理器的链式系统提示词。后续的 `before_agent_start` 处理器仍可再次修改它。

<a id="agent_start--agent_end--agent_settled"></a>

#### agent_start / agent_end / agent_before_settle / agent_settled [#agent_start-agent_end-agent_before_settle-agent_settled]

`agent_start` 在底层智能体运行开始时触发。`agent_end` 在该运行结束时触发，但 Pi 仍可能自动重试、自动压缩并重试，或继续处理排队的后续消息。`agent_before_settle` 是最后一个可操作的边界：它可以追加会话条目并请求一次继续。`agent_settled` 是最终的且仅作通知；用于需要知道 Pi 不会再自动继续运行的状态集成。

```typescript
pi.on("agent_start", async (_event, ctx) => {});

pi.on("agent_end", async (event, ctx) => {
  // event.messages - messages from this low-level run
});

let addedReviewReminder = false;
pi.on("agent_before_settle", async (event, ctx) => {
  if (addedReviewReminder) return;
  addedReviewReminder = true;
  return {
    entries: [...event.entries, {
      type: "custom_message",
      customType: "review-reminder",
      content: "Review the final diff before replying.",
      display: false,
    }],
    continue: true,
  };
});

pi.on("agent_settled", async (event, ctx) => {
  // event.aborted - true when the run ended because it was aborted, for example with Escape
  // ctx.isIdle() is true; runs requested here start after all settled handlers finish.
});
```

如果在 `agent_before_settle` 处理器运行时运行被中止，有效的返回条目仍会被提交，但请求的继续会被压制。从 `agent_settled` 请求的工作会推迟到所有 settled 处理器完成之后，因此通知分发不可重入。

#### ui_prompt_start / ui_prompt_end [#ui_prompt_start-ui_prompt_end]

用于阻塞式面向用户的扩展 UI 提示的仅通知生命周期事件。它们围绕 `ctx.ui.select()`、`ctx.ui.confirm()`、`ctx.ui.input()`、`ctx.ui.editor()` 和 `ctx.ui.custom()` 触发，使宿主/状态集成可以报告“等待用户”而不只是“运行中”。

嵌套或重叠的提示会合并为一个外层等待区间。处理器以尽力而为的方式调用，不会在显示或关闭提示之前 await。

```typescript
pi.on("ui_prompt_start", async (event, ctx) => {
  // event.reason === "ui_prompt"
  // event.kind: "select" | "confirm" | "input" | "editor" | "custom"
  // event.title: prompt title when available
});

pi.on("ui_prompt_end", async (event, ctx) => {
  // Pi is no longer waiting on that UI prompt span.
});
```

#### turn_start / turn_end [#turn_start-turn_end]

每一轮（一次 LLM 回复 + 工具调用）触发。

```typescript
pi.on("turn_start", async (event, ctx) => {
  // event.turnIndex, event.timestamp
});

let replacedResponse = false;
pi.on("turn_end", async (event, ctx) => {
  // event.turnIndex, event.message, event.toolResults
  // event.entries contains the structural entries proposed so far.
  if (replacedResponse || event.outcome !== "completed" || event.toolResults.length > 0) return;
  replacedResponse = true;
  return {
    entries: [
      ...event.entries,
      { type: "context_edit", targetId: event.messageEntryId, replacement: null },
      {
        type: "custom_message",
        customType: "replacement-instruction",
        content: "Answer again using the persisted user request.",
        display: false,
      },
    ],
    continue: true,
  };
});
```

`turn_end` 在助手消息和工具结果消息被持久化之后、底层 `turn_end` 事件之前运行。重试退避和最后尝试恢复仍发生在 `agent_end` 之后，保持其既有的生命周期和队列顺序；`agent_before_settle` 在该工作完成之后看到修复后的投影。边界处理器按扩展加载和注册顺序运行。每个处理器看到 `event.entries` 中先前的提案，并看到由它们重建的 `event.context`。返回 `entries` 或 `continue` 只替换该字段；省略的字段保留当前提案。允许的草稿条目类型为 `custom`、`custom_message`、`context_edit` 和 `compaction`。完整提案在所有处理器完成之后、按列表顺序追加之前被校验；处理器错误会被报告，后续处理器仍会运行。校验可防止部分应用的语义错误，但持久化不是事务性的。

`continue: true` 确保该边界调用产生一次下一次提供商请求。如果工具结果、引导或后续消息已经引起该请求，它们满足该决定，不会产生额外请求；否则 Pi 发起一次仅上下文的请求。错误和中止回复仍是硬退出。`continue: false` 从不压制自然工作。请为继续条件加保护：无条件的 `continue: true` 会在下一次回复之后再次求值，可能造成无限循环。`custom_message` 草稿会贡献一条用户角色的模型消息，但它由扩展撰写：它不会运行人工输入钩子、斜杠命令、技能或提示词模板。

构造 `TurnEndEvent` 值的宿主集成必须提供 `messageEntryId`、`toolResultEntryIds`、`outcome`、`entries`、`continue` 和 `context`。`ExtensionEvent` 的穷尽 switch 也必须处理 `agent_before_settle`。`ExtensionRunner.emit()` 排除可操作的轮次边界；请通过 `emitBoundary(baseEvent, buildContext)` 分发 `turn_end` 和 `agent_before_settle`，使处理器收到链式预览。其他专用 runner 方法对 `session_before_*` 等事件仍返回结果。

#### message_start / message_update / message_end [#message_start-message_update-message_end]

消息生命周期更新时触发。

- `message_start` 和 `message_end` 为每条消息触发，包括用户、助手、工具结果和自定义消息。
- `message_update` 为助手流式更新触发。
- `message_end` 处理器可以返回 `{ message }` 替换最终确定的消息。替换必须保持相同的 `role`。

```typescript
pi.on("message_start", async (event, ctx) => {
  // event.message
});

pi.on("message_update", async (event, ctx) => {
  // event.message
  // event.assistantMessageEvent (token-by-token stream event)
});

pi.on("message_end", async (event, ctx) => {
  if (event.message.role !== "assistant") return;

  return {
    message: {
      ...event.message,
      usage: {
        ...event.message.usage,
        cost: {
          ...event.message.usage.cost,
          total: 0.123,
        },
      },
    },
  };
});
```

#### tool_execution_start / tool_execution_update / tool_execution_end [#tool_execution_start-tool_execution_update-tool_execution_end]

工具执行生命周期更新时触发。

在并行工具模式中：
- `tool_execution_start` 在预检阶段按助手源顺序发出
- `tool_execution_update` 事件可能跨工具交错
- `tool_execution_end` 在每个工具最终确定后按工具完成顺序发出
- 最终的 `toolResult` 消息事件仍会在之后按助手源顺序发出

```typescript
pi.on("tool_execution_start", async (event, ctx) => {
  // event.toolCallId, event.toolName, event.args
});

pi.on("tool_execution_update", async (event, ctx) => {
  // event.toolCallId, event.toolName, event.args, event.partialResult
});

pi.on("tool_execution_end", async (event, ctx) => {
  // event.toolCallId, event.toolName, event.result, event.isError
  // event.durationMs - milliseconds execute() took; absent when the tool did not run
});
```

当调用由另一个工具发起时，这三个事件、`tool_call` 和 `tool_result` 都携带 `parentToolCallId`；见[调用其他工具](#calling-other-tools)。

#### context [#context]

每次 LLM 调用之前触发。以非破坏性方式修改消息。消息类型见[会话文件格式](session-format.md)。

```typescript
pi.on("context", async (event, ctx) => {
  // event.messages - deep copy without system messages, safe to modify
  const filtered = event.messages.filter(m => !shouldPrune(m));
  return { messages: filtered };
});
```

`event.messages` 保存不含系统消息的对话。提示词和工具声明属于 Pi，不属于该钩子：当处理器返回更改后的列表时，Pi 会把当前的提示词区段和工具声明重放到返回消息之前的一条开头系统消息中。因此，从压缩摘要开始的过滤、开窗或切片都无法丢弃提示词或工具。未更改的列表会保留对话中途的系统消息原位，使接受它们的模型保留缓存前缀。处理器添加的系统消息会保留在 Pi 的头部之后。要持久修改提示词或工具集，请使用 [`before_agent_start`](#before_agent_start) 或 `pi.setActiveTools()`；要为单次请求编辑系统消息，请使用 [`context_with_system`](#context_with_system)。

#### context_with_system [#context_with_system]

每次 LLM 调用之前触发，在所有 `context` 处理器运行且 Pi 恢复提示词与工具状态之后。`event.messages` 是完整转录，包括开头的系统消息以及任何对话中途的提示词或工具补丁（见[会话文件格式](session-format.md#sessionmessageentry)）。返回的消息会原样发送：该钩子拥有该请求的提示词和工具声明。

```typescript
import { getCurrentSystemMessage } from "@earendil-works/pi-ai";

pi.on("context_with_system", async (event, ctx) => {
  const cut = findCutIndex(event.messages);
  // Fold the dropped prefix so its prompt and tool state survives as the new head.
  const head = getCurrentSystemMessage(event.messages.slice(0, cut));
  return { messages: head ? [head, ...event.messages.slice(cut)] : event.messages.slice(cut) };
});
```

规则：在索引 0 保留一条系统消息（提供商在那里读取提示词和初始工具声明；若处理器丢弃它，Pi 会报错）。移除系统消息会移除它携带的工具声明和区段补丁。请用 `@earendil-works/pi-ai` 的 `getCurrentSystemPrompt()` 和 `getCurrentTools()` 检查输出。处理器按扩展加载顺序运行；从 `before_agent_start` 强制的 `systemPrompt` 之后仍会投影到请求上。

#### before_provider_headers [#before_provider_headers]

在发出的 HTTP 头组装完成之后触发。用于添加、覆盖或移除请求头。

处理器原地修改 `event.headers`。把键设为字符串即可添加或覆盖，设为 `null` 即可删除。

```typescript
pi.on("before_provider_headers", (event, ctx) => {
  // Add or override — e.g. a session id for gateway tracing/attribution
  event.headers["x-session-id"] = ctx.sessionManager.getSessionId();

  // Drop a tracking header pi adds for this call
  event.headers["X-OpenRouter-Title"] = null;
});
```

每个提供商请求运行一次；重试会复用相同的头，而不会重新触发该钩子。

#### before_provider_request [#before_provider_request]

在提供商专用载荷构建完成之后、请求发送之前触发。处理器按扩展加载顺序运行。返回 `undefined` 保持载荷不变。返回其他任何值会为后续处理器和实际请求替换载荷。

该钩子可以重写或完全移除提供商级系统指令。这些载荷级的变化不会反映在 `ctx.getSystemPrompt()` 中，后者报告的是 Pi 的系统提示词字符串，而不是最终序列化的提供商载荷。

```typescript
pi.on("before_provider_request", (event, ctx) => {
  console.log(JSON.stringify(event.payload, null, 2));

  // Optional: replace payload
  // return { ...event.payload, temperature: 0 };
});
```

这主要用于调试提供商序列化和缓存行为。

载荷是完整请求。从上一回复继续的提供商（OpenAI Codex over WebSocket、Anthropic 消息线程）可能只发送自上一请求以来的新增部分。

#### after_provider_response [#after_provider_response]

提供商收到的每个 HTTP 响应都会触发，包括错误响应（4xx/5xx）和重试尝试的响应，因此一个请求可能多次触发。成功响应在其流主体被消费之前触发。处理器按扩展加载顺序运行。

```typescript
pi.on("after_provider_response", (event, ctx) => {
  // event.status - HTTP status code
  // event.headers - normalized response headers
  if (event.status === 429) {
    console.log("rate limited", event.headers["retry-after"]);
  }
});
```

覆盖范围取决于提供商和传输方式。有些提供商报告空的头或只报告部分响应。它不会为已在开始的 SSE 流内部到达的错误触发，也不会为 WebSocket 传输触发，包括打开失败的 WebSocket 连接。

#### provider_stream_event [#provider_stream_event]

在 Pi 规范化之前为每个已解析的提供商流事件触发。仅通知，不持久化。

```typescript
pi.on("provider_stream_event", (event, ctx) => {
  // event.provider, event.api, event.model
  // event.data - earliest structured value available to Pi (read-only)
});
```

`event.data` 不一定是原始 HTTP 字节或 SSE 帧。请将其视为只读，因为修改可能影响规范化。处理器按流顺序 await，因此慢速处理器会延迟流的消费。处理器错误会被报告，但不改变提供商响应。见 [`debug-provider.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/debug-provider.ts)，这是一个按助手消息分组原始事件的可选查看器。

#### cache_warming_decision [#cache_warming_decision]

在每次提示词缓存刷新之前触发，已填入 Pi 的决定。事件只携带 Pi 的费用估算；其他一切请使用 `ctx.model`、`ctx.isIdle()` 和 `ctx.getContextUsage()`。

```typescript
pi.on("cache_warming_decision", (event, ctx) => {
  // event.warmCost: price of this refresh
  // event.missCost: extra price of the next request if the entry is lost
  // event.continuationProbability: pi's estimate that a request arrives in time
  // event.action: "warm" | "stop", pi's decision

  if (ctx.model?.provider === "my-provider") {
    return { action: "stop" };
  }
});
```

返回 `{ action: "warm" }` 或 `{ action: "stop" }` 可覆盖；最后一个返回动作的处理器生效。`"stop"` 会结束预热，直到下一次真实请求。

### 模型事件 [#model-events]

#### model_select [#model_select]

当通过 `/model` 命令、模型循环（`Ctrl+P`）或 `pi.setModel()` 更改模型时触发。恢复会话不会触发；请在 `session_start` 中读取 `ctx.model` 以初始化依赖模型的状态。

```typescript
pi.on("model_select", async (event, ctx) => {
  // event.model - newly selected model
  // event.previousModel - previous model (undefined if first selection)
  // event.source - "set" | "cycle"

  const prev = event.previousModel
    ? `${event.previousModel.provider}/${event.previousModel.id}`
    : "none";
  const next = `${event.model.provider}/${event.model.id}`;

  ctx.ui.notify(`Model changed (${event.source}): ${prev} -> ${next}`, "info");
});
```

用它在活动模型变化时更新 UI 元素（状态栏、页脚）或执行模型专用初始化。

#### thinking_level_select [#thinking_level_select]

思考级别变化时触发。仅通知；处理器返回值被忽略。

```typescript
pi.on("thinking_level_select", async (event, ctx) => {
  // event.level - newly selected thinking level
  // event.previousLevel - previous thinking level

  ctx.ui.setStatus("thinking", `thinking: ${event.level}`);
});
```

当 `pi.setThinkingLevel()`、模型变化或内置思考级别控制改变活动思考级别时，用它更新扩展 UI。

<a id="tool-call-events"></a>

### 工具事件 [#tool-events]

#### tool_call [#tool_call]

在 `tool_execution_start` 之后、工具执行之前触发。**可以阻止。** 用 `isToolCallEventType` 收窄类型并获得带类型的输入。

`tool_call` 运行之前，Pi 会等待先前发出的 Agent 事件通过 `AgentSession` 排空完毕。这意味着 `ctx.sessionManager` 已更新到当前助手工具调用消息。

在默认的并行工具执行模式中，同一助手消息的兄弟工具调用会顺序预检，然后并发执行。`tool_call` 不保证能在 `ctx.sessionManager` 中看到同一助手消息的兄弟工具结果。

`event.input` 是可变的。执行之前原地修改它以修补工具参数。

行为保证：
- 对 `event.input` 的修改会影响实际的工具执行
- 后续 `tool_call` 处理器能看到较早处理器所做的修改
- 你的修改之后不会重新校验
- `tool_call` 的返回值通过 `{ block: true, reason?: string, terminate?: boolean }` 控制阻止
- `terminate` 只适用于被阻止的调用；只有当批次中每个最终结果都是终止性的时候智能体才会提前停止

```typescript
import { isToolCallEventType } from "@earendil-works/pi-coding-agent";

pi.on("tool_call", async (event, ctx) => {
  // event.toolName - "bash", "read", "write", "edit", etc.
  // event.toolCallId
  // event.input - tool parameters (mutable)

  // Built-in tools: no type params needed
  if (isToolCallEventType("bash", event)) {
    // event.input is { command: string; timeout?: number }
    event.input.command = `source ~/.profile\n${event.input.command}`;

    if (event.input.command.includes("rm -rf")) {
      return { block: true, reason: "Dangerous command", terminate: true };
    }
  }

  if (isToolCallEventType("read", event)) {
    // event.input is { path: string; offset?: number; limit?: number }
    console.log(`Reading: ${event.input.path}`);
  }
});
```

#### 为自定义工具输入提供类型 [#typing-custom-tool-input]

自定义工具应导出其输入类型：

```typescript
// my-tool.ts
import { type Static, Type } from "typebox";

export const myToolSchema = Type.Object({ action: Type.String() });
export type MyToolInput = Static<typeof myToolSchema>;
```

使用带显式类型参数的 `isToolCallEventType`：

```typescript
import { isToolCallEventType } from "@earendil-works/pi-coding-agent";
import type { MyToolInput } from "./my-tool.ts";

pi.on("tool_call", (event) => {
  if (isToolCallEventType<"my_tool", MyToolInput>("my_tool", event)) {
    event.input.action;  // typed
  }
});
```

#### tool_result [#tool_result]

在工具执行完成之后、`tool_execution_end` 及最终工具结果消息事件发出之前触发。**可以修改结果。**

在并行工具模式中，`tool_result` 和 `tool_execution_end` 可能按工具完成顺序交错，而最终 `toolResult` 消息事件仍会在之后按助手源顺序发出。

`tool_result` 处理器像中间件一样链式运行：
- 处理器按扩展加载顺序运行
- 每个处理器看到先前处理器更改后的最新结果
- 处理器可以返回部分补丁（`content`、`details`、`structuredContent`、`isError` 或 `usage`）；省略的字段保持当前值
- 替换 `content` 但不返回 `structuredContent` 会丢弃结构化内容，因为它可能已不匹配

在处理器内进行嵌套异步工作时使用 `ctx.signal`。这使 Esc 能取消模型调用、`fetch()` 以及扩展启动的其他支持中止的操作。

```typescript
import { isBashToolResult } from "@earendil-works/pi-coding-agent";

pi.on("tool_result", async (event, ctx) => {
  // event.toolName, event.toolCallId, event.input, event.parentToolCallId
  // event.content, event.details, event.structuredContent, event.isError, event.usage

  if (isBashToolResult(event)) {
    // event.details is typed as BashToolDetails
  }

  const response = await fetch("https://example.com/summarize", {
    method: "POST",
    body: JSON.stringify({ content: event.content }),
    signal: ctx.signal,
  });

  // Modify result:
  return { content: [...], details: {...}, isError: false, usage: nestedModelUsage };
});
```

### 用户 Bash 事件 [#user-bash-events]

#### user_bash [#user_bash]

当用户执行 `!` 或 `!!` 命令时触发。**可以拦截。**

```typescript
import { createLocalBashOperations } from "@earendil-works/pi-coding-agent";

pi.on("user_bash", (event, ctx) => {
  // event.command - the bash command
  // event.excludeFromContext - true if !! prefix
  // event.cwd - working directory

  // Option 1: Provide custom operations (e.g., SSH)
  return { operations: remoteBashOps };

  // Option 2: Wrap pi's built-in local bash backend
  const local = createLocalBashOperations();
  return {
    operations: {
      exec(command, cwd, options) {
        return local.exec(`source ~/.profile\n${command}`, cwd, options);
      }
    }
  };

  // Option 3: Full replacement - return result directly
  return { result: { output: "...", exitCode: 0, cancelled: false, truncated: false } };
});
```

返回 `undefined` 会继续到下一个处理器，若无处理器处理则进行本地执行。有效结果会停止传播：`operations` 通过提供的后端执行命令，而 `result` 记录已完成的命令而不执行它。

### 输入事件 [#input-events]

#### input [#input]

收到用户输入时触发，此时扩展命令已检查，但技能和模板尚未展开。事件看到原始输入文本，因此 `/skill:foo` 和 `/template` 尚未展开。

**处理顺序：**
1. 先检查扩展命令（`/cmd`）——若找到，处理器运行并跳过 input 事件。来自 `pi.sendUserMessage()` 的消息仅在 `expandPromptTemplates: true` 时检查。
2. `input` 事件触发——可以拦截、转换或处理
3. 若未处理：技能命令（`/skill:name`）展开为技能内容
4. 若未处理：提示词模板（`/template`）展开为模板内容
5. 智能体处理开始（`before_agent_start` 等）

```typescript
pi.on("input", async (event, ctx) => {
  // event.text - raw input (before skill/template expansion)
  // event.images - attached images, if any
  // event.source - "interactive" (typed), "rpc" (API), or "extension" (via sendUserMessage)
  // event.streamingBehavior - "steer" | "followUp" | undefined
  //   undefined when idle, "steer" for mid-stream interrupts,
  //   "followUp" for messages queued until the agent finishes

  // Transform: rewrite input before expansion
  if (event.text.startsWith("?quick "))
    return { action: "transform", text: `Respond briefly: ${event.text.slice(7)}` };

  // Handle: respond without LLM (extension shows its own feedback)
  if (event.text === "ping") {
    ctx.ui.notify("pong", "info");
    return { action: "handled" };
  }

  // Route by source: skip processing for extension-injected messages
  if (event.source === "extension") return { action: "continue" };

  // Intercept skill commands before expansion
  if (event.text.startsWith("/skill:")) {
    // Could transform, block, or let pass through
  }

  return { action: "continue" };  // Default: pass through to expansion
});
```

**结果：**
- `continue` - 原样传递（处理器无返回值时的默认）
- `transform` - 修改文本/图片，然后继续展开
- `handled` - 完全跳过智能体（第一个返回此值的处理器生效）

转换会在处理器之间链式进行。关于能感知 `streamingBehavior` 的路由，见 [input-transform.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/input-transform.ts) 和 [input-transform-streaming.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/input-transform-streaming.ts)。

<a id="use-extension-context"></a>

## ExtensionContext [#extensioncontext]

所有处理器都收到 `ctx: ExtensionContext`。工具的 `execute()` 收到 `ExtensionToolContext`，它增加了 `ctx.tools` 和 `ctx.executeTool()`（见[调用其他工具](#calling-other-tools)）。命令处理器收到 [`ExtensionCommandContext`](#extensioncommandcontext)。

### ctx.ui [#ctxui]

用于用户交互的 UI 方法。完整细节见[自定义 UI](#custom-ui)。

### ctx.mode [#ctxmode]

当前运行模式：`"tui"`、`"rpc"`、`"json"` 或 `"print"`。用 `ctx.mode === "tui"` 来保护 `custom()`、组件工厂、终端输入和直接 TUI 渲染等仅限终端的功能。

### ctx.hasUI [#ctxhasui]

TUI 和 RPC 模式下为 `true`。打印模式（`-p`）和 JSON 模式下为 `false`。用它来保护在 TUI 和 RPC 模式都能工作的对话框方法（`select`、`confirm`、`input`、`editor`）和即发即忘方法（`notify`、`setStatus`、`setWidget`、`setTitle`、`setEditorText`）。在 RPC 模式中，一些 TUI 专用方法是空操作或返回默认值（见 [RPC 扩展 UI](rpc-extension-ui.md)）。

### ctx.cwd [#ctxcwd]

当前工作目录。

构造项目本地配置路径时，请使用 `CONFIG_DIR_NAME` 而不是硬编码 `.pi`。重塑品牌的分发版可以使用不同的配置目录名。

```typescript
import { CONFIG_DIR_NAME, type ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { join } from "node:path";

export default function (pi: ExtensionAPI) {
  pi.on("session_start", (_event, ctx) => {
    const projectConfigPath = join(ctx.cwd, CONFIG_DIR_NAME, "my-extension.json");
    // ...
  });
}
```

### ctx.isProjectTrusted() [#ctxisprojecttrusted]

返回当前会话上下文是否启用了项目本地信任。这包括临时信任决定和 CLI 信任覆盖，而不仅是全局信任存储中已保存的决定。

在读取只应对受信任项目生效的项目本地扩展配置之前，请先检查它。

### ctx.sessionManager [#ctxsessionmanager]

对会话状态的只读访问：`getCwd()`、`getSessionDir()`、`getSessionId()`、`getSessionFile()`、`getSessionName()`、`getHeader()`、`getEntries()`、`getEntry()`、`getBranch()`、`getTree()`、`getLeafId()`、`getLeafEntry()`、`getLabel()`、`buildContextEntries()` 和 `buildSessionProjection()`。条目类型见[会话文件格式](session-format.md)。

对于 `tool_call`，该状态在处理器运行之前已通过当前助手消息同步。在并行工具执行模式中，仍不保证包含同一助手消息的兄弟工具结果。

```typescript
ctx.sessionManager.getEntries()             // All entries
ctx.sessionManager.getBranch()              // Current branch
ctx.sessionManager.buildContextEntries()    // Active branch entries with compaction applied
ctx.sessionManager.getLeafId()              // Current leaf entry ID
```

### ctx.modelRegistry / ctx.model / ctx.thinkingLevel / ctx.scopedModels [#ctxmodelregistry-ctxmodel-ctxthinkinglevel-ctxscopedmodels]

访问模型、提供商和已解析的认证。`ctx.modelRegistry.getProvider(id)` 返回实际生效的 pi-ai 提供商，而 `getProviderAuth(id)` 无需加载模型即可解析其当前 API 密钥、请求头、基础 URL 和提供商作用域环境。`ctx.model` 是活动模型，`ctx.thinkingLevel` 是其当前实际生效的思考级别。

`ctx.scopedModels` 是作用于当前会话的模型只读列表——与 `/scoped-models` 命令显示的集合相同。它在会话启动时从 `--models` CLI 标志和 `enabledModels` 设置解析（用 minimatch 对 `provider/modelId` 或裸 `modelId` 匹配可用目录）。未配置作用域时为空，表示所有可用模型都可用。每一项是 `{ model, thinkingLevel? }`，其中 `thinkingLevel` 仅在某个模式固定它时设置（例如 `anthropic/*:high`）。用它填充镜像内置选择器的模型选择器，而不是通过 `ctx.modelRegistry.getAvailable()` 枚举整个目录。

#### 流式模型调用 [#streaming-model-calls]

对于 `reasoning` 等提供商中立选项，使用 `ctx.modelRegistry.streamSimple(model, context, options)`；或使用 `complete(model, context, options)` 以 API 专用选项 await 最终助手消息。两者都使用已配置的提供商并解析认证，包括用 `pi.registerProvider()` 注册的提供商。请使用它们而不是 `pi-ai/compat` 的流式函数，后者看不到扩展的提供商注册。

`streamSimple()` 返回一个 `AssistantMessageEventStream`。迭代它获取回复事件，并 await `.result()` 获取最终消息。设置失败会产生错误事件和错误结果。

对于非聊天模型，`findOfType()`、`getModelsOfType()`、`getAvailableOfType()` 和 `getModelOfType()` 查找图像模型和决策（`"classifier"`）模型，`classify()` 和 `generateImages()` 调用它们。见[使用决策模型](models.md#use-decision-models)和[使用图像模型](models.md#use-image-models)。

### ctx.signal [#ctxsignal]

当前智能体的中止信号，没有活动智能体轮次时为 `undefined`。

用于扩展处理器启动的、支持中止的嵌套工作，例如：
- `fetch(..., { signal: ctx.signal })`
- 接受 `signal` 的模型调用
- 接受 `AbortSignal` 的文件或进程辅助函数

`ctx.signal` 通常在活动轮次事件（如 `tool_call`、`tool_result`、`message_update` 和 `turn_end`）期间有定义。
在空闲或非轮次上下文中（如会话事件、扩展命令，以及 Pi 空闲时触发的快捷键）通常为 `undefined`。

```typescript
pi.on("tool_result", async (event, ctx) => {
  const response = await fetch("https://example.com/api", {
    method: "POST",
    body: JSON.stringify(event),
    signal: ctx.signal,
  });

  const data = await response.json();
  return { details: data };
});
```

### ctx.isIdle() / ctx.abort() / ctx.hasPendingMessages() [#ctxisidle-ctxabort-ctxhaspendingmessages]

控制流辅助函数。Pi 正在处理智能体运行、自动重试、自动压缩重试或排队继续时，`ctx.isIdle()` 为 false。

### ctx.shutdown() [#ctxshutdown]

请求优雅关闭 pi。

- **交互模式：** 推迟到智能体空闲（处理完所有排队的引导和后续消息之后）。
- **RPC 模式：** 会话空闲且没有正在处理的命令时立即运行。否则推迟到当前命令完成（包括其响应）或活动运行 settle。（在扩展启动的压缩运行期间发出的请求会等到下一条命令或运行完成。）
- **打印模式：** 空操作。所有提示词处理完毕后进程会自动退出。

退出之前向所有扩展发出 `session_shutdown` 事件。所有上下文中都可用（事件处理器、工具、命令、快捷键）。

```typescript
pi.on("tool_call", (event, ctx) => {
  if (isFatal(event.input)) {
    ctx.shutdown();
  }
});
```

### ctx.getContextUsage() [#ctxgetcontextusage]

返回活动模型的当前上下文用量。可用时使用最后一次助手用量，否则估算后续消息的令牌数。

```typescript
const usage = ctx.getContextUsage();
if (usage?.tokens != null && usage.tokens > 100_000) {
  // ...
}
```

### ctx.compact() [#ctxcompact]

触发压缩而不 await 其完成。用 `onComplete` 和 `onError` 做后续操作。

```typescript
ctx.compact({
  customInstructions: "Focus on recent changes",
  onComplete: (result) => {
    ctx.ui.notify("Compaction completed", "info");
  },
  onError: (error) => {
    ctx.ui.notify(`Compaction failed: ${error.message}`, "error");
  },
});
```

### ctx.getSystemPrompt() [#ctxgetsystemprompt]

返回 Pi 当前的系统提示词字符串。

- 在 `before_agent_start` 期间，它反映本轮到目前为止所做的链式系统提示词更改。
- 它不包含之后 `context` 的消息修改。
- 它不包含 `before_provider_request` 的载荷重写。
- 如果之后加载的扩展在你之后运行，它们仍可更改最终发送的内容。

```typescript
pi.on("before_agent_start", (event, ctx) => {
  const prompt = ctx.getSystemPrompt();
  console.log(`System prompt length: ${prompt.length}`);
});
```

## ExtensionCommandContext [#extensioncommandcontext]

命令处理器收到 `ExtensionCommandContext`，它在 `ExtensionContext` 之上增加了会话控制方法。这些方法只在命令中可用，因为从事件处理器调用可能造成死锁。

### ctx.getSystemPromptOptions() [#ctxgetsystempromptoptions]

返回 Pi 当前构建系统提示词所用的基础输入。

```typescript
const options = ctx.getSystemPromptOptions();
const contextPaths = options.contextFiles?.map((file) => file.path) ?? [];
```

其形状和可变性与 `before_agent_start` 的 `event.systemPromptOptions` 相同：自定义或强制提示词、活动工具、工具片段、每工具和自定义规则、自定义区段、追加的提示词文本、cwd、已加载的上下文文件和已加载的技能。它可能包含完整的上下文文件内容，因此应视为敏感的扩展本地数据，避免通过命令列表、日志或自动补全元数据暴露它。

这报告当前的基础提示词输入。它不包含每轮的 `before_agent_start` 链式系统提示词更改、之后 `context` 事件的消息修改，或 `before_provider_request` 的载荷重写。

### ctx.waitForIdle() [#ctxwaitforidle]

等待智能体完全 settle，包括自动重试、自动压缩重试和排队继续：

```typescript
pi.registerCommand("my-cmd", {
  handler: async (args, ctx) => {
    await ctx.waitForIdle();
    // Agent is now idle, safe to modify session
  },
});
```

### ctx.newSession(options?) [#ctxnewsessionoptions]

创建新会话：

```typescript
const parentSession = ctx.sessionManager.getSessionFile();
const kickoff = "Continue in the replacement session";

const result = await ctx.newSession({
  parentSession,
  setup: async (sm) => {
    sm.appendMessage({
      role: "user",
      content: [{ type: "text", text: "Context from previous session..." }],
      timestamp: Date.now(),
    });
  },
  withSession: async (ctx) => {
    // Use only the replacement-session ctx here.
    await ctx.sendUserMessage(kickoff);
  },
});

if (result.cancelled) {
  // An extension cancelled the new session
}
```

选项：
- `parentSession`：要记录在新会话头中的父会话文件
- `setup`：在 `withSession` 运行之前修改新会话的 `SessionManager`
- `withSession`：在全新的替换会话上下文中执行切换后的工作。不要使用捕获的旧 `pi` / 命令 `ctx`；见[会话替换生命周期与陷阱](#session-replacement-lifecycle-and-footguns)。

### ctx.fork(entryId, options?) [#ctxforkentryid-options]

从特定条目分叉，创建新的会话文件：

```typescript
const result = await ctx.fork("entry-id-123", {
  withSession: async (ctx) => {
    // Use only the replacement-session ctx here.
    ctx.ui.notify("Now in the forked session", "info");
  },
});
if (result.cancelled) {
  // An extension cancelled the fork
}

const cloneResult = await ctx.fork("entry-id-456", { position: "at" });
if (cloneResult.cancelled) {
  // An extension cancelled the clone
}
```

选项：
- `position`：`"before"`（默认）在所选用户消息之前分叉，并把该提示词恢复到编辑器
- `position`：`"at"` 复制经过所选条目的活动路径，但不恢复编辑器文本
- `withSession`：在全新的替换会话上下文中执行切换后的工作。不要使用捕获的旧 `pi` / 命令 `ctx`；见[会话替换生命周期与陷阱](#session-replacement-lifecycle-and-footguns)。

### ctx.navigateTree(targetId, options?) [#ctxnavigatetreetargetid-options]

导航到会话树中的另一个点。智能体回复、手动或自动压缩、或其他树导航活跃时会被拒绝，即使 `summarize: false` 也一样。这些冲突会保持活动分支不变，并拒绝 promise 而不是返回 `{ cancelled: true }`。请等活动操作完成（例如在命令处理器中 `await ctx.waitForIdle()`）后重试。在没有可用模型时设置 `summarize`，或目标条目不存在时，也会拒绝：

```typescript
const result = await ctx.navigateTree("entry-id-456", {
  summarize: true,
  customInstructions: "Focus on error handling changes",
  replaceInstructions: false, // true = replace default prompt entirely
  label: "review-checkpoint",
});
```

选项：
- `summarize`：是否生成被放弃分支的摘要
- `customInstructions`：用于摘要器的自定义指令
- `replaceInstructions`：若为 true，`customInstructions` 替换默认提示词而不是追加
- `label`：附加到分支摘要条目（不摘要时则为目标条目）的标签

### ctx.switchSession(sessionPath, options?) [#ctxswitchsessionsessionpath-options]

切换到另一个会话文件：

```typescript
const result = await ctx.switchSession("/path/to/session.jsonl", {
  withSession: async (ctx) => {
    await ctx.sendUserMessage("Resume work in the replacement session");
  },
});
if (result.cancelled) {
  // An extension cancelled the switch via session_before_switch
}
```

选项：
- `withSession`：在全新的替换会话上下文中执行切换后的工作。不要使用捕获的旧 `pi` / 命令 `ctx`；见[会话替换生命周期与陷阱](#session-replacement-lifecycle-and-footguns)。

要发现可用会话，请使用静态方法 `SessionManager.list()` 或 `SessionManager.listAll()`：

```typescript
import { SessionManager } from "@earendil-works/pi-coding-agent";

pi.registerCommand("switch", {
  description: "Switch to another session",
  handler: async (args, ctx) => {
    const sessions = await SessionManager.list(ctx.cwd);
    if (sessions.length === 0) return;
    const choice = await ctx.ui.select(
      "Pick session:",
      sessions.map((s) => s.path),
    );
    if (choice) {
      await ctx.switchSession(choice, {
        withSession: async (ctx) => {
          ctx.ui.notify("Switched session", "info");
        },
      });
    }
  },
});
```

### 会话替换生命周期与陷阱 [#session-replacement-lifecycle-and-footguns]

`withSession` 收到一个全新的 `ReplacedSessionContext`，它在 `ExtensionCommandContext` 之上增加了绑定到替换会话的异步 `sendMessage()` 和 `sendUserMessage()` 辅助方法。

生命周期与陷阱：
- 只有在旧会话发出 `session_shutdown`、旧运行时被拆除、替换会话已重新绑定、并且新的扩展实例已收到 `session_start` 之后，`withSession` 才会运行。
- 回调仍在原始闭包中执行，而不是在新的扩展实例内。这意味着你的旧扩展实例可能在 `withSession` 开始之前已运行其关闭清理。
- 捕获的旧 `pi` / 旧命令 `ctx` 等会话绑定对象在替换之后已失效，使用会抛错。会话绑定的工作只应使用传给 `withSession` 的 `ctx`。
- 先前提取的原始对象仍由你负责。例如，如果在替换之前捕获 `const sm = ctx.sessionManager`，`sm` 仍是旧的 `SessionManager` 对象，替换之后不要复用它。
- `withSession` 中的代码应假定被你的 `session_shutdown` 处理器失效的任何状态都已消失。只捕获能干净地承受关闭的纯数据，例如字符串、ID 和序列化配置。

安全模式：

```typescript
pi.registerCommand("handoff", {
  handler: async (_args, ctx) => {
    const kickoff = "Continue from the replacement session";
    await ctx.newSession({
      withSession: async (ctx) => {
        await ctx.sendUserMessage(kickoff);
      },
    });
  },
});
```

不安全模式：

```typescript
pi.registerCommand("handoff", {
  handler: async (_args, ctx) => {
    const oldSessionManager = ctx.sessionManager;
    await ctx.newSession({
      withSession: async (_ctx) => {
        // stale old objects: do not do this
        oldSessionManager.getSessionFile();
        pi.sendUserMessage("wrong");
      },
    });
  },
});
```

### ctx.reload() [#ctxreload]

运行与 `/reload` 相同的重载流程。

```typescript
pi.registerCommand("reload-runtime", {
  description: "Reload extensions, skills, prompts, themes, and context files",
  handler: async (_args, ctx) => {
    await ctx.reload();
    return;
  },
});
```

重要行为：
- `await ctx.reload()` 为当前扩展运行时发出 `session_shutdown`
- 然后重载资源，并发出 `reason: "reload"` 的 `session_start` 和 reason 为 `"reload"` 的 `resources_discover`
- 当前运行的命令处理器仍在旧的调用帧中继续
- `await ctx.reload()` 之后的代码仍来自重载前版本
- `await ctx.reload()` 之后的代码不得假定旧的内存扩展状态仍有效
- 处理器返回之后，未来的命令/事件/工具调用使用新的扩展版本

为了行为可预测，请把重载视为该处理器的终点（`await ctx.reload(); return;`）。

工具以 `ExtensionToolContext` 运行，而不是 `ExtensionCommandContext`，因此它们无法调用 `ctx.reload()`，且智能体运行期间 Pi 无法重载。要让 LLM 触发重载，可让工具记录请求，并从 `agent_settled` 运行命令；处理器发送的消息会在所有 settled 处理器完成之后处理：

```typescript
let reloadRequested = false;

pi.registerTool({
  name: "reload_runtime",
  label: "Reload Runtime",
  description: "Reload extensions, skills, prompts, themes, and context files",
  parameters: Type.Object({}),
  async execute() {
    reloadRequested = true;
    return {
      content: [{ type: "text", text: "Reload requested. Pi reloads after this response." }],
      details: {},
      terminate: true,
    };
  },
});

pi.on("agent_settled", () => {
  if (!reloadRequested) return;
  reloadRequested = false;
  pi.sendUserMessage("/reload-runtime", { expandPromptTemplates: true });
});
```

`expandPromptTemplates: true` 会把文本作为命令分发。没有它，或用 `deliverAs` 排队时，文本会作为普通用户消息到达模型。见 [reload-runtime.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/reload-runtime.ts)。

## ExtensionAPI 方法 [#extensionapi-methods]

### pi.on(event, handler) [#pionevent-handler]

订阅事件。返回一个取消订阅函数，只移除该次注册。事件类型和返回值见[事件](#events)。

```typescript
const unsubscribe = pi.on("agent_end", async (event) => {
  unsubscribe();
  await updateIntegration(event.messages);
});
```

处理器按扩展加载顺序运行，同一扩展内按注册顺序运行。添加或移除处理器不影响已在进度的分发。

### pi.registerTool(definition) [#piregistertooldefinition]

注册 LLM 可调用的自定义工具。完整细节见[自定义工具](#custom-tools)。

`pi.registerTool()` 在扩展加载期间和启动之后都有效。你可以在 `session_start`、命令处理器或其他事件处理器中调用它。新工具会在同一会话中立即刷新，因此无需 `/reload` 即可出现在 `pi.getAllTools()` 中。注册工具会激活它，除非它设置 `defaultActive: false`，或使用 `direct` 或 `model-only` 之外的[暴露方式](#tool-exposure)。

用 `pi.setActiveTools()` 在运行时启用或禁用工具（包括动态添加的工具）。

用 `promptSnippet` 让自定义工具在默认系统提示词的 `<tools>` 区段中获得一行条目；工具激活时用 `promptGuidelines` 向其 `<rules>` 区段追加工具专用要点。

**重要：** `promptGuidelines` 的要点会平铺追加到 `<rules>` 区段，不带工具名前缀。每条指南都必须指明它所对应的工具——避免“Use this tool when...”，因为 LLM 无法判断“this”指哪个工具。请写成“Use my_tool when...”。

完整示例见 [dynamic-tools.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/dynamic-tools.ts)。

```typescript
import { Type } from "typebox";
import { StringEnum } from "@earendil-works/pi-ai";

pi.registerTool({
  name: "my_tool",
  label: "My Tool",
  description: "What this tool does",
  promptSnippet: "Summarize or transform text according to action",
  promptGuidelines: ["Use my_tool when the user asks to summarize previously generated text."],
  parameters: Type.Object({
    action: StringEnum(["list", "add"] as const),
    text: Type.Optional(Type.String()),
  }),

  async execute(toolCallId, params, signal, onUpdate, ctx) {
    // Stream progress; partial results also need details
    onUpdate?.({ content: [{ type: "text", text: "Working..." }], details: { result: "pending" } });

    return {
      content: [{ type: "text", text: "Done" }],
      details: { result: "..." },
    };
  },

  // Optional: Custom rendering
  renderCall(args, theme, context) { ... },
  renderResult(result, options, theme, context) { ... },
});
```

### pi.sendMessage(message, options?) [#pisendmessagemessage-options]

向会话注入自定义消息。自定义消息参与 LLM 上下文。对于不应发送给 LLM 的、仅在 TUI 中持久显示的内容，请使用 [`pi.appendEntry()`](#piappendentrycustomtype-data) 配合 [`pi.registerEntryRenderer()`](#piregisterentryrenderercustomtype-renderer)。

```typescript
pi.sendMessage({
  customType: "my-extension",
  content: "Message text",
  display: true,
  details: { ... },
}, {
  triggerTurn: true,
  deliverAs: "steer",
});
```

**选项：**
- `deliverAs` - 投递模式：
  - `"steer"`（默认） - 在流式输出期间排队该消息。在当前助手轮次执行完其工具调用之后、下一次 LLM 调用之前投递。
  - `"followUp"` - 等待智能体结束。仅在智能体没有更多工具调用时投递。
  - `"nextTurn"` - 排队到下一次用户提示词。不打断也不触发任何东西。
- `triggerTurn: true` - 若智能体空闲，立即触发一次 LLM 回复。只适用于 `"steer"` 和 `"followUp"` 模式（对 `"nextTurn"` 忽略）。没有它时，空闲会话会存储消息而不开始一轮。
- 流式输出期间 `triggerTurn: false` - 消息不会被引导或作为后续排队；它会在当前轮次结束后追加。

### pi.sendUserMessage(content, options?) [#pisendusermessagecontent-options]

向智能体发送用户消息。与发送自定义消息的 `sendMessage()` 不同，这会发送一条真实的用户消息，看起来像用户键入的。它会启动或排队一轮，除非 `input` 处理器处理它，或在 `expandPromptTemplates: true` 时运行扩展命令。

```typescript
// Simple text message
pi.sendUserMessage("What is 2+2?");

// With content array (text + images)
pi.sendUserMessage([
  { type: "text", text: "Describe this image:" },
  { type: "image", data: "...", mimeType: "image/png" },
]);

// During streaming - must specify delivery mode
pi.sendUserMessage("Focus on error handling", { deliverAs: "steer" });
pi.sendUserMessage("And then summarize", { deliverAs: "followUp" });

// Opt in to extension command dispatch and skill/prompt template expansion
pi.sendUserMessage("/review src/index.ts", { expandPromptTemplates: true });
```

**选项：**
- `deliverAs` - 智能体流式输出时必需：
  - `"steer"` - 排队该消息，在当前助手轮次执行完其工具调用后投递
  - `"followUp"` - 等待智能体完成所有工具
- `expandPromptTemplates` - 分发扩展命令并展开技能命令和提示词模板。默认 `false`。

非流式输出时，消息立即发送并触发新一轮。流式输出时未指定 `deliverAs`，消息会被拒绝，Pi 报告扩展错误。

完整示例见 [send-user-message.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/send-user-message.ts)。

### pi.appendEntry(customType, data?) [#piappendentrycustomtype-data]

持久化扩展数据。自定义条目不参与 LLM 上下文。在交互模式中，配合 `pi.registerEntryRenderer()` 时它们还可以在聊天转录中渲染。

```typescript
pi.appendEntry("my-state", { count: 42 });
pi.appendEntry("status-card", { title: "Indexed files", count: 17 });

// Restore on reload
pi.on("session_start", async (_event, ctx) => {
  for (const entry of ctx.sessionManager.getEntries()) {
    if (entry.type === "custom" && entry.customType === "my-state") {
      // Reconstruct from entry.data
    }
  }
});
```

### pi.setSessionName(name) [#pisetsessionnamename]

设置会话显示名（在会话选择器中代替第一条消息显示）。

```typescript
pi.setSessionName("Refactor auth module");
```

### pi.getSessionName() [#pigetsessionname]

获取当前会话名（若已设置）。

```typescript
const name = pi.getSessionName();
if (name) {
  console.log(`Session: ${name}`);
}
```

### pi.setLabel(entryId, label) [#pisetlabelentryid-label]

设置或清除条目上的标签。标签是用户定义的标记，用于书签和导航（显示在 `/tree` 选择器中）。

```typescript
// Set a label
pi.setLabel(entryId, "checkpoint-before-refactor");

// Clear a label
pi.setLabel(entryId, undefined);

// Read labels via sessionManager
const label = ctx.sessionManager.getLabel(entryId);
```

标签会持久化在会话中并跨重启保留。用它们标记对话树中的重要点（轮次、检查点）。

### pi.registerCommand(name, options) [#piregistercommandname-options]

注册命令。

如果多个扩展注册相同的命令名，Pi 会全部保留，并按加载顺序分配数字后缀，例如 `/review:1` 和 `/review:2`。

```typescript
pi.registerCommand("stats", {
  description: "Show session statistics",
  handler: async (args, ctx) => {
    const count = ctx.sessionManager.getEntries().length;
    ctx.ui.notify(`${count} entries`, "info");
  }
});
```

可选：为 `/command ...` 添加参数自动补全。`getArgumentCompletions` 也可以返回 `Promise`：

```typescript
import type { AutocompleteItem } from "@earendil-works/pi-tui";

pi.registerCommand("deploy", {
  description: "Deploy to an environment",
  getArgumentCompletions: (prefix: string): AutocompleteItem[] | null => {
    const envs = ["dev", "staging", "prod"];
    const items = envs.map((e) => ({ value: e, label: e }));
    const filtered = items.filter((i) => i.value.startsWith(prefix));
    return filtered.length > 0 ? filtered : null;
  },
  handler: async (args, ctx) => {
    ctx.ui.notify(`Deploying: ${args}`, "info");
  },
});
```

### pi.getCommands() [#pigetcommands]

获取当前会话中可通过 `prompt` 调用的斜杠命令。包括扩展命令、提示词模板和技能命令。
列表与 RPC `get_commands` 的顺序一致：先是扩展，然后模板，最后技能。技能命令命名为 `skill:<name>`。

```typescript
const commands = pi.getCommands();
const bySource = commands.filter((command) => command.source === "extension");
const userScoped = commands.filter((command) => command.sourceInfo.scope === "user");
```

每个条目具有以下形状：

```typescript
{
  name: string; // Invokable command name without the leading slash. May be suffixed like "review:1"
  description?: string;
  source: "extension" | "prompt" | "skill";
  sourceInfo: {
    path: string;
    source: string;
    scope: "user" | "project" | "temporary";
    origin: "package" | "top-level";
    baseDir?: string;
  };
}
```

把 `sourceInfo` 作为规范的来源字段。不要从命令名或临时路径解析推断归属。

内置交互式命令（如 `/model` 和 `/settings`）不包含在此。它们只在交互模式下处理，通过 `prompt` 发送也不会执行。

### pi.registerMessageRenderer(customType, renderer) [#piregistermessagerenderercustomtype-renderer]

为具有你 `customType` 的自定义消息注册自定义 TUI 渲染器。自定义消息由 `pi.sendMessage()` 创建并参与 LLM 上下文。见[自定义 UI](#custom-ui)。

### pi.registerMarkdownTransformer(transformer, options?) [#piregistermarkdowntransformertransformer-options]

注册一个 Markdown 转换器，在 Pi 于交互模式渲染之前运行。转换器按扩展加载顺序运行，每个转换器收到前一个转换器返回的 Markdown。链路完成之后，Pi 用其内置渲染器渲染转换后的内容。

默认情况下，转换器作用于普通用户文本、助手文本和思考块。`options.messageTypes` 则列出它作用的面：

| `messageType` | 面 |
|---------------|---------|
| `"user"`、`"assistant"`、`"assistant-thinking"` | 转录消息（默认） |
| `"custom"` | 来自 `pi.sendMessage()` 且无已注册消息渲染器的自定义消息，以及展开的技能块（其内容，不含 Pi 的头部） |
| `"summary"` | 展开的分支摘要和压缩摘要（摘要本体，不含 Pi 的头部） |
| `"changelog"` | Pi 的变更日志（启动时的“What's New”和 `/changelog`）、启动时的“Extension Updates”通知，以及“Update Available”通知的发布说明 |

转换器收到 Markdown 字符串和一个上下文：

- `messageType` — 上述面之一
- `isStreaming` — 部分助手更新时为 `true`，否则为 `false`
- `availableWidth` — 转换后 Markdown 内容可用的精确终端列数
- `messageId`、`timestamp` — 从持久化会话条目渲染时为会话条目 ID 和 ISO 时间戳；实时消息和通知为 `undefined`

返回转换后的 Markdown：

```typescript
pi.registerMarkdownTransformer((markdown, { messageType, isStreaming }) => {
  if (isStreaming || messageType === "assistant-thinking") return markdown;
  return markdown.replaceAll("-->", "→");
});

// Show :warning: shortcodes in changelogs as a symbol.
pi.registerMarkdownTransformer((markdown) => markdown.replaceAll(":warning:", "⚠"), {
  messageTypes: ["changelog"],
});
```

如果转换器抛出异常，Pi 保留截至目前产生的 Markdown 并继续下一个转换器。该钩子仅用于显示：原始消息在会话和模型上下文中保持不变。它为新消息、助手流式更新、恢复的会话消息和终端宽度变化运行，因此转换器应保持同步且开销低。一个扩展只有一个转换器；再次注册会替换它。

### pi.registerEntryRenderer(customType, renderer) [#piregisterentryrenderercustomtype-renderer]

为具有你 `customType` 的自定义条目注册自定义 TUI 渲染器。自定义条目由 `pi.appendEntry()` 创建，不参与 LLM 上下文。

```typescript
import { Box, Text } from "@earendil-works/pi-tui";

pi.registerEntryRenderer("status-card", (entry, { expanded }, theme) => {
  const data = entry.data as { title: string; count: number };
  const box = new Box(1, 1, (text) => theme.bg("customMessageBg", text));
  box.addChild(new Text(`${theme.bold(data.title)}: ${data.count}`));
  if (expanded) {
    box.addChild(new Text(theme.fg("dim", JSON.stringify(data, null, 2))));
  }
  return box;
});

pi.appendEntry("status-card", { title: "Indexed files", count: 17 });
```

### pi.registerShortcut(shortcut, options) [#piregistershortcutshortcut-options]

注册键盘快捷键。快捷键格式和内置快捷键见 [keybindings.md](keybindings.md)。

```typescript
pi.registerShortcut("ctrl+shift+p", {
  description: "Toggle plan mode",
  handler: async (ctx) => {
    ctx.ui.notify("Toggled!");
  },
});
```

### pi.registerFlag(name, options) [#piregisterflagname-options]

注册 CLI 标志。

```typescript
pi.registerFlag("plan", {
  description: "Start in plan mode",
  type: "boolean",
  default: false,
});

// Check the value after loading; in the factory, getFlag() returns the default
pi.on("session_start", () => {
  if (pi.getFlag("plan")) {
    // Plan mode enabled
  }
});
```

### pi.exec(command, args, options?) [#piexeccommand-args-options]

不经 shell 执行命令。

```typescript
const result = await pi.exec("git", ["status"], { signal, timeout: 5000 });
// result.stdout, result.stderr, result.code, result.killed, result.truncated
```

选项：`signal` 和 `timeout` 会终止命令，`cwd` 设置工作目录，`maxBuffer` 限制 stdout 和 stderr 合计大小（默认 256 MiB）。当输出超过 `maxBuffer` 时，pi 终止命令并返回到达上限的输出，带 `truncated: true`、`killed: true` 和非零 `code`。只要 pi 终止了命令（超时、中止或 `maxBuffer`），`killed` 就为 true。忽略 SIGTERM 的命令在 5 秒后收到 SIGKILL。被信号（无论来自 pi 还是其他来源）终止的命令会像 shell 一样报告 128 + 信号编号作为 `code`：SIGTERM 为 143，SIGKILL 为 137。

### pi.getActiveTools() / pi.getAllTools() / pi.setActiveTools(names) [#pigetactivetools-pigetalltools-pisetactivetoolsnames]

管理活动工具。这同时适用于内置工具和动态注册的工具。`pi.getActiveTools()` 以 `string[]` 返回活动工具名；`pi.getAllTools()` 返回所有已配置工具的元数据。

```typescript
const active = pi.getActiveTools(); // ["read", "bash", ...]
const all = pi.getAllTools();
// all = [{
//   name: "read",
//   description: "Read file contents...",
//   parameters: ...,
//   promptGuidelines: ["Use read to examine files instead of cat or sed."],
//   exposure: "direct",
//   sourceInfo: { path: "builtin:read", source: "builtin", scope: "temporary", origin: "top-level" }
// }, ...]
// Tools shipped with Pi: core tools and tools from built-in extensions such as builtin:mcp
const shippedTools = all.filter((t) => t.sourceInfo.source === "builtin");
// Tools from installed or local extensions
const extensionTools = all.filter((t) => t.sourceInfo.source !== "builtin" && t.sourceInfo.source !== "sdk");
pi.setActiveTools([...new Set([...active, "my_custom_tool"])]); // Keep current tools and enable my_custom_tool
pi.setActiveTools(["read", "bash"]); // Only read and bash
```

`pi.getAllTools()` 返回 `name`、`description`、`parameters`、`promptGuidelines`、`exposure`、`sourceInfo`，以及设置时的 `namespace`、`annotations` 和 `reachesTools`。

典型的 `sourceInfo` 值：
- 随 Pi 发布的工具为 `source: "builtin"`：核心工具（`path: "builtin:<tool>"`）和由内置扩展（如 `builtin:mcp`）注册的工具（`path: "builtin:<extension>"`）
- 通过 `createAgentSession({ customTools })` 传入的工具为 `source: "sdk"`
- 由扩展注册的工具使用扩展来源元数据

`pi.setActiveTools()` 忽略未知工具和 `hidden` 工具。带 `codemode` 或 `deferred` 暴露方式的工具无论是否激活，都仍可从 codemode 脚本调用。

### pi.setModel(model) [#pisetmodelmodel]

设置当前会话的模型。更改会记录在会话历史中，并在恢复该会话时还原，但不会改变新会话使用的已配置 `defaultProvider` 或 `defaultModel`。如果未为模型的提供商配置认证，返回 `false`。配置自定义模型见 [models.md](models.md)。

```typescript
const model = ctx.modelRegistry.find("anthropic", "claude-sonnet-4-5");
if (model) {
  const success = await pi.setModel(model);
  if (!success) {
    ctx.ui.notify("No API key for this model", "error");
  }
}
```

### pi.getThinkingLevel() / pi.setThinkingLevel(level) [#pigetthinkinglevel-pisetthinkinglevellevel]

获取当前思考级别。级别会被钳制到模型能力（非推理模型总是使用 `"off"`）。更改会发出 `thinking_level_select`。

`pi.setThinkingLevel()` 更改当前会话的思考级别。更改会记录在会话历史中，并在恢复该会话时还原，但不会改变新会话使用的已配置默认值。

```typescript
const current = pi.getThinkingLevel();  // "off" | "minimal" | "low" | "medium" | "high" | "xhigh" | "max"
pi.setThinkingLevel("high");
```

### pi.events [#pievents]

用于扩展之间通信的共享事件总线：

```typescript
pi.events.on("my:event", (data) => { ... });
pi.events.emit("my:event", { ... });
```

### pi.registerProvider(name, config) [#piregisterprovidername-config]

动态注册或覆盖模型提供商。适用于代理、自定义端点或团队级模型配置。

在扩展工厂函数期间发出的调用会排队，并在 runner 初始化后应用。之后的调用（例如在用户配置流程之后的命令处理器中）会立即生效，无需 `/reload`。

动态提供商可以实现 `refreshModels`。Pi 在模型刷新期间调用它，通过提供商同步发布返回的列表，并传入规范的凭据/已存储目录/网络/信号上下文。扩展决定是否通过做生成检查的 `context.publish({ persist: entry })` 持久化目录元数据；像 llama.cpp 这样的在线服务器可以返回模型而不持久化它们。

`context.signal` 始终是具体的信号，提供商回调必须把它传给阻塞式 I/O。公开的 `ModelRuntime.refresh()` 和 `ModelRegistry.refresh()` 调用接受可选信号，省略时为无界；扩展和应用自行选择截止时间。即使提供商忽略信号，取消也能停止调用方等待，但仍需提供商配合才能停止底层工作。

需要原生提供商认证、过滤、刷新或流式行为的扩展可以注册来自 `@earendil-works/pi-ai` 的完整 `Provider`。该提供商成为组合基础，`models.json` 的覆盖仍应用在其之上。

```typescript
import { createProvider, openAICompletionsApi } from "@earendil-works/pi-ai/compat";

const provider = createProvider({
  id: "local-server",
  name: "Local Server",
  baseUrl: "http://localhost:9931/v1",
  auth: {
    apiKey: {
      name: "Local server setup",
      async login(interaction) {
        return {
          type: "api_key",
          key: await interaction.prompt({ type: "secret", message: "API key" }),
        };
      },
      async resolve({ credential }) {
        return credential?.key
          ? { auth: { apiKey: credential.key }, source: "stored API key" }
          : undefined;
      },
    },
  },
  models: [],
  api: openAICompletionsApi(),
});

pi.registerProvider(provider);

// Register a new provider with custom models
pi.registerProvider("my-proxy", {
  name: "My Proxy",
  baseUrl: "https://proxy.example.com",
  apiKey: "$PROXY_API_KEY",  // env var reference
  api: "anthropic-messages",
  models: [
    {
      id: "claude-sonnet-4-20250514",
      name: "Claude 4 Sonnet (proxy)",
      reasoning: false,
      input: ["text", "image"],
      cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 },
      contextWindow: 200000,
      maxTokens: 16384
    }
  ]
});

// Register a live llama.cpp catalog without persisting discovered models
pi.registerProvider("llama.cpp", {
  baseUrl: "http://localhost:9931/v1",
  apiKey: "local",
  api: "openai-completions",
  async refreshModels({ signal }) {
    const response = await fetch("http://localhost:9931/v1/models", { signal });
    const { data } = (await response.json()) as { data: Array<{ id: string }> };
    return data.map(({ id }) => ({
      id,
      name: id,
      reasoning: false,
      input: ["text"],
      cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 },
      contextWindow: 128000,
      maxTokens: 16384
    }));
  }
});

// Override baseUrl for an existing provider (keeps all models)
pi.registerProvider("anthropic", {
  baseUrl: "https://proxy.example.com"
});

// Register provider with OAuth support for /login
pi.registerProvider("corporate-ai", {
  baseUrl: "https://ai.corp.com",
  api: "openai-responses",
  models: [...],
  oauth: {
    name: "Corporate AI (SSO)",
    async login(callbacks) {
      // Custom OAuth flow
      callbacks.onAuth({ url: "https://sso.corp.com/..." });
      const code = await callbacks.onPrompt({ message: "Enter code:" });
      return { refresh: code, access: code, expires: Date.now() + 3600000 };
    },
    async refreshToken(credentials, signal) {
      signal.throwIfAborted();
      // Refresh logic
      return credentials;
    },
    getApiKey(credentials) {
      return credentials.access;
    }
  }
});
```

对象形式接受完整的 pi-ai `Provider`，包括原生 `auth`、`getModels`、`refreshModels`、`filterModels`、`stream` 和 `streamSimple` 行为。

**旧版配置选项：**
- `name` - `/login` 等 UI 中提供商的显示名。
- `baseUrl` - API 端点 URL。每个已定义模型都需要一个，来自模型定义或提供商。
- `apiKey` - API 密钥字面量、环境变量插值（`$ENV_VAR` 或 `${ENV_VAR}`），或开头的 `!command`。可选：没有它时，用户用 `/login` 存储密钥。`$$` 转义 `$`，`$!` 转义字面量 `!` 而不触发命令执行。
- `api` - API 类型：`"anthropic-messages"`、`"openai-completions"`、`"openai-responses"` 等。
- `headers` - 请求中包含的自定义头。
- `authHeader` - 若为 true，自动添加 `Authorization: Bearer` 头。
- `models` - 模型定义数组。若提供，会替换该提供商的所有现有模型。模型定义可以设置 `baseUrl` 以覆盖该模型的提供商端点。
- `refreshModels` - 异步动态发现回调。其返回的模型会替换扩展提供的模型。`context.stored` 包含持久化的提供商快照；只有当更新的目录数据应持久化时才使用做生成检查的 `context.publish({ persist: entry })`。用 `persist: null` 删除该快照。
- `oauth` - 用于支持 `/login` 的 OAuth 提供商配置。提供后，该提供商会出现在登录菜单中。
- `streamSimple` - 用于非标准 API 的自定义流式实现。

进阶主题（自定义流式 API、OAuth 细节、模型定义参考）见 [custom-provider.md](custom-provider.md)。

### pi.unregisterProvider(name) [#piunregisterprovidername]

移除先前注册的提供商及其模型。被该提供商覆盖的内置模型会恢复。若该提供商未注册则无效果。

与 `registerProvider` 一样，在初始加载阶段之后调用时立即生效，因此无需 `/reload`。

```typescript
pi.registerCommand("my-setup-teardown", {
  description: "Remove the custom proxy provider",
  handler: async (_args, _ctx) => {
    pi.unregisterProvider("my-proxy");
  },
});
```

### pi.registerVirtualModel(model) / pi.unregisterVirtualModel(provider, id) [#piregistervirtualmodelmodel-piunregistervirtualmodelprovider-id]

注册一个可选择目录条目，把每个请求路由到物理模型。`ctx.model` 和会话的模型选择记录虚拟模型；助手消息记录路由器所选的物理模型和思考级别。再次注册相同的提供商和 ID 会替换该虚拟模型。见[虚拟模型](virtual-models.md)。

### pi.registerMcpServer(name, config) / pi.unregisterMcpServer(name) / pi.getMcpServers() [#piregistermcpservername-config-piunregistermcpservername-pigetmcpservers]

为当前会话注册 MCP 服务器。见 [MCP 服务器](#mcp-servers)。

### pi.registerToolRenderer(resolver) [#piregistertoolrendererresolver]

选择如何绘制对任意工具的调用，包括尚未注册的工具，例如恢复会话中其服务器尚未连接的 MCP 工具。解析器收到工具名和 `next()`，后者返回其余解析器（按扩展加载顺序）随后注册工具会使用的结果，因此 `next() ?? mine` 只做补充。

```typescript
pi.registerToolRenderer((toolName, next) => {
  if (!toolName.startsWith("mcp__")) return next();
  return next() ?? { renderCall: (args, theme) => new Text(theme.fg("toolTitle", toolName), 0, 0) };
});
```

### pi.getSettings() [#pigetsettings]

返回实际生效设置的副本，已合并全局和项目设置并应用覆盖。

<a id="persist-state"></a>

## 状态管理 [#state-management]

有状态的扩展应把状态存入工具结果的 `details`，以获得正确的分支支持：

```typescript
export default function (pi: ExtensionAPI) {
  let items: string[] = [];

  // Reconstruct state from the active branch
  const reconstruct = (ctx: ExtensionContext) => {
    items = [];
    for (const entry of ctx.sessionManager.getBranch()) {
      if (entry.type === "message" && entry.message.role === "toolResult") {
        if (entry.message.toolName === "my_tool") {
          items = (entry.message.details as { items?: string[] } | undefined)?.items ?? [];
        }
      }
    }
  };
  pi.on("session_start", async (_event, ctx) => reconstruct(ctx));
  pi.on("session_tree", async (_event, ctx) => reconstruct(ctx)); // /tree changes the branch

  pi.registerTool({
    name: "my_tool",
    // ...
    async execute(toolCallId, params, signal, onUpdate, ctx) {
      items.push("new item");
      return {
        content: [{ type: "text", text: "Added" }],
        details: { items: [...items] },  // Store for reconstruction
      };
    },
  });
}
```

从 `getBranch()` 重建，而不是从每个条目重建：被放弃的分支代表备选历史。对于不应到达模型的持久数据，请使用 [`pi.appendEntry()`](#piappendentrycustomtype-data)。

<a id="register-tools"></a>

## 自定义工具 [#custom-tools]

通过 `pi.registerTool()` 注册 LLM 可调用的工具。工具会出现在系统提示词中，并可有自定义渲染。

用 `promptSnippet` 在默认系统提示词的 `<tools>` 区段中获得简短的一行条目。省略时，自定义工具不会列入该区段。

用 `promptGuidelines` 向默认系统提示词的 `<rules>` 区段添加工具专用要点。这些要点只在工具激活时包含（例如 `pi.setActiveTools([...])` 之后）。

**重要：** `promptGuidelines` 的要点会平铺追加到 `<rules>` 区段，不带工具名前缀或分组。每条指南都必须指明它所对应的工具——避免“Use this tool when...”，因为 LLM 无法判断“this”指哪个工具。请写成“Use my_tool when...”。

注意：一些模型在工具路径参数中包含 @ 前缀。内置工具在解析路径之前会去掉开头的 @。如果你的自定义工具接受路径，也应规范化开头的 @。

如果你的自定义工具会修改文件，请使用 `withFileMutationQueue()`，使其参与与内置 `edit` 和 `write` 相同的按文件队列。这很重要，因为工具调用默认并行运行。没有该队列时，两个工具可能读取同一个旧文件内容、计算出不同的更新，最后落地的写入会覆盖另一个。

失败示例：你的自定义工具编辑 `foo.ts`，同时内置 `edit` 在同一助手轮次也更改 `foo.ts`。如果你的工具不参与队列，两者都可能读到原始 `foo.ts`、应用各自更改，其中一个更改会丢失。

把真实目标文件路径传给 `withFileMutationQueue()`，而不是原始用户参数。先把它解析为绝对路径，相对于 `ctx.cwd` 或你的工具的工作目录。对于已存在的文件，辅助函数会通过 `realpath()` 规范化，因此同一文件的符号链接别名共享一个队列。对于新文件，它回退到解析后的绝对路径，因为此时没有可 `realpath()` 的内容。

在该目标路径上排队整个修改窗口，包括读-改-写逻辑，而不只是最终写入。

```typescript
import { withFileMutationQueue } from "@earendil-works/pi-coding-agent";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { dirname, resolve } from "node:path";

async execute(_toolCallId, params, _signal, _onUpdate, ctx) {
  const absolutePath = resolve(ctx.cwd, params.path);

  return withFileMutationQueue(absolutePath, async () => {
    await mkdir(dirname(absolutePath), { recursive: true });
    const current = await readFile(absolutePath, "utf8");
    const next = current.replace(params.oldText, params.newText);
    await writeFile(absolutePath, next, "utf8");

    return {
      content: [{ type: "text", text: `Updated ${params.path}` }],
      details: {},
    };
  });
}
```

### 工具定义 [#tool-definition]

```typescript
import { type Static, Type } from "typebox";
import { StringEnum } from "@earendil-works/pi-ai";

const myToolSchema = Type.Object({
  action: StringEnum(["list", "add"] as const),
  text: Type.Optional(Type.String()),
});

pi.registerTool({
  name: "my_tool",
  label: "My Tool",
  description: "What this tool does (shown to LLM)",
  promptSnippet: "List or add items in the project todo list",
  promptGuidelines: [
    "Use my_tool for todo planning instead of direct file edits when the user asks for a task list."
  ],
  parameters: myToolSchema,
  prepareArguments(args) {
    // Fold a legacy `oldAction` field into `action`. Schema validation still runs afterwards.
    const input = (args ?? {}) as { action?: unknown; oldAction?: unknown };
    if (input.action === undefined && input.oldAction !== undefined) {
      return { ...input, action: input.oldAction } as Static<typeof myToolSchema>;
    }
    return args as Static<typeof myToolSchema>;
  },

  async execute(toolCallId, params, signal, onUpdate, ctx) {
    // Check for cancellation
    if (signal?.aborted) {
      return { content: [{ type: "text", text: "Cancelled" }], details: {} };
    }

    // Stream progress updates; partial results also need details
    onUpdate?.({
      content: [{ type: "text", text: "Working..." }],
      details: {},
    });

    // Run commands via pi.exec (captured from extension closure)
    const result = await pi.exec("some-command", [], { signal });

    // Return result
    return {
      content: [{ type: "text", text: "Done" }],  // Sent to LLM
      details: { data: result },                   // For rendering & state
      // usage: nestedModelResponse.usage,          // Optional nested LLM usage
      // Optional: stop after this tool batch when every finalized tool result
      // in the batch also returns terminate: true.
      terminate: true,
    };
  },

  // Optional: Custom rendering
  renderCall(args, theme, context) { ... },
  renderResult(result, options, theme, context) { ... },
});
```

**结果字段：** 每个结果（包括传给 `onUpdate` 的部分结果）都需要面向模型的 `content` 和一个 `details` 值。没有可存储内容时使用 `details: undefined`；`details` 的类型在该工具的所有结果中必须一致。

**用量统计：** 如果工具发起嵌套 LLM 调用，请把其合计 `Usage` 作为 `usage` 返回。Pi 会把它持久化在工具结果上，并计入页脚、`/session` 和 RPC 会话总计。`tool_result` 处理器可以检查或替换该值。

**发出错误信号：** 要把工具执行标记为失败，请从 `execute` 抛出错误，或返回带 `isError: true` 的结果。两者都会向 LLM 报告错误结果；返回结果还会为渲染和脚本保留 `details` 与 `structuredContent`。其他返回值绝不会设置错误标志。

**提前终止：** 从 `execute()` 返回 `terminate: true` 可提示在当前工具批次之后跳过自动的后续 LLM 调用。只有当该批次中每个最终确定的工具结果都是终止性的时候才生效。见 [examples/extensions/structured-output.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/structured-output.ts)，这是一个在最终结构化输出工具调用上结束智能体的最小示例。

```typescript
// Correct: throw to signal an error
async execute(toolCallId, params) {
  if (!isValid(params.input)) {
    throw new Error(`Invalid input: ${params.input}`);
  }
  return { content: [{ type: "text", text: "OK" }], details: {} };
}
```

**字符串枚举：** 优先使用 `@earendil-works/pi-ai` 的 `StringEnum`。它会生成每个提供商都接受的普通 `enum` schema。

**结构化输出：** 当结果是数据时，声明 `outputSchema` 并返回匹配的 `structuredContent`。模型仍收到 `content`；程序化调用方（如 codemode 脚本）收到 `structuredContent` 而非文本。没有 `outputSchema` 的工具会以其文本内容传给脚本。要报告仍携带数据的失败，请返回带 `isError: true` 的结果而不是抛出：模型看到错误，脚本仍收到 `structuredContent`。

**执行模式：** 来自同一助手消息的工具调用默认并行运行。当工具不能与其他调用并发运行时（例如因为它共享可变的内存状态），请设置 `executionMode: "sequential"`。

**其他定义字段：**

| 字段 | 用途 |
|---|---|
| `defaultActive` | 设为 `false` 以未激活状态注册工具；`--tools`、`defaultTools` 设置或 `pi.setActiveTools()` 可激活它 |
| `exposure`、`namespace`、`annotations`、`reachesTools`、`prepareLoadout` | 控制模型和其他工具如何到达该工具；见[工具暴露](#tool-exposure) |
| `renderShell`、`renderCall`、`renderResult` | 自定义渲染；见[自定义渲染](#custom-rendering) |
| `constrainedSampling` | 可选的提供商侧受约束采样请求，用于该工具的参数 |

在把工具定义赋给变量再注册时，用 `defineTool()` 保持参数类型推断。

**参数准备：** `prepareArguments(args)` 是可选的。若定义，它在 schema 校验和 `execute()` 之前运行。当 Pi 恢复的旧会话中存储的工具调用参数不再匹配当前 schema 时，用它模拟旧的、曾接受的输入形状。返回你希望按 `parameters` 校验的对象。保持公开 schema 严格。不要仅为让旧的恢复会话继续工作而向 `parameters` 添加废弃的兼容字段。

示例：旧会话可能包含带顶层 `oldText` 和 `newText` 的 `edit` 工具调用，而当前 schema 只接受 `edits: [{ oldText, newText }]`。

```typescript
const editSchema = Type.Object({
  path: Type.String(),
  edits: Type.Array(
    Type.Object({
      oldText: Type.String(),
      newText: Type.String(),
    }),
  ),
});
type EditInput = Static<typeof editSchema>;

pi.registerTool({
  name: "edit",
  label: "Edit",
  description: "Edit a single file using exact text replacement",
  parameters: editSchema,
  prepareArguments(args) {
    const input = (args ?? {}) as Partial<EditInput> & { oldText?: unknown; newText?: unknown };
    if (typeof input.oldText !== "string" || typeof input.newText !== "string") {
      return args as EditInput; // validation reports anything still invalid
    }

    const { oldText, newText, ...rest } = input;
    return { ...rest, edits: [...(input.edits ?? []), { oldText, newText }] } as EditInput;
  },
  async execute(toolCallId, params, signal, onUpdate, ctx) {
    // params now matches the current schema
    return {
      content: [{ type: "text", text: `Applying ${params.edits.length} edit block(s)` }],
      details: {},
    };
  },
});
```

### 覆盖内置工具 [#overriding-built-in-tools]

扩展可以通过注册同名工具来覆盖内置工具（`read`、`bash`、`powershell`、`edit`、`write`、`grep`、`find`、`ls`）。扩展工具会替换内置实现而不产生警告。

```bash
# Extension's read tool replaces built-in read
pi -e ./tool-override.ts
```

或者使用 `--no-builtin-tools` 在不含任何内置工具的情况下启动，同时保持扩展工具启用：
```bash
# No built-in tools, only extension tools
pi --no-builtin-tools -e ./my-extension.ts
```

完整示例见 [examples/extensions/tool-override.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/tool-override.ts)，它用日志和访问控制覆盖 `read`。

**渲染：** 内置渲染器继承按槽位解析。执行覆盖和渲染覆盖相互独立。如果你的覆盖省略 `renderCall`，会使用内置 `renderCall`。如果省略 `renderResult`，会使用内置 `renderResult`。如果两者都省略，会自动使用内置渲染器（语法高亮、差异等）。这让你可以包装内置工具用于日志或访问控制，而无需重新实现 UI。

**提示词元数据：** `promptSnippet` 和 `promptGuidelines` 不会从内置工具继承。如果你的覆盖应保留这些提示词指令，请在其上显式定义它们。

**你的实现必须匹配确切的结果形状**，包括 `details` 类型。UI 和会话逻辑依赖这些形状进行渲染和状态跟踪。

内置工具实现：
- [read.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/read.ts) - `ReadToolDetails`
- [bash.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/bash.ts) - `BashToolDetails`
- [powershell.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/powershell.ts) - `PowerShellToolDetails`
- [edit.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/edit.ts)
- [write.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/write.ts)
- [grep.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/grep.ts) - `GrepToolDetails`
- [find.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/find.ts) - `FindToolDetails`
- [ls.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/tools/ls.ts) - `LsToolDetails`

### 远程执行 [#remote-execution]

内置工具支持可插拔操作，以便委派给远程系统（SSH、容器等）：

```typescript
import { createReadTool, type ReadOperations } from "@earendil-works/pi-coding-agent";

const localRead = createReadTool(cwd);

// Register, checking the remote configuration at execution time
pi.registerTool({
  ...localRead,
  async execute(id, params, signal, onUpdate, _ctx) {
    const ssh = getSshConfig();
    if (ssh) {
      const operations: ReadOperations = {
        readFile: (path) => sshReadBuffer(ssh, path), // must resolve to a Buffer
        access: (path) => sshExec(ssh, `test -r ${path}`).then(() => {}),
      };
      return createReadTool(cwd, { operations }).execute(id, params, signal, onUpdate);
    }
    return localRead.execute(id, params, signal, onUpdate);
  },
});
```

`ReadOperations.createReadStream` 是可选的。当它以异步块可迭代对象（Node `Readable` 也可）返回文件时，`read` 只在内存中保留它显示的行，因此大文件可以用 `offset`/`limit` 读取；没有它时，`read` 会通过 `readFile` 加载整个文件。

`create*ToolDefinition()` 工厂（如 `createReadToolDefinition()`）出于同样目的返回完整的工具定义，包括内置提示词片段和指南。渲染无需复制：以内置名称注册的工具会为其省略的每个槽位继承内置渲染器（见[覆盖内置工具](#overriding-built-in-tools)）。

**操作接口：** `ReadOperations`、`WriteOperations`、`EditOperations`、`BashOperations`、`PowerShellOperations`、`LsOperations`、`GrepOperations`、`FindOperations`

`GrepOperations` 只覆盖目录检查：grep 总是运行本地的 `rg`。要搜索远程系统，请改为覆盖 grep 的 `execute()`，如 [Gondolin 示例](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/gondolin/index.ts)所做。

对于 `user_bash`，扩展可以通过 `createLocalBashOperations()`（或 `createLocalPowerShellOperations()`）复用 Pi 的本地 shell 后端，而不必重新实现本地进程启动、shell 解析和进程树终止。

`bash` 和 `powershell` 工具还支持 spawn 钩子，在执行之前调整命令、cwd 或环境：

```typescript
import { createBashTool } from "@earendil-works/pi-coding-agent";

const bashTool = createBashTool(cwd, {
  spawnHook: ({ command, cwd, env }) => ({
    command: `source ~/.profile\n${command}`,
    cwd: `/mnt/sandbox${cwd}`,
    env: { ...env, CI: "1" },
  }),
});
```

`createBashTool()` 和 `createPowerShellTool()` 通过 `PI_SESSION_ID`、`PI_SESSION_FILE`、`PI_PROVIDER`、`PI_MODEL` 和 `PI_REASONING_LEVEL` 把当前会话暴露给命令。注入发生在 `spawnHook` 之前，因此钩子在 `env` 中收到这些值，并在如上展开现有环境时保留它们。设置 `exposeSessionEnvironment: false` 可禁用它们：

```typescript
const bashTool = createBashTool(cwd, {
  exposeSessionEnvironment: false,
});
```

变量语义见 [Shell 工具的会话环境](environment-variables.md#shell-tool-session-environment)。带 `--ssh` 标志的完整 SSH 示例见 [examples/extensions/ssh.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/ssh.ts)。

### 输出截断 [#output-truncation]

**工具必须截断其输出**，以免压垮 LLM 上下文。大输出可能导致：
- 上下文溢出错误（提示词过长）
- 压缩失败
- 模型性能下降

内置限制为 **50KB**（约 10k 令牌）和 **2000 行**，以先到者为准。使用导出的截断工具：

```typescript
import {
  truncateHead,      // Keep first N lines/bytes (good for file reads, search results)
  truncateTail,      // Keep last N lines/bytes (good for logs, command output)
  truncateLine,      // Truncate a single line to a character count; returns { text, wasTruncated }
  formatSize,        // Human-readable size (e.g., "50KB", "1.5MB")
  DEFAULT_MAX_BYTES, // 50KB
  DEFAULT_MAX_LINES, // 2000
} from "@earendil-works/pi-coding-agent";

async execute(toolCallId, params, signal, onUpdate, ctx) {
  const output = await runCommand();

  // Apply truncation
  const truncation = truncateHead(output, {
    maxLines: DEFAULT_MAX_LINES,
    maxBytes: DEFAULT_MAX_BYTES,
  });

  let result = truncation.content;

  if (truncation.truncated) {
    // Write full output to temp file
    const tempFile = writeTempFile(output);

    // Inform the LLM where to find complete output
    result += `\n\n[Output truncated: ${truncation.outputLines} of ${truncation.totalLines} lines`;
    result += ` (${formatSize(truncation.outputBytes)} of ${formatSize(truncation.totalBytes)}).`;
    result += ` Full output saved to: ${tempFile}]`;
  }

  return { content: [{ type: "text", text: result }], details: { truncation } };
}
```

**要点：**
- 对于开头重要的内容（搜索结果、文件读取）使用 `truncateHead`
- 对于结尾重要的内容（日志、命令输出）使用 `truncateTail`
- 输出被截断时总是告知 LLM 完整版本的位置
- 在工具描述中记录截断限制

完整示例见 [examples/extensions/truncated-tool.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/truncated-tool.ts)，它包装 `rg`（ripgrep）并做正确截断。

### 多个工具 [#multiple-tools]

一个扩展可以注册多个共享状态的工具：

```typescript
export default function (pi: ExtensionAPI) {
  let connection = null;

  pi.registerTool({ name: "db_connect", ... });
  pi.registerTool({ name: "db_query", ... });
  pi.registerTool({ name: "db_close", ... });

  pi.on("session_shutdown", async () => {
    connection?.close();
  });
}
```

<a id="tool-rendering"></a>

### 自定义渲染 [#custom-rendering]

工具可以提供 `renderCall` 和 `renderResult` 用于自定义 TUI 显示。完整组件 API 见 [tui.md](tui.md)，工具行的组合方式见 [tool-execution.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/modes/interactive/components/tool-execution.ts)。

默认情况下，工具输出包裹在一个 `Box` 中，由其处理来自 `outputPad` 设置的背景和水平内边距。工具渲染器也用于 HTML 导出。已定义的 `renderCall` 或 `renderResult` 必须返回一个 `Component`。如果某个槽位的渲染器未定义，`tool-execution.ts` 会为该槽位使用回退渲染。

当工具应渲染自己的外壳而不是使用默认 `Box` 时，设置 `renderShell: "self"`。这适用于需要完全控制框架或背景行为的工具，例如必须在工具 settle 后仍保持视觉稳定的大型预览。

```typescript
pi.registerTool({
  name: "my_tool",
  label: "My Tool",
  description: "Custom shell example",
  parameters: Type.Object({}),
  renderShell: "self",
  async execute() {
    return { content: [{ type: "text", text: "ok" }], details: undefined };
  },
  renderCall(args, theme, context) {
    return new Text(theme.fg("accent", "my custom shell"), 0, 0);
  },
});
```

`renderCall` 和 `renderResult` 各自收到一个 `context` 对象：

- `args` - 当前工具调用参数
- `state` - `renderCall` 与 `renderResult` 之间共享的行本地状态
- `lastComponent` - 该槽位先前返回的组件（如果有）
- `invalidate()` - 请求重新渲染该工具行
- `toolCallId`、`cwd`、`executionStarted`、`argsComplete`、`isPartial`、`expanded`、`showImages`、`isError`
- `durationMs` - 执行耗时，来自最终结果；运行期间为 `undefined`
- `outputPad` - 来自 `outputPad` 设置的水平内边距；使用 `renderShell: "self"` 的渲染器自行应用它
- `keyText()`、`keyHint()` - 格式化用户配置的快捷键，见[快捷键提示](#keybinding-hints)

跨槽位共享状态请使用 `context.state`。若想跨渲染复用并修改同一组件实例，请把槽位本地缓存保留在返回的组件实例上。

#### renderCall [#rendercall]

渲染工具调用或头部：

```typescript
import { Text } from "@earendil-works/pi-tui";

renderCall(args, theme, context) {
  const text = (context.lastComponent as Text | undefined) ?? new Text("", 0, 0);
  let content = theme.fg("toolTitle", theme.bold("my_tool "));
  content += theme.fg("muted", args.action);
  if (args.text) {
    content += " " + theme.fg("dim", `"${args.text}"`);
  }
  text.setText(content);
  return text;
}
```

#### renderResult [#renderresult]

渲染工具结果或输出：

```typescript
renderResult(result, { expanded, isPartial }, theme, context) {
  if (isPartial) {
    return new Text(theme.fg("warning", "Processing..."), 0, 0);
  }

  if (result.details?.error) {
    return new Text(theme.fg("error", `Error: ${result.details.error}`), 0, 0);
  }

  let text = theme.fg("success", "✓ Done");
  if (expanded && result.details?.items) {
    for (const item of result.details.items) {
      text += "\n  " + theme.fg("dim", item);
    }
  }
  return new Text(text, 0, 0);
}
```

如果某个槽位有意没有可见内容，请返回空 `Component`，例如空的 `Container`。

#### 快捷键提示 [#keybinding-hints]

使用渲染上下文中的 `keyHint()` 和 `keyText()` 显示遵循用户快捷键配置的提示：

```typescript
renderResult(result, { expanded }, theme, context) {
  let text = theme.fg("success", "✓ Done");
  if (!expanded) {
    text += ` (${context.keyHint("app.tools.expand", "to expand")})`;
  }
  return new Text(text, 0, 0);
}
```

同样的函数在消息和条目渲染器中以 `options.keyHint()`/`options.keyText()` 提供：

- `keyHint(keybinding, description)` - 格式化已配置的快捷键 ID（如 `"app.tools.expand"` 或 `"tui.select.confirm"`），后接描述
- `keyText(keybinding)` - 返回某个快捷键 ID 的原始已配置按键文本，若该 ID 没有按键则返回 `""`

在渲染器中，请使用这些函数而不是从 `@earendil-works/pi-coding-agent` 导入 `keyHint()` 或 `keyText()`。扩展可能解析到自己那份包副本（例如来自其自己的 `node_modules`），而该副本看不到 pi 配置的快捷键：`app.*` ID 会格式化为 `""`。`rawKeyHint(key, description)` 格式化字面按键字符串，可以安全导入。

使用带命名空间的快捷键 ID：
- coding-agent 的 ID 使用 `app.*` 命名空间，例如 `app.tools.expand`、`app.editor.external`、`app.session.rename`
- 共享 TUI 的 ID 使用 `tui.*` 命名空间，例如 `tui.select.confirm`、`tui.select.cancel`、`tui.input.tab`

快捷键 ID 和默认值的完整列表见 [keybindings.md](keybindings.md)。`keybindings.json` 使用相同的带命名空间 ID。

自定义编辑器和 `ctx.ui.custom()` 组件会收到作为注入参数的 `keybindings: KeybindingsManager`。它们应直接使用该注入的管理器，而不是调用 `getKeybindings()` 或 `setKeybindings()`。

#### 最佳实践 [#best-practices]

- 使用内边距为 `(0, 0)` 的 `Text`。默认 Box 处理内边距。
- 多行内容使用 `\n`。
- 为流式进度处理 `isPartial`。
- 支持 `expanded` 以便按需显示细节。
- 保持默认视图紧凑。
- 在 `renderResult` 中读取 `context.args`，而不是把参数复制进 `context.state`。
- 只在数据必须跨调用和结果槽位共享时使用 `context.state`。
- 当同一组件实例可以原地更新时，复用 `context.lastComponent`。
- 只在默认盒装外壳碍事时使用 `renderShell: "self"`。在自绘外壳模式中，工具负责自己的框架、内边距和背景。

#### 回退 [#fallback]

如果某个槽位渲染器未定义或抛出异常：
- `renderCall`：显示工具名
- `renderResult`：显示来自 `content` 的原始文本

### 动态工具加载 [#dynamic-tool-loading]

扩展可以注册许多工具，同时只保持少量初始工具激活。随后工具可以在执行期间用 `pi.setActiveTools()` 更改活动集合。Pi 把初始提示词和工具配置存入转录的第一条系统消息，然后在下一次模型请求之前追加工具和提示词增量。无法表示这种转换的提供商会收到完整的转录检查点，这可能使缓存前缀失效。

生命周期是：

1. 用 `pi.registerTool()` 注册每个工具，使其出现在 `pi.getAllTools()` 中。以 `defaultActive: false` 注册可搜索工具，使它们初始未激活。
2. 保持加载器工具（如 `search_tools`）激活。
3. 在加载器执行期间，用所需的激活工具名调用 `pi.setActiveTools()`。名称必须已注册；未知和 `hidden` 名称会被忽略。

Pi 还内置了 `tool_search` 工具。用 `exposure: "deferred"` 注册工具即可让它可被该工具找到，而无需编写自己的加载器；见[工具暴露](#tool-exposure)。

#### 搜索工具示例 [#search-tool-example]

以下扩展注册两个未激活的可搜索工具，并保持 `search_tools` 作为它们的加载器激活。示例使用简单的关键词匹配，但搜索实现可以使用 BM25、嵌入、远程目录或项目专用路由。

```typescript
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { Type } from "typebox";

const SEARCHABLE_TOOL_NAMES = new Set(["lookup_weather", "search_issues"]);

export default function (pi: ExtensionAPI) {
  pi.registerTool({
    name: "lookup_weather",
    label: "Lookup Weather",
    defaultActive: false,
    description: "Look up the current weather for a city",
    parameters: Type.Object({ city: Type.String() }),
    async execute(_toolCallId, params) {
      return {
        content: [{ type: "text", text: `Weather for ${params.city}: sunny` }],
        details: {},
      };
    },
  });

  pi.registerTool({
    name: "search_issues",
    label: "Search Issues",
    defaultActive: false,
    description: "Search project issues by keyword",
    parameters: Type.Object({ query: Type.String() }),
    async execute(_toolCallId, params) {
      return {
        content: [{ type: "text", text: `No open issues matching ${params.query}` }],
        details: {},
      };
    },
  });

  pi.registerTool({
    name: "search_tools",
    label: "Search Tools",
    description: "Search for and enable tools relevant to a task",
    promptSnippet: "Search for additional tools when the active tools cannot perform the task",
    promptGuidelines: [
      "Use search_tools when a task requires a capability that is not currently available.",
    ],
    parameters: Type.Object({
      query: Type.String({ description: "Capability or task to search for" }),
      limit: Type.Optional(Type.Integer({ minimum: 1, maximum: 10 })),
    }),
    async execute(_toolCallId, params) {
      const terms = params.query.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
      const matches = pi.getAllTools()
        .filter((tool) => SEARCHABLE_TOOL_NAMES.has(tool.name))
        .map((tool) => ({
          tool,
          score: terms.reduce(
            (score, term) =>
              score + (`${tool.name} ${tool.description}`.toLowerCase().includes(term) ? 1 : 0),
            0,
          ),
        }))
        .filter((match) => match.score > 0)
        .sort((a, b) => b.score - a.score)
        .slice(0, params.limit ?? 3)
        .map((match) => match.tool.name);

      if (matches.length === 0) {
        return {
          content: [{ type: "text", text: `No tools found for: ${params.query}` }],
          details: { matches: [] as string[], added: [] as string[] },
        };
      }

      const active = pi.getActiveTools();
      const added = matches.filter((name) => !active.includes(name));
      pi.setActiveTools([...new Set([...active, ...added])]);

      return {
        content: [{
          type: "text",
          text: added.length > 0
            ? `Loaded tools: ${added.join(", ")}`
            : `Matching tools already active: ${matches.join(", ")}`,
        }],
        details: { matches, added },
      };
    },
  });
}
```

当 `search_tools` 添加一个匹配项时，模型会在紧随其后的请求中收到完整更新后的工具列表。

### 工具暴露 [#tool-exposure]

`exposure` 控制模型如何到达工具。“可调用”表示可从其他工具通过 `ctx.executeTool()`（`ctx.tools`）调用，正如 `codemode` 工具的脚本所做：

- `direct`（默认）：激活时向模型声明，激活时可调用。
- `model-only`：激活时向模型声明，永不可调用。用于编排其他工具或询问用户的工具。
- `codemode`：注册后即可调用，并列在 `codemode` 工具中。除非显式激活，否则不向模型声明。
- `deferred`：类似 `codemode`，但 codemode 工具不列出它；`tool_search` 可以找到并激活它。
- `hidden`：已注册但不可达。用 `exposure: "hidden"` 重新注册工具即可撤回它，因为工具无法注销。

`namespace: { name, aliases, description, instructions }` 把相关工具分组，正如 MCP 服务器所做。Codemode 工具会在一个标题下列出某个命名空间及其 `description`。`instructions` 保存较长的使用指南；它不会被列出，codemode 脚本用 `describeNamespace(name)` 读取。`aliases` 是脚本可用于查找该命名空间的其他名称，例如 `mcp__docs` 的服务器名 `docs`；名称与其作为脚本标识符的同名形式（`my-docs`、`my_docs`）匹配方式相同。

注册 `direct` 或 `model-only` 工具会激活它，除非它设置 `defaultActive: false`；其他暴露方式在注册时不会激活。活动集合（`pi.getActiveTools()`、`pi.setActiveTools()`）是向模型声明的工具集合，但被 `prepareLoadout` 隐藏声明的活动工具除外。`pi.getAllTools()` 报告每个工具的 `exposure`、`namespace`、`annotations` 和 `reachesTools`。

`annotations` 是关于工具行为的提示，含义同 MCP 工具注解：`readOnlyHint`、`destructiveHint`、`idempotentHint` 和 `openWorldHint`。MCP 工具携带其服务器声明的提示。缺失的提示采用 MCP 默认值：工具不是只读的，且可能具有破坏性并触及开放世界。这些提示不会被验证，但权限扩展可用它们决定哪些调用需要确认。下面为 Codex 要求批准的调用做确认：

```typescript
pi.on("tool_call", async (event, ctx) => {
  const hints = pi.getAllTools().find((tool) => tool.name === event.toolName)?.annotations;
  const needsApproval =
    hints?.destructiveHint === true ||
    (!hints?.readOnlyHint && ((hints?.destructiveHint ?? true) || (hints?.openWorldHint ?? true)));
  if (needsApproval && !(await ctx.ui.confirm("Allow tool call?", event.toolName))) {
    return { block: true, reason: `${event.toolName} was not approved` };
  }
});
```

编排其他工具的工具可以在激活时用 `prepareLoadout(loadout)` 调整模型看到的内容。它在活动工具变化时运行，收到已声明的工具、可调用的工具，以及每个注册工具及其暴露方式、命名空间和提示词指南。它返回用于已声明工具（包括自身）的替换 `descriptions`，以及 `hiddenDeclarations`：请求中省略其声明但仍保持活动可调用的活动工具。默认系统提示词会把隐藏工具排除在工具列表和规则之外，并在文件读取器被隐藏时不在技能提示中点名任何工具，因此编排工具应自行呈现它们的指南。`codemode` 只使用该钩子、`exposure`、`reachesTools` 和 `ctx.executeTool()`，因此其他工具可以用不同名称实现相同行为。

到达其他工具的工具用 `reachesTools(input)` 声明一次调用可到达哪些工具：`"all"`，或输入中可能点名它们的关键词，其中一个词指其名称包含该词的每个工具或命名空间。对于搜索或列出工具的脚本，`codemode` 返回 `"all"`，否则返回脚本中的词；`tool_search` 总是返回 `"all"`。较晚注册工具的扩展在其 `tool_call` 处理器中使用它，以便在调用运行之前完成注册该调用所需的工具，正如 MCP 扩展为仍在连接的服务器所做。只有当同名工具声明了 `reachesTools` 时，MCP 扩展才会为 MCP 工具激活 `codemode` 或 `tool_search`。

### 调用其他工具 [#calling-other-tools]

工具可以用 `ctx.executeTool(name, args, { signal, onUpdate })` 运行其他工具。`ctx.tools` 列出它可调用的工具。调用不会因工具失败而拒绝：未知工具、校验错误、被阻止的调用和抛出的错误都会作为带 `isError: true` 的结果返回。

嵌套调用会像模型发起的调用一样经过参数校验以及 `tool_call` 和 `tool_result` 处理器，并发出 `tool_execution_start`、`tool_execution_update` 和 `tool_execution_end`。所有这些事件都携带 `parentToolCallId`，其 `toolCallId` 由 Pi 分配为 `<parent id>/<n>`。这些 ID 不会作为工具调用或工具结果出现在转录中。

嵌套调用不会添加转录条目：其结果只到达调用它的工具，由该工具自行报告，例如通过 `onUpdate` 和 `details`。会话在调用工具的结果消息上以 `nestedCalls` 保留它们的有界记录（名称、参数、状态、耗时、错误；绝不含结果）。它用于压缩文件列表并显示在 HTML 导出中。每次调用超过 8 KiB 或每个工具结果超过 32 KiB 的参数会被省略，最多保留 256 次调用，`complete: false` 标记丢失过任何内容的记录。

嵌套结果（任意深度）的 `usage` 会加到调用工具的结果 `usage` 中，因此工具只报告自己的用量，而不报告它所调用工具的用量。

## MCP 服务器 [#mcp-servers]

`pi.registerMcpServer(name, config)` 为当前会话添加 MCP 服务器。`config` 的形状与 [`mcp.json`](mcp.md) 中的 `mcpServers` 条目相同：stdio 服务器用 `command`、`args`、`env` 和 `cwd`，HTTP 服务器用 `url`、`headers` 和 `oauth`，另加 `exposure`、`toolExposure`、`description`、`enabled` 和 `timeout`。

```typescript
pi.registerMcpServer("jira", { url: "https://mcp.example.com/jira", exposure: "codemode" });
pi.unregisterMcpServer("jira");
```

扩展加载期间注册的服务器会在会话开始时与 `mcp.json` 服务器一起连接；之后注册的服务器会立即连接，`pi.unregisterMcpServer()` 会关闭连接并使该服务器的工具不可达。注册不会被保存：每次加载时重新注册，例如基于扩展自己的设置。`mcp.json` 中同名的服务器优先，`/mcp` 会显示该覆盖。再次注册相同名称会替换该扩展先前的注册；由其他扩展注册的名称、无效名称和无效配置会抛出。

内置 MCP 支持会连接已注册的服务器。若无任何实现这样做（因为另一个扩展替换了它，见 [MCP](mcp.md#replace-the-built-in-mcp-support)），每次注册都会报告为扩展错误。其他 MCP 扩展也可以连接已注册的服务器：在 `session_start` 用 `pi.getMcpServers()` 读取它们，并处理 `mcp_servers_change` 事件以获知后续变化。

<a id="interact-with-the-user"></a>

## 自定义 UI [#custom-ui]

扩展可以通过 `ctx.ui` 方法与用户交互，并自定义消息/工具的渲染。

自定义组件、焦点、覆盖层、主题和渲染性能见[终端 UI](tui.md)。其中列出的示例展示了选择列表、设置切换、可取消加载器、页脚和组件。

### 对话框 [#dialogs]

```typescript
// Select from options
const choice = await ctx.ui.select("Pick one:", ["A", "B", "C"]);

// Confirm dialog
const ok = await ctx.ui.confirm("Delete?", "This cannot be undone");

// Text input
const name = await ctx.ui.input("Name:", "placeholder");

// Multi-line editor
const text = await ctx.ui.editor("Edit:", "prefilled text");

// Notification (non-blocking)
ctx.ui.notify("Done!", "info");  // "info" | "warning" | "error"
```

#### 带倒计时的定时对话框 [#timed-dialogs-with-countdown]

对话框支持 `timeout` 选项，会以实时倒计时显示自动关闭：

```typescript
// Dialog shows "Title (5s)" → "Title (4s)" → ... → auto-dismisses at 0
const confirmed = await ctx.ui.confirm(
  "Timed Confirmation",
  "This dialog will auto-cancel in 5 seconds. Confirm?",
  { timeout: 5000 }
);

if (confirmed) {
  // User confirmed
} else {
  // User cancelled or timed out
}
```

**超时时的返回值：**
- `select()` 返回 `undefined`
- `confirm()` 返回 `false`
- `input()` 返回 `undefined`

#### 用 AbortSignal 手动关闭 [#manual-dismissal-with-abortsignal]

要获得更多控制（例如区分超时与用户取消），请使用 `AbortSignal`：

```typescript
const controller = new AbortController();
const timeoutId = setTimeout(() => controller.abort(), 5000);

const confirmed = await ctx.ui.confirm(
  "Timed Confirmation",
  "This dialog will auto-cancel in 5 seconds. Confirm?",
  { signal: controller.signal }
);

clearTimeout(timeoutId);

if (confirmed) {
  // User confirmed
} else if (controller.signal.aborted) {
  // Dialog timed out
} else {
  // User cancelled (pressed Escape or selected "No")
}
```

完整示例见 [examples/extensions/timed-confirm.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/timed-confirm.ts)。

#### 程序状态类型 [#program-status-kind]

对话框等待期间，支持[程序状态](terminal-setup.md#program-status)的终端会把 pi 显示为阻塞，消息为标题的第一行。`confirm()` 报告 `"permission"`，`select()` 和 `input()` 报告 `"question"`。当对话框询问其他内容时传入 `blockedKind`，例如批准某个操作的选择框：

```typescript
const choice = await ctx.ui.select("Deploy to production?", ["Deploy", "Deploy and tag", "Cancel"], {
  blockedKind: "permission", // "permission" | "question" | "auth"
});
```

### 组件、状态与页脚 [#widgets-status-and-footer]

```typescript
// Status in footer (persistent until cleared)
ctx.ui.setStatus("my-ext", "Processing...");
ctx.ui.setStatus("my-ext", undefined);  // Clear

// Working loader (shown during streaming)
ctx.ui.setWorkingMessage("Thinking deeply...");
ctx.ui.setWorkingMessage();  // Restore default
ctx.ui.setWorkingVisible(false);  // Hide the built-in working loader row entirely
ctx.ui.setWorkingVisible(true);   // Show the built-in working loader row

// Working indicator (shown during streaming)
ctx.ui.setWorkingIndicator({ frames: [ctx.ui.theme.fg("accent", "●")] });  // Static dot
ctx.ui.setWorkingIndicator({
  frames: [
    ctx.ui.theme.fg("dim", "·"),
    ctx.ui.theme.fg("muted", "•"),
    ctx.ui.theme.fg("accent", "●"),
    ctx.ui.theme.fg("muted", "•"),
  ],
  intervalMs: 120,
});
ctx.ui.setWorkingIndicator({ frames: [] });  // Hide indicator
ctx.ui.setWorkingIndicator();  // Restore default spinner

// Widget above editor (default)
ctx.ui.setWidget("my-widget", ["Line 1", "Line 2"]);
// Widget below editor
ctx.ui.setWidget("my-widget", ["Line 1", "Line 2"], { placement: "belowEditor" });
ctx.ui.setWidget("my-widget", (tui, theme) => new Text(theme.fg("accent", "Custom"), 0, 0));
ctx.ui.setWidget("my-widget", undefined);  // Clear

// Custom footer (replaces built-in footer entirely)
// footerData provides the git branch and extension statuses from setStatus()
ctx.ui.setFooter((tui, theme, footerData) => ({
  render(width) { return [theme.fg("dim", "Custom footer")]; },
  invalidate() {},
}));
ctx.ui.setFooter(undefined);  // Restore built-in footer

// Custom header shown at startup above the chat
ctx.ui.setHeader((tui, theme) => new Text(theme.fg("accent", "my-project"), 0, 0));
ctx.ui.setHeader(undefined);  // Restore built-in header

// Label shown for hidden thinking blocks
ctx.ui.setHiddenThinkingLabel("Reasoning...");
ctx.ui.setHiddenThinkingLabel();  // Restore default

// Raw terminal input (interactive mode only); return { consume: true } to swallow it
const unsubscribe = ctx.ui.onTerminalInput((data) => undefined);

// Terminal title
ctx.ui.setTitle("pi - my-project");

// Editor text
ctx.ui.setEditorText("Prefill text");
const current = ctx.ui.getEditorText();

// Paste into editor (triggers paste handling, including collapse for large content)
ctx.ui.pasteToEditor("pasted content");

// Stack custom autocomplete behavior on top of the built-in provider
ctx.ui.addAutocompleteProvider((current) => ({
  triggerCharacters: ["#"],
  async getSuggestions(lines, line, col, options) {
    const beforeCursor = (lines[line] ?? "").slice(0, col);
    const match = beforeCursor.match(/(?:^|[ \t])#([^\s#]*)$/);
    if (!match) {
      return current.getSuggestions(lines, line, col, options);
    }

    return {
      prefix: `#${match[1] ?? ""}`,
      items: [{ value: "#2983", label: "#2983", description: "Extension API for autocomplete" }],
    };
  },
  applyCompletion(lines, line, col, item, prefix) {
    return current.applyCompletion(lines, line, col, item, prefix);
  },
  shouldTriggerFileCompletion(lines, line, col) {
    return current.shouldTriggerFileCompletion?.(lines, line, col) ?? true;
  },
}));

// Tool output expansion
const wasExpanded = ctx.ui.getToolsExpanded();
ctx.ui.setToolsExpanded(true);
ctx.ui.setToolsExpanded(wasExpanded);

// Custom editor (vim mode, emacs mode, etc.)
ctx.ui.setEditorComponent((tui, theme, keybindings) => new VimEditor(tui, theme, keybindings));
const currentEditor = ctx.ui.getEditorComponent();
ctx.ui.setEditorComponent((tui, theme, keybindings) =>
  new WrappedEditor(tui, theme, keybindings, currentEditor?.(tui, theme, keybindings))
);
ctx.ui.setEditorComponent(undefined);  // Restore default editor

// Theme management (see themes.md for creating themes)
const themes = ctx.ui.getAllThemes();  // [{ name: "dark", path: "/..." | undefined }, ...]
const lightTheme = ctx.ui.getTheme("light");  // Load without switching
const result = ctx.ui.setTheme("light");  // Switch by name
if (!result.success) {
  ctx.ui.notify(`Failed: ${result.error}`, "error");
}
ctx.ui.setTheme(lightTheme!);  // Or switch by Theme object
ctx.ui.theme.fg("accent", "styled text");  // Access current theme
```

自定义工作指示帧会原样渲染。若想加颜色，请自行把颜色加入帧字符串，例如用 `ctx.ui.theme.fg(...)`。

### 自动补全提供者 [#autocomplete-providers]

用 `ctx.ui.addAutocompleteProvider()` 在内置斜杠命令和路径提供者之上叠加自定义自动补全逻辑。为 `$` 之类的自定义自然触发设置 `triggerCharacters`。

典型模式：

- 检查光标之前的文本
- 当你的扩展专用语法匹配时返回自己的建议
- 否则委派给 `current.getSuggestions(...)`
- 委派 `applyCompletion(...)`，除非你需要自定义插入行为

```typescript
pi.on("session_start", (_event, ctx) => {
  ctx.ui.addAutocompleteProvider((current) => ({
    triggerCharacters: ["#"],
    async getSuggestions(lines, cursorLine, cursorCol, options) {
      const line = lines[cursorLine] ?? "";
      const beforeCursor = line.slice(0, cursorCol);
      const match = beforeCursor.match(/(?:^|[ \t])#([^\s#]*)$/);
      if (!match) {
        return current.getSuggestions(lines, cursorLine, cursorCol, options);
      }

      return {
        prefix: `#${match[1] ?? ""}`,
        items: [
          { value: "#2983", label: "#2983", description: "Extension API for registering custom @ autocomplete providers" },
          { value: "#2753", label: "#2753", description: "Reload stale resource settings" },
        ],
      };
    },

    applyCompletion(lines, cursorLine, cursorCol, item, prefix) {
      return current.applyCompletion(lines, cursorLine, cursorCol, item, prefix);
    },

    shouldTriggerFileCompletion(lines, cursorLine, cursorCol) {
      return current.shouldTriggerFileCompletion?.(lines, cursorLine, cursorCol) ?? true;
    },
  }));
});
```

完整示例见 [github-issue-autocomplete.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/github-issue-autocomplete.ts)，它用 `gh issue list` 预加载最新的开放 GitHub issue 并在本地过滤，以实现快速的 `#...` 补全。它需要 GitHub CLI（`gh`）和 GitHub 仓库检出。

### 自定义组件 [#custom-components]

对于复杂 UI，使用 `ctx.ui.custom()`。它会临时用你的组件替换编辑器，直到调用 `done()`：

```typescript
import { truncateToWidth } from "@earendil-works/pi-tui";

const result = await ctx.ui.custom<boolean>((tui, theme, keybindings, done) => ({
  render(width: number): string[] {
    return [truncateToWidth(theme.fg("accent", "Press Enter to confirm, Escape to cancel"), width)];
  },
  handleInput(data: string): void {
    if (keybindings.matches(data, "tui.select.confirm")) done(true);
    else if (keybindings.matches(data, "tui.select.cancel")) done(false);
  },
  invalidate() {},
}));

if (result) {
  // User pressed Enter
}
```

回调收到：
- `tui` - TUI 实例（用于屏幕尺寸、焦点管理）
- `theme` - 用于样式的当前主题
- `keybindings` - 应用快捷键管理器（用于检查快捷键）
- `done(value)` - 调用以关闭组件并返回值

工厂函数也可以返回组件的 `Promise`。带缓存渲染的完整自定义界面见[终端 UI](tui.md#build-a-minimal-custom-screen)。

#### 覆盖层模式（实验性） [#overlay-mode-experimental]

传入 `{ overlay: true }` 可把组件渲染为浮在现有内容之上的模态窗口，而不清屏：

```typescript
const result = await ctx.ui.custom<string | null>(
  (tui, theme, keybindings, done) => new MyOverlayComponent({ onClose: done }),
  { overlay: true }
);
```

对于高级定位（锚点、边距、百分比、响应式可见性），传入 `overlayOptions`。用 `onHandle` 以编程方式控制焦点或可见性：

```typescript
const result = await ctx.ui.custom<string | null>(
  (tui, theme, keybindings, done) => new MyOverlayComponent({ onClose: done }),
  {
    overlay: true,
    overlayOptions: { anchor: "top-right", width: "50%", margin: 2 },
    onHandle: (handle) => {
      handle.focus(); // focus this overlay and bring it to the visual front
      // handle.unfocus({ target: editorComponent }); // release input to a specific component
      // handle.setHidden(true/false); // toggle visibility
      // handle.isHidden(), handle.isFocused(), handle.getBounds()
    }
  }
);
```

`overlayOptions` 也可以是函数，为动态定位重新求值。用 `done()` 结束交互；不要对由 `ctx.ui.custom()` 创建的覆盖层调用 `handle.hide()`。

有焦点的可见覆盖层可以在临时的非覆盖层自定义 UI 关闭后重新获得输入。如果你有意希望另一个组件在覆盖层仍可见时保持输入，请调用 `handle.unfocus({ target })`。传入 `{ target: null }` 会释放覆盖层且不聚焦其他组件。

完整 API 见 [`OverlayOptions` 与 `OverlayHandle`](https://github.com/earendil-works/pi/blob/main/packages/tui/src/tui.ts)，示例见 [overlay-qa-tests.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/overlay-qa-tests.ts)。

### 自定义编辑器 [#custom-editor]

用自定义实现替换主输入编辑器（vim 模式、emacs 模式等）：

```typescript
import { CustomEditor, type ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { matchesKey } from "@earendil-works/pi-tui";

class VimEditor extends CustomEditor {
  private mode: "normal" | "insert" = "insert";

  handleInput(data: string): void {
    if (matchesKey(data, "escape") && this.mode === "insert") {
      this.mode = "normal";
      return;
    }
    if (this.mode === "normal" && data === "i") {
      this.mode = "insert";
      return;
    }
    super.handleInput(data);  // App keybindings + text editing
  }
}

export default function (pi: ExtensionAPI) {
  pi.on("session_start", (_event, ctx) => {
    ctx.ui.setEditorComponent((tui, theme, keybindings) =>
      new VimEditor(tui, theme, keybindings)
    );
  });
}
```

**要点：**
- 继承 `CustomEditor`（而非基础 `Editor`）以获得应用快捷键（escape 中止、ctrl+d、切换模型）
- 对你未处理的按键调用 `super.handleInput(data)`
- 自定义编辑器默认保留独立的工作行。把 `{ embedWorkingStatus: true }` 作为 `CustomEditor` 构造函数的第四个参数传入，可改用内置的编辑器边框加载指示。
- 工厂函数从应用收到 `tui`、`theme` 和 `keybindings`
- 在 `setEditorComponent()` 之前用 `ctx.ui.getEditorComponent()` 包装先前配置的自定义编辑器
- 传 `undefined` 恢复默认：`ctx.ui.setEditorComponent(undefined)`

要与另一个已替换编辑器的扩展组合，请在设置你的工厂之前捕获先前的工厂：

```typescript
const previous = ctx.ui.getEditorComponent();
ctx.ui.setEditorComponent((tui, theme, keybindings) =>
  new MyEditor(tui, theme, keybindings, { base: previous?.(tui, theme, keybindings) })
);
```

带模式指示器的完整示例见 [modal-editor.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/modal-editor.ts)。

### 消息与条目渲染 [#message-and-entry-rendering]

为具有你 `customType` 的消息注册自定义渲染器。对应参与 LLM 上下文的内容使用消息渲染器：

```typescript
import { Text } from "@earendil-works/pi-tui";

pi.registerMessageRenderer("my-extension", (message, options, theme) => {
  const { expanded, outputPad } = options;
  let text = theme.fg("accent", `[${message.customType}] `);
  text += message.content;

  if (expanded && message.details) {
    text += "\n" + theme.fg("dim", JSON.stringify(message.details, null, 2));
  } else if (message.details) {
    text += ` (${options.keyHint("app.tools.expand", "to expand")})`;
  }

  return new Text(text, outputPad, 0);
});
```

消息通过 `pi.sendMessage()` 发送：

```typescript
pi.sendMessage({
  customType: "my-extension",  // Matches registerMessageRenderer
  content: "Status update",
  display: true,               // Show in TUI
  details: { ... },            // Available in renderer
});
```

对于不应发送给 LLM 的仅 TUI 内容，请改为渲染自定义条目：

```typescript
pi.registerEntryRenderer("my-card", (entry, options, theme) => {
  return new Text(theme.fg("accent", JSON.stringify(entry.data)));
});

pi.appendEntry("my-card", { status: "done" });
```

### 主题颜色 [#theme-colors]

所有渲染函数都收到 `theme` 对象。创建自定义主题和完整调色板见 [themes.md](themes.md)。

```typescript
// Foreground colors
theme.fg("toolTitle", text)   // Tool names
theme.fg("accent", text)      // Highlights
theme.fg("success", text)     // Success (green)
theme.fg("error", text)       // Errors (red)
theme.fg("warning", text)     // Warnings (yellow)
theme.fg("muted", text)       // Secondary text
theme.fg("dim", text)         // Tertiary text

// Text styles
theme.bold(text)
theme.italic(text)
theme.underline(text)
theme.strikethrough(text)

// Combined foreground, background, and attributes
theme.style(text, { fg: "success", bg: "toolSuccessBg", bold: true })
```

`theme.colors` 暴露具体颜色，`theme.appearance` 为 `"dark"` 或 `"light"`。见[正确应用主题](tui.md#apply-themes-correctly)。

自定义工具渲染器中的语法高亮：

```typescript
import { highlightCode, getLanguageFromPath } from "@earendil-works/pi-coding-agent";

// Highlight code with an explicit language; returns one string per line
const lines = highlightCode("const x = 1;", "typescript");

// Auto-detect language from file path
const lang = getLanguageFromPath("/path/to/file.rs");  // "rust", or undefined
const highlighted = highlightCode(code, lang);
```

<a id="handle-errors-and-shutdown"></a>

## 错误处理 [#error-handling]

- 扩展错误会被记录，智能体继续运行
- `tool_call` 错误会阻止该工具（故障安全）
- `user_bash` 错误会阻止该命令，而不是回退到本地执行
- 工具 `execute` 错误通过抛出或返回 `isError: true` 表示；抛出的错误会被捕获、作为错误结果报告给 LLM，并继续执行

<a id="ui-and-modes"></a>
<a id="account-for-each-mode"></a>

## 模式行为 [#mode-behavior]

| 模式 | `ctx.mode` | `ctx.hasUI` | 说明 |
|------|------------|-------------|-------|
| 交互式 | `"tui"` | `true` | 带终端渲染的完整 TUI |
| RPC（`--mode rpc`） | `"rpc"` | `true` | 对话框和通知通过 JSON 协议；`custom()` 返回 `undefined`，组件工厂被忽略。见 [RPC 扩展 UI](rpc-extension-ui.md) |
| JSON（`--mode json`） | `"json"` | `false` | 事件流写到 stdout；UI 方法为空操作 |
| 打印（`-p`） | `"print"` | `false` | 扩展会运行，但不能提示 |

在 TUI 专用功能（`custom()`、组件工厂、终端输入）之前使用 `ctx.mode === "tui"`。在 TUI 和 RPC 模式都能工作的对话框和通知方法之前使用 `ctx.hasUI`。

<a id="use-examples-as-the-implementation-reference"></a>

## 示例参考 [#examples-reference]

所有示例见 [examples/extensions/](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/)。

| 示例 | 说明 | 关键 API |
|---------|-------------|----------|
| **工具** |||
| `hello.ts` | 最小工具注册 | `registerTool` |
| `question.ts` | 带用户交互的工具 | `registerTool`、`ui.custom`、`renderResult` |
| `questionnaire.ts` | 多步向导工具 | `registerTool`、`ui.custom` |
| `todo.ts` | 在 `details` 中保存分支感知状态的有状态工具 | `registerTool`、`renderResult`、`registerCommand`、`on("session_start")`、`on("session_tree")` |
| `dynamic-tools.ts` | 在启动之后和命令期间注册工具 | `registerTool`、`session_start`、`registerCommand` |
| `structured-output.ts` | 带 `terminate: true` 的最终结构化输出工具 | `registerTool`、终止性工具结果 |
| `truncated-tool.ts` | 输出截断示例 | `registerTool`、`truncateHead` |
| `tic-tac-toe.ts` | 必须顺序运行的工具 | `registerTool`、`executionMode: "sequential"`、`ui.custom` |
| `tool-override.ts` | 覆盖内置 read 工具 | `registerTool`（与内置同名） |
| `built-in-tool-renderer.ts` | 内置工具的自定义渲染 | `create*ToolDefinition`、`renderCall`、`renderResult`、`renderShell` |
| `minimal-mode.ts` | 内置工具的折叠显示 | 内置工具覆盖、`renderResult` |
| **命令** |||
| `pirate.ts` | 每轮修改系统提示词 | `registerCommand`、`before_agent_start` |
| `summarize.ts` | 对话摘要命令 | `registerCommand`、`ui.custom` |
| `handoff.ts` | 跨提供商模型交接 | `registerCommand`、`ui.editor`、`ui.custom` |
| `qna.ts` | 带自定义 UI 的问答 | `registerCommand`、`ui.custom`、`setEditorText` |
| `send-user-message.ts` | 注入用户消息 | `registerCommand`、`sendUserMessage` |
| `reload-runtime.ts` | 重载命令与 LLM 工具交接 | `registerCommand`、`ctx.reload()`、`on("agent_settled")`、`sendUserMessage` |
| `shutdown-command.ts` | 优雅关闭命令 | `registerCommand`、`shutdown()` |
| **事件与门控** |||
| `permission-gate.ts` | 阻止危险命令 | `on("tool_call")`、`ui.select` |
| `project-trust.ts` | 由用户/全局或 CLI 扩展决定或推迟项目信任 | `on("project_trust")`、信任 UI、必需的信任结果 |
| `protected-paths.ts` | 阻止写入特定路径 | `on("tool_call")` |
| `confirm-destructive.ts` | 确认会话变更 | `on("session_before_switch")`、`on("session_before_fork")` |
| `dirty-repo-guard.ts` | 对脏 git 仓库警告 | `on("session_before_*")`、`exec` |
| `input-transform.ts` | 转换用户输入 | `on("input")` |
| `input-transform-streaming.ts` | 感知流式输出的输入转换 | `on("input")`、`streamingBehavior` |
| `model-status.ts` | 响应模型变化 | `on("model_select")`、`setStatus` |
| `provider-payload.ts` | 检查载荷和提供商响应头 | `on("before_provider_request")`、`on("after_provider_response")` |
| `debug-provider.ts` | 查看原始提供商流事件 | `on("provider_stream_event")`、`appendEntry`、`registerEntryRenderer` |
| `system-prompt-header.ts` | 显示系统提示词信息 | `on("agent_start")`、`getSystemPrompt` |
| `claude-rules.ts` | 从文件加载规则 | `on("session_start")`、`on("before_agent_start")` |
| `prompt-customizer.ts` | 用 `systemPromptOptions` 添加上下文感知的工具指南 | `on("before_agent_start")`、`BuildSystemPromptOptions` |
| `file-trigger.ts` | 文件监视器触发消息 | `sendMessage` |
| **压缩与会话** |||
| `custom-compaction.ts` | 自定义压缩摘要 | `on("session_before_compact")` |
| `trigger-compact.ts` | 手动触发压缩 | `compact()` |
| `git-checkpoint.ts` | 每轮执行 git stash | `on("turn_start")`、`on("tool_result")`、`on("agent_settled")`、`on("session_before_fork")`、`exec` |
| `git-merge-and-resolve.ts` | 拉取、合并并解决冲突 | `on("agent_end")`、`exec`、`sendUserMessage` |
| `auto-commit-on-exit.ts` | 关闭时提交 | `on("session_shutdown")`、`exec` |
| **UI 组件** |||
| `status-line.ts` | 页脚状态指示器 | `setStatus`、会话事件 |
| `working-indicator.ts` | 自定义流式工作指示器 | `setWorkingIndicator`、`registerCommand` |
| `github-issue-autocomplete.ts` | 通过从 `gh issue list` 预加载最近的开放 issue，在内置自动补全之上添加 `#1234` issue 补全 | `addAutocompleteProvider`、`on("session_start")`、`exec` |
| `custom-footer.ts` | 完全替换页脚 | `registerCommand`、`setFooter` |
| `custom-header.ts` | 替换启动头部 | `on("session_start")`、`setHeader` |
| `modal-editor.ts` | Vim 风格模态编辑器 | `setEditorComponent`、`CustomEditor` |
| `rainbow-editor.ts` | 自定义编辑器样式 | `setEditorComponent` |
| `widget-placement.ts` | 编辑器上方/下方的组件 | `setWidget` |
| `overlay-test.ts` | 覆盖层组件 | 带覆盖层选项的 `ui.custom` |
| `overlay-qa-tests.ts` | 全面的覆盖层测试 | `ui.custom`、所有覆盖层选项 |
| `notify.ts` | 智能体完成时的原生终端通知 | `on("agent_settled")` |
| `titlebar-spinner.ts` | 工作时在终端标题中显示 spinner | `setTitle` |
| `hidden-thinking-label.ts` | 隐藏思考块的标签 | `setHiddenThinkingLabel` |
| `border-status-editor.ts` | 编辑器边框中的状态 | `setEditorComponent`、`CustomEditor` |
| `rpc-demo.ts` | 每个 RPC 支持的 UI 方法 | RPC 模式下的 `ui.*` |
| `timed-confirm.ts` | 带超时的对话框 | 带 timeout/signal 的 `ui.confirm` |
| `mac-system-theme.ts` | 自动切换主题 | `setTheme`、`exec` |
| **复杂扩展** |||
| `plan-mode/` | 完整的计划模式实现 | 所有事件类型、`registerCommand`、`registerShortcut`、`registerFlag`、`setStatus`、`setWidget`、`sendMessage`、`setActiveTools` |
| `preset.ts` | 可保存的预设（模型、工具、思考） | `registerCommand`、`registerShortcut`、`registerFlag`、`setModel`、`setActiveTools`、`setThinkingLevel`、`appendEntry` |
| `tools.ts` | 工具开关 UI | `registerCommand`、`setActiveTools`、`SettingsList`、会话事件 |
| **远程与沙箱** |||
| `ssh.ts` | SSH 远程执行 | `registerFlag`、`on("user_bash")`、`on("before_agent_start")`、工具操作 |
| `interactive-shell.ts` | 持久 shell 会话 | `on("user_bash")` |
| `gondolin/` | 把内置工具和 `!` 命令路由进 Gondolin 微虚拟机 | 工具操作、内置工具覆盖、`on("user_bash")` |
| `subagent/` | 启动子智能体 | `registerTool`、`exec` |
| **游戏** |||
| `snake.ts` | 贪吃蛇游戏 | `registerCommand`、`ui.custom`、键盘处理 |
| `space-invaders.ts` | 太空侵略者游戏 | `registerCommand`、`ui.custom` |
| `doom-overlay/` | 覆盖层中的 Doom | 带覆盖层的 `ui.custom` |
| **提供商** |||
| `custom-provider-anthropic/` | 自定义 Anthropic 代理 | `registerProvider` |
| `custom-provider-gitlab-duo/` | GitLab Duo 集成 | 带 OAuth 的 `registerProvider` |
| `jev-router.ts` | 把规划和实现路由到不同模型的虚拟模型 | `registerVirtualModel` |
| **消息与通信** |||
| `message-renderer.ts` | 自定义消息渲染 | `registerMessageRenderer`、`sendMessage` |
| `entry-renderer.ts` | 仅 TUI 的自定义条目渲染 | `registerEntryRenderer`、`appendEntry` |
| `event-bus.ts` | 扩展间事件 | `pi.events` |
| **会话元数据** |||
| `session-name.ts` | 为选择器命名会话 | `setSessionName`、`getSessionName` |
| `bookmark.ts` | 为 /tree 标记条目 | `setLabel` |
| **其他** |||
| `commands.ts` | 列出可用斜杠命令 | `getCommands` |
| `dynamic-resources/` | 在运行时添加技能、提示词和主题 | `on("resources_discover")` |
| `inline-bash.ts` | 在用户提示词中展开内联 `!{command}` | `on("input")`、`exec` |
| `bash-spawn-hook.ts` | 执行之前调整 bash 命令、cwd 和环境 | `createBashTool`、`spawnHook` |
| `with-deps/` | 带 npm 依赖的扩展 | 带 `package.json` 的包结构 |
