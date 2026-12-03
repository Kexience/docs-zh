---
source_url: https://docs.pi.dev/latest/sdk
source_hash: sha256:30f78a074aee6ba2f60e534efcf1d1a7edd2a48b9e526662fd6aec82d13c5af1
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# SDK [#sdk]

`@earendil-works/pi-coding-agent` 把 Pi 嵌入 Node.js 或 Bun 进程。它提供对命令行应用所用智能体、会话、工具、模型和资源的直接 TypeScript 访问。

需要进程内 TypeScript 集成时使用 SDK。需要与语言无关或隔离子进程时，见 [CLI 集成](cli-integration.md)。

```typescript
import { createAgentSession } from "@earendil-works/pi-coding-agent";

const { session } = await createAgentSession();

try {
  await session.prompt("What files are in the current directory?");
  console.log(session.getLastAssistantText());
} finally {
  session.dispose();
}
```

这使用工作目录、已发现的资源、已保存的设置和已配置的凭据。`prompt()` 在运行结束时解析。

[完整的最小示例](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/01-minimal.ts)还会流式输出文本事件。所有 [SDK 示例](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/sdk/)都与仓库一起做类型检查。

<a id="session-management"></a>

## 会话生命周期 [#session-lifecycle]

`createAgentSession()` 创建一个 `AgentSession`。该会话拥有一个对话、其模型和工具、排队消息、压缩状态和扩展运行时。

通过 `session.messages`、`session.model`、`session.thinkingLevel`、`session.systemPrompt` 和 `session.getActiveToolNames()` 读取当前状态。

`session.systemPrompt` 是只读的，返回当前实际生效的系统提示词，包括尚未发送给模型的更改。工具更改会在下一次请求之前向模型声明。

<a id="sessionmanager-api"></a>

### 会话存储 [#session-storage]

会话默认持久化。`SessionManager` 拥有持久化或内存中的条目树，并跟踪其活动叶节点。分支操作改变该叶节点而不删除被放弃的分支。Pi 重建模型上下文时，管理器选择活动分支并应用压缩。

`SessionManager` 是最终模型上下文的权威来源。要恢复外部历史，请用包含这些条目的管理器构造会话。赋值 `session.agent.state.messages` 不会替换持久化上下文。

当宿主不需要会话文件时，使用内存管理器：

```typescript
import { createAgentSession, SessionManager } from "@earendil-works/pi-coding-agent";

const { session } = await createAgentSession({
  sessionManager: SessionManager.inMemory(),
});
```

创建、打开、继续、列出和分叉会话的示例见已验证的[会话示例](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/11-sessions.ts)。[会话文件格式](session-format.md)定义了持久化的 JSONL 契约，[消息类型](message-types.md)定义了转录值。精确的方法与签名请使用导出的 TypeScript 声明或 [`session-manager.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/session-manager.ts)。

`cwd` 选择用于项目资源发现、上下文文件、会话归组和内置工具路径的工作区。当目标与 `process.cwd()` 不同时，请显式传入。

`session.dispose()` 中止活动工作、使扩展上下文失效、断开与智能体的连接并移除事件监听器。会话不再需要时调用它。

`AgentSessionRuntime` 增加了 `newSession()`、`switchSession()`、`fork()` 和 `importFromJsonl()`。每个操作都会替换活动 `AgentSession`，并为目标工作目录重建服务。

运行时替换之后，订阅属于旧的 `AgentSession`，必须重新绑定。见[会话运行时示例](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/13-session-runtime.ts)。

## 提示 [#prompting]

`prompt()` 处理扩展命令，并在普通用户消息进入智能体之前展开基于文件的提示词模板。对于被接受的智能体运行，它在运行结束（包括自动重试）后解析。

在会话已经流式输出时发送的提示词必须说明是引导当前运行还是跟随其后。不带该选择的 `prompt()` 调用会被拒绝，而不是猜测。这也适用于会话空闲时发送的提示词：如果此调用在执行其 `input` 处理器或认证检查时另一个提示词启动了运行（例如同一 tick 中的两次 `prompt()` 调用），它会被排入该运行或以同样方式被拒绝。

引导消息在当前的助手轮次及其工具调用之后进入。后续消息在当前运行完成待办工作之后进入。`steer()` 和 `followUp()` 直接暴露这些行为，若输入被排队（包括被扩展转换之后）则返回 `"queued"`，若被扩展消费则返回 `"handled"`。

`abort()` 停止活动操作并等待会话变为空闲。`waitForIdle()` 只等待而不中止。

## 订阅事件 [#subscribing-to-events]

当宿主需要流式输出时，请在提示之前订阅：

```typescript
const unsubscribe = session.subscribe((event) => {
  if (event.type === "message_update" && event.assistantMessageEvent.type === "text_delta") {
    process.stdout.write(event.assistantMessageEvent.delta);
  }
});

try {
  await session.prompt("Explain this repository");
} finally {
  unsubscribe();
}
```

会话事件报告消息更新、工具执行、队列、压缩、重试和运行生命周期变化。

`message_end` 包含权威的已完成消息。`agent_end` 标记一次底层智能体运行的结束，但之后仍可能有自动恢复或排队的工作。

当宿主需要知道 Pi 不会再自动继续时，使用 `agent_settled`。

## 配置会话 [#configuring-a-session]

没有覆盖时，工厂会创建一个 `ModelRuntime`、文件支持的 `SettingsManager`、持久化 `SessionManager`、`DefaultResourceLoader` 以及配置的默认工具。

每个边界都可以显式提供：

- `modelRuntime`、`model`、`thinkingLevel` 和 `scopedModels` 控制模型访问与选择。
- `settingsManager` 提供合并后的设置或内存配置。
- `sessionManager` 提供持久化或内存中的对话历史。
- `resourceLoader` 提供扩展、技能、提示词模板、主题和上下文文件。
- `tools`、`noTools`、`excludeTools` 和 `customTools` 控制活动工具集。

想要标准发现并带有选定覆盖时，使用 `DefaultResourceLoader`。当宿主完全拥有资源存储与发现时，提供自定义 `ResourceLoader`。

<a id="inlineextension"></a>

内联扩展工厂可通过 `DefaultResourceLoader` 提供。只有当某个内联扩展在诊断和启动输出中需要稳定名称时，才给它 `InlineExtension` 名称。带 `replaceable: true` 的具名内联扩展，如果另一个扩展注册了与它在加载期间注册的工具、命令或标志同名的项，则会被排除，而不是两者都加载并产生冲突。CLI 内置的 codemode、工具搜索和 MCP 扩展是可替换的。带 `builtin: true` 的具名条目不是内联扩展：它提供 `builtin:<name>` 扩展的代码，后者像已配置的扩展文件一样加载。它默认加载，列在 `pi config` 中，并可通过 `extensions` 设置中的 `-builtin:<name>` 或 `noExtensions` 禁用；`additionalExtensionPaths: ["builtin:<name>"]` 可显式加载它。它在项目信任确定之后加载，因此无法处理 `project_trust`。CLI 的内置扩展就使用这一机制。

<a id="codemode-mcp"></a>

CLI 把 `codemode`、`tool_search` 和 MCP 作为内置扩展加载。SDK 会话不会；请把 `createCodemodeExtension()`、`createToolSearchExtension()` 和 `createMcpExtension()` 加入 `DefaultResourceLoader` 的 `extensionFactories`。`codemode` 和 `tool_search` 以未激活状态注册：通过 `defaultTools` 设置启用它们（`["+codemode", "+tool_search"]` 会保留其他默认工具），或让 MCP 扩展激活它们：对带 `codemode` 暴露方式的服务器激活 `codemode`，对带 `deferred` 暴露方式的服务器激活 `tool_search`。MCP 扩展在 `session_start` 时连接其服务器，因此要调用 `session.bindExtensions()`。见 [Codemode 与 MCP](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/14-codemode-mcp.ts)。

针对[模型](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/02-custom-model.ts)、[工具](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/05-tools.ts)、[扩展](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/06-extensions.ts)和[完全控制](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/12-full-control.ts)的专题示例。

## 示例 [#examples]

| 示例 | 用途 |
|---|---|
| [最小示例](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/01-minimal.ts) | 创建、提示、观察并释放会话 |
| [自定义模型](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/02-custom-model.ts) | 选择模型和思考级别 |
| [系统提示词](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/03-custom-prompt.ts) | 替换或追加系统提示词 |
| [技能](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/04-skills.ts) | 发现、过滤和添加技能 |
| [工具](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/05-tools.ts) | 选择内置工具及其工作目录 |
| [扩展](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/06-extensions.ts) | 加载基于文件的和内联的扩展 |
| [上下文文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/07-context-files.ts) | 添加或替换项目指令 |
| [提示词模板](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/08-prompt-templates.ts) | 添加文件式提示词模板 |
| [凭据](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/09-api-keys-and-oauth.ts) | 配置凭据和模型存储 |
| [设置](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/10-settings.ts) | 提供文件支持或内存中的设置 |
| [会话](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/11-sessions.ts) | 控制会话持久化与恢复 |
| [完全控制](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/12-full-control.ts) | 替换默认发现与状态服务 |
| [会话运行时](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/13-session-runtime.ts) | 安全替换活动会话 |
| [Codemode 与 MCP](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/sdk/14-codemode-mcp.ts) | 添加 `codemode`、`tool_search` 和 MCP 扩展 |

<a id="exports"></a>

## 资源 [#resources]

- [选择模型](models.md)涵盖模型选择与兼容端点；[提供商](providers.md)涵盖凭据和提供商专用设置。
- [配置](configuration.md)解释常规发现与设置；[设置](settings.md)列出每个设置项。
- [会话与上下文](sessions.md)解释会话行为；[会话文件格式](session-format.md)定义持久化条目；[消息类型](message-types.md)定义共享的转录值。
- [扩展](extensions.md)、[技能](skills.md)和[提示词模板](prompt-templates.md)记录通过 `ResourceLoader` 提供的资源。
- [CLI 集成](cli-integration.md)涵盖进程内 SDK 集成之外的打印、JSON 和 RPC 替代方案。
