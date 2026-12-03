---
source_url: https://omp.sh/docs/mcp-authoring
source_hash: sha256:273c66abcd05945bc3cd5cd95184836f51d9bbf44a377b9d6f47157bd8c621ad
translated_at: 2026-12-03T10:56:24+08:00
translation_version: 1
---

# 编写 MCP 服务器

> 构建一个 MCP 服务器，接到 omp 上，并塑造它的工具、结果和错误，让 omp 用得好。

MCP 服务器通过 Model Context Protocol 暴露工具。当集成应运行在 omp 进程之外、可用任何语言编写，或作为托管服务供团队共享时，就构建一个。如果工具只给 omp 用且能装进一个 TypeScript 文件，[扩展](extension-authoring.md)更轻。

本页讲 omp 对一个服务器有什么期待。以用户身份连接服务器见 [MCP 服务器](mcp.md)。

## 构建一个最小服务器

官方 SDK 处理协议。在你的项目里安装：

```sh
npm install @modelcontextprotocol/server zod
```

把下面内容存为 `mcp/hello.mjs`：

```js
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import * as z from "zod/v4";

function createServer() {
  const server = new McpServer({ name: "hello", version: "1.0.0" });

  server.registerTool(
    "greet",
    {
      description: "Greet one person by name.",
      inputSchema: z.object({ name: z.string().min(1).describe("The person's name") }),
    },
    async ({ name }) => ({ content: [{ type: "text", text: `Hello, ${name}!` }] }),
  );

  return server;
}

void serveStdio(createServer);
console.error("hello server running");
```

在同一项目的会话里连接它，然后测试：

```text
/mcp add hello --scope project -- node ./mcp/hello.mjs
/mcp test hello
```

`/mcp test` 连接并列出服务器的工具，但不调用它们。要跑你的处理器，提出工作：

> Greet Ada with the hello server.

改完服务器代码后，运行 `/mcp reconnect hello`。

## omp 如何呈现你的工具

| 你定义的 | omp 怎么处理 |
|---|---|
| 工具名 | 变成 `mcp__<server>_<tool>`，转小写，`a-z`、`0-9` 和 `_` 之外的每个字符换成 `_`。工具名开头重复的 `<server>_` 会去掉一次。超过 64 字符的名字被截断并加哈希后缀。 |
| 工具描述 | 展示给模型。模型常常只看第一行直到它去查该工具，所以让那一行说清工具做什么。 |
| 输入 schema | 在调用到达你之前用于校验参数。 |
| 服务器指令 | 加入系统提示词，每个服务器最多 4,000 字符。用户可以按服务器关掉。 |
| 诸如 `readOnlyHint` 的注解 | 随工具记录。它们不改变审批：每个 MCP 工具都按写入对待。见[工具审批](approvals.md)。 |

两个名字规范化后相同的工具会冲突，omp 保留一个。请用简短、有区分度的小写名字，例如 `search_issues` 和 `create_invoice`。

## 写经得起传输的 schema

omp 在发送之前会清理参数：

- 空字符串或空对象的可选字段被省略。必需字段、`0`、`false`、`null` 和数组原样发送。
- 可选字段上的 `null` 会被丢掉，除非你的 schema 允许那里为 `null`。
- omp 自己的文件地址（例如 `local://` 路径）会换成真实文件系统路径。

所以要校验到达的内容，不要指望模型留空的字段会有占位值。

好的 schema 也能帮模型正确调用你：

- 描述每个属性，并在适用处使用 enum 和边界。
- 只在调用没有它就无法工作时把字段标为 `required`。
- 在处理器里检查权限。schema 不是授权。
- 名字一旦有人依赖就保持稳定。

## 返回结果与错误

每次调用都返回 `content`。文本最通用：

```js
return { content: [{ type: "text", text: "Created invoice INV-1042." }] };
```

| 你返回 | omp 怎么做 |
|---|---|
| 文本内容 | 交给模型。在对话记录里渲染为 Markdown。 |
| 图片内容 | 把图片交给模型。 |
| 嵌入资源内容 | 与文本合并。 |
| `structuredContent` | 保留它，并作为 JSON 块加入结果，除非你的文本已包含同样的 JSON。 |
| `isError: true` | 把调用标为失败，并把你的文本展示给模型。 |

对模型能据以行动的失败用 `isError: true`：

```js
return { content: [{ type: "text", text: "Customer C-17 does not exist." }], isError: true };
```

协议错误留给真正的故障：依赖不可用或某个 bug。两种错误里都不要放密钥或堆栈。

## 处理长调用

| 情况 | omp 怎么做 |
|---|---|
| 工具调用运行很久 | 默认最多等 10 分钟。用户可以按服务器用 `timeout` 修改。 |
| 你发送进度通知 | 作为工具调用上的实时更新显示。每次都会重置截止时间，总共最多一小时。 |
| 用户按 `Esc` | 发送 `notifications/cancelled`。请停止工作。 |
| 其他请求，例如列出工具 | 30 秒后超时。 |

任何超过几秒的事都请发送进度。

## 支持无状态请求

omp 讲 MCP 修订版 `2026-07-28`，并回退到 `2025-11-25` 及更早的 `initialize` 握手。它会检测你的服务器讲哪一种并记住。

这个差别对你的用户很重要：

| 你的服务器 | omp 如何运行它 |
|---|---|
| 无状态，`2026-07-28` | 一个进程或一个远程端点服务所有配置匹配的 omp 会话。首次使用时启动，闲置时停止。 |
| 需要 `initialize` 握手 | 每个 omp 会话一个进程，持续到该会话结束。 |

当前的 SDK 会给你无状态修订版。尽量避免在内存里保留逐连接状态。共享服务器可以在闲置时停止，下次调用再启动。

omp 缓存你的工具、提示词和资源列表，因此不必启动服务器就能显示它们。列表变化时，声明 `listChanged` 并发送对应的 `notifications/tools/list_changed`、`notifications/prompts/list_changed` 或 `notifications/resources/list_changed`。omp 随后无需重启就刷新。

## 向用户索取输入

`2026-07-28` 修订版上的服务器可以在工具调用、提示词或资源读取中途向用户提问。omp 把你请求的 schema 显示为表单。用户可以提交、拒绝或取消。

- omp 只支持表单请求，不支持 URL 请求。
- 只有有人在能回答时，omp 才声明该能力。在打印模式和其他无头运行里不会。提问之前先检查请求的能力，并准备兜底。
- 使用普通字段：字符串、数字、布尔和选项。给每个必需字段一个定义。

omp 还会用会话的项目目录回答 `roots/list`。

## 提供提示词与资源

- **提示词**变成名为 `/<server>:<prompt>` 的斜杠命令。声明的参数从用户在命令后输入的内容填充。
- **资源**列在 `/mcp resources` 里。用户打开 `mcp.notifications` 时，omp 订阅资源更新并把它们加入对话。

## 通过 HTTP 运行

本地 stdio 服务器适合一台机器。托管或共享服务请提供 Streamable HTTP，让用户用 `"type": "http"` 和你的 URL 添加。

- 认证每个请求。用 OAuth 时，以标准 `WWW-Authenticate` 挑战回答 `401`，让 omp 能找到你的授权服务器。用户用 `/mcp reauth <name>` 登录。
- 如果某个工具需要的权限超过会话已有权限，返回带 `_meta["mcp/www_authenticate"]` 的错误结果。omp 会重新授权并重试该调用一次。
- omp 设置自己的 `MCP-Protocol-Version` 头。在 `2026-07-28` 修订版上它还会发送 `Mcp-Method` 和 `Mcp-Name`。
- 新服务器不应使用较旧的 HTTP+SSE 传输。omp 只为现有服务器保留支持。

## 本地服务器细节

- 除非用户设置 `cwd`，omp 在项目目录里启动 stdio 服务器。你参数里的相对路径从那里解析。
- 在 stdout 上每行写一条 JSON-RPC 消息。日志写到 stderr。
- 你的进程退出或启动失败时，omp 在错误里显示 stderr 的最后部分。退出之前请在那里打印清晰的消息。
- 关闭时，omp 先关 stdin，然后发 `SIGTERM`，再发 `SIGKILL`。stdin 关闭时就退出。
- 同时接受数字和字符串请求 ID。omp 默认发送数字。

## 分发

给用户一条命令去运行：

```text
/mcp add hello -- npx -y @you/hello-mcp
```

或者把定义提交到仓库作为 `.omp/mcp.json`，让项目里每个人都有这个服务器：

```json
{
  "mcpServers": {
    "hello": {
      "command": "npx",
      "args": ["-y", "@you/hello-mcp"]
    }
  }
}
```

想把服务器与技能和命令打包，把它放进[插件](extension-authoring.md#把扩展打包成插件)里的 `.mcp.json`。

## 调试服务器

1. 不经过 omp 运行它。MCP Inspector 会列出并调用你的工具：`npx @modelcontextprotocol/inspector node ./mcp/hello.mjs`。
2. 运行 `/mcp test hello` 检查 omp 能否连接并列出工具。
3. 让 omp 做这项工作，然后在对话记录里读工具结果。
4. 每次改代码后运行 `/mcp reconnect hello`，改配置后运行 `/mcp reload`。

| 症状 | 检查 |
|---|---|
| `ENOENT`，或找不到命令 | `command`、`args` 里的路径和 `cwd`。 |
| 测试挂住或超时 | 服务器必须回答第一个请求。看它往 stderr 打印了什么。 |
| 服务器立刻断开 | 它启动时崩溃了。错误里会包含它最后的 stderr 输出。 |
| 测试通过但真实调用失败 | `/mcp test` 不调用工具。在 Inspector 里复现该调用。 |
| 某个工具缺失 | 两个名字规范化后相同，或另一个同名服务器定义获胜。运行 `/mcp list`。 |
| 新工具不出现 | 运行 `/mcp reconnect <name>`，或发送 `notifications/tools/list_changed`。 |
| 服务器返回 401 或 403 | 检查 token，或运行 `/mcp reauth <name>`。 |
| 你的提问从未到达用户 | 会话没有表单 UI，或服务器在较旧的修订版上。 |

## 相关

- [MCP 服务器](mcp.md)：用户如何添加、认证和管理你的服务器。
- [编写扩展](extension-authoring.md)：改为写进程内工具，或把服务器打包进插件。
- [工具审批](approvals.md)：用户如何控制你的工具何时运行。
- [MCP 规范](https://modelcontextprotocol.io/specification/2026-07-28)：你的服务器实现的协议。
