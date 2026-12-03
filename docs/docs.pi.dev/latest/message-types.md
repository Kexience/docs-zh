---
source_url: https://docs.pi.dev/latest/message-types
source_hash: sha256:4dc1befb84d59716cfa561a52c3208cd7b9805409258ae296ecf507c3128e7c6
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 消息类型 [#message-types]

Pi 在 SDK 状态、生命周期事件、RPC 响应和持久化的会话消息条目中使用 `AgentMessage` 值。本页定义这些共享消息及其内容块。

消息时间戳是 Unix 毫秒时间戳，与[会话条目](session-format.md#entry-base)上的 ISO 8601 时间戳不同。

源码定义：

- [`packages/ai/src/types.ts`](https://github.com/earendil-works/pi/blob/main/packages/ai/src/types.ts) 定义面向提供商的消息和内容块。
- [`packages/agent/src/types.ts`](https://github.com/earendil-works/pi/blob/main/packages/agent/src/types.ts) 定义可扩展的 `AgentMessage` 联合类型。
- [`packages/coding-agent/src/core/messages.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/messages.ts) 添加编码智能体的消息角色。

## 内容块 [#content-blocks]

### TextContent [#textcontent]

```typescript
interface TextContent {
  type: "text";
  text: string;
  textSignature?: string;
}
```

`textSignature` 包含提供商专用的消息元数据，请将其视为不透明。

### ImageContent [#imagecontent]

```typescript
interface ImageContent {
  type: "image";
  data: string;
  mimeType: string;
}
```

`data` 是 base64 编码的图片数据。`mimeType` 标识其媒体类型，如 `image/png` 或 `image/jpeg`。

### ThinkingContent [#thinkingcontent]

```typescript
interface ThinkingContent {
  type: "thinking";
  thinking: string;
  thinkingSignature?: string;
  redacted?: boolean;
}
```

思考签名包含提供商专用的重放数据，请将其视为不透明。被编辑（redacted）的块可能没有可见的思考文本，但仍在 `thinkingSignature` 中保留加密载荷。

### ToolCall [#toolcall]

```typescript
interface ToolCall {
  type: "toolCall";
  id: string;
  name: string;
  arguments: Record<string, any>;
  thoughtSignature?: string;
  namespace?: string;
}
```

`thoughtSignature` 是提供商专用的。`namespace` 标识动态加载或带命名空间的工具的 OpenAI Responses 命名空间。

## 用量 [#usage]

助手消息总是包含用量。当工具执行了嵌套模型工作时，工具结果也可以包含用量。

```typescript
interface Usage {
  input: number;
  output: number;
  cacheRead: number;
  cacheWrite: number;
  cacheWrite1h?: number;
  reasoning?: number;
  totalTokens: number;
  cost: {
    input: number;
    output: number;
    cacheRead: number;
    cacheWrite: number;
    total: number;
  };
}
```

存在时，`reasoning` 已包含在 `output` 中；不要再次相加。`cacheWrite1h` 是 `cacheWrite` 中按一小时保留写入的子集。

## 基础消息 [#base-messages]

### SystemMessage [#systemmessage]

```typescript
interface SystemMessage {
  role: "system";
  content: string | TextContent[];
  sections?: Record<string, string | null>;
  toolsAdded?: Tool[];
  toolsRemoved?: ToolReference[];
  timestamp: number;
}
```

开头的系统消息声明初始提示词和工具。之后的系统消息可以追加指令、替换或移除具名提示词区段，以及添加或移除工具。按顺序重放它们即可得到当前状态。

### UserMessage [#usermessage]

```typescript
interface UserMessage {
  role: "user";
  content: string | (TextContent | ImageContent)[];
  timestamp: number;
}
```

### AssistantMessage [#assistantmessage]

```typescript
interface AssistantMessage {
  role: "assistant";
  content: (TextContent | ThinkingContent | ToolCall)[];
  api: string;
  provider: string;
  model: string;
  responseModel?: string;
  responseId?: string;
  providerThinkingLevel?: string;
  thinkingLevel?: ModelThinkingLevel;
  diagnostics?: AssistantMessageDiagnostic[];
  usage: Usage;
  stopReason: "pending" | "stop" | "length" | "toolUse" | "error" | "aborted" | "deferred";
  deferred?: DeferredHandle;
  errorMessage?: string;
  rawStopReason?: string;
  endTurn?: boolean;
  timestamp: number;
}
```

`responseModel` 记录提供商报告的具体模型（当提供商报告时），可能与请求的模型相同。`responseId`、`providerThinkingLevel`、`thinkingLevel`、`diagnostics` 和 `rawStopReason` 保留提供商或运行时细节。

`"pending"` 用于流式传输中的部分助手消息。`message_end` 中的已完成消息具有终止停止原因，Pi 不会把 `"pending"` 助手消息持久化到会话 JSONL。

`"deferred"` 响应带有 `DeferredHandle`，包含取回它所需的提供商数据：

```typescript
interface DeferredHandle {
  provider: string;
  modelId: string;
  api: string;
  id: string;
  expiresAt?: number;
  pollAfterMs?: number;
  data?: JsonValue;
}
```

### ToolResultMessage [#toolresultmessage]

```typescript
interface ToolResultMessage<TDetails = any> {
  role: "toolResult";
  toolCallId: string;
  toolName: string;
  content: (TextContent | ImageContent)[];
  details?: TDetails;
  usage?: Usage;
  nestedCalls?: NestedToolCalls;
  isError: boolean;
  timestamp: number;
}
```

`details` 因工具而异。可选的 `usage` 报告该工具执行的嵌套模型工作，并计入全会话统计，但不属于主模型调用用量。`nestedCalls` 记录该工具对其他工具所发起调用的有界元数据：

```typescript
interface NestedToolCalls {
  calls: NestedToolCallRecord[];
  complete: boolean;
}

interface NestedToolCallRecord {
  id: string;
  name: string;
  arguments?: JsonObject;
  argumentsBytes?: number;
  status: "ok" | "error" | "unfinished";
  durationMs?: number;
  error?: string;
}
```

## 编码智能体消息 [#coding-agent-messages]

coding-agent 包用四种角色扩展 `AgentMessage`。

### BashExecutionMessage [#bashexecutionmessage]

由直接 shell 命令创建，包括 RPC 的 [`bash`](rpc-commands.md#bash) 命令。它不是 LLM 工具结果。

```typescript
interface BashExecutionMessage {
  role: "bashExecution";
  command: string;
  output: string;
  exitCode: number | undefined;
  cancelled: boolean;
  truncated: boolean;
  fullOutputPath?: string;
  fullOutputError?: string; // why the full output could not be saved, when truncated
  excludeFromContext?: boolean;
  timestamp: number;
}
```

除非 `excludeFromContext` 为 true，Pi 会在下一次模型请求之前把该消息转换为用户角色文本。

### CustomMessage [#custommessage]

在扩展发送上下文消息时创建。

```typescript
interface CustomMessage<T = unknown> {
  role: "custom";
  customType: string;
  content: string | (TextContent | ImageContent)[];
  display: boolean;
  details?: T;
  timestamp: number;
}
```

Pi 会为其模型请求把内容转换为用户消息。`display` 控制终端渲染；`details` 不会发送给模型。

### BranchSummaryMessage [#branchsummarymessage]

```typescript
interface BranchSummaryMessage {
  role: "branchSummary";
  summary: string;
  fromId: string | null;
  timestamp: number;
}
```

Pi 从持久化的 `branch_summary` 条目创建该上下文消息。

### CompactionSummaryMessage [#compactionsummarymessage]

```typescript
interface CompactionSummaryMessage {
  role: "compactionSummary";
  summary: string;
  tokensBefore: number;
  timestamp: number;
}
```

Pi 从持久化的 `compaction` 条目创建该上下文消息。

## AgentMessage 联合类型 [#agentmessage-union]

在编码智能体中，该联合类型等价于：

```typescript
type AgentMessage =
  | SystemMessage
  | UserMessage
  | AssistantMessage
  | ToolResultMessage
  | BashExecutionMessage
  | CustomMessage
  | BranchSummaryMessage
  | CompactionSummaryMessage;
```

在更底层的 agent 包中，`AgentMessage` 为 `Message | CustomAgentMessages[keyof CustomAgentMessages]`。应用可以通过 TypeScript 声明合并添加角色，因此使用方在接收来自增强宿主的消息时应容忍未知的自定义角色。
