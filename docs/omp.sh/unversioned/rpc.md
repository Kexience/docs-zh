---
source_url: https://omp.sh/docs/rpc
source_hash: sha256:b76fc556185910b02220b311eadd04bb90f4273cc8e773491fb496bcbf662501
translated_at: 2026-12-03T10:56:24+08:00
translation_version: 1
---

# RPC

> 把 omp 作为子进程启动，通过每行交换一个 JSON 对象，从任何语言驱动一个完整会话。

RPC 模式把 omp 作为没有终端 UI 的长生命周期进程运行。你的程序把命令写进它的 stdin，从它的 stdout 读取响应和事件，每行一个 JSON 对象。任何能启动进程并解析 JSON 的东西都能用它。

当你的程序需要一个能保持打开的会话时用 RPC：多条提示词、流式输出、引导、取消、切换模型或回答审批请求。最接近的替代品范围更窄：

| 你想做的事 | 使用 |
| --- | --- |
| 跑一条提示词并读答案 | [无头模式与 CI](headless.md)：`omp -p` 或 `omp --mode json` |
| 从同一进程里的 Bun 应用调用 omp | [SDK](sdk.md) |
| 连接讲 Agent Client Protocol 的编辑器 | [编辑器（ACP）](acp.md) |
| 从任何语言驱动会话 | RPC，即本页 |

## 以 RPC 模式启动 omp

```sh
omp --mode rpc --no-session
```

`--no-session` 让对话不进入会话存储。省掉它就像其他会话一样保存。常规启动参数这里也有效：`--model`、`--cwd`、`--config`、`--approval-mode` 以及 [CLI 参考](cli.md)里的其余参数。

用三条独立的管道启动进程：

- **stdin**：你写命令，每行一个 JSON 对象，都以换行结尾。
- **stdout**：omp 写响应、事件和请求，那里不会出现别的东西。
- **stderr**：日志和诊断。不要喂给 JSON 解析器。

omp 写的第一行是 `ready` 帧。发任何东西之前先等它。

## 发送提示词并读取答案

一次完整交互看起来像这样。`→` 行是你发送的；其余是 omp 写的。

```text
  {"type":"ready","protocolVersion":1,"supportedProtocolVersions":[1,2],"maxFrameBytes":1048576,"maxReassembledFrameBytes":67108864,"supportsBashExcludeFromContext":true}
→ {"id":"p1","type":"prompt","message":"Reply with only the word ok"}
  {"id":"p1","type":"response","command":"prompt","success":true}
  {"type":"agent_start"}
  {"type":"message_update","messageId":"msg-2","assistantMessageEvent":{"type":"text_delta","contentIndex":0,"delta":"ok"},"message":{"role":"assistant","content":[]}}
  {"type":"agent_end","messages":[],"isTerminal":true,"yielded":true}
  {"type":"prompt_result","id":"p1","agentInvoked":true,"status":"completed","sessionSettled":true}
  {"type":"session_settled"}
```

每条提示词都会发生三件事：

1. 带你的 `id` 的 **`response`** 表示提示词已被接受。它不表示工作完成。
2. 智能体工作时**事件**流式到达。
3. 带你的 `id` 的 **`prompt_result`** 说明提示词如何结束。

下面是用 Python 标准库写的同一个交互客户端：

```python
import json
import subprocess

proc = subprocess.Popen(
    ["omp", "--mode", "rpc", "--no-session"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    bufsize=1,
)

def send(frame):
    proc.stdin.write(json.dumps(frame) + "\n")
    proc.stdin.flush()

frames = (json.loads(line) for line in proc.stdout)

ready = next(frames)
if ready.get("type") != "ready":
    raise RuntimeError(f"expected ready, got {ready!r}")

send({"id": "p1", "type": "prompt", "message": "Reply with only the word ok"})

text = []
for frame in frames:
    kind = frame.get("type")

    if kind == "response" and frame.get("id") == "p1":
        if not frame["success"]:
            raise RuntimeError(frame["error"])
        if frame.get("data", {}).get("agentInvoked") is False:
            break  # a slash command handled it; no agent turn follows

    elif kind == "message_update":
        event = frame["assistantMessageEvent"]
        if event["type"] == "text_delta":
            text.append(event["delta"])

    elif kind == "prompt_result" and frame.get("id") == "p1":
        if frame["status"] != "completed":
            detail = frame.get("error", {}).get("message", frame["status"])
            raise RuntimeError(f"prompt failed: {detail}")
        break

proc.stdin.close()      # tells omp to shut down
for _ in frames:        # keep reading until omp closes stdout
    pass
proc.wait()

print("".join(text))
```

这个客户端是最小的。它会跳过 omp 可以向你发送的请求，而真实宿主必须回答；见[回答 omp 的请求](#回答-omp-的请求)。

## 知道提示词何时完成

给每条命令一个 `id`。omp 在 `response` 和 `prompt_result` 上回显它，而这是把答案与问题匹配的唯一可靠方式。不要依赖帧到达的顺序。

提示词以两种方式之一结束：

- `response` 带 `"data": {"agentInvoked": false}`。某个斜杠命令当场处理了该提示词，之后不会有 `prompt_result`。
- 到达一个带相同 `id` 的 `prompt_result` 帧。

| `prompt_result` 字段 | 含义 |
| --- | --- |
| `status` | `completed`、`aborted` 或 `error`。 |
| `error` | 在 `status: "error"` 时出现：`message`、`retryable`，已知时还有 `provider`、`model`、`httpStatus`。`code: "cost_cap"` 表示会话达到其支出上限。 |
| `agentInvoked` | 提示词在没有智能体轮次的情况下完成时为 `false`。 |
| `sessionSettled` | 没有东西还在运行时为 `true`。后台任务或子代理仍能唤醒智能体时为 `false`。 |

provider 请求失败不是命令失败。`response` 仍说 `success: true`；失败表现为 `prompt_result.status: "error"`。

**已回答与已结束。** `prompt_result` 表示智能体已作答。如果智能体启动了后台任务或子代理，它们的结果之后还能开始更多轮次。当没有任何东西能再次唤醒会话时，omp 写一个 `session_settled` 帧。在 `prompt_result` 上展示答案；在关闭或回收进程之前等 `session_settled`。

## 跟踪工作进展

| 事件 | 用它来 |
| --- | --- |
| `message_update` | 流式输出。`assistantMessageEvent.type` 是 `text_delta`、`thinking_delta` 或工具调用步骤。 |
| `message_start`、`message_end` | 拿到每条完整消息。`message_end` 是权威版本。 |
| `tool_execution_start`、`tool_execution_update`、`tool_execution_end` | 显示哪个工具在运行、进度和结果。 |
| `agent_start`、`agent_end` | 标记一次运行。`isTerminal: false` 的 `agent_end` 表示运行继续。 |
| `auto_retry_start`、`auto_compaction_start` | 解释一次暂停：omp 正在重试请求或压缩上下文。 |
| `queue_update` | 显示等待投递的消息。 |
| `notice` | 显示信息性、警告或错误消息。 |

每个 `message_start`、`message_update` 和 `message_end` 都带一个 `messageId`，同一条消息保持不变。

保留你在 `message_end` 里收到的消息。不要把 `agent_end.messages` 当成对话记录：大运行时，omp 会省略已经发给你的消息。

忽略你不认识的事件类型。新类型会随时间加入。要只接收你处理的事件，发送带事件名列表的 `set_event_filter`。

## 在智能体工作时继续输入

| 命令 | 作用 |
| --- | --- |
| `steer` | 在下一个安全点把消息投递给正在运行的轮次。 |
| `follow_up` | 在智能体本将停止时排队一条消息。 |
| 带 `streamingBehavior` 的 `prompt` | 同上，逐提示词选择：`"steer"` 或 `"followUp"`。 |

```json
{"id":"s1","type":"steer","message":"Skip the migration files."}
```

你早前的提示词仍在运行时发送的普通 `prompt` 会失败，除非它带 `streamingBehavior`。

`queue_update` 事件列出等待中的内容。要收回一条排队消息，发送带其文本和队列（`"steering"` 或 `"followUp"`）的 `remove_queued_message`。

## 取消工作

| 命令 | 它停止什么 |
| --- | --- |
| `abort` | 正在运行的轮次。仍开着的提示词以 `status: "aborted"` 结束。 |
| `abort_and_prompt` | 正在运行的轮次，然后用一步启动新提示词。 |
| `abort_and_restore_queue` | 正在运行的轮次，并归还你排队的消息，以便你放回输入框。 |
| `abort_retry` | 待执行的自动重试。 |
| `abort_bash` | 你用 `bash` 命令启动的 shell 命令。 |

## 回答 omp 的请求

stdout 上有些帧是给你宿主的问题。每个都有 `id`，omp 会等到你用该 `id` 回复。你自己的命令挂着时也要持续读 stdout，否则一个轮次可能卡在你从未看到的问题上。

### 审批与对话框

当工具调用需要审批，或扩展打开对话框时，omp 发送 `extension_ui_request`：

```json
{"type":"extension_ui_request","id":"ui_7","method":"confirm","title":"Confirm","message":"Continue?","timeout":30000}
```

在 stdin 上回复：

```json
{"type":"extension_ui_response","id":"ui_7","confirmed":true}
```

| `method` | 用以下内容回复 |
| --- | --- |
| `select` | `value`：所选选项的标签。工具审批以 `select` 形式到达，其选项就是审批选项。 |
| `confirm` | `confirmed`：`true` 或 `false`。 |
| `input`、`editor` | `value`：文本。 |
| `form` | `data`：按名称提交的字段。请求在 `html` 里带一个完整的 HTML 表单。 |
| `notify`、`setStatus`、`setWidget`、`set_editor_text`、`open_url` | 什么都不用。它们只是通知你。 |
| `cancel` | 什么都不用。关闭 `targetId` 指名的对话框。 |

要忽略任何问题，回复 `"cancelled": true`。

默认 omp 批准每次工具调用，所以审批请求只在用户设置或你的 `--approval-mode` 参数要求时出现。见[工具审批](approvals.md)。

omp 问多少取决于你如何启动它：

| 启动方式 | 你收到的对话框 |
| --- | --- |
| `--mode rpc` | 工具审批和扩展对话框。 |
| `--mode rpc-ui` | 上面这些，以及智能体用 `ask` 工具向用户提的问题，以 `form` 请求发送。 |
| `--mode rpc --no-ui` | 除你启动的 `login` 的登录步骤外，没有。扩展对话框取默认答案，需要审批的工具调用被拒绝。 |

只有你的宿主能渲染表单时才选 `rpc-ui`。未回答的 `form` 会阻塞该轮次。

### 你自己的工具

注册由你宿主实现的工具，智能体就能像其他工具一样调用它们：

```json
{"id":"t1","type":"set_host_tools","tools":[{"name":"lookup_ticket","description":"Fetch a support ticket by ID.","parameters":{"type":"object","properties":{"ticketId":{"type":"string"}},"required":["ticketId"],"additionalProperties":false}}]}
```

智能体调用其中一个时，omp 发送：

```json
{"type":"host_tool_call","id":"host_1","toolCallId":"toolu_123","toolName":"lookup_ticket","arguments":{"ticketId":"T-42"}}
```

运行该工具并用相同 `id` 回复：

```json
{"type":"host_tool_result","id":"host_1","result":{"content":[{"type":"text","text":"T-42 is open."}]}}
```

在顶层加 `"isError": true` 报告失败。先发送带 `partialResult` 的 `host_tool_update` 帧流式报告进度。如果 omp 发送 `host_tool_cancel`，停止 `targetId` 指名的调用。

再次发送 `set_host_tools` 会替换整个集合。

### 你自己的 URL scheme

`set_host_uri_schemes` 让你的宿主提供虚拟文件。注册 `db` 这类 scheme 之后，读取 `db://users/42` 会以 `host_uri_request` 到达，你用携带 `content` 的 `host_uri_result` 回答。把 scheme 标为 `writable` 也能收到写入。帧的形状在[参考](#来自-omp-的请求及其回复)里。

## 读取并改变会话状态

| 你想做的事 | 发送 |
| --- | --- |
| 查看模型、思考级别、会话文件、队列和上下文用量 | `get_state` |
| 列出模型并切换 | `get_available_models`，然后用 `provider` 和 `modelId` 调 `set_model` |
| 改变思考级别 | 带 `level` 的 `set_thinking_level` |
| 在同一进程里开始新对话 | `new_session` |
| 打开已保存会话 | 带 `sessionPath` 的 `switch_session` |
| 把进程绑到一个会话目录并继续最新的 | 带 `sessionDir` 的 `open_session` |
| 读对话记录 | `get_messages_page`，沿 `nextCursor` 直到它消失 |
| 立刻压缩上下文 | `compact` |
| 列出用户可输入的斜杠命令 | `get_available_commands` |
| 不经过模型运行一条 shell 命令 | 带 `command` 的 `bash` |
| 登录某个 provider | `get_login_providers`，然后带 `providerId` 的 `login` |

`bash` 与其他命令并行运行，所以它的响应可能在你之后发送的命令响应之后才到达。

你用 `set_model`、`set_thinking_level` 以及队列与重试命令所做的改变只作用于本会话，不编辑用户的设置文件。

## 处理错误

失败的命令返回普通响应，进程继续运行：

```json
{"id":"m1","type":"response","command":"set_model","success":false,"error":"Model not found: provider/model"}
```

| 情况 | 你会看到 |
| --- | --- |
| 不是有效 JSON 的行 | 一个 `"command":"parse"` 且无 `id` 的失败响应。下一行照常读取。 |
| provider 请求失败 | `status: "error"` 的 `prompt_result`。 |
| 扩展抛错 | 一个 `extension_error` 帧，不是响应。 |
| 启动时续接的会话其模型已不可用 | 一个 `source: "session-model-restore"` 的 `notice` 帧，然后 omp 在 `ready` 之前以退出码 `1` 退出。传 `--model`，或不用 `--resume` 启动并改用 `open_session`。 |
| 会话无法写入磁盘 | 一个 `source: "session-persistence"` 的 `notice` 帧。 |
| omp 意外退出 | stdout 关闭。把所有未决请求视为未知。 |

有些失败在 `error` 旁带机器可读的 `code`，例如 `get_messages_page` 的 `session_busy` 和 `stale_cursor`。有 `code` 时按它分支，而不是匹配消息文本。

## 关闭

关闭 omp 的 stdin。omp 会完成已经接受的命令、拒绝它正等待的问题、保存会话并以退出码 `0` 退出。持续读 stdout 直到它关闭；omp 会等你读完最后的帧。

## 使用客户端库

你不必自己写传输。这些客户端会启动进程、把响应与请求匹配、处理大帧，并把每条命令暴露为方法。

| 语言 | 包 | 位置 |
| --- | --- | --- |
| Bun 上的 TypeScript | `@oh-my-pi/pi-coding-agent` 里的 `RpcClient` | `bun add @oh-my-pi/pi-coding-agent` |
| Python | `omp-rpc`，以 `omp_rpc` 导入 | [omp 仓库](https://github.com/can1357/oh-my-pi)里的 `sdk/python/omp-rpc` |
| Rust | `omp-rpc` crate | 仓库里的 `sdk/rust/omp-rpc` |
| Go | `github.com/can1357/oh-my-pi/sdk/go/omp-rpc` | 仓库里的 `sdk/go/omp-rpc` |

在 TypeScript 里，告诉客户端启动哪条命令：

```ts
import { RpcClient } from "@oh-my-pi/pi-coding-agent";

const client = new RpcClient({ command: ["omp"], args: ["--no-session"] });
await client.start();
try {
  await client.promptAndWait("Reply with just the word hello");
  console.log(await client.getLastAssistantText());
} finally {
  await client.stop();
}
```

在 Python 里：

```python
from omp_rpc import RpcClient

with RpcClient(provider="anthropic", model="claude-sonnet-4-5") as client:
    turn = client.prompt_and_wait("Reply with just the word hello")
    print(turn.require_assistant_text())
```

仓库还把整个协议描述为 JSON Schema 文件 `rpc-wire.schema.json`，可用于为其他语言生成客户端。它列出每条命令和帧，包括本页省略的语音、听写和词预测命令。

## 限制

- 一个进程同一时刻服务一个会话。并发会话请跑多个进程。
- `@file` 启动参数会被拒绝。把文件引用放进提示词文本，或用 `images` 字段附加图片。
- omp 在 RPC 模式下不生成会话标题。用 `set_session_name` 设置一个。
- 除非 `goal.continuationModes` 设置包含 `rpc`，目标不会在 RPC 上自行继续。
- 在终端里绘制的扩展特性（例如自定义组件与编辑器）在 RPC 里没有等价物。

## 协议参考

以下内容写给编写或调试客户端的人。如果你用某个客户端库，可以到此为止。

### 帧与大帧

每个帧是单独一行的一个 JSON 对象。启动时协议是版本 1：omp 从不写超过 `maxFrameBytes`（1 MiB）的行。会超长的响应以 `RPC response exceeded the transport limit` 失败，超大事件会省略字段。

要完整接收大帧，在 `ready` 之后立刻切到版本 2：

```json
{"id":"protocol-1","type":"negotiate_protocol","protocolVersion":2}
```

成功响应之后，omp 把超大的帧拆成一串 `rpc_chunk` 帧：

```json
{"type":"rpc_chunk","chunkId":"rpc-1","index":0,"count":7,"byteLength":1600042,"data":"eyJ0eXBlIjoicmVzcG9uc2UiLC4uLn0="}
```

重组一个帧：

1. 收集同一 `chunkId` 的块直到凑齐 `count` 个。`index` 从 `0` 开始且不跳号。这一串不会被其他帧打断。
2. 对每个 `data` 做 base64 解码并按序拼接。总数必须等于 `byteLength`，且不得超过 `maxReassembledFrameBytes`（64 MiB）。
3. 把字节按 UTF-8 解码，解析为一个 JSON 对象。像它在一行里到达那样处理该对象。

你发送的帧永远不分块。每个保持在 `maxFrameBytes` 之下。

长历史请用 `get_messages_page` 而不是 `get_messages`。它默认返回最多 100 条消息（`limit` 接受 1 到 256）。页面以 `code: "stale_cursor"` 失败时，不带游标重新开始。以 `code: "session_busy"` 失败时，等会话停止流式输出。

### 信封

每条命令接受可选的字符串 `id`。每条命令恰好得到一个响应：

```text
Success: { "id"?, "type": "response", "command": "<type>", "success": true, "data"? }
Failure: { "id"?, "type": "response", "command": "<type>", "success": false, "error": "<text>", "code"? }
```

命令按接收顺序逐个运行，但有三个例外会与其他命令并行：`bash`、对 omp 请求的回复，以及 `prompt` 和 `steer_subagent` 的接纳。

### 命令

`?` 标记可选字段。

**提示词与队列**

| `type` | 字段 | 响应 `data` |
| --- | --- | --- |
| `prompt` | `message`、`images?`、`streamingBehavior?` | 本地处理时 `agentInvoked: false` |
| `steer` | `message`、`images?` | 无 |
| `follow_up` | `message`、`images?` | 无 |
| `abort` | 无 | 无 |
| `abort_and_prompt` | `message`、`images?` | 无 |
| `abort_and_restore_queue` | 无 | `steering`、`followUp`：被撤回的消息 |
| `abort_and_deliver_queue` | 无 | `aborted` |
| `resume` | 无 | 无 |
| `remove_queued_message` | `message`、`queue` | `removed` |
| `promote_queued_message` | `message` | `promoted` |
| `set_steering_mode`、`set_follow_up_mode` | `mode`：`"all"` 或 `"one-at-a-time"` | 无 |
| `set_interrupt_mode` | `mode`：`"immediate"` 或 `"wait"` | 无 |

**会话**

| `type` | 字段 | 响应 `data` |
| --- | --- | --- |
| `get_state` | 无 | 会话状态对象 |
| `get_session_stats` | 无 | 消息计数、token 总量和成本 |
| `new_session` | `parentSession?` | `cancelled` |
| `clear_context` | 无 | `droppedCount` |
| `open_session` | `sessionDir`、`provider?`、`modelId?` | `cancelled`、`resumed`、`sessionId`、`sessionFile` |
| `switch_session` | `sessionPath`、`provider?`、`modelId?` | `cancelled` |
| `fork` | `entryId?` | `cancelled` |
| `branch` | `entryId` | `text`、`cancelled` |
| `navigate_tree` | `entryId`、`summarize?`、`customInstructions?` | `cancelled`、`editorText?` |
| `set_label` | `entryId`、`label?` | 无 |
| `set_session_name` | `name` | 无 |
| `get_messages` | 无 | `messages` |
| `get_messages_page` | `cursor?`、`limit?` | `messages`、`nextCursor?`、`totalMessages` |
| `get_entries` | `since?` | `entries`、`leafId` |
| `get_tree` | 无 | `tree`、`leafId` |
| `get_branch_messages` | 无 | `messages` |
| `get_last_assistant_text` | 无 | `text` |
| `export_html` | `outputPath?` | `path` |
| `compact` | `customInstructions?` | 压缩结果 |
| `handoff` | `customInstructions?` | `savedPath?`，或 `null` |
| `set_auto_compaction`、`set_auto_retry` | `enabled` | 无 |
| `abort_retry` | 无 | 无 |
| `set_todos` | `phases` | `todoPhases` |
| `goal` | `op`：`get`、`create`、`resume`、`pause` 或 `drop`；`objective?`；`token_budget?` | `goal`、`state` |

**模型**

| `type` | 字段 | 响应 `data` |
| --- | --- | --- |
| `get_available_models` | 无 | `models` |
| `set_model` | `provider`、`modelId`、`thinkingLevel?`、`role?` | 选中的模型 |
| `cycle_model` | 无 | `model`、`thinkingLevel`、`isScoped`，或 `null` |
| `get_available_thinking_levels` | 无 | `levels` |
| `set_thinking_level` | `level` | 无 |
| `cycle_thinking_level` | 无 | `level`，或 `null` |
| `set_fast_mode`、`set_slow_mode` | `enabled` | `enabled`（快速模式还有 `active`） |
| `set_cache_warming` | `mode`：`"off"`、`"streaming"` 或 `"idle"` | `mode` |

**宿主集成**

| `type` | 字段 | 响应 `data` |
| --- | --- | --- |
| `negotiate_protocol` | `protocolVersion: 2` | `protocolVersion` |
| `set_event_filter` | `events`（事件名列表，或 `null` 表示全部）、`messageUpdates?` | `events`、`messageUpdates` |
| `set_host_tools` | `tools` | `toolNames` |
| `set_host_uri_schemes` | `schemes` | `schemes` |
| `set_ask_dialog` | `enabled` | `enabled` |
| `get_available_commands` | 无 | `commands` |
| `bash` | `command`、`excludeFromContext?` | 输出、退出码和截断细节 |
| `abort_bash` | 无 | 无 |
| `get_login_providers` | 无 | `providers` |
| `login` | `providerId` | `providerId` |
| `get_logout_accounts` | `providerId` | `accounts` |
| `logout` | `providerId`、`credentialId` | `remainingSource?` |

**子代理与侧问**

| `type` | 字段 | 响应 `data` |
| --- | --- | --- |
| `set_subagent_subscription` | `level`：`"off"`、`"progress"` 或 `"events"` | `level` |
| `get_subagents` | 无 | `subagents` |
| `get_subagent_messages` | `subagentId?`、`sessionFile?`、`fromByte?` | `entries`、`messages`、`nextByte`、`reset` |
| `steer_subagent` | `subagentId`、`message` | 无 |
| `cancel_subagent` | `subagentId` | `cancelled` |
| `btw` | `question`、`recordId?` | `record` |
| `btw_cancel` | `recordId?` | `cancelled` |
| `get_btw_history` | 无 | `records` |

`images` 是对象列表，含 `type: "image"`、base64 的 `data`，以及 `image/png` 这类 `mimeType`。

子代理帧默认关闭。设为 `"progress"` 时 omp 发送 `subagent_lifecycle` 和 `subagent_progress` 帧；设为 `"events"` 时它还会把每个子代理自己的事件转发为 `subagent_event`。

### omp 写的帧

| `type` | 何时 | 主要字段 |
| --- | --- | --- |
| `ready` | 一次，最先 | `protocolVersion`、`supportedProtocolVersions`、`maxFrameBytes`、`maxReassembledFrameBytes` |
| `response` | 每条命令一次 | 见[信封](#信封) |
| `prompt_result` | 每条提示词一次，除非其响应已经说 `agentInvoked: false` | `id`、`status`、`agentInvoked`、`sessionSettled`、`error?` |
| `session_settled` | 没有东西能再次唤醒会话时 | 无 |
| `agent_start`、`agent_end` | 一次运行开始或模型循环停止 | `agent_end`：`messages`、`isTerminal`、`yielded`、`awaitingAsyncWork?` |
| `turn_start`、`turn_end` | 一次模型响应前后 | `turn_end`：`message`、`toolResults` |
| `message_start`、`message_update`、`message_end` | 一条消息前后 | `messageId`、`message`；更新会加 `assistantMessageEvent` |
| `tool_execution_start`、`tool_execution_update`、`tool_execution_end` | 一次工具调用前后 | `toolCallId`、`toolName`，然后是 `args`、`partialResult`，或 `result` 和 `isError` |
| `auto_compaction_start`、`auto_compaction_end`、`manual_compaction_start`、`manual_compaction_end` | 一次压缩前后 | `reason`、`action`、`result?`、`aborted` |
| `auto_retry_start`、`auto_retry_end` | 一次重试前后 | `attempt`、`maxAttempts`、`delayMs`、`errorMessage` |
| `retry_fallback_applied`、`retry_fallback_succeeded` | 重试切换了模型 | `from`、`to`、`role` |
| `model_changed`、`thinking_level_changed` | 模型或思考级别变了 | 用 `get_state` 读新值 |
| `queue_update` | 等待中的消息变了 | `steering`、`followUp` |
| `goal_updated` | 目标状态变了 | `goal`、`state?` |
| `notice` | 会话有话说 | `level`、`message`、`source?` |
| `available_commands_update` | 启动时和斜杠命令变化时 | `commands` |
| `command_output` | 本地处理的斜杠命令打印了文本 | `text` |
| `session_info_update`、`config_update` | 斜杠命令改了标题、模型或思考级别 | `title?`、`sessionId`；`model?`、`thinkingLevel?` |
| `extension_error` | 扩展抛错 | `extensionPath`、`event`、`error` |
| `rpc_chunk` | 版本 2，用于超大帧 | 见[帧与大帧](#帧与大帧) |
| `rpc_frame_error` | 即使分块也放不下的帧 | `error`、`originalType?` |

`assistantMessageEvent.type` 是 `start`、`text_start`、`text_delta`、`text_end`、`thinking_start`、`thinking_delta`、`thinking_end`、`image_end`、`toolcall_start`、`toolcall_delta`、`toolcall_end`、`done` 或 `error` 之一。注意 `toolcall` 的拼写没有下划线。

消息有 `role`：`user`、`developer`、`assistant`、`toolResult`、`bashExecution`、`pythonExecution`、`custom`、`fileMention`、`branchSummary` 或 `compactionSummary`。助手消息持有 `content` 块列表，块有 `type`（如 `text`、`thinking`、`toolCall` 或 `image`），外加 `usage` 和 `stopReason`。存储消息时请保留你不认识的字段和块类型。[会话格式](session-format.md#消息条目)描述了同样的消息形状。

### 来自 omp 的请求及其回复

| omp 写 | 你回复 |
| --- | --- |
| 带 `id`、`method` 和该方法字段的 `extension_ui_request` | 带相同 `id` 和一个 `value`、`confirmed`、`data`、`answers` 或 `cancelled: true` 的 `extension_ui_response` |
| 带 `id`、`toolCallId`、`toolName`、`arguments` 的 `host_tool_call` | 可选的带 `id` 和 `partialResult` 的 `host_tool_update` 帧，然后是带 `id` 和 `result` 的 `host_tool_result` |
| 带 `targetId` 的 `host_tool_cancel` | 无。停止那个调用。 |
| 带 `id`、`operation`（`read` 或 `write`）、`url` 以及写入时 `content` 的 `host_uri_request` | 带 `id` 的 `host_uri_result`，读取时带 `content`；或 `isError: true` 加 `error` |
| 带 `targetId` 的 `host_uri_cancel` | 无。停止那个请求。 |

按 `method` 分的对话框字段：

| `method` | 字段 |
| --- | --- |
| `select` | `title`、`options`（标签）、`optionDetails?`、`timeout?` |
| `confirm` | `title`、`message`、`timeout?` |
| `input` | `title`、`placeholder?`、`timeout?`、`secret?` |
| `editor` | `title`、`prefill?` |
| `form` | `html`、`timeout?` |
| `ask` | `questions`、`timeout?`。只在 `set_ask_dialog` 启用后发送；用 `answers` 回复。 |
| `notify` | `message`、`notifyType?` |
| `setStatus` | `statusKey`、`statusText?` |
| `setWidget` | `widgetKey`、`widgetLines?`、`widgetPlacement?` |
| `set_editor_text` | `text` |
| `open_url` | `url`、`launchUrl?`、`instructions?`。在 `login` 期间发送；`launchUrl` 存在时打开它。 |
| `cancel` | `targetId` |

请求有 `timeout` 时，omp 在这么多毫秒后用默认值回答，并发送 `cancel`，让你关闭对话框。之后的回复被忽略。

`form` 的回复必须满足表单自身的约束，例如 `required` 和 `pattern`。无效回复会让提出该问题的工具调用失败。

`set_host_tools` 的工具定义有 `name`、`description`、`parameters`（JSON Schema 对象），以及可选的 `label` 和 `hidden`。`set_host_uri_schemes` 的 scheme 定义有 `scheme`（不含 `://`），以及可选的 `description`、`writable` 和 `immutable`。`local` 和 `skill` 这类内置 scheme 不能注册。

### 客户端清单

1. 每个会话启动一个进程，并等待 `ready`。
2. 每行写一个 JSON 对象，每次写完都刷新。
3. 持续读 stdout，包括你的命令挂着的时候。
4. 给每条命令唯一 `id` 并按它匹配。
5. 把 `prompt_result` 当作“已作答”，把 `session_settled` 当作“已结束”。
6. 如果可能出现大消息，协商版本 2 并重组分块。
7. 回答每个期待回复的 `extension_ui_request`、每个 `host_tool_call` 和每个 `host_uri_request`。
8. 忽略你不认识的帧类型和字段。
9. 要停止时，关闭 stdin、把 stdout 读到末尾，并等进程退出。

## 相关

- [SDK](sdk.md)：同一个智能体在 Bun 进程内，无需协议
- [无头模式与 CI](headless.md)：一条提示词加一个退出码，供脚本使用
- [工具审批](approvals.md)：omp 何时在运行工具前询问
- [会话格式](session-format.md)：你的 RPC 会话写出的已保存会话文件
