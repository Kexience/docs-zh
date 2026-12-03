---
source_url: https://omp.sh/docs/sdk
source_hash: sha256:0661bdcdddcc29c302878c6f17de9f03ae70ce495ed207521c9d3701e5c136d5
translated_at: 2026-12-03T10:56:24+08:00
translation_version: 1
---

# SDK

> 在你自己的 Bun 应用里运行 omp 会话、流式接收它们的事件，并给智能体提供调用你代码的工具。

SDK 就是作为库的 omp 智能体。你的应用创建会话、发送提示词并接收事件，全在一个进程里。它与 CLI 运行的是同一个智能体，工具、设置和凭据都相同。

当你的宿主是运行在 Bun 上的 TypeScript 或 JavaScript 时用 SDK。其他语言，或想把 omp 放在独立进程里，用 [RPC](rpc.md)。从 shell 脚本发一条提示词，用[无头模式](headless.md)。

## 安装

```sh
bun add @oh-my-pi/pi-coding-agent
```

该包需要 Bun 1.4.4 或更新版本。它不能在 Node.js 上运行。

会话使用 omp 已有的凭据。第一条提示词之前，先用 `omp` 和 `/login` 登录一次，或设置 provider API key，例如 `ANTHROPIC_API_KEY`。见 [Provider](providers.md)。

## 运行一条提示词

创建 `embed.ts`：

```ts
import { createAgentSession } from "@oh-my-pi/pi-coding-agent";

const { session, modelFallbackMessage } = await createAgentSession({
  cwd: process.cwd(),
});

if (modelFallbackMessage) {
  console.error(modelFallbackMessage);
}

const unsubscribe = session.subscribe((event) => {
  if (
    event.type === "message_update" &&
    event.assistantMessageEvent.type === "text_delta"
  ) {
    process.stdout.write(event.assistantMessageEvent.delta);
  }
});

try {
  await session.prompt("Summarize this repository in three bullets.");
  process.stdout.write("\n");
} finally {
  unsubscribe();
  await session.dispose();
}
```

在 omp 应该工作的项目里运行它：

```sh
bun run embed.ts
```

答案边写边流到你的终端。`prompt()` 在智能体结束其轮次时解析，包括沿途的每一次工具调用。

## 会话会自行拾取什么

`createAgentSession()` 不带任何选项也能工作。你省略的一切，它都像 CLI 那样发现：

- 你的凭据及其解锁的模型；
- 你的[设置](settings.md)，全局和项目；
- 项目的[上下文文件](context-files.md)、[技能](skills.md)、规则、提示词模板和斜杠命令；
- 扩展、[MCP 服务器](mcp.md)和语言服务器；
- 设置里启用的内置工具；
- omp 常规会话存储里的一个已保存会话文件。

所以在你已经用 omp 的项目里创建的会话，表现就像 omp 在那里一样。只为你应用需要自己掌控的部分传选项。

| 选项 | 默认值 | 传它来 |
| --- | --- | --- |
| `cwd` | 进程工作目录 | 在另一个项目上工作。 |
| `additionalDirectories` | 无 | 添加更多工作区目录。 |
| `sessionManager` | 为 `cwd` 保存的会话 | 把会话留在内存里，或续接已保存的。 |
| `model` | 从会话、再设置中选择 | 使用一个具体的模型对象。 |
| `modelPattern` | 无 | 像 `--model` 那样按名称选模型，例如 `"opus"` 或 `"openai/gpt-5.2"`。 |
| `thinkingLevel` | 来自设置 | 设置思考级别，例如 `"low"` 或 `"high"`。 |
| `settings` | 你的设置文件 | 使用你在代码里构建的设置。 |
| `systemPrompt` | omp 的系统提示词 | 替换提示词，或传一个编辑默认值的函数。 |
| `appendSystemPrompt` | 无 | 在默认提示词后追加固定指令。 |
| `toolNames` | 设置里启用的工具 | 按名字索要特定内置工具。 |
| `restrictToolNames` | `false` | 让 `toolNames` 成为完整工具列表。 |
| `customTools` | 无 | 给智能体由你应用实现的工具。 |
| `extensions` | 无 | 加载你代码里定义的扩展。 |
| `additionalExtensionPaths` | 无 | 加载额外扩展文件。 |
| `disableExtensionDiscovery` | `false` | 跳过用户和项目的扩展。 |
| `enableMCP` | `true` | 关闭 MCP 服务器发现。 |
| `enableLsp` | `true` | 关闭语言服务器。 |
| `autoApprove` | `false` | 批准每次工具调用，像 `--auto-approve`。 |
| `deadline` | 无 | 在某个墙钟时间（Unix 毫秒）停止会话。 |

`createAgentSession()` 返回的不只是会话。多数宿主用到的字段是 `session`、`modelFallbackMessage`（omp 无法使用所请求模型时设置，含原因）和 `mcpManager`。

## 把会话留在内存或磁盘

默认会保存对话，之后你可以用 `omp --resume` 在终端 UI 里打开它。对请求范围的工作、不该留下任何痕迹的，把它留在内存里：

```ts
import { createAgentSession, SessionManager } from "@oh-my-pi/pi-coding-agent";

const { session } = await createAgentSession({
  sessionManager: SessionManager.inMemory(),
});
```

要继续早先的工作，交给会话一个指向它的管理器：

```ts
// The most recent session for this project
const recent = await SessionManager.continueRecent(process.cwd());

// Or pick one from the list
const sessions = await SessionManager.list(process.cwd());
const chosen = await SessionManager.open(sessions[0].path);

const { session } = await createAgentSession({ sessionManager: chosen });
```

`session.sessionFile` 是已保存文件的路径，内存会话则为 `undefined`。已保存会话包含什么见[会话](sessions.md)，文件布局见[会话格式](session-format.md)。

## 在代码里选择模型与设置

让 omp 发现凭据，然后你自己挑模型和设置：

```ts
import {
  createAgentSession,
  discoverAuthStorage,
  ModelRegistry,
  SessionManager,
  Settings,
} from "@oh-my-pi/pi-coding-agent";

const authStorage = await discoverAuthStorage();
const modelRegistry = new ModelRegistry(authStorage);
await modelRegistry.refresh();

const model = modelRegistry.getAvailable()[0];
if (!model) {
  throw new Error("No model is available. Sign in with omp first.");
}

const settings = Settings.isolated({
  "compaction.enabled": true,
  "retry.enabled": true,
});

const { session } = await createAgentSession({
  authStorage,
  modelRegistry,
  model,
  thinkingLevel: "medium",
  settings,
  sessionManager: SessionManager.inMemory(),
  enableMCP: false,
});
```

`Settings.isolated()` 只用你传入的键构建设置，其他一概不要，因此用户的设置文件不会渗进你的应用。`getAvailable()` 只返回有可用凭据的模型。

如果你同时传 `authStorage` 和 `modelRegistry`，请用同一个 `authStorage` 对象构建注册表。会话创建会拒绝不匹配的一对。

## 对事件作出反应

`session.subscribe(listener)` 返回一个移除监听器的函数。这些是多数宿主会处理的事件：

| 事件 | 用它来 |
| --- | --- |
| `message_update` | 流式输出。`assistantMessageEvent.type` 是 `text_delta`、`thinking_delta`、`toolcall_start` / `toolcall_delta` / `toolcall_end` 步骤、`done` 或 `error`。 |
| `message_start`、`message_end` | 拿到每条完整的用户、助手和工具结果消息。 |
| `tool_execution_start`、`tool_execution_update`、`tool_execution_end` | 展示工具进度。结束事件带 `result` 和 `isError`。 |
| `turn_start`、`turn_end` | 标记一次模型响应及其工具结果。 |
| `agent_start`、`agent_end` | 标记一次运行。`agent_end` 只触发一次，即确认没有东西能继续该运行时。 |
| `agent_pause` | 知道模型停下了但运行仍开着，例如后台任务或子代理在工作。 |
| `auto_compaction_start`、`auto_compaction_end` | 显示 omp 正在压缩上下文。 |
| `auto_retry_start`、`auto_retry_end` | 显示 omp 正在重试失败的 provider 请求。 |
| `queue_update` | 显示等待投递的消息。 |
| `notice` | 展示来自会话的信息性、警告或错误消息。 |

会话不会等你的监听器。如果监听器做缓慢或异步的工作且顺序重要，请自己排队那项工作。

## 在智能体工作时继续输入

| 调用 | 作用 |
| --- | --- |
| `session.prompt(text, options?)` | 发送提示词。传 `{ images }` 附加图片。 |
| `session.steer(text)` | 在下一个安全点把消息投递给正在运行的轮次。 |
| `session.followUp(text)` | 在智能体本将停止时排队一条消息。 |
| `session.abort()` | 取消正在运行的轮次，并等到智能体空闲。 |

轮次运行时调用 `prompt()` 需要在其选项里带 `streamingBehavior: "steer"` 或 `"followUp"`。直接调用 `steer()` 或 `followUp()` 表达的是同一件事，更直白。

当扩展的某个斜杠命令处理了该文本而没有调用模型时，`prompt()` 返回 `false`，否则返回 `true`。

## 等待后台工作

智能体可以启动比其轮次活得更久的后台任务和子代理。它们的结果会唤醒会话并开始另一轮。在读取最终答案或释放会话之前，等整个运行结束：

```ts
await session.prompt("Run the test suite in the background and fix what fails.");
await session.waitForRunEnd();

console.log(session.getLastAssistantText());
```

`session.isRunActive` 告诉你运行是否仍开着，而不必等待。

## 从你的应用给智能体一个工具

自定义工具是一个对象，含名称、描述、参数 schema 和一个 `execute` 函数。用包导出的 `z` 构建 schema。

```ts
import {
  createAgentSession,
  type CustomTool,
  z,
} from "@oh-my-pi/pi-coding-agent";

const lookupTicket: CustomTool = {
  name: "lookup_ticket",
  label: "Lookup ticket",
  description: "Fetch a support ticket by its public ticket ID.",
  parameters: z.object({ ticketId: z.string() }),

  async execute(_toolCallId, { ticketId }, _onUpdate, _context, signal) {
    const response = await fetch(
      `https://support.example.test/tickets/${encodeURIComponent(ticketId)}`,
      { signal },
    );

    if (!response.ok) {
      return {
        content: [{ type: "text", text: `Ticket lookup failed (${response.status}).` }],
        isError: true,
      };
    }

    return {
      content: [{ type: "text", text: JSON.stringify(await response.json()) }],
    };
  },
};

const { session } = await createAgentSession({
  customTools: [lookupTicket],
});
```

三点能让工具表现良好：

- 把 `signal` 传给任何可被取消的东西。`session.abort()` 通过它到达你的代码。
- 对模型能反应的失败返回 `isError: true`，例如“找不到”。只在取消或 bug 时抛错。
- 在 `execute` 里检查权限。schema 校验参数形状，不校验这个用户能否读那张工单。

想打包工具、钩子和命令以便在你的应用之外复用，请改为写扩展。见[编写扩展](extension-authoring.md)。

## 限制智能体能做什么

`toolNames` 是索要工具；单靠它不会移除其他工具。要让它成为完整列表，加上 `restrictToolNames: true`。受限会话还会排除 MCP 服务器、扩展、自定义命令和语言服务器，除非你显式索要。

```ts
const { session } = await createAgentSession({
  toolNames: ["read", "grep", "glob"],
  restrictToolNames: true,
});
```

你自己的 `customTools` 会被排除在受限会话之外，除非你在 `toolNames` 里列出它们的名字并设置 `allowRestrictedCustomTools: true`。

工具审批遵循用户的 `tools.approvalMode` 设置，默认批准一切。如果该设置或某个逐工具策略要求确认，而你的宿主无法显示提示，该调用被拒绝并告知模型原因。传 `autoApprove: true` 批准每次调用，或用 `Settings.isolated({ "tools.approvalMode": "write" })` 在代码里设置模式。见[工具审批](approvals.md)。

## 压缩上下文或交接

长会话会自行压缩。想在你选择的时刻做：

```ts
// Summarize older history in place
await session.compact("Keep the decisions about the importer.");

// Write a handoff document and continue from it
await session.compact("Focus on what is left to do.", { mode: "handoff" });
```

调用 `session.abortCompaction()` 可取消任一操作。每种方法保留什么见[上下文与压缩](context.md)。

## 在一个进程里运行多个会话

每个顶层会话把自己注册到名字 `Main` 下，而一个注册表只允许一个 `Main`。要并行运行独立会话，给每个自己的注册表：

```ts
import { AgentRegistry, createAgentSession } from "@oh-my-pi/pi-coding-agent";

const { session } = await createAgentSession({
  agentRegistry: new AgentRegistry(),
});
```

## 清理

总要释放会话，即使发生错误之后。`dispose()` 停止正在运行的工作、关闭会话的后台任务、浏览器标签页和 MCP 连接，并关闭会话文件。调用两次是安全的。

如果你的宿主有自己的异步关闭步骤，先调用 `session.beginDispose()`。它立刻对新工作关闭会话，所以你在关闭期间不会有新工作开始：

```ts
session.beginDispose();
await closeMyOwnResources();
await session.dispose();
```

导入 SDK 不会安装信号处理器。你的应用决定 `SIGINT` 和 `SIGTERM` 时发生什么。

## 处理失败

| 什么失败 | 你如何看到 |
| --- | --- |
| 会话创建：选项不对，或 `authStorage` 与 `modelRegistry` 不匹配 | `createAgentSession()` 拒绝。 |
| 续接的会话其已存模型不再可用 | `createAgentSession()` 以 `Could not restore model <provider/id>` 拒绝。传 `model` 选一个。 |
| 没有模型或凭据 | `session.prompt()` 拒绝。用 `omp` 登录、设置 API key 变量，或传自己的 `authStorage`。 |
| 前一条提示词仍在运行时发了第二条 | `session.prompt()` 拒绝，除非你传 `streamingBehavior`。 |
| provider 请求 | 一个 `message_update` 事件的 `assistantMessageEvent.type` 为 `"error"`，以及最终助手消息的 `stopReason: "error"`。 |
| 工具调用 | `tool_execution_end` 带 `isError: true`。模型看到错误，通常会试别的做法。 |
| 请求的模型没找到 | `modelFallbackMessage` 被设置，并解释 omp 改用了什么。展示给你的用户。 |

## 在 SDK 与 RPC 之间选择

| | SDK | RPC |
| --- | --- | --- |
| 宿主语言 | Bun 上的 TypeScript 或 JavaScript | 任何能启动进程并解析 JSON 的东西 |
| omp 在哪里运行 | 你的进程内部 | 子进程里 |
| 你的工具 | 直接调用的函数 | 你的宿主通过 stdio 回答的请求 |
| omp 崩溃时 | 你的进程受影响 | 只有子进程退出 |

该包还导出 `RpcClient`，一个 RPC 协议的 TypeScript 客户端，用于你想把 omp 放在子进程里而宿主仍是 Bun 的场景。见 [RPC](rpc.md#使用客户端库)。

## 相关

- [RPC](rpc.md)：用 JSON 行从任何语言驱动 omp
- [编写扩展](extension-authoring.md)：打包工具、钩子和命令以便复用
- [无头模式与 CI](headless.md)：从脚本发一条提示词，不写代码
- [设置](settings.md)：可以传给 `Settings.isolated()` 的键
