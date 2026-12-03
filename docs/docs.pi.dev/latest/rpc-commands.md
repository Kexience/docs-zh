---
source_url: https://docs.pi.dev/latest/rpc-commands
source_hash: sha256:a9b930a96292138e3f06dc9d1346294814eb481b83d77ac705e5047ff7abc2b9
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# RPC 命令 [#rpc-commands]

本参考列出 [RPC 模式](rpc.md)下 stdin 接受的全部命令。每条命令和响应都是一个 JSON 对象。共享消息值使用[消息类型](message-types.md)。

## 提示 [#prompting]

### prompt [#prompt]

向智能体发送用户提示词。命令响应在提示词被接受、排队或处理后发出。接受之后事件会继续异步流式输出。

```json
{"id": "req-1", "type": "prompt", "message": "Hello, world!"}
```

带图片：
```json
{"type": "prompt", "message": "What's in this image?", "images": [{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}]}
```

**流式输出期间**：如果智能体已在流式输出，必须指定 `streamingBehavior` 来排队消息：

```json
{"type": "prompt", "message": "New instruction", "streamingBehavior": "steer"}
```

- `"steer"`：在智能体运行时排队该消息。它会在当前助手轮次执行完工具调用之后、下一次 LLM 调用之前投递。
- `"followUp"`：等到智能体结束。仅在智能体停止时投递。

如果智能体正在流式输出且未指定 `streamingBehavior`，命令会返回错误。

**扩展命令**：如果消息是扩展命令（如 `/mycommand`），即使在流式输出期间也会立即执行。扩展命令通过 `pi.sendMessage()` 自行管理其 LLM 交互。

**输入展开**：技能命令（`/skill:name`）和提示词模板（`/template`）在发送/排队之前展开。

响应：
```json
{"id": "req-1", "type": "response", "command": "prompt", "success": true, "data": {"disposition": "started"}}
```

`data.disposition` 为 `"handled"` 表示扩展命令或输入处理器消费了提示词，为 `"queued"` 表示 Pi 在运行期间排队了它，为 `"started"` 表示 Pi 接受它以启动运行。这描述的是提交的提示词，而不是扩展启动的独立工作，也不保证完成。

`success: true` 表示提示词已被接受、排队或立即处理。`success: false` 表示提示词在接受之前就被拒绝。接受之后的失败通过普通事件和消息流报告，而不是同一请求 ID 的第二个 `response`。

`images` 字段是可选的。每张图片使用 `ImageContent` 格式：`{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}`。

### steer [#steer]

在智能体运行时排队一条引导消息。它会在当前助手轮次执行完工具调用之后、下一次 LLM 调用之前投递。技能命令和提示词模板会展开。不允许扩展命令（请改用 `prompt`）。

```json
{"type": "steer", "message": "Stop and do this instead"}
```

带图片：
```json
{"type": "steer", "message": "Look at this instead", "images": [{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}]}
```

`images` 字段是可选的。每张图片使用 `ImageContent` 格式（与 `prompt` 相同）。

响应：
```json
{"type": "response", "command": "steer", "success": true, "data": {"disposition": "queued"}}
```

`data.disposition` 为 `"handled"` 表示输入处理器消费了该引导消息，为 `"queued"` 表示 Pi 排队了它（包括被处理器转换之后）。它不保证该消息仍在队列中。

如何控制引导消息的处理见 [set_steering_mode](#set_steering_mode)。

### follow_up [#follow_up]

排队一条后续消息，在智能体结束后处理。仅在智能体没有更多工具调用或引导消息时投递。技能命令和提示词模板会展开。不允许扩展命令（请改用 `prompt`）。

```json
{"type": "follow_up", "message": "After you're done, also do this"}
```

带图片：
```json
{"type": "follow_up", "message": "Also check this image", "images": [{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}]}
```

`images` 字段是可选的。每张图片使用 `ImageContent` 格式（与 `prompt` 相同）。

响应：
```json
{"type": "response", "command": "follow_up", "success": true, "data": {"disposition": "queued"}}
```

`data.disposition` 的 `"handled"` 或 `"queued"` 含义与 `steer` 相同，适用于这条后续消息。

如何控制后续消息的处理见 [set_follow_up_mode](#set_follow_up_mode)。

### abort [#abort]

中止当前操作并等待会话变为空闲后再响应。

```json
{"type": "abort"}
```

响应：
```json
{"type": "response", "command": "abort", "success": true}
```

### clear_queue [#clear_queue]

移除排队的引导和后续消息并返回其文本。

```json
{"type": "clear_queue"}
```

响应：
```json
{
  "type": "response",
  "command": "clear_queue",
  "success": true,
  "data": {
    "steering": ["Change direction"],
    "followUp": ["Summarize when finished"]
  }
}
```

要实现交互式的 Esc 行为，请在 `abort` 之前发送 `clear_queue`，然后把返回的文本恢复到客户端编辑器中。当排队消息仍留在会话中时，`abort` 会继续处理它们。

### new_session [#new_session]

开始一个全新会话。可由 `session_before_switch` 扩展事件处理器取消。

```json
{"type": "new_session"}
```

带可选的父会话跟踪：
```json
{"type": "new_session", "parentSession": "/path/to/parent-session.jsonl"}
```

响应：
```json
{"type": "response", "command": "new_session", "success": true, "data": {"cancelled": false}}
```

如果被扩展取消：
```json
{"type": "response", "command": "new_session", "success": true, "data": {"cancelled": true}}
```

## 状态 [#state]

### get_state [#get_state]

获取当前会话状态。

```json
{"type": "get_state"}
```

响应：
```json
{
  "type": "response",
  "command": "get_state",
  "success": true,
  "data": {
    "model": {...},
    "thinkingLevel": "medium",
    "isStreaming": false,
    "isCompacting": false,
    "steeringMode": "all",
    "followUpMode": "one-at-a-time",
    "sessionFile": "/path/to/session.jsonl",
    "sessionId": "abc123",
    "sessionName": "my-feature-work",
    "autoCompactionEnabled": true,
    "messageCount": 5,
    "pendingMessageCount": 0
  }
}
```

`model` 字段是完整的 [Model](#model-object) 对象，未选择模型时省略。`sessionName` 字段是通过 `set_session_name` 设置的显示名，未设置时省略。

### get_messages [#get_messages]

获取对话中的所有消息。

```json
{"type": "get_messages"}
```

响应：
```json
{
  "type": "response",
  "command": "get_messages",
  "success": true,
  "data": {"messages": [...]}
}
```

消息是 `AgentMessage` 对象（见[消息类型](message-types.md)）。

## 模型 [#model]

### set_model [#set_model]

切换到指定模型。

```json
{"type": "set_model", "provider": "anthropic", "modelId": "claude-sonnet-4-20250514"}
```

响应包含完整的 [Model](#model-object) 对象：
```json
{
  "type": "response",
  "command": "set_model",
  "success": true,
  "data": {...}
}
```

### cycle_model [#cycle_model]

循环到下一个可用模型。只有一个可用模型时返回 `null` 数据。

```json
{"type": "cycle_model"}
```

响应：
```json
{
  "type": "response",
  "command": "cycle_model",
  "success": true,
  "data": {
    "model": {...},
    "thinkingLevel": "medium",
    "isScoped": false
  }
}
```

`model` 字段是完整的 [Model](#model-object) 对象。

### get_available_models [#get_available_models]

列出所有已配置的模型。

```json
{"type": "get_available_models"}
```

响应包含完整的 [Model](#model-object) 对象数组：
```json
{
  "type": "response",
  "command": "get_available_models",
  "success": true,
  "data": {
    "models": [...]
  }
}
```

## 思考 [#thinking]

### set_thinking_level [#set_thinking_level]

为支持推理/思考的模型设置该级别。

```json
{"type": "set_thinking_level", "level": "high"}
```

级别：`"off"`、`"minimal"`、`"low"`、`"medium"`、`"high"`、`"xhigh"`、`"max"`

`"xhigh"` 和 `"max"` 仅在所选模型支持时提供。包括 GPT-5.6 在内的一些模型同时提供两者。

响应：
```json
{"type": "response", "command": "set_thinking_level", "success": true}
```

### cycle_thinking_level [#cycle_thinking_level]

在可用思考级别间循环。模型不支持思考时返回 `null` 数据。

```json
{"type": "cycle_thinking_level"}
```

响应：
```json
{
  "type": "response",
  "command": "cycle_thinking_level",
  "success": true,
  "data": {"level": "high"}
}
```

### get_available_thinking_levels [#get_available_thinking_levels]

列出当前模型支持的思考级别。不支持推理的模型返回 `["off"]`。

```json
{"type": "get_available_thinking_levels"}
```

响应：
```json
{
  "type": "response",
  "command": "get_available_thinking_levels",
  "success": true,
  "data": {
    "levels": ["off", "minimal", "low", "medium", "high"]
  }
}
```

## 队列模式 [#queue-modes]

### set_steering_mode [#set_steering_mode]

控制引导消息（来自 `steer`）的投递方式。

```json
{"type": "set_steering_mode", "mode": "one-at-a-time"}
```

模式：
- `"all"`：在当前助手轮次执行完其工具调用后投递所有引导消息
- `"one-at-a-time"`：每个完成的助手轮次投递一条引导消息（默认）

响应：
```json
{"type": "response", "command": "set_steering_mode", "success": true}
```

### set_follow_up_mode [#set_follow_up_mode]

控制后续消息（来自 `follow_up`）的投递方式。

```json
{"type": "set_follow_up_mode", "mode": "one-at-a-time"}
```

模式：
- `"all"`：智能体结束时投递所有后续消息
- `"one-at-a-time"`：每次智能体完成投递一条后续消息（默认）

响应：
```json
{"type": "response", "command": "set_follow_up_mode", "success": true}
```

## 压缩 [#compaction]

### compact [#compact]

手动压缩对话上下文以减少令牌用量。

```json
{"type": "compact"}
```

带自定义指令：
```json
{"type": "compact", "customInstructions": "Focus on code changes"}
```

响应：
```json
{
  "type": "response",
  "command": "compact",
  "success": true,
  "data": {
    "summary": "Summary of conversation...",
    "firstKeptEntryId": "abc123",
    "tokensBefore": 150000,
    "estimatedTokensAfter": 32000,
    "usage": {
      "input": 32000,
      "output": 1200,
      "cacheRead": 0,
      "cacheWrite": 0,
      "totalTokens": 33200,
      "cost": {"input": 0.01, "output": 0.02, "cacheRead": 0, "cacheWrite": 0, "total": 0.03}
    },
    "details": {}
  }
}
```

`estimatedTokensAfter` 是在压缩后立即对重建消息上下文的启发式估算，不是提供商精确的令牌计数。`usage` 报告生成摘要的 LLM 调用，自定义压缩处理器可能省略它。

### set_auto_compaction [#set_auto_compaction]

在上下文接近满时启用或禁用自动压缩。

```json
{"type": "set_auto_compaction", "enabled": true}
```

响应：
```json
{"type": "response", "command": "set_auto_compaction", "success": true}
```

## 重试 [#retry]

### set_auto_retry [#set_auto_retry]

对临时错误（过载、速率限制、5xx）启用或禁用自动重试。

```json
{"type": "set_auto_retry", "enabled": true}
```

响应：
```json
{"type": "response", "command": "set_auto_retry", "success": true}
```

### abort_retry [#abort_retry]

中止进行中的重试（取消延迟并停止重试）。

```json
{"type": "abort_retry"}
```

响应：
```json
{"type": "response", "command": "abort_retry", "success": true}
```

## Bash [#bash]

### bash [#bash]

执行 shell 命令并把输出加入对话上下文。命令运行时输出以 `bash_execution_update` 事件流式输出；响应包含最终结果。

```json
{"id": "req-1", "type": "bash", "command": "ls -la"}
```

当命令输出应存入会话但在下一次提示词时从模型上下文中省略时，把 `excludeFromContext` 设为 `true`。

包含 `id` 可将流式的 `bash_execution_update` 事件与该命令关联。

响应：
```json
{
  "id": "req-1",
  "type": "response",
  "command": "bash",
  "success": true,
  "data": {
    "output": "total 48\ndrwxr-xr-x ...",
    "exitCode": 0,
    "cancelled": false,
    "truncated": false
  }
}
```

如果输出被截断，会包含 `fullOutputPath`，或在完整输出无法保存时（例如临时目录已满）包含带原因的 `fullOutputError`：
```json
{
  "type": "response",
  "command": "bash",
  "success": true,
  "data": {
    "output": "truncated output...",
    "exitCode": 0,
    "cancelled": false,
    "truncated": true,
    "fullOutputPath": "/tmp/pi-bash-abc123.log"
  }
}
```

**bash 结果如何到达 LLM：**

`bash` 命令立即执行并返回一个 `BashResult`。在内部，会创建一条 `BashExecutionMessage` 并存入智能体的消息状态。

发送下一条 `prompt` 命令时，Pi 会在把上下文消息发送给模型之前转换它们。除非 `excludeFromContext` 为 true，`BashExecutionMessage` 会变成如下格式的 `UserMessage`：

````
Ran `ls -la`
```
total 48
drwxr-xr-x ...
```
````

这意味着：
1. 包含的 bash 输出在**下一条提示词**时到达模型，而不是立即到达。
2. 提示词之前可以运行多条 bash 命令；Pi 会包含每个未设置 `excludeFromContext` 的输出。

### abort_bash [#abort_bash]

中止正在运行的 bash 命令。

```json
{"type": "abort_bash"}
```

响应：
```json
{"type": "response", "command": "abort_bash", "success": true}
```

## 会话 [#session]

### get_session_stats [#get_session_stats]

获取令牌用量、费用统计和当前上下文窗口用量。

```json
{"type": "get_session_stats"}
```

响应：
```json
{
  "type": "response",
  "command": "get_session_stats",
  "success": true,
  "data": {
    "sessionFile": "/path/to/session.jsonl",
    "sessionId": "abc123",
    "userMessages": 5,
    "assistantMessages": 5,
    "toolCalls": 12,
    "toolResults": 12,
    "totalMessages": 22,
    "tokens": {
      "input": 50000,
      "output": 10000,
      "cacheRead": 40000,
      "cacheWrite": 5000,
      "total": 105000
    },
    "cost": 0.45,
    "contextUsage": {
      "tokens": 60000,
      "contextWindow": 200000,
      "percent": 30
    }
  }
}
```

`tokens` 和 `cost` 涵盖整个会话中的助手消息、工具报告的用量以及压缩/分支摘要生成。`contextUsage` 包含用于压缩和页脚显示的实际当前上下文窗口估算。

没有可用模型或上下文窗口时省略 `contextUsage`。在压缩后、新的压缩后助手回复提供有效用量数据之前，`contextUsage.tokens` 和 `contextUsage.percent` 为 `null`。

### export_html [#export_html]

把会话导出为 HTML 文件。

```json
{"type": "export_html"}
```

带自定义路径：
```json
{"type": "export_html", "outputPath": "/tmp/session.html"}
```

响应：
```json
{
  "type": "response",
  "command": "export_html",
  "success": true,
  "data": {"path": "/tmp/session.html"}
}
```

### switch_session [#switch_session]

加载另一个会话文件。可由 `session_before_switch` 扩展事件处理器取消。

```json
{"type": "switch_session", "sessionPath": "/path/to/session.jsonl"}
```

响应：
```json
{"type": "response", "command": "switch_session", "success": true, "data": {"cancelled": false}}
```

如果扩展取消了切换：
```json
{"type": "response", "command": "switch_session", "success": true, "data": {"cancelled": true}}
```

### fork [#fork]

从活动分支上较早的用户消息创建新分叉。可由 `session_before_fork` 扩展事件处理器取消。返回被分叉消息的文本。

```json
{"type": "fork", "entryId": "abc123"}
```

响应：
```json
{
  "type": "response",
  "command": "fork",
  "success": true,
  "data": {"text": "The original prompt text...", "cancelled": false}
}
```

如果扩展取消了分叉：
```json
{
  "type": "response",
  "command": "fork",
  "success": true,
  "data": {"cancelled": true}
}
```

### clone [#clone]

把当前活动分支在当前位置复制到新会话。可由 `session_before_fork` 扩展事件处理器取消。

```json
{"type": "clone"}
```

响应：
```json
{
  "type": "response",
  "command": "clone",
  "success": true,
  "data": {"cancelled": false}
}
```

如果扩展取消了克隆：
```json
{
  "type": "response",
  "command": "clone",
  "success": true,
  "data": {"cancelled": true}
}
```

### get_fork_messages [#get_fork_messages]

获取可从中分叉的用户消息。

```json
{"type": "get_fork_messages"}
```

响应：
```json
{
  "type": "response",
  "command": "get_fork_messages",
  "success": true,
  "data": {
    "messages": [
      {"entryId": "abc123", "text": "First prompt..."},
      {"entryId": "def456", "text": "Second prompt..."}
    ]
  }
}
```

### get_entries [#get_entries]

按追加顺序获取所有会话条目（不含会话头）。会话是带稳定 ID 的仅追加条目树，因此条目 ID 可作为持久游标：把你已经见过的最后一个条目 ID 作为 `since` 传入，即可只获取严格在其之后的条目，即使客户端重启也有效。与 `get_messages` 不同，这包括压缩前的历史和被放弃的分支。

```json
{"type": "get_entries"}
```

带游标：
```json
{"type": "get_entries", "since": "abc123"}
```

响应：
```json
{
  "type": "response",
  "command": "get_entries",
  "success": true,
  "data": {
    "entries": [
      {"type": "message", "id": "def456", "parentId": "abc123", "timestamp": "...", "message": {"role": "user", "...": "..."}}
    ],
    "leafId": "def456"
  }
}
```

`leafId` 是当前叶条目（空会话为 `null`）的 ID，客户端可在一轮内判断活动分支是否移动。如果 `since` 不匹配任何条目 ID，响应为 `success: false`。

### get_tree [#get_tree]

把会话作为条目树获取。每个节点为 `{entry, children, label?, labelTimestamp?}`。结果是数组，因为导航 API 可以创建多个根；父链断裂的孤立条目也会作为根出现。

```json
{"type": "get_tree"}
```

响应：
```json
{
  "type": "response",
  "command": "get_tree",
  "success": true,
  "data": {
    "tree": [
      {
        "entry": {"type": "message", "id": "abc123", "parentId": null, "...": "..."},
        "children": [
          {"entry": {"type": "message", "id": "def456", "parentId": "abc123", "...": "..."}, "children": []}
        ]
      }
    ],
    "leafId": "def456"
  }
}
```

### get_last_assistant_text [#get_last_assistant_text]

获取最后一条助手消息的文本内容。来自中止或失败轮次、或仅调用工具而无文本的消息会被跳过。

```json
{"type": "get_last_assistant_text"}
```

响应：
```json
{
  "type": "response",
  "command": "get_last_assistant_text",
  "success": true,
  "data": {"text": "The assistant's response..."}
}
```

不存在助手文本时 `text` 值为 `null`。

### set_session_name [#set_session_name]

为当前会话设置显示名。名称会出现在会话列表中并帮助识别会话。

```json
{"type": "set_session_name", "name": "my-feature-work"}
```

响应：
```json
{
  "type": "response",
  "command": "set_session_name",
  "success": true
}
```

当前会话名可通过 `get_state` 的 `sessionName` 字段获取。要在启动 RPC 模式时设置初始名称，请向 `pi --mode rpc` 进程传入 `--name <name>` 或 `-n <name>`。

## 可发现命令 [#discoverable-commands]

### get_commands [#get_commands]

获取可用命令（扩展命令、提示词模板和技能）。在 `prompt` 命令中给名称加上 `/` 前缀即可运行。

```json
{"type": "get_commands"}
```

响应：
```json
{
  "type": "response",
  "command": "get_commands",
  "success": true,
  "data": {
    "commands": [
      {
        "name": "fix-tests",
        "description": "Fix failing tests",
        "source": "prompt",
        "sourceInfo": {
          "path": "/home/user/myproject/.pi/agent/prompts/fix-tests.md",
          "source": "local",
          "scope": "project",
          "origin": "top-level"
        }
      }
    ]
  }
}
```

每个命令包含：
- `name`：命令名（使用 `/name`）
- `description`：人类可读的描述（扩展命令可选）
- `source`：命令类型：
  - `"extension"`：在扩展中通过 `pi.registerCommand()` 注册
  - `"prompt"`：从提示词模板 `.md` 文件加载
  - `"skill"`：从技能目录加载（名称以 `skill:` 为前缀）
- `sourceInfo`：注册该命令的资源的元数据：
  - `path`：资源的绝对路径
  - `source`：Pi 的发现方式，如 `"local"`、`"auto"` 或 `"cli"`
  - `scope`：`"user"`、`"project"` 或 `"temporary"`
  - `origin`：直接加载的资源为 `"top-level"`，包资源为 `"package"`
  - `baseDir`：包的基目录（如适用）

**注意**：内置 TUI 命令（`/settings`、`/hotkeys` 等）不包含在内。它们只在交互模式下处理，通过 `prompt` 发送也不会执行。

## Model 对象 [#model-object]

模型命令返回完整的已配置模型定义。费用以每百万令牌的美元计。

```json
{
  "id": "claude-sonnet-4-20250514",
  "name": "Claude Sonnet 4",
  "api": "anthropic-messages",
  "provider": "anthropic",
  "baseUrl": "https://api.anthropic.com",
  "reasoning": true,
  "input": ["text", "image"],
  "contextWindow": 200000,
  "maxTokens": 16384,
  "cost": {
    "input": 3.0,
    "output": 15.0,
    "cacheRead": 0.3,
    "cacheWrite": 3.75
  }
}
```

模型配置见[配置兼容端点](models.md#configure-a-compatible-endpoint)。在 TypeScript 中请使用 `@earendil-works/pi-ai` 导出的 `Model` 类型。
