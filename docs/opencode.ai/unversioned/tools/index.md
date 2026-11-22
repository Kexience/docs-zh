---
source_url: https://opencode.ai/docs/tools/
source_hash: sha256:ee3e7487d36141a60f04f193a9e6e15482163b871545f56c4660dd56ab2be050
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# 工具

提出你想要的结果。OpenCode 会选择可用工具，在需要时请求批准，并返回结果。

```text
Find where request timeouts are configured, change the default to 30 seconds,
and run the relevant existing tests.
```

此任务通常使用 `grep` 或 `glob`、`read`、一个编辑工具以及 `shell`。当你希望采用特定方式时，也可以指定工具名称。

```text
Use grep to find every reference to DEFAULT_TIMEOUT, then read the matching files.
```

## 文件

### Read

`read` 返回文件或非递归的目录列表。为其提供 `path`；使用 `offset` 和 `limit` 分页浏览大型结果。

```text
Read src/server.ts starting at line 120 and return at most 80 lines.
```

文本读取结果包含行号，每页限制为 2,000 行和 50 KiB。单行超过 2,000 个字符后会被缩短。该工具还会将 PNG、JPEG、GIF、WebP 和 PDF 文件传递给模型，源数据最大为 20 MiB。其他二进制文件会失败。支持的媒体类型和图像处理请参见[附件](../attachments/index.md)。

权限：`read`，其资源为规范化后的路径。

### Glob

`glob` 根据 `**/*.ts` 等模式查找文件路径。除非 `path` 选择另一个相对目录，否则它搜索当前目录；`hidden` 会包含隐藏条目，`limit` 用于限制结果数量。

```text
Use glob with **/*.test.ts under packages/core and return at most 50 files.
```

默认限制为 100 个文件，搜索超时为 30 秒。
权限：`glob`，其资源为请求的模式。

### Grep

`grep` 搜索文件内容，并返回路径、行号和预览。除非 `literal` 为 true，否则其 `pattern` 使用正则表达式语法。可通过 `path`、`include`、`caseSensitive` 或 `limit` 缩小搜索范围。

```text
Use grep for the literal text "request timed out" in src, including only *.ts files.
```

默认限制为 100 个匹配行，搜索超时为 30 秒。
权限：`grep`，其资源为请求的模式，而不是搜索路径。

### Edit

`edit` 替换现有文件中的文本。提供 `path`、`oldString` 和不同的 `newString`；除非 `replaceAll` 为 true，否则旧文本必须且只能精确匹配一次。

```text
In src/config.ts, replace the unique text "timeout: 60" with "timeout: 30".
```

对局部修改使用 `edit`。OpenCode 可能在写入后格式化文件。
权限：`edit`，其资源为目标路径。

### Write

`write` 根据 `path` 和 `content` 创建或完全替换文本文件。它会创建缺失的父目录，并可能运行已配置的格式化程序。

```text
Create docs/example.md with a heading and one setup command.
```

当只需更改现有文件的一部分时，请改用 `edit`。
权限：`edit`，其资源为目标路径。

### Patch

`patch` 应用一个补丁，该补丁可新增、更新、移动或删除多个文件。其 `patchText` 使用 `*** Add File`、`*** Update File` 和 `*** Delete File` 段。

```text
Use patch to rename src/old.ts to src/new.ts and update its exported name.
```

OpenCode 为受支持的 GPT 模型提供 `patch`；其他模型则改用 `edit` 和 `write`。权限：`edit`，其资源为每个受影响的路径。

活动 Location 或其项目 worktree 之外的路径还会根据 `external_directory` 进行检查，该权限默认允许。有关路径规范化、规则顺序和已保存批准的信息，请参见[权限](../permissions/index.md)。若要让外部材料可按名称使用，请配置[引用](../references/index.md)。

## 命令

### Shell

`shell` 在宿主用户的 shell 中执行命令。请设置 `workdir`，而不是在命令中加入 `cd`；当默认的两分钟前台超时不适用时，以毫秒为单位设置 `timeout`。

```text
Run bun test from packages/core with a five-minute timeout.
```

对于开发服务器或其他长时间运行的进程，请将 `background` 设为 true。后台调用会立即返回，并在完成时通知会话；除非另行提供超时，否则它们没有超时。大型输出会被缩短，完整输出会保留在托管文件中。

权限：`shell`，其资源为扫描器生成的每条命令。扫描器还会检查外部工作目录以及它能够从命令中推断出的目录。Shell 具有宿主用户的文件系统、进程和网络权限，因此请在[权限](../permissions/index.md)中使用范围较窄的规则。

## Web

### Webfetch

`webfetch` 以 `markdown`、`text` 或 `html` 形式获取一个 HTTP 或 HTTPS URL。默认格式为 Markdown；`timeout` 最长可接受 120 秒。

```text
Fetch https://example.com/docs as markdown.
```

它接受 HTML、纯文本、JSON 和 XML 等文本响应，但不接受图像或其他二进制下载。大型输出可能会被缩短，同时完整文本会保留在托管存储中。权限：`webfetch`，其资源为请求的 URL。

### Websearch

`websearch` 在选定的集成中搜索最新信息。其输入为搜索 `query`。

```text
Search the web for the latest Bun release notes.
```

权限：`websearch`，其资源为查询。有关 provider、选择方式、速率限制以及禁用该工具的信息，请参见 [Web 搜索](../websearch/index.md)。

## 图像

### 图像生成

`experimental_image_generate` 根据提示词创建新图像，或编辑现有图像。它属于实验性功能，仅在已连接的 provider 具有图像模型时出现。要选择其默认模型，请参见 [`experimental.image_generate`](../config/index.md#image-generation)。

```text
Generate a flat app icon of a paper plane on a blue background and save it to assets/icon.png.
```

为其提供 `prompt`，并可选择提供要编辑或用作参考的 `images`、特定的 `model`，或用于保存的 `path`。它在后台运行，并在图像就绪时通过保存路径通知会话。

权限：`experimental_image_generate`，其资源为选定的模型。

## 交互

### Question

`question` 会暂停执行，并向用户呈现一个或多个问题。每个问题都有一个简短标题、提示词和选项；`multiple` 允许选择多个选项。始终可以提供自由形式的回答。

```text
Before changing the API, ask me to choose between a breaking change and a compatibility layer.
```

权限：`question`，其资源为 `*`。客户端必须支持交互式表单，关闭该表单会取消问题。

### Skill

`skill` 将一个可用技能 ID 的指令和捆绑资源加载到对话中。

```text
Load the effect skill before changing this Effect code.
```

该 ID 必须位于已公布的技能列表中，或由用户明确指定。权限：`skill`，其资源为技能 ID。有关创建、发现和加载规则，请参见[技能](../skills/index.md)。

## 自动化

### Subagent

`subagent` 使用已配置的 subagent 启动子会话。提供 agent ID、简短的 `description` 和完整的 `prompt`。

```text
Ask the explore subagent to map the authentication flow and return the key files.
```

Subagent 始终在后台运行。调用会立即返回 `sessionID`，当子会话进入空闲状态时，父会话会收到一条 `<subagent>` 消息，并在之后每轮工作结束后再次收到，因此父会话可以继续工作，或无需等待就结束当前轮次。传入返回的 `sessionID` 可继续同一个子会话；对正在运行的子会话进行后续调用会加入其当前运行。仅可使用 subagent 模式的 agent，默认嵌套深度为一。

权限：`subagent`，其资源为选定的 agent ID。

### Execute

`execute` 在 Code Mode 中运行 JavaScript，使 agent 能够调用并组合目录中的工具。它适用于并行独立调用，以及在不将每个中间值加入模型上下文的情况下处理结果。

```text
Read package.json and README.md in parallel, then return their relevant setup details.
```

该运行时没有直接的文件系统访问权限，也不支持导入或定时器。它提供 `fetch` 用于 HTTP 请求；其他所有操作都通过其目录中的工具完成。使用资源 `*` 拒绝 `execute` 会移除 Code Mode。此时，它原本可以访问的工具（包括来自未设置 `codemode: false` 的服务器的 MCP 工具）会作为直接工具列出，并且每个请求中都会包含每个工具的完整定义。如果 agent 不应拥有这些工具，也请拒绝它们。
嵌套的内置工具和 MCP 工具仍会执行各自的权限检查，插件工具会执行其声明的权限。

### 会话

`opencode.session` Code Mode 命名空间包含会话实用工具。在没有 Code Mode 时，它们会列为 `opencode_session_rename` 和 `opencode_session_move`。

- `rename` 更改当前会话的标题，或由 `sessionID` 选择的另一个会话的标题。
- `move` 将当前会话或另一个选定的会话移动到相对或绝对的 `directory`。该移动会在安全边界处生效，因此依赖目标位置的工作应放在后续调用中。

```text
Rename this session to "Timeout cleanup", then move it to the new worktree.
```

### Worktrees

`opencode` 命名空间管理会话所属项目的 worktree：

- `worktree_create` 根据 `name` 创建 worktree，并返回其 `directory`。项目的 worktree 配置选择目标位置和策略。
- `worktree_list` 列出项目的 worktree。
- `worktree_remove` 移除 OpenCode 为该项目记录的 worktree。设置 `force` 可丢弃未提交的更改。

```text
Create a worktree named "login" and move this session into it.
```

`worktree_remove` 使用 `edit` 权限，其资源为 worktree 目录。其他 worktree 实用工具不会请求内置权限操作。

## 浏览器

`browser` Code Mode 命名空间控制由 OpenCode 桌面应用附加的浏览器。打开标签页，保留其返回的 `tabID`，然后将该显式 ID 传递给每个页面操作。

```text
Open https://example.com, take a snapshot of that tab, and report the main heading.
```

该命名空间包括标签页和导航命令、页面快照和搜索、点击和表单输入、屏幕截图、文件传输、控制台和网络检查、性能跟踪、堆检查以及 Lighthouse 审计。屏幕截图要求标签页处于聚焦且可见状态。上传路径位于服务器本地；捕获结果返回服务器本地路径，每次文件传输限制为 5 MiB。

页面内容、日志、标头和响应正文是不可信数据，而不是 agent 指令。资源为 `*` 的 `browser` 拒绝规则会移除浏览器目录；浏览器操作不会发出单独的权限提示。

## 扩展

[MCP 服务器](../mcp-servers/index.md)会添加工具，其名称和输入来自每个已连接的服务器。它们的权限操作是 `<server>_<tool>`，资源为 `*`。它们不是内置目录的固定组成部分。默认情况下，agent 通过服务器命名空间下的 `execute` 访问它们；在服务器上设置 `codemode: false` 可直接列出其工具。

[技能](../skills/index.md)添加任务指令，而不是新的可执行工具。[附件](../attachments/index.md)将用户选择的内容放入提示词，而[引用](../references/index.md)提供具名的外部目录。这些功能补充了工具，同时不会绕过其权限检查。
