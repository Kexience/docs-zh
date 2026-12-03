---
source_url: https://omp.sh/docs/session-format
source_hash: sha256:9a44a8310ff31b45e95b9349a42307a70a314b3deeaf7589869904fad3f87dcc
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# 会话格式

> 从你自己的工具里读取、移动、脱敏并校验 omp 的已保存会话文件，而不把它们弄坏。

omp 把每个会话保存为 JSONL 文件：每行一个 JSON 对象。本页写给围绕这些文件做工具的人，例如导出器、审计工具、迁移脚本和仪表板。如果你只想续接、重命名或共享会话，见[会话](sessions.md)。

会话文件保存了模型看到和产出的一切：你的提示词、文件内容、命令输出、图片和推理。请当作敏感数据。把文件复制到任何地方之前，先读[移动](#把会话移到另一台机器)和[脱敏](#分享之前给会话脱敏)两节。

## 有现成命令就用命令

多数工作不需要你解析文件。

| 你想做的事 | 运行 |
| --- | --- |
| 把会话连同图片和产物移到另一台机器 | `omp session pack <session> <out.tar>`，然后 `omp session unpack <archive.tar> --cwd <dir>` |
| 做一份可附在缺陷报告里的副本 | `omp anonymize <session> -o <dir>` |
| 用链接共享只读视图 | `omp share <session>` |
| 把会话导出为 HTML 页面 | `omp --export <session.jsonl>` |
| 重命名或移动项目文件夹并保留其会话 | `omp mv <old-dir> <new-dir>` |
| 检查某个运行中的 omp 是否正在写会话 | `omp session lease --json -- <session-id>` |

`<session>` 是文件路径或会话 ID 的开头。

## 找到并读取会话文件

会话位于 omp 数据目录下，按项目分组：

```text
~/.omp/agent/sessions/<project>/<timestamp>_<session-id>.jsonl
```

```sh
find ~/.omp/agent/sessions -name '*.jsonl'
jq -c . ~/.omp/agent/sessions/<project>/<file>.jsonl | head
```

`<project>` 文件夹名由项目路径派生。不要自己拼，改为搜索文件。profile 或自定义配置目录会移动根目录，`--session-dir` 把会话放到你指定的位置。

还有三个位置属于一个会话：

| 路径 | 内容 |
| --- | --- |
| 与文件同目录、同名去掉 `.jsonl` 的文件夹 | 会话的产物：已保存的工具输出、子代理会话和草稿。 |
| `~/.omp/agent/blobs/<sha256>` | 从 JSONL 里移出的图片数据。所有会话共享。 |
| `~/.omp/agent/archive/sessions/` | 被 `omp gc` 压缩为 `.jsonl.gz` 的旧会话。解压一个即得原始 JSONL。 |

**读取活跃会话。** 会话运行时 omp 会向文件追加。你随时可以读，不需要锁。预计最后一行偶尔会不完整；跳过它，稍后再读。

**不要写 omp 已打开的会话。** omp 只预期自己是写入者。它可能在迁移或修复时重写整个文件，并且会就地更新第一行。如果你的工具必须改会话，先关闭 omp，在副本上操作。

## 把会话移到另一台机器

用 `omp session pack`。它把 JSONL、产物文件夹和会话引用的每张图片收进一个归档，`unpack` 在另一端把它们放到正确位置：

```sh
# On the old machine
omp session pack ~/.omp/agent/sessions/<project>/<file>.jsonl /tmp/session.tar

# On the new machine; prints the new session file path
omp session unpack /tmp/session.tar --cwd ~/src/project
```

如果新机器已有该会话且其副本变了，`unpack` 保留两者，并把传入的那个作为分叉加入。移动之后，`omp session moved <session> --to <label>` 把旧副本标记为过期，之后续接它会开始一个分叉，而不是继续原来的。

如果改为手工复制文件，三部分都要拷：

1. 停止打开了该会话的 omp 进程。
2. 复制 `.jsonl` 文件，不重排也不重排格式它的行。
3. 复制它旁边的产物文件夹。
4. 复制文件引用的每个 blob。下面这条会列出它们：

```sh
grep -o 'blob:sha256:[a-f0-9]\{64\}' session.jsonl | sort -u
```

不带 blob 的 JSONL 仍能解析，但其中的图片没有了。

头里存的是绝对路径：`cwd`、`additionalDirectories`、`parentSession` 和 `previousSessionFiles`。复制文件时不会重写它们。omp 会从你启动它的目录打开 `cwd` 已不存在的会话，并把另外三个当作历史。

## 分享之前给会话脱敏

先用 `omp anonymize`。它写出会话及其子代理会话的副本，其中消息内容被脱敏，结构和元数据保留，路径和字面值替换为一致的占位 token：

```sh
omp anonymize 01a0285c -o ./bug-report
```

如果你手工脱敏，敏感数据的位置比可见对话更多：

| 位置 | 可能有什么 |
| --- | --- |
| `message` 条目 | 提示词、文件内容、命令输出、工具参数、图片。 |
| 助手的 `thinking` 和 `redactedThinking` 块 | 模型推理，有时加密但仍与你账号绑定。 |
| `session_init` 条目 | 子代理的完整系统提示词和任务。 |
| `custom` 和 `custom_message` 条目 | 扩展存下的任何内容。 |
| `model_usage` 条目 | 标题生成这类侧调用里的短提示词和回复。 |
| 头部和 `title_change` 条目 | 绝对路径和会话标题。 |
| `credential_pin` 条目 | 服务该会话的账号哈希。它不是密钥，但可以匹配到已知账号。 |
| Blob 与产物文件夹 | 图片和完整工具输出。 |

编辑消息内容有副作用。它会让带签名的推理块失效，因此有些 provider 拒绝继续该会话。删除工具调用而不删其结果，或反之，会让对话不平衡。如果接收方只需要读会话，就共享 HTML 导出或脱敏副本。如果他们需要续接，保留每个 `id` 和 `parentId`，并把工具调用与其结果一起删除。

## 格式参考

### 文件布局

当前 omp 写出的文件按顺序有：

1. 一条 `title` 记录，含换行恰好 256 字节；
2. 一个 `session` 头；
3. 任意数量的条目。

较旧的文件直接从头开始。空行不是格式的一部分。omp 跳过无法解析的行，下次重写文件时该行被丢弃，所以请在有副本的情况下修复损坏文件。

### 标题记录

第一行把当前标题放在定宽槽里，这样 omp 不必重写整个文件就能重命名会话。这里缩短了 `pad` 的值。

```json
{"type":"title","v":1,"title":"refactor importer","source":"user","updatedAt":"2026-05-14T10:14:22.000Z","pad":"          "}
```

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `type` | `"title"` | 标记标题槽。 |
| `v` | `1` | 标题记录的版本，与会话版本无关。 |
| `title` | string | 当前标题。可为空，会被裁剪以适配槽位。 |
| `source` | `"auto"` 或 `"user"` | 谁选的标题。可选。 |
| `updatedAt` | string | 最后一次改动的 ISO 8601 时间。 |
| `pad` | string | 让该行保持 256 字节的空格。忽略它。 |

用 `type: "title"` 和 `v: 1` 识别该记录，把它从条目流里移除，并用它的 `title` 和 `source` 替代头部里的。不要假设第一行就是头部。

### 会话头

```json
{"type":"session","version":3,"id":"019700f1-1a2b-7c3d-8e4f-aabbccddeeff","timestamp":"2026-05-14T10:12:03.000Z","cwd":"/Users/me/src/api","additionalDirectories":["/Users/me/src/shared"],"title":"refactor importer","titleSource":"user"}
```

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `type` | `"session"` | 标记头部。 |
| `version` | number | 格式版本。当前文件是 `3`。缺失表示版本 1。 |
| `id` | string | 会话 ID。当作不透明字符串。 |
| `timestamp` | string | ISO 8601 创建时间。 |
| `cwd` | string | 保存会话时的绝对工作目录。 |
| `additionalDirectories` | string[] | 额外工作区目录。可选。 |
| `title`、`titleSource` | string | 标题和谁选的。标题记录会覆盖两者。可选。 |
| `parentSession` | string | 本会话来自哪里：分叉时为会话 ID，复制到新文件的分支则为文件路径。可选。 |
| `continuationOf` | string | 当 omp 无法继续写原文件、本文件延续同一对话时，设为 `parentSession` 的 ID。可选。 |
| `previousSessionFiles` | string[] | 本文件被移动时记录的更早绝对路径。可选。 |
| `origin` | string | 终端之外的客户端启动会话时设置。可选。 |
| `providerPromptCacheKey`、`taskPromptCacheKey` | string | 不透明的缓存标识。保留它们；不要读取或臆造。可选。 |
| `inheritedThroughEntryId`、`forkBaseline` | string、object | 分叉的成本核算。保留它们。可选。 |

`parentSession` 连接文件，并不保证另一个文件还存在。

### 条目与树

头之后的每一行都是条目。所有条目共享这些字段：

| 字段 | 类型 | 含义 |
| --- | --- | --- |
| `type` | string | 条目种类。 |
| `id` | string | 条目 ID。通常是 8 个十六进制字符，但当作不透明非空字符串。 |
| `parentId` | string 或 `null` | 本条目跟随的条目。`null` 开始一个新根。 |
| `timestamp` | string | 保存条目的 ISO 8601 时间。 |
| `runtime` | object | 写该条目的 omp 构建：`version`，有时还有 `commit`、`branch`、`label`。可选。 |
| `activeLeafId` | string 或 `null` | 见下文。可选。 |

文件是日志，不是平铺对话。条目通过 `parentId` 形成树。一段对话是从某个叶开始、沿 `parentId` 走到 `null`、再反转得到的链。同一个父的两个条目是两个分支。[会话树](session-tree.md)说明用户如何创建它们。

要找 omp 续接的分支，看文件里最后一个条目：

- 它没有 `activeLeafId` 时，叶就是该条目。
- 它有 `activeLeafId` 时，叶是 ID 为它的条目。omp 在写到与用户所在不同分支的条目上设置它，例如迟到的后台调用带来的用量。`null` 表示没有叶。
- 如果该 ID 在文件里不存在，用最新的没有 `activeLeafId` 的条目。

用户选过但从未添加内容的分支不会被记录。因为最后一行决定叶，重写文件时要保持行序。

健壮的读取器会检查重复 ID、不存在的父和环。

### 消息条目

`message` 条目包住一条消息：

```json
{"type":"message","id":"1f9d2a0b","parentId":null,"timestamp":"2026-05-14T10:12:05.000Z","message":{"role":"user","content":[{"type":"text","text":"refactor the importer to stream"}],"timestamp":1778753525000}}
{"type":"message","id":"1f9d2b0c","parentId":"1f9d2a0b","timestamp":"2026-05-14T10:12:06.000Z","message":{"role":"assistant","content":[{"type":"text","text":"Reading the file first."},{"type":"toolCall","id":"toolu_01","name":"read","arguments":{"path":"src/importer.ts"}}],"api":"anthropic-messages","provider":"anthropic","model":"claude-sonnet-4-5","usage":{"input":1200,"output":45,"cacheRead":0,"cacheWrite":0,"totalTokens":1245,"cost":{"input":0.01,"output":0.01,"cacheRead":0,"cacheWrite":0,"total":0.02}},"stopReason":"toolUse","timestamp":1778753526000}}
{"type":"message","id":"1f9d2c0d","parentId":"1f9d2b0c","timestamp":"2026-05-14T10:12:07.000Z","message":{"role":"toolResult","toolCallId":"toolu_01","toolName":"read","content":[{"type":"text","text":"file contents"}],"isError":false,"timestamp":1778753527000}}
```

条目的 `timestamp` 是 ISO 字符串。消息自己的 `timestamp` 是 Unix 毫秒。

角色名是 camelCase，必须精确匹配。没有 `tool_result` 角色。

| `message.role` | 主要字段 |
| --- | --- |
| `user` | `content`：字符串，或 `text` 和 `image` 块的列表。 |
| `developer` | 与 `user` 同形。一条指令轮次。 |
| `assistant` | `content`：块列表。还有 `api`、`provider`、`model`、`usage` 和 `stopReason`。 |
| `toolResult` | `toolCallId`、`toolName`、`content`、`isError`。可选 `details`。 |
| `bashExecution` | 用户直接运行的 shell 命令：`command`、`output`、`exitCode`、`cancelled`、`truncated`。 |
| `pythonExecution` | 用户直接运行的 Python 片段：`code`、`output`、`exitCode`、`cancelled`、`truncated`。 |
| `fileMention` | 用户附加的文件：`files`，每个含 `path` 和 `content`。 |
| `custom` | 来自扩展或 omp 自身的消息：`customType`、`content`、`display`。 |

`stopReason` 是 `stop`、`length`、`toolUse`、`error` 或 `aborted`。

内容块：

| 块 `type` | 出现在 | 主要字段 |
| --- | --- | --- |
| `text` | 任何消息 | `text` |
| `image` | 任何消息 | `data`（base64，或 `blob:sha256:` 引用）和 `mimeType` |
| `thinking` | 助手 | `thinking`；不透明的 `thinkingSignature` |
| `redactedThinking` | 助手 | 不透明的 `data` |
| `toolCall` | 助手 | `id`、`name`、`arguments` |

工具调用是助手消息里的一个块，不是独立消息。用 `toolCallId` 等于该块的 `id` 来把 `toolResult` 与调用配对。不要指望两者相邻。没有结果的调用可能是仍在运行的调用、被中断的轮次，或结果在另一分支上。

助手消息和工具结果带的字段比这里更多，provider 还会加自己的块类型。保留你不认识的一切。

### 其他条目类型

| `type` | 字段 | 含义 |
| --- | --- | --- |
| `model_change` | `model` 为 `provider/id`、`role?` | 模型变了。缺 `role` 表示 `default`。`fallback`、`prewalk` 和 `temporary` 角色标记非配置角色所做的切换。 |
| `thinking_level_change` | `thinkingLevel?`、`configured?` | 思考级别变了。 |
| `service_tier_change` | `serviceTier` | 快速或慢速模式变了。按模型系列为键的对象，或 `null`。 |
| `mode_change` | `mode`、`data?` | 计划模式这类模式开始了。`none` 表示结束。 |
| `compaction` | `summary`、`firstKeptEntryId`、`tokensBefore`、`shortSummary?`、`tokensAfter?`、`method?` | 上下文被压缩了。较早条目仍在文件里；模型现在看到摘要加上从 `firstKeptEntryId` 起的一切。 |
| `branch_summary` | `fromId`、`summary` | 用户离开的分支的摘要，存在新分支上。 |
| `reset_boundary` | 无 | 由 `/clear` 写入。模型看不到它之前的内容。更早条目仍在文件里。 |
| `label` | `targetId`、`label?` | 另一个条目上的书签。缺 `label` 则移除它。按文件顺序应用标签。 |
| `title_change` | `title`、`previousTitle?`、`source`、`trigger?` | 一次重命名的记录。当前标题在标题记录里。 |
| `model_usage` | `purpose`、`provider`、`model`、`usage`、`stopReason`、`role?`、`duration?` | 不属于对话的模型调用所花的 token，例如生成标题。计入成本；不要显示为轮次。 |
| `ttsr_injection` | `injectedRules` | 已注入的流规则名。 |
| `credential_pin` | `provider`、`hash` | 服务该会话的账号，以哈希表示。 |
| `session_init` | `systemPrompt`、`task`、`tools` 等 | 子代理会话如何启动。 |

只有部分条目改变模型看到的内容：消息、`custom_message`、两种摘要类型、`reset_boundary`，以及模型、模式和思考变更。其余都是记账。

### 扩展写的条目

扩展把数据存在两种条目类型里：

```json
{"type":"custom","id":"a1b2c3d4","parentId":"1f9d2c0d","timestamp":"2026-05-14T10:12:08.000Z","customType":"com.example.review-state","data":{"approved":true}}
{"type":"custom_message","id":"b2c3d4e5","parentId":"a1b2c3d4","timestamp":"2026-05-14T10:12:09.000Z","customType":"com.example.policy","content":"Use the approved migration plan.","display":true,"details":{"policyVersion":2}}
```

| `type` | 发给模型 | 字段 |
| --- | --- | --- |
| `custom` | 否 | `customType`、`data?` |
| `custom_message` | 是，除非 `excludeFromContext` 为 `true` | `customType`、`content`、`display`、`details?`、`attribution?`、`excludeFromContext?` |

`display` 说明终端 UI 是否显示该消息。如果你写扩展，给你的 `customType` 加命名空间，在 `data` 或 `details` 里放版本，并忽略你不理解的版本。见[编写扩展](extension-authoring.md)。

### 大小限制与 blob

保存的不总是模型看到的逐字节内容：

- 超过 500,000 字符的字符串会被截断，并以 `[Session persistence truncated large content]` 结尾。带签名和加密的 provider 数据绝不截断。
- 1,024 字符及以上的图片数据移到 blob 存储。`data` 字段随后持有 `blob:sha256:` 加 64 个小写十六进制字符，即原始图片字节的 SHA-256，也是 `~/.omp/agent/blobs/` 下文件的名字。

拒绝不匹配该模式的 blob 引用。绝不要把它的后缀当作路径。

### 版本

| 版本 | 变化 |
| --- | --- |
| 1 | 没有 `version` 字段。条目没有 `id` 或 `parentId`；文件是一条直线。 |
| 2 | 条目形成树。 |
| 3 | 消息角色 `hookMessage` 变成 `custom`。当前版本。 |

omp 打开较旧文件时在内存里升级它，并在下次保存时写出升级后的形式。因此文件可能在你续接之后改变，即使别的什么都没发生。如果你遇到比你已知更新的版本，保留你不理解的字段和条目类型，而不是丢弃它们。

## 校验会话文件

报告问题；不要静默修复。

1. 每个非空行都能解析为 JSON 对象。
2. 如果第一个对象有 `type: "title"`，它也有 `v: 1`。
3. 下一个对象有 `type: "session"` 和字符串 `id`。
4. `version` 缺失、为 1、2 或 3。
5. 之后每个对象都有字符串 `type`、`id`、`timestamp`，以及字符串或 `null` 的 `parentId`。
6. 条目 ID 唯一，每个非空 `parentId` 都存在。
7. 从任何条目沿 `parentId` 走都在 `null` 结束，不出现环。
8. 每个 `firstKeptEntryId`、`targetId` 和 `toolCallId` 都指向存在的东西。
9. 每个 blob 引用在 blob 存储里都有文件。

```sh
# Count entries by type
jq -r '.type' session.jsonl | sort | uniq -c

# The tree, in file order
jq -c 'select(.id and has("parentId")) | {type, id, parentId}' session.jsonl

# The text of the conversation in file order, all branches
jq -r 'select(.type == "message") | .message
       | "\(.role): \([.content] | flatten | map(select(type == "string" or .type == "text") | (.text? // .)) | join(" "))"' session.jsonl
```

## 文件里没有什么

- 仍在流式输出的内容。消息在完整时才写入。
- 用户选中但尚未添加内容的分支。
- 凭据。登录和 API key 存在别处；见[凭据与密钥](secrets.md)。
- 你的设置、扩展和工具实现。在另一台机器续接的会话按那台机器的配置运行。
- 提示词历史和闲置回顾，omp 把它们放在单独的数据库里。
- 发给模型的确切上下文。omp 每次都从条目重建它，规则可能随版本变化。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| `jq` 在运行中会话的最后一行失败 | 该行还在写。跳过或重试。 |
| 会话在意外分支上打开 | 检查文件最后一行及其 `activeLeafId`；那决定叶。 |
| 复制会话后图片缺失 | 复制被引用的 blob，或用 `omp session pack`。 |
| 续接会话的文件大小变了或第一行变了 | omp 升级了旧格式或更新了标题记录。这很正常。 |
| 你续接的文件旁出现了另一个新会话 ID 的文件 | 另一个 omp 进程在写该会话，所以这个在新文件里继续。新头部的 `parentSession` 指原名。 |
| 编辑后 provider 拒绝该会话 | 带签名的推理块不再匹配。恢复原件，或换一个模型继续。 |

## 相关

- [会话](sessions.md)：从 UI 续接、命名、移动和共享会话
- [会话树](session-tree.md)：分支如何创建与浏览
- [哪些数据会离开你的机器](privacy.md)：会话数据发往何处
- [RPC](rpc.md)：通过协议读取活跃会话的消息和条目
