---
source_url: https://omp.sh/docs/context
source_hash: sha256:06c6b3b5c49a5476bebbd495a2e2d9d18120aa520e623cbeea3444566236491f
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 上下文与压缩

> 看清是什么填满了你的上下文窗口，让自动压缩维持长会话继续运转，并有意识地使用 /compact、/handoff 和 /shake。

每个模型的上下文窗口都是有限的。在长会话里，读文件、命令输出和对话轮次最终会把它填满。自动压缩默认开启，因此 omp 会一直工作下去，不需要你手工介入。

随时查看当前用量和生效的压缩阈值：

```text
/context
```

当会话已经压缩过时，状态栏的上下文计量还会显示它压缩了多少次。

## 是什么填满了上下文

你当前的上下文窗口里有：

- 系统提示词、加载的上下文文件（`AGENTS.md`、`CLAUDE.md`），以及已启用的工具/技能清单。
- 对话消息、工具调用和推理块。
- 工具输出——文件内容、命令日志和搜索结果。
- 附加的图片（以及 `snapcompact` 运行过的位图归档帧）。

若想在 provider 提供更大声明的上下文窗口时选用它（可能带溢价计费），切换 `/extended-context [on|off|status]` 或设置 `extendedContext: true`（默认 `false`）。

## 自动压缩如何工作

在调用压缩方法之前，omp 会先自动裁剪那些被重新读取过的文件的旧副本（`compaction.supersedeReads`，默认 `true`），并消去没有有用内容的已消费结果，比如空搜索或超时的等待（`compaction.dropUseless`，默认 `true`）。

当用量仍然越过触发点时，omp 按 `compaction.methodOrder` 依次尝试，某个方法不可用或失败就往下走。默认顺序是：

1. `remote`：当前路由支持时，用 provider 原生的服务端压缩。
2. `snapcompact`：把较早的历史在本地归档到密集位图图片上，供具备视觉能力的模型使用，不发摘要请求。
3. `handoff`：生成一份结构化的延续简报，覆盖目标、决策、进度和下一步。
4. `shake`：把符合条件的臃肿工具输出和大块内容替换成简短、可恢复的 `local://N.log` 外溢引用，不调用模型。
5. `soft`：用一个模型在本地摘要较早的历史。

无论哪种方法成功，omp 都会逐字保留最近的轮次（由 `compaction.keepRecentTokens` 指定，默认 `20000`），只替换模型实时窗口中较早的历史。常规压缩绝不会删除你已保存的会话历史——更早的轮次在[会话树](session-tree.md)里依然可以导航。

### 当前的触发规则

- **默认规则（`thresholdPercent: -1`、`thresholdTokens: -1`）**：omp 在**模型上下文窗口减去预留量、且封顶 690,000 token** 时压缩。因此百万 token 模型默认在 690K token 时压缩，而不是等到 1M。
- **预留量计算**：`compaction.reserveTokens` 未设置时，omp 取 16,384 token 与窗口 15% 中较大者（较小的窗口用比例预留）。
- **显式覆盖**：`compaction.thresholdTokens`（固定 token 数）覆盖 `compaction.thresholdPercent`。`compaction.modelThresholds` 里的逐模型条目（也可在 `/models` 里编辑）对精确的 `provider/model-id` 或 `provider/*` 前缀匹配覆盖全局阈值。
- **检查时机**：某轮越过阈值后、长工具循环中的安全中途边界（`compaction.midTurnEnabled: true`）、上下文溢出或输出不完整的恢复时（随后自动重试），以及可选的闲置期间（`compaction.idleEnabled: false`）。

默认情况下，`compaction.asyncEnabled: true` 会在阈值稍前投机性地准备好可用的摘要以缩短暂停，`compaction.autoContinue: true` 会在轮次后的阈值压缩之后自动继续。

### 屏幕上你会看到什么

压缩期间 omp 显示状态指示器；按 `Escape` 取消。完成后对话记录里会出现一条细分割线——例如 `soft-compacted`、`remote-compacted` 或 `handed-off`——旁边显示 token 减少量。压缩前的轮次默认折叠在分割线之后（`display.collapseCompacted: true`）；按 `Ctrl+O` 展开阅读摘要。

## 手动恢复：`/compact`、`/handoff` 与 `/shake`

挑最轻的、正好适合当前问题的命令：

| 情况 | 命令 | 会发生什么 |
| --- | --- | --- |
| 你想要更多空间，或想左右哪些内容留下 | `/compact [focus]` | 按 `compaction.methodOrder` 压缩较早的上下文（`soft` 兜底），插入分割线，然后等你的下一条提示词。 |
| 这一次你想指定某一个方法 | `/compact <soft\|remote\|snapcompact\|handoff> [focus]` | 运行一次该方法，不修改已保存的设置（`snapcompact` 不接受 focus 文本）。 |
| 你要进入新阶段，想要一份结构化简报 | `/handoff [focus]` | `/compact handoff` 的别名：在后台生成结构化延续简报，并**就地压缩当前会话**。 |
| 臃肿的命令日志、图片或推理挤占了窗口 | `/shake [elide\|images\|thinking]` | 就地剥掉选中的重型内容，不摘要对话。 |
| 你想在同一会话里重来一遍 | `/clear` | 就地丢弃实时对话上下文，保留会话 ID 和文件。 |

轮次正在流式生成时，你可以用跟进键（`Ctrl+Q` 或 `Ctrl+Enter`）排队 `/compact`，这样智能体一让出就会压缩。即使 `compaction.enabled` 为 `false`，手动 `/compact`、`/handoff` 和 `/shake` 仍然有效。

### 用 focus 文本指挥压缩

当某条线索比其他都重要时，在 `/compact` 或 `/handoff` 后面加日常语言的说明：

```text
/compact Preserve the API decisions, unresolved test failure, and exact next steps. Treat benchmark runs as disposable.
```

### 用 `/handoff` 做结构化检查点

在自然的阶段边界用 `/handoff`——比如从调查转向实现，或暂停后回来——这时你想要一份面向任务的简报（目标、已完成的工作、关键决策、约束、下一步）：

```text
/handoff Preserve the failing test output, hypotheses ruled out, and the next two files to update.
```

> **注意：** 尽管名字叫 handoff，`/handoff` 是**就地压缩当前会话**。你的会话 ID、标题和分支保持不变，它不会打开新会话，默认也不保存 Markdown 文件（`compaction.handoffSaveToDisk: true` 只为**自动**交接保存 Markdown 产物）。要开一个独立会话，用[会话](sessions.md)里的 `/fork` 或 `/new`。

因为 `/handoff` 在后台准备摘要，它不会突然拆掉正在运行的轮次。生成期间按 `Escape` 可取消且不修改上下文。

### 不摘要直接丢掉臃肿内容（`/shake`）

| 命令 | 移除 | 恢复方式 |
| --- | --- | --- |
| `/shake` 或 `/shake elide` | 符合条件的工具输出和大的围栏/XML 块 | 在持久化会话里保存为可恢复的 `local://N.log` 外溢文件。 |
| `/shake images` | 当前上下文里的图片块 | 无法恢复（不生成外溢文件）。 |
| `/shake thinking` | 不为原生 provider 重放所需的已存储推理块 | 无法恢复（不生成外溢文件）。 |

如果被 `/shake elide` 移除的结果之后变得重要，让 omp 从占位符里读取 `local://N.log` 引用。

## 配置压缩

多数会话用默认值就很好。要调整阈值或启用闲置压缩，用 `/settings` 的 **Context → Compaction**、`omp config set`，或 `config.yml`：

```yaml
compaction:
  enabled: true
  idleEnabled: true
  idleThresholdTokens: 200000
  idleTimeoutSeconds: 300
  modelThresholds:
    anthropic/claude-opus-*: 500000
```

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `compaction.enabled` | `true` | 启用自动上下文维护。为 `false` 时手动命令仍有效。 |
| `compaction.methodOrder` | `[remote, snapcompact, handoff, shake, soft]` | 自动维护时按序尝试的兜底列表。 |
| `compaction.thresholdPercent` | `-1` | 以百分比（1–99）触发。`-1` 用窗口减预留量，封顶 690K token。 |
| `compaction.thresholdTokens` | `-1` | 为正数时用固定 token 触发；覆盖 `thresholdPercent`。 |
| `compaction.modelThresholds` | `{}` | 逐模型映射 `provider/model-id` 或 `provider/*` 到 token 基数（`500000`）、固定触发（`"f500000"`）或百分比（`"80%"`）。 |
| `compaction.reserveTokens` | 未设置 | 基于预留量的计算所用余量（默认：16,384 或窗口 15% 中的较大者）。 |
| `compaction.summaryMaxTokens` | 未设置 | 生成摘要的输出 token 上限（未设置时为 `min(0.8 * reserve, 16384)`）。 |
| `compaction.keepRecentTokens` | `20000` | 压缩后逐字保留的近期对话大致 token 数。 |
| `compaction.midTurnEnabled` | `true` | 在长工具循环中的安全边界检查阈值。 |
| `compaction.asyncEnabled` | `true` | 在阈值稍前投机性地准备可用的摘要。 |
| `compaction.autoContinue` | `true` | 轮次后的阈值维护之后自动继续。 |
| `compaction.idleEnabled` | `false` | 上下文超过 `idleThresholdTokens` 时在闲置期间压缩。 |
| `compaction.idleThresholdTokens` | `200000` | 触发闲置压缩的最小上下文大小。 |
| `compaction.idleTimeoutSeconds` | `300` | 压缩前的闲置延迟（对于 1 小时的提示词缓存，会改为在缓存过期前压缩）。 |
| `compaction.supersedeReads` | `true` | 文件被重新读取后裁剪其旧副本。 |
| `compaction.dropUseless` | `true` | 消去被标记为无事的已消费工具结果（空搜索、超时等待）。 |
| `compaction.handoffSaveToDisk` | `false` | 为**自动**交接把 Markdown 交接文件保存进会话产物。 |
| `compaction.handoffTimeoutSeconds` | `0` | 生成交接的墙钟超时秒数（`0` 表示禁用）。 |
| `contextPromotion.enabled` | `false` | 溢出时先提升到模型更大上下文的档位，再压缩。 |
| `extendedContext` | `false` | 在支持时使用更大声明的上下文窗口（可能产生溢价计费）。 |
| `display.collapseCompacted` | `true` | 在实时对话记录里把压缩前的历史折叠到分割线之后。 |

## 让会话保持精简

- **无关工作用 `/new` 或 `/clear` 重开。** 全新上下文比压缩无关历史更快、更便宜、也更锋利。
- **让旁支离开主线。** 快速侧问用 `?`（`/btw`），旁支修复用 `/tan`。
- **把本地检查对模型隐藏。** 只给自己看的命令用 `!!` 和 `$$`。
- **把吵闹的调查委派出去。** 子代理吸收大量搜索和测试日志，只返回简明摘要。
- **压缩前先 shake。** 当唯一的问题是一个巨大的构建日志时，`/shake` 能在不摘要对话的情况下回收空间。
- **在阶段边界交接。** 在探索与实现之间运行 `/handoff <focus>`，让决策保持清晰。
- **固定指令要短。** 偶尔用到的工作流放进[技能](skills.md)，而不是把所有东西都塞进 `AGENTS.md`。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| 自动压缩没有触发 | 运行 `/context` 比较估算用量与解析出的阈值，并确认 `compaction.enabled` 为 `true`。记住 `compaction.idleEnabled` 默认 `false`。 |
| `/compact` 提示会话太小或已压缩 | 最新边界之后没有足够的较早历史。继续工作，稍后再压缩。 |
| `snapcompact` 失败 | Snapcompact 需要具备视觉能力的模型和覆盖全部文字的字体。改用 `/compact soft` 或 `/compact remote`。 |
| 压缩后上下文仍几乎填满 | 运行 `/shake` 清掉臃肿输出或图片，降低 `compaction.keepRecentTokens`，或带紧凑的 focus 运行 `/compact soft`。 |
| 早先的重要细节丢失了 | 在压缩分割线上按 `Ctrl+O` 查看摘要，或打开 `/tree` 回访完整的压缩前历史。 |
| `/handoff` 失败或超时 | 阅读报告的 provider 错误；原上下文保持不变。凭据或网络恢复后重试，或调高 `compaction.handoffTimeoutSeconds`。 |

## 相关

- [会话](sessions.md)：开新会话、分叉、导出，以及清理已保存的历史。
- [会话树](session-tree.md)：回访压缩边界之前的轮次，或切换分支。
- [记忆](memory.md)：跨独立会话存储持久事实。
- [上下文文件](context-files.md)：让 `AGENTS.md` 和固定指令保持精简。
