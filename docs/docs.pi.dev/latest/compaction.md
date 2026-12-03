---
source_url: https://docs.pi.dev/latest/compaction
source_hash: sha256:b5b23d10bb86d8ab32b67f80a7e57febd953222c6da6fd422ae91d232ef28faf
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 压缩参考 [#compaction-reference]

本参考描述自动压缩、分支摘要、持久化条目和扩展钩子。用户工作流见[会话与上下文](sessions.md#manage-conversation-context)。

**源码文件**（[pi](https://github.com/earendil-works/pi)）：
- [`packages/coding-agent/src/core/compaction/compaction.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/compaction.ts) - 自动压缩逻辑
- [`packages/coding-agent/src/core/compaction/branch-summarization.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/branch-summarization.ts) - 分支摘要
- [`packages/coding-agent/src/core/compaction/utils.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/utils.ts) - 共享工具（文件跟踪、序列化）
- [`packages/coding-agent/src/core/session-manager.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/session-manager.ts) - 条目类型（`CompactionEntry`、`BranchSummaryEntry`）
- [`packages/coding-agent/src/core/extensions/types.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/extensions/types.ts) - 扩展事件类型

要在项目中使用 TypeScript 定义，请查看 `node_modules/@earendil-works/pi-coding-agent/dist/`。

## 概述 [#overview]

Pi 有两种摘要机制：

| 机制 | 触发 | 用途 |
|-----------|---------|---------|
| 压缩 | 上下文超过阈值，或执行 `/compact` | 摘要旧消息以释放上下文 |
| 分支摘要 | `/tree` 导航 | 切换分支时保留上下文 |

两者使用密切相关的结构化格式，并累积跟踪文件操作。摘要请求会禁用提示词缓存写入，因为这些一次性提示词不太可能被复用。

## 压缩 [#compaction]

### 触发时机 [#when-it-triggers]

自动压缩在以下情况触发：

```
contextTokens > contextWindow - reserveTokens
```

默认 `reserveTokens` 为 16384 个令牌（可在 `~/.pi/agent/settings.json` 或 `<project-dir>/.pi/settings.json` 中配置）。它只决定压缩何时开始。摘要请求使用模型的输出上限，必要时会缩减以确保输入和输出适配上下文窗口。

在多轮智能体运行中，Pi 会在工具完成且其结果被追加之后、开始下一次助手回复之前检查规范的投影上下文。若越过阈值，Pi 在 `prepareNextTurn` 期间压缩，然后在 `turn_start` 之前执行已有的追赶式引导轮询。如果已完成的工具批次终结了本次运行，且没有排队消息需要另一次回复，Pi 会跳过这次轮次间检查。Pi 还会在新用户提示词之前检查，并在底层运行结束后执行最后尝试的溢出恢复。

提供商的上下文溢出错误或过早的最终 `stopReason: "length"` 可以选择一次压缩并重试的恢复尝试。带工具调用的 length 回复会保留其合成的失败工具结果，并遵循普通的工具/队列调度，而不是强制结束运行。

也可以用 `/compact [instructions]` 手动触发，其中可选指令用于聚焦摘要。

### 工作方式 [#how-it-works]

1. **寻找切点**：在最终确定的会话投影中向后遍历，累加令牌估算值，直到达到 `keepRecentTokens`（默认 20k，可在 `~/.pi/agent/settings.json` 或 `<project-dir>/.pi/settings.json` 中配置）
2. **提取消息**：收集从上一个保留边界（或会话开始）到切点的投影消息
3. **生成摘要**：调用 LLM 以结构化格式生成摘要，存在上一份摘要时作为迭代上下文传入
4. **追加条目**：保存带摘要和 `firstKeptEntryId` 的 `CompactionEntry`
5. **重建上下文**：会话为下一次请求重建上下文，使用摘要加从 `firstKeptEntryId` 起的消息

```
Before compaction:

  entry:  0     1     2     3      4     5     6      7      8     9
        ┌─────┬─────┬─────┬──────┬─────┬─────┬──────┬──────┬─────┬─────┐
        │ hdr │ usr │ ass │ tool │ usr │ ass │ tool │ tool │ ass │ tool│
        └─────┴─────┴─────┴──────┴─────┴─────┴──────┴──────┴─────┴─────┘
                └────────┬───────┘ └──────────────┬──────────────┘
               messagesToSummarize            kept messages
                                   ↑
                          firstKeptEntryId (entry 4)

After compaction (new entry appended):

  entry:  0     1     2     3      4     5     6      7      8     9     10
        ┌─────┬─────┬─────┬──────┬─────┬─────┬──────┬──────┬─────┬─────┬─────┐
        │ hdr │ usr │ ass │ tool │ usr │ ass │ tool │ tool │ ass │ tool│ cmp │
        └─────┴─────┴─────┴──────┴─────┴─────┴──────┴──────┴─────┴─────┴─────┘
               └──────────┬──────┘ └──────────────────────┬───────────────────┘
                 not sent to LLM                    sent to LLM
                                                         ↑
                                              starts from firstKeptEntryId

What the LLM sees:

  ┌────────┬─────────┬─────┬─────┬──────┬──────┬─────┬──────┐
  │ system │ summary │ usr │ ass │ tool │ tool │ ass │ tool │
  └────────┴─────────┴─────┴─────┴──────┴──────┴─────┴──────┘
       ↑         ↑      └─────────────────┬────────────────┘
    prompt   from cmp          messages from firstKeptEntryId
```

重复压缩时，被摘要的范围从上次压缩的保留边界（`firstKeptEntryId`）开始，而不是压缩条目本身；如果该保留条目在路径中找不到，则回退到上次压缩之后的条目。不保留任何内容的压缩会把自己的 ID 记录为 `firstKeptEntryId`；重复压缩从该条目之后开始。这样，挺过先前压缩的消息也会被纳入下一次摘要。Pi 还会在写入新的 `CompactionEntry` 之前，从重建并应用上下文编辑后的会话投影重新计算 `tokensBefore`，使令牌计数反映被替换的实际压缩前上下文。被省略的原始条目仍会存储，但不影响切点选择、摘要、检查点或令牌估算。

### 溢出与 length 恢复的顺序 [#overflow-and-length-recovery-ordering]

恢复保持既有的生命周期和队列顺序。已完成的尝试对 `turn_end` 和 `agent_end` 仍然可见；随后运行后的恢复会在全新重试之前修复持久化的模型上下文：

```text
persist final assistant response
→ extension/public turn_end
→ extension/public agent_end
→ append context_edit omissions for the selected attempt
→ for overflow/length: run session_before_compact and append compaction on success
→ start the retry as a fresh run
```

如果恢复性压缩失败或被取消，Pi 保留省略编辑、不追加压缩，也不安排内部重试。已有的排队工作仍遵循普通的引导和后续规则。`agent_before_settle` 在恢复处理之后看到修复后的投影。原始转录历史、导出、计费总计和历史搜索扩展仍可检查被省略的尝试。

### 拆分用户消息区间 [#split-user-message-spans]

用户消息区间以一条用户消息开始，包含直到下一条用户消息的所有轮次。通常，压缩在用户消息边界处切割。

当一个用户消息区间超过 `keepRecentTokens` 时，切点会落在该区间内的某条助手消息上。这就是拆分用户消息区间：

```
Split user-message span (one span exceeds budget):

  entry:  0     1     2      3     4      5      6     7      8
        ┌─────┬─────┬─────┬──────┬─────┬──────┬──────┬─────┬──────┐
        │ hdr │ usr │ ass │ tool │ ass │ tool │ tool │ ass │ tool │
        └─────┴─────┴─────┴──────┴─────┴──────┴──────┴─────┴──────┘
                ↑                                     ↑
         turnStartIndex = 1                  firstKeptEntryId = 7
                │                                     │
                └──── turnPrefixMessages (1-6) ───────┘
                                                      └── kept (7-8)

  isSplitTurn = true
  messagesToSummarize = []  (no earlier user-message spans)
  turnPrefixMessages = [usr, ass, tool, ass, tool, tool]
```

对于拆分的用户消息区间，Pi 生成两份摘要并合并：
1. **历史摘要**：先前的上下文（如果有）
2. **用户消息区间前缀摘要**：拆分区间的前段

### 切点规则 [#cut-point-rules]

有效切点为：
- 用户消息
- 助手消息
- BashExecution 消息
- 自定义消息（custom_message、branch_summary）

绝不在工具结果处切割（它们必须与其工具调用在一起）。

只有当不可见上下文的后缀包含被省略的助手尝试且没有未省略的产上下文条目时，准备阶段才会把保留边界推进到该后缀中。恢复性的 `context_edit` 省略满足该规则；本质不可见的上下文元数据可以与之共存。仅元数据以及新追加的自定义消息不会移动切点。影响候选输入或被摘要前缀的替换编辑也会阻止推进，因为被省略的助手回答的是编辑前的输入；最终被省略的后缀条目的替换仍属安全。这样，超预算的恢复输入得以摘要，同时保留使被放弃尝试保持省略的编辑，而不会让簿记改变新模型输入是否原样保留。

### CompactionEntry 结构 [#compactionentry-structure]

定义于 [`session-manager.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/session-manager.ts)：

```typescript
interface CompactionEntry<T = unknown> {
  type: "compaction";
  id: string;
  parentId: string | null;
  timestamp: string;
  summary: string;
  firstKeptEntryId: string;
  tokensBefore: number;
  usage?: Usage;       // LLM usage that generated the summary
  fromHook?: boolean;  // true if provided by extension (legacy field name)
  details?: T;         // implementation-specific data
}

// Default compaction uses this for details (from compaction.ts):
interface CompactionDetails {
  readFiles: string[];
  modifiedFiles: string[];
}
```

扩展可以在 `details` 中存储任何可 JSON 序列化的数据。默认压缩跟踪文件操作，但自定义扩展实现可以使用自己的结构。生成的和扩展提供的摘要在可用时会存储其 LLM `usage`，使会话总计包含摘要工作。

实现见 [`prepareCompaction()`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/compaction.ts) 和 [`compact()`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/compaction.ts)。直接以编程方式生成摘要时，`generateSummary()` 返回摘要文本，`generateSummaryWithUsage()` 返回 `{ text, usage }`。

## 分支摘要 [#branch-summarization]

### 触发时机 [#when-it-triggers]

当你用 `/tree` 导航到另一个分支时，Pi 会提议摘要你正在离开的工作。这会把被离开分支的上下文注入新分支。

### 工作方式 [#how-it-works]

1. **寻找公共祖先**：旧位置和新位置共享的最深节点
2. **收集条目**：从旧叶节点回到公共祖先
3. **按预算准备**：包含消息直到令牌预算（最新优先）
4. **生成摘要**：以结构化格式调用 LLM
5. **追加条目**：在导航点保存 `BranchSummaryEntry`

```
Tree before navigation:

         ┌─ B ─ C ─ D (old leaf, being abandoned)
    A ───┤
         └─ E ─ F (target)

Common ancestor: A
Entries to summarize: B, C, D

After navigation with summary:

         ┌─ B ─ C ─ D
    A ───┤
         └─ E ─ F ─ [summary of B,C,D] (new leaf)
```

### 累积文件跟踪 [#cumulative-file-tracking]

默认压缩和分支摘要会累积跟踪文件。两者都从被摘要消息中的工具调用提取文件操作。压缩还会沿袭先前由 Pi 生成的压缩所带来的文件列表。分支摘要会沿袭其摘要条目中由 Pi 生成的分支摘要带来的文件列表。

因此，文件跟踪会跨默认压缩和嵌套的默认分支摘要累积。Pi 不会自动沿袭 `fromHook` 字段为 `true` 的扩展生成摘要中的文件列表；扩展自行管理其 `details` 格式。

### BranchSummaryEntry 结构 [#branchsummaryentry-structure]

定义于 [`session-manager.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/session-manager.ts)：

```typescript
interface BranchSummaryEntry<T = unknown> {
  type: "branch_summary";
  id: string;
  parentId: string | null;
  timestamp: string;
  summary: string;
  fromId: string;      // Entry we navigated from
  usage?: Usage;       // LLM usage that generated the summary
  fromHook?: boolean;  // true if provided by extension (legacy field name)
  details?: T;         // implementation-specific data
}

// Default branch summarization uses this for details (from branch-summarization.ts):
interface BranchSummaryDetails {
  readFiles: string[];
  modifiedFiles: string[];
}
```

与压缩相同，扩展可以在 `details` 中存储自定义数据。

实现见 [`collectEntriesForBranchSummary()`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/branch-summarization.ts)、[`prepareBranchEntries()`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/branch-summarization.ts) 和 [`generateBranchSummary()`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/branch-summarization.ts)。

## 摘要格式 [#summary-format]

两种格式都包含目标、约束与偏好、进展、关键决定和后续步骤。压缩摘要还包含关键上下文。分支摘要到后续步骤为止。相关时，Pi 会向任一格式追加文件列表。

压缩摘要使用以下格式：

```markdown
## Goal
[What the user is trying to accomplish]

## Constraints & Preferences
- [Requirements mentioned by user]

## Progress
### Done
- [x] [Completed tasks]

### In Progress
- [ ] [Current work]

### Blocked
- [Issues, if any]

## Key Decisions
- **[Decision]**: [Rationale]

## Next Steps
1. [What should happen next]

## Critical Context
- [Data needed to continue]

<read-files>
path/to/file1.ts
path/to/file2.ts
</read-files>

<modified-files>
path/to/changed.ts
</modified-files>
```

### 消息序列化 [#message-serialization]

摘要之前，消息通过 [`serializeConversation()`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/compaction/utils.ts) 序列化为文本：

```
[User]: What they said
[Assistant]: Response text
[Assistant tool calls]: read(path="foo.ts"); edit(path="bar.ts", ...)
[Tool result]: Output from tool
```

这可以防止模型把它当作要继续的对话。

思考块会被省略。提供商会返回真实推理的摘要，而重放的思考往往不属于模型当前的实时上下文，因此包含它可能使摘要请求比其摘要的上下文还大。

序列化时，工具结果会被截断到 2000 个字符。超过该限制的内容会替换为指示截断字符数的标记。这使摘要请求保持在合理的令牌预算内，因为工具结果（尤其是来自 `read` 和 `bash` 的）通常是上下文大小的最大贡献者。

## 通过扩展自定义摘要 [#custom-summarization-via-extensions]

扩展可以拦截并自定义压缩和分支摘要。事件类型定义见 [`extensions/types.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/extensions/types.ts)。

### session_before_compact [#session_before_compact]

在自动压缩或 `/compact` 之前触发。可以取消或提供自定义摘要。见类型文件中的 `SessionBeforeCompactEvent` 和 `CompactionPreparation`。

```typescript
pi.on("session_before_compact", async (event, ctx) => {
  const { preparation, branchEntries, customInstructions, reason, willRetry, signal } = event;

  // preparation.messagesToSummarize - messages to summarize
  // preparation.turnPrefixMessages - user-message-span prefix (if isSplitTurn)
  // preparation.previousSummary - previous compaction summary
  // preparation.fileOps - extracted file operations
  // preparation.tokensBefore - context tokens before compaction
  // preparation.firstKeptEntryId - where kept messages start
  // preparation.settings - effective settings after applying model overrides

  // branchEntries - all entries on current branch (for custom state)
  // reason - "manual" (/compact), "threshold", or "overflow"
  // willRetry - whether the aborted turn is retried after compaction (overflow recovery)
  // signal - AbortSignal (pass to LLM calls)

  // Cancel:
  return { cancel: true };

  // Custom summary:
  return {
    compaction: {
      summary: "Your summary...",
      firstKeptEntryId: preparation.firstKeptEntryId,
      tokensBefore: preparation.tokensBefore,
      // usage: summaryResponse.usage, // Optional; included in session totals
      details: { /* custom data */ },
    }
  };
});
```

#### 把消息转换为文本 [#converting-messages-to-text]

要用自己的模型生成摘要，请用 `serializeConversation` 把消息转换为文本：

```typescript
import { convertToLlm, serializeConversation } from "@earendil-works/pi-coding-agent";

pi.on("session_before_compact", async (event, ctx) => {
  const { preparation } = event;
  
  // Convert AgentMessage[] to Message[], then serialize to text
  const conversationText = serializeConversation(
    convertToLlm(preparation.messagesToSummarize)
  );
  // Returns:
  // [User]: message text
  // [Assistant]: response text
  // [Assistant tool calls]: read(path="..."); bash(command="...")
  // [Tool result]: output text

  // Now send to your model for summarization
  const { summary, usage } = await myModel.summarize(conversationText);
  
  return {
    compaction: {
      summary,
      firstKeptEntryId: preparation.firstKeptEntryId,
      tokensBefore: preparation.tokensBefore,
      usage,
    }
  };
});
```

使用另一模型的完整示例见 [custom-compaction.ts](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/custom-compaction.ts)。

### session_compact_failed [#session_compact_failed]

在手动或自动压缩失败或被中止时触发。这对需要把 `session_before_compact` 尝试与最终结果配对的遥测扩展很有用。

```typescript
pi.on("session_compact_failed", async (event, ctx) => {
  const { reason, errorMessage, aborted, willRetry, fromExtension } = event;
  // reason - "manual" (/compact), "threshold", or "overflow"
  // errorMessage - present for non-abort failures
  // aborted - true for canceled/aborted compactions
  // willRetry - whether the aborted turn would have retried after compaction
  // fromExtension - whether extension-provided compaction content was being used
});
```

### session_before_tree [#session_before_tree]

在 `/tree` 导航之前触发。无论用户是否选择摘要都会触发。可以取消导航或提供自定义摘要。

```typescript
pi.on("session_before_tree", async (event, ctx) => {
  const { preparation, signal } = event;

  // preparation.targetId - where we're navigating to
  // preparation.oldLeafId - current position (being abandoned)
  // preparation.commonAncestorId - shared ancestor
  // preparation.entriesToSummarize - entries that would be summarized
  // preparation.userWantsSummary - whether user chose to summarize

  // Cancel navigation entirely:
  return { cancel: true };

  // Provide custom summary (only used if userWantsSummary is true):
  if (preparation.userWantsSummary) {
    return {
      summary: {
        summary: "Your summary...",
        // usage: summaryResponse.usage, // Optional; included in session totals
        details: { /* custom data */ },
      }
    };
  }
});
```

见类型文件中的 `SessionBeforeTreeEvent` 和 `TreePreparation`。

## 设置 [#settings]

在 `~/.pi/agent/settings.json` 或 `<project-dir>/.pi/settings.json` 中配置压缩：

```json
{
  "compaction": {
    "enabled": true,
    "reserveTokens": 16384,
    "keepRecentTokens": 20000
  }
}
```

| 设置 | 默认值 | 说明 |
|---------|---------|-------------|
| `enabled` | `true` | 启用自动压缩 |
| `reserveTokens` | `16384` | 低于该空闲上下文令牌数时开始自动压缩 |
| `keepRecentTokens` | `20000` | 保留（不摘要）的最近令牌数 |

用 `"enabled": false` 禁用自动压缩。仍可用 `/compact` 手动压缩。

### 按模型覆盖 [#per-model-overrides]

用 `compaction.modelOverrides` 为不同模型调整令牌预算：

```json
{
  "compaction": {
    "reserveTokens": 16384,
    "keepRecentTokens": 20000,
    "modelOverrides": {
      "some-provider/big-model": {
        "reserveTokens": 400000
      }
    }
  }
}
```

对于上下文窗口为 1M 的模型，此覆盖在超过 600K 令牌时触发压缩，并保留通常的 20000 个最近令牌。其他模型保留通常的 16384 令牌保留量。

键是精确、区分大小写的 `provider/modelId` 值，包括模型 ID 内的任何斜杠。每个 `reserveTokens` 和 `keepRecentTokens` 值按模型覆盖、普通设置、内置默认值依次独立回退。值必须是非负安全整数。匹配的模型覆盖中的无效值在读取时报错；只有省略的字段才回退到普通设置。模型覆盖条目必须是对象。无效的普通令牌设置在读取时报错，即使活动模型有有效的覆盖。只有省略的普通值才使用内置默认值。`enabled` 仍是全局的，不按模型设置。

这些解析后的值用于手动压缩、所有自动阈值检查、溢出恢复以及扩展可见的 `preparation.settings`。切换模型会影响后续检查和压缩，但不改变普通设置。已经在进行的压缩使用该操作所捕获的模型和设置。分支摘要设置不受影响。

覆盖在全局和项目设置中都有效。文件在查找之前递归合并，因此全局的模型专用值优先于项目级回退值；项目必须覆盖该模型条目才能修改它。细节见[设置](settings.md#per-model-compaction-overrides)。
