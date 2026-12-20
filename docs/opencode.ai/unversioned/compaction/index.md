---
source_url: https://opencode.ai/docs/compaction/
source_hash: sha256:8e019b37a53c05db5ce1907d5d0ef8aee0da701a571e0b8cd6960866ab76b1b3
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# 压缩

压缩通过用摘要替换较早的对话，为长会话腾出空间，让会话能够越过模型的上下文限制继续运行。

## 工作原理

当会话接近模型的上下文限制时，OpenCode 会总结当前整个对话。它还会在摘要旁边保留最近的对话，默认约 15,000 个 token，以便最近的确切细节仍然可用。

```text
before   [ system prompt ][ older conversation ............ ][ recent 15k ][ pending work ]
request  [ system prompt ][ older conversation ............ ][ recent 15k ][ summary instructions ]
after    [ system prompt ][ summary of older + recent ][ recent 15k ][ pending work ]
```

发送完整对话可以让摘要请求在 provider 支持时复用普通请求的提示词缓存。后续压缩会使用自该检查点以来的对话更新现有摘要。

## 开始

自动压缩默认开启：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "compaction": {
    "auto": true,
    "keep": { "tokens": 15000 },
  },
}
```

压缩是有损的。当最近的确切细节很重要时，请增大 `keep.tokens`，或者在自动压缩发生前自行请求压缩。

## 手动

可随时请求压缩，即使历史很短：

```sh
opencode api post /api/session/ses_example/compact --data '{}'
```

`api` 命令会发现后台服务并与其完成认证。其响应确认请求已被接受，但不会等待摘要完成。关注 `session.compaction.*` 事件以了解其何时完成。完整操作请参阅 [API reference](../build/api/index.md)。

| 规则 | 行为 |
| --- | --- |
| 时机 | 在下一个安全点运行，先于仍在等待的提示词。 |
| 重复 | 在一个请求待处理期间发出的请求会合并到其中。 |
| 自动化 | 当 `compaction.auto` 为 `false` 时仍然有效。 |

传入 `id` 可使精确重试具备幂等性。将同一 ID 复用于不同请求会返回冲突。

```sh
opencode api post /api/session/ses_example/compact --data '{"id":"msg_compact_once"}'
```

## 设置

将 `compaction` 添加到任意 [OpenCode configuration file](../config/index.md)：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "compaction": {
    "auto": false,
    "keep": { "tokens": 24000 },
    "buffer": "20%",
  },
}
```

| 字段 | 默认值 | 行为 |
| --- | ---: | --- |
| `auto` | `true` | 在接近上下文限制时自动压缩，并在 provider 以请求过长为由拒绝时恢复一次。手动压缩始终有效。 |
| `background` | `true` | 提前写入摘要，使自动压缩无需等待摘要。参见 [Background compaction](../README.md#background-compaction)。 |
| `keep.tokens` | `15000` | 保留在摘要旁边的近似最近对话量。值越大保留的细节越多，但留给新工作的空间越少。 |
| `buffer` | `"15%"`，至少 16k | 保持空闲的模型上下文窗口比例。会话达到其余部分后，自动压缩开始。值越大压缩越早。 |

`keep.tokens` 接受非负整数。

### Buffer

`buffer` 是每个模型窗口的百分比，因此一个设置可适配所有模型：

| 模型窗口 | `"buffer": "20%"` 时压缩点 |
| ---: | ---: |
| 128k | ~102k |
| 1M | 800k |

- 它表示保持空闲的空间，而不是压缩开始的点：`"20%"` 会在窗口 80% 满时压缩。
- 接受 `"1%"` 到 `"99%"`，包括 `"12.5%"` 这样的小数。
- 像 `20000` 这样的 token 数量也可以。相同的数量在小窗口中占比很大，在大窗口中占比很小。
- 大于或等于模型窗口的 token 数量会被忽略，并应用默认值。

### 窗口

窗口是模型的输入上限（`limit.input`），并以它的上下文上限（`limit.context`）为界。只有其中一个的模型使用那一个。两个都没有的模型没有自动压缩；当 provider 以请求过长拒绝时，OpenCode 会压缩一次。

配置中的上限覆盖每次只替换一个字段。当目录同时设置两个上限时，只提高 `limit.context` 会让窗口仍停在目录的输入上限，因此也要一并设置 `limit.input`：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "openai": {
      "models": {
        "gpt-6.1-sol": {
          "limit": { "context": 1050000, "input": 1000000 },
        },
      },
    },
  },
}
```

## 模型

默认情况下，OpenCode 使用会话的模型自行写入摘要。设置 `agents.compaction.model` 以使用另一个模型生成摘要：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "agents": {
    "compaction": { "model": "anthropic/claude-sonnet-5-5" },
  },
}
```

如果无法解析该模型，OpenCode 会回退到会话的模型。

## 后台压缩

OpenCode 会在会话继续进行的同时提前写入摘要，并在需要压缩时将其换入。这样自动压缩就不必为了写入摘要而暂停会话：

```text
60k tokens before the threshold   summary of the conversation so far starts in the background
                                  the session keeps going; the summary is held, not applied
threshold                         the held summary is swapped in; everything since it is kept as is
```

在较小的上下文窗口中，摘要最迟会在上次压缩后的第一个响应与阈值之间的中点开始。

| 规则 | 行为 |
| --- | --- |
| 成本 | 摘要请求会复用提示词缓存。从未被使用的摘要（例如因为会话在达到阈值前结束）仍然会消耗 token。 |
| 等待 | 如果到需要压缩时摘要仍在写入，会话会等待其完成。 |
| 回退 | 如果自持有的摘要以来的对话增长超过阈值的约 40%，或者对话开头发生变化，压缩会照常生成摘要。 |
| 跳过 | 原生压缩不使用此机制。刚切换模型后，或中断时间超过提示词缓存生命周期后，会改为从下一个响应开始。 |
| 存储 | 持有的摘要存放在内存中，重启后丢失。 |

关闭它，以便仅在需要压缩时写入摘要：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "compaction": {
    "background": false,
  },
}
```

## Provider

某些 provider 可以在其侧压缩对话。使用 `settings.compaction` 按 provider 或模型启用：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "openai": {
      "settings": { "compaction": { "type": "native" } },
      "models": {
        "gpt-6.1-sol": { "settings": { "compaction": { "type": "summary" } } },
      },
    },
  },
}
```

模型设置会覆盖 provider 设置。`native` 使用 provider 的压缩；`summary` 使用 OpenCode 自身的压缩。

使用原生压缩时，OpenCode 会将对话发送到 provider 的压缩端点。provider 会返回一个不透明、加密的条目，用来代替较早的对话。你的最近消息和附件（最多 `keep.tokens`）会与其一起保留：

```text
before   [ older conversation ........................ ][ recent user messages ]
after    [ encrypted checkpoint + recent user messages ]
```

| 主题 | 行为 |
| --- | --- |
| 支持 | OpenAI Responses 模型。支持情况因部署和模型而异。 |
| 阈值 | 与摘要压缩使用相同的 `auto` 和 `buffer` 设置。手动请求也可用。 |
| 可移植性 | 加密检查点仅适用于相同的 provider 和模型。如果切换模型，会话会改为从原始对话继续。 |
| 过长 | 如果 provider 以压缩请求过长拒绝，OpenCode 会用更小的请求重试。它不会切换到摘要。 |

## 摘要

摘要采用结构化格式，以便另一个 agent 可以据此接手工作：

```md
## Objective
Finish the authentication migration.

## Next Move
- Update the callback handler.
- Verify the login flow.
```

它涵盖目标与需求、决策、已完成和进行中的工作、阻塞项与下一步行动，以及相关文件。在与其一起保留的最近对话中，较长的工具输出会被缩短，附件数据会被替换为简短描述。

压缩后，你的指令文件的当前版本会成为会话的基线；参见 [Instructions](../instructions/index.md)。

## 限制

| 限制 | 结果 |
| --- | --- |
| 模型 | 摘要压缩遵循 `agents.compaction.model`；否则使用会话的模型。原生压缩始终使用会话的模型。 |
| 历史 | 压缩需要可替换的较早对话。当请求主要由固定指令和工具 schema 构成时，它无法腾出空间。 |
| 大小 | 如果要压缩的对话本身过长，OpenCode 会发送缩短后的文本版本，并可能省略最旧的交互。 |
| 恢复 | 因过长而被拒绝的请求会被压缩并重试一次。第二次拒绝会作为错误返回。 |
| 存储 | 较早的消息即使不再发送给模型，也仍会保留存储。 |

例如，压缩在此处无法提供帮助：

```text
128k context = 120k fixed instructions and tools + 8k conversation
```

## 迁移

V1 使用 tail-turn 和 pruning 行为。V2 使用摘要和 `compaction.keep.tokens`：

```jsonc
{
  "compaction": {
    "keep": { "tokens": 15000 }
  }
}
```

本页中的设置和行为适用于 V2。
