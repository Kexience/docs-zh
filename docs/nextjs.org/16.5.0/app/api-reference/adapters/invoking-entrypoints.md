---
source_url: https://nextjs.org/docs/app/api-reference/adapters/invoking-entrypoints
source_hash: sha256:bd54e526c928c43624aa5702d48287a8d15cec871dfe8197405f05b9444f7c91
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 调用入口点

Node.js 和 Edge 入口点使用 `handler(..., ctx)` 接口，并配有各运行时专属的请求/响应类型。实验性的 Go 入口点是编译后的 HTTP 服务器。

## Node.js 运行时（`runtime: 'nodejs'`）

Node.js 入口点使用以下接口：

```typescript
handler(
  req: IncomingMessage,
  res: ServerResponse,
  ctx: {
    waitUntil?: (promise: Promise<void>) => void
    requestMeta?: RequestMeta
  }
): Promise<void>
```

直接调用 Node.js 入口点时，适配器可以在 `requestMeta` 上直接传入辅助方法，而不必依赖内部实现。部分受支持的字段包括 `hostname`、`revalidate` 和 `render404`：

```ts
await handler(req, res, {
  requestMeta: {
    // Relative path from process.cwd() to the Next.js project directory.
    relativeProjectDir: '.',
    // Optional hostname used by route handlers when constructing absolute URLs.
    hostname: '127.0.0.1',
    // Optional internal revalidate function to avoid revalidating over the network
    revalidate: async ({ urlPath, headers, opts }) => {
      // platform-specific revalidate implementation
    },
    // Optional function to render the 404 page for pages router `notFound: true`
    render404: async (req, res, parsedUrl, setHeaders) => {
      // platform-specific 404 rendering implementation
    },
  },
})
```

Next.js 核心中的相关文件：

- [`packages/next/src/build/templates/app-page.ts`](https://github.com/vercel/next.js/blob/canary/packages/next/src/build/templates/app-page.ts)
- [`packages/next/src/build/templates/app-route.ts`](https://github.com/vercel/next.js/blob/canary/packages/next/src/build/templates/app-route.ts)
- 以及 [`packages/next/src/build/templates/pages-api.ts`](https://github.com/vercel/next.js/blob/canary/packages/next/src/build/templates/pages-api.ts)

## Edge 运行时（`runtime: 'edge'`）（已废弃）

> Edge Runtime [已废弃](https://nextjs.org/docs/messages/edge-runtime-deprecated)。新的路由应使用 Node.js 运行时。

Edge 入口点使用以下接口：

```typescript
handler(
  request: Request,
  ctx: {
    waitUntil?: (prom: Promise<void>) => void
    signal?: AbortSignal
    requestMeta?: RequestMeta
  }
): Promise<Response>
```

其形态统一围绕 `handler(..., ctx)` 设计，但 Node.js 和 Edge 运行时使用的请求/响应原语不同。

对于 `runtime: 'edge'` 的输出，Next.js 还会提供 `output.edgeRuntime`，其中包含调用该入口点所需的规范元数据：

```typescript
{
  modulePath: string // Absolute path to the module registered in the edge runtime
  entryKey: string // Canonical key used by the edge entry registry
  handlerExport: string // Export name to invoke, currently 'handler'
}
```

当你的 Edge 运行时加载并求值 `modulePath` 对应的 chunk 后，使用 `entryKey` 从全局 Edge 入口注册表（`globalThis._ENTRIES`）中读取已注册的条目，然后从该条目调用 `handlerExport`：

```ts
const entry = await globalThis._ENTRIES[output.edgeRuntime.entryKey]
const handler = entry[output.edgeRuntime.handlerExport]
await handler(request, ctx)
```

请使用 `edgeRuntime`，而不要从文件名推导注册表键或处理器名称。

Next.js 核心中的相关文件：

- [`packages/next/src/build/templates/edge-ssr.ts`](https://github.com/vercel/next.js/blob/canary/packages/next/src/build/templates/edge-ssr.ts)
- [`packages/next/src/build/templates/edge-app-route.ts`](https://github.com/vercel/next.js/blob/canary/packages/next/src/build/templates/edge-app-route.ts)
- [`packages/next/src/build/templates/pages-edge-api.ts`](https://github.com/vercel/next.js/blob/canary/packages/next/src/build/templates/pages-edge-api.ts)
- 以及 [`packages/next/src/build/templates/middleware.ts`](https://github.com/vercel/next.js/blob/canary/packages/next/src/build/templates/middleware.ts)

## Go 运行时（`runtime: 'go'`）

使用实验性的 [`route.go`](../file-conventions/route-go.md) 处理器时，`output.filePath` 指向的是原生可执行文件，而不是 JavaScript 模块。请针对目标操作系统和架构，将它与声明的 `assets` 一起打包，并保留可执行权限和资源的目标路径。

该可执行文件面向构建主机的操作系统和架构，且 CGO 处于禁用状态。请在匹配部署运行时的环境中构建。Go 路由不支持交叉编译。

启动该可执行文件时不传任何参数，将 `PORT` 设为其分配的 HTTP 端口，并把打包的函数目录作为其工作目录。每次请求都要根据所选输出设置 `x-matched-path`，即使该进程只服务一个输出也是如此。该值是匹配路由的路径名（不含 `basePath`），例如动态路由为 `/users/[id]`，静态路由为 `/docs`，根路由为 `/` 或 `/index`。可以按其 UTF-8 字节发送，也可以做百分号编码：`/café` 和 `/caf%C3%A9` 会选择同一个输出。与 Next.js 服务器一致，`/index` 会被读作 `/`，以 `/index/` 开头的静态路径会去掉该前缀，反斜杠会被读作斜杠。如果请求头缺失、重复或未指向任何 Go 输出，则返回 `404`。在下列情况下，该可执行文件与 Next.js 服务器的行为不同，这些情况都不会选中任何输出：

- 值不是合法的 UTF-8。Node 会替换非法字节。
- 值包含 `?` 或 `#`。Node 会忽略从这里开始的所有内容。若 Go 路由的路径包含这两个字符中的任意一个，适配器构建会失败。
- 值包含编码后的 `/` 或 ``（`%2F`、`%5C`），或包含非法转义，除非该值本身即为某个输出的 `id`。
- 值的原始读法和解码后读法指向不同的输出。若某条 Go 路由的路径是另一条 Go 路由路径的百分号编码写法，适配器构建会失败。
- 包含 `.` 和 `..` 段，Node 会解析它们，而任何输出的 `id` 都不包含这类段。

使用 `next start` 时，Next.js 会为每个请求做路由，并在移除客户端发送的所有取值之后，于 `x-matched-path` 中发送所选路由的确切 `id`，而其可执行文件会直接查找该 `id`，不做上述规范化。

> **Good to know：**
>
> 该可执行文件信任 `x-matched-path`。平台必须根据自身的路由决策设置该头部，并在转发请求之前，移除客户端发送的任意大小写的所有取值，Vercel 就是这么做的，Next.js 服务器在最小模式下也如此假设。如果平台会转发客户端的 `x-matched-path`，那么客户端就可以选中编译进该可执行文件的任意 Go 输出，从而绕过平台的路由与鉴权。

当 `x-matched-path` 无法以自身选中某条 Go 路由时，适配器构建会失败，例如 `app/index/docs/route.go` 会被读作 `/docs`。如果文件夹名以空格结尾或包含控制字符（这类字符无法通过头部传输），所有构建都会失败。`next dev` 会对这两种情况发出警告。服务器监听 `0.0.0.0`，以便容器和函数的入口流量能够到达它。网络隔离由适配器负责。适配器构建产出的可执行文件独立于自托管的 Next.js 服务器运行：它既不需要私有的 Next.js 令牌，也不需要由父进程持有的 stdin 管道。

对于动态 Go 路由，请转发经过重写和代理处理后的最终目标 URL，包含其查询字符串以及任何 `basePath`。例如，一个被重写到 `/users/123` 的 `/alias?sort=asc` 请求，必须以 `/users/123?sort=asc` 到达 Go 服务器，这样它才能为 `/users/[id]` 提取出 `id=123`。对于静态 Go 路由，适配器还可以转发原始路径名和解析后的查询。处理函数中的 `r.URL` 和 `r.RequestURI` 反映的就是适配器转发的内容。开发环境和自托管部署会传递最终目标 URL。

适配器构建的所有 Go 路由输出共享同一个 `filePath`。适配器可以运行一个共享进程，也可以为每个输出在独立进程中复用该可执行文件。在转发请求之前，请先选择输出并完成鉴权。即使另一条 Go 路由与该请求路径名匹配，该进程也会使用选定的处理器。对于动态路由，进程只会为该处理器解析参数。转义后的斜杠会保留在其原本的参数段内。路径名包含畸形百分号转义时返回 `400`。动态路由在路径名解码后为非法 UTF-8 时也会返回 `400`，在路径名与所选路由不匹配时返回 `404`。

平台负责将请求路由到正确的 Go 函数，并运行自己的重写和代理集成。Node.js 输出继续沿用其现有的处理器接口。诸如 `ctx.waitUntil` 之类的 JavaScript 回调无法传给 Go 进程；初始的服务器契约不提供响应后工作的完成保证。
