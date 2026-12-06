---
source_url: https://nextjs.org/docs/app/guides/mcp
source_hash: sha256:5c28f27431d38edbf1789a49e2884e1549ba8ef37496ab6eaa17571d8ded76e8
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 将编码智能体连接到 Next.js MCP 服务器

[Model Context Protocol (MCP)](https://modelcontextprotocol.io) 是一个开放标准，让 AI 智能体和编码助手通过一个共享接口与你的应用交互。

在 Next.js 16 及更高版本中，开发服务器在 `/_next/mcp` 暴露了一个 MCP 端点。它把运行中应用的错误、路由、日志和编译问题视图提供给编码智能体。要把你的智能体客户端连接到它，请安装 [`next-devtools-mcp`](https://www.npmjs.com/package/next-devtools-mcp) 包。

诸如 [`next-dev-loop`](./ai-agents.md#next-dev-loop) 这样的技能会直接调用 `/_next/mcp`，因此它们无需这项配置即可使用。

## 快速开始

使用 [`add-mcp`](https://www.npmjs.com/package/add-mcp) 为你机器上的编码智能体安装 `next-devtools-mcp`：

```bash title="Terminal"
npx add-mcp next-devtools-mcp@latest
```

或者把它添加到项目根目录的 `.mcp.json` 文件中：

```json title=".mcp.json"
{
  "mcpServers": {
    "next-devtools": {
      "command": "npx",
      "args": ["-y", "next-devtools-mcp@latest"]
    }
  }
}
```

当你启动开发服务器时，`next-devtools-mcp` 会发现并连接到正在运行的 Next.js 实例。客户端特定的配置请参阅 [next-devtools-mcp 仓库](https://github.com/vercel/next-devtools-mcp)。

## 能力

`next-devtools-mcp` 会把你的智能体客户端连接到 Next.js 开发服务器。它为智能体提供以下工具：

- **`nextjs_index`**：发现正在运行的 Next.js 开发服务器，并列出每个服务器暴露的运行时工具。
- **`nextjs_call`**：在已发现的开发服务器上调用某个运行时工具。
- **`nextjs_docs`**：引导智能体使用随已安装 Next.js 一起打包在 `node_modules/next/dist/docs/` 中的版本匹配文档。
- **`browser_eval`**：引导智能体使用 [`agent-browser`](https://github.com/vercel-labs/agent-browser) CLI 在真实浏览器中验证页面。

`nextjs_docs` 和 `browser_eval` 本身并不执行工作。它们告诉智能体文档在哪里或如何运行 CLI，由智能体直接使用。

### 运行时工具

通过 `nextjs_call`，智能体可以使用 Next.js 开发服务器在 `/_next/mcp` 暴露的工具：

- **`get_errors`**：获取当前错误状态，包括 `next.config` 校验等 Next.js 全局错误、浏览器运行时错误，以及带源码映射堆栈的构建错误。
- **`get_logs`**：获取开发日志文件的路径，其中包含浏览器控制台日志和服务器输出。
- **`get_page_metadata`**：获取关于当前页面渲染由哪些部分构成的运行时元数据。要求页面已在浏览器中打开。
- **`get_project_metadata`**：获取项目路径和开发服务器 URL。
- **`get_routes`**：通过扫描文件系统获取所有将成为入口点的路由。返回按路由类型（`appRouter`、`pagesRouter`）分组的路由。动态段以 `[param]` 或 `[...slug]` 模式出现。
- **`get_server_action_by_id`**：按 ID 查找服务器操作，以找到其源文件和导出名。
- **`get_compilation_issues`**：为所有路由构建模块图，并返回解析错误、缺失模块、转换错误等编译问题。不需要浏览器会话。仅限 Turbopack。
- **`compile_route`**：编译特定路由而不向它发起 HTTP 请求。接受 `routeSpecifier`（例如 `get_routes` 返回的 `/blog/[slug]`）或 `path`（例如 `/blog/hello-world`），后者会被解析为匹配的路由。返回该路由的任何编译问题。仅限 Turbopack。
- **`get_request_insights`**：获取由本地 span 记录器捕获的近期 App Router 请求时间线、服务器 fetch 和缓存行为。需要 `experimental.requestInsights`。

借助这些编译工具，智能体可以在仍在编辑代码时，从运行中的开发服务器检查代码是否能编译，而无需运行 `next build`。

## 开发工作流

1. 启动 Next.js 开发服务器：

**pnpm**

```bash
pnpm dev
```

**npm**

```bash
npm run dev
```

**yarn**

```bash
yarn dev
```

**bun**

```bash
bun dev
```

2. 你的编码智能体会通过 `next-devtools-mcp` 连接到正在运行的 Next.js 实例。

3. 在浏览器中打开你正在处理的页面。`get_errors` 和 `get_page_metadata` 等工具会从活跃的浏览器会话中读取。

4. 像下面的示例那样，向你的智能体询问运行中应用的情况。

## 示例

### 错误检测与诊断

向你的智能体询问运行中应用里的错误：

我的应用当前有哪些错误？

智能体将会：

- 用 `nextjs_index` 发现正在运行的开发服务器
- 通过 `nextjs_call` 调用 `get_errors` 获取当前错误
- 分析错误并给出修复建议

**智能体响应（点击展开）**

```txt
> fix errors on the page

⏺ I'll check which errors the running app reports before changing anything.

⏺ next-devtools - nextjs_index (MCP)
⏺ next-devtools - nextjs_call (MCP)(port: 3000, toolName: "get_errors")
  ⎿ # Found errors in 1 browser session(s)

    ## Session: /about

    **1 error(s) found**

    ### Runtime Errors

    #### Error 1 (Type: recoverable)

    **Error**: Hydration failed because the server rendered text didn't match the client.

⏺ The /about page renders "server" on the server and "client" in the browser,
  which causes a hydration mismatch. I'll fix the component and check again.
```

### 概念与最佳实践

提出概念性问题：

在 App Router 中什么时候应该使用 'use client'？

智能体会读取随项目打包的版本匹配 Next.js 文档，并结合你的代码库中的示例作答。

## 工作原理

Next.js 16+ 开发服务器运行一个内置的 MCP 端点，位于 `/_next/mcp`。`next-devtools-mcp` 包会发现这些端点并与它们通信，因此它可以：

- 连接到运行在不同端口上的多个 Next.js 实例
- 把工具调用转发到正确的 Next.js 开发服务器
- 为每个实例向智能体提供同一套工具

通过 `next-devtools-mcp` 连接的智能体在不同 Next.js 项目和版本中使用相同的配置。

该端点默认启用。要禁用它，请在 `next.config` 中把 `experimental.mcpServer` 设为 `false`。

## 故障排除

### MCP 服务器无法连接

- 使用 Next.js 16 或更高版本
- 确认 `next-devtools-mcp` 已在你的智能体客户端中配置，例如在 `.mcp.json` 中
- 检查 `next.config` 中的 `experimental.mcpServer` 是否未设为 `false`
- 使用 `npm run dev` 启动开发服务器，或如果它已在运行则重启
- 检查你的编码智能体是否已加载 MCP 服务器配置

* [AI 编码智能体](./ai-agents.md)：了解 Next.js 如何帮助 AI 编码智能体使用最新的框架指南、检查应用、验证改动并报告问题。
