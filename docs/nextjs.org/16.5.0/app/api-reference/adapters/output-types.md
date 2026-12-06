---
source_url: https://nextjs.org/docs/app/api-reference/adapters/output-types
source_hash: sha256:961f0dcc90d9a4183b07355a91ba386a8c75ea40cc2b3c29f01a51f21c8984fe
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 输出类型

`outputs` 对象包含各类构建输出的数组：

- `outputs.pages`：来自 `pages/` 目录的 React 页面
- `outputs.pagesApi`：来自 `pages/api/` 的 API 路由
- `outputs.appPages`：来自 `app/` 目录的 React 页面
- `outputs.appRoutes`：来自 `app/` 的 API 与元数据路由
- `outputs.prerenders`：启用 ISR 的路由和静态预渲染
- `outputs.staticFiles`：静态资源和自动静态优化的页面
- `outputs.middleware`：中间件函数（如果存在）

> **Note：**
>
> 当 `config.output` 设为 `'export'` 时，只有 `outputs.staticFiles` 会被填充。由于整个应用都以静态文件形式导出，其余数组（`pages`、`appPages`、`pagesApi`、`appRoutes`、`prerenders`）都将为空。

对于任何 `runtime: 'edge'` 的路由输出，都会包含 `edgeRuntime`，其中含有在你的 Edge 运行时中调用该输出的规范入口元数据。注意，Edge Runtime [已废弃](https://nextjs.org/docs/messages/edge-runtime-deprecated)。

## Pages（`outputs.pages`）

来自 `pages/` 目录的 React 页面：

```typescript
{
  type: 'PAGES'
  id: string           // Route identifier
  filePath: string     // Path to the built file
  pathname: string     // URL pathname
  sourcePage: string   // Original source file path in pages/ directory
  runtime: 'nodejs' | 'edge'
  assets: Record<string, string>  // Traced dependencies (key: relative path from repo root, value: absolute path)
  assetsHashes: Record<string, string>  // Content hashes of each `assets` entry (key: same as `assets`, value: content hash)
  wasmAssets?: Record<string, string>  // Bundled wasm files (key: name, value: absolute path)
  edgeRuntime?: {
    modulePath: string    // Absolute path to the module registered in the edge runtime
    entryKey: string      // Canonical key used by the edge entry registry
    handlerExport: string // Export name to invoke, currently 'handler'
  }
  config: {
    maxDuration?: number  // Maximum duration of the route in seconds
    preferredRegion?: string | string[]  // Preferred deployment region (deprecated)
    env?: Record<string, string>  // Environment variables (edge runtime only)
  }
}
```

## API Routes（`outputs.pagesApi`）

来自 `pages/api/` 的 API 路由：

```typescript
{
  type: 'PAGES_API'
  id: string           // Route identifier
  filePath: string     // Path to the built file
  pathname: string     // URL pathname
  sourcePage: string   // Original relative source file path
  runtime: 'nodejs' | 'edge'
  assets: Record<string, string>  // Traced dependencies (key: relative path from repo root, value: absolute path)
  assetsHashes: Record<string, string>  // Content hashes of each `assets` entry (key: same as `assets`, value: content hash)
  wasmAssets?: Record<string, string>  // Bundled wasm files (key: name, value: absolute path)
  edgeRuntime?: {
    modulePath: string    // Absolute path to the module registered in the edge runtime
    entryKey: string      // Canonical key used by the edge entry registry
    handlerExport: string // Export name to invoke, currently 'handler'
  }
  config: {
    maxDuration?: number  // Maximum duration of the route in seconds
    preferredRegion?: string | string[]  // Preferred deployment region (deprecated)
    env?: Record<string, string>  // Environment variables (edge runtime only)
  }
}
```

## App Pages（`outputs.appPages`）

来自 `app/` 目录的 React 页面：

```typescript
{
  type: 'APP_PAGE'
  id: string           // Route identifier
  filePath: string     // Path to the built file
  pathname: string     // URL pathname. Includes .rsc suffix for RSC routes
  sourcePage: string   // Original relative source file path
  runtime: 'nodejs' | 'edge' // Runtime the route is built for
  assets: Record<string, string>  // Traced dependencies (key: relative path from repo root, value: absolute path)
  assetsHashes: Record<string, string>  // Content hashes of each `assets` entry (key: same as `assets`, value: content hash)
  wasmAssets?: Record<string, string>  // Bundled wasm files (key: name, value: absolute path)
  edgeRuntime?: {
    modulePath: string    // Absolute path to the module registered in the edge runtime
    entryKey: string      // Canonical key used by the edge entry registry
    handlerExport: string // Export name to invoke, currently 'handler'
  }
  config: {
    maxDuration?: number  // Maximum duration of the route in seconds
    preferredRegion?: string | string[]  // Preferred deployment region (deprecated)
    env?: Record<string, string>  // Environment variables (edge runtime only)
  }
}
```

## App Routes（`outputs.appRoutes`）

来自 `app/` 目录的 API 与元数据路由：

```typescript
{
  type: 'APP_ROUTE'
  id: string           // Route identifier
  filePath: string     // Path to the built file
  pathname: string     // URL pathname
  sourcePage: string   // Original relative source file path
  runtime: 'nodejs' | 'edge' | 'go' // Runtime the route is built for
  assets: Record<string, string>  // Traced dependencies (key: relative path from repo root, value: absolute path)
  assetsHashes: Record<string, string>  // Content hashes of each `assets` entry (key: same as `assets`, value: content hash)
  wasmAssets?: Record<string, string>  // Bundled wasm files (key: name, value: absolute path)
  edgeRuntime?: {
    modulePath: string    // Absolute path to the module registered in the edge runtime
    entryKey: string      // Canonical key used by the edge entry registry
    handlerExport: string // Export name to invoke, currently 'handler'
  }
  config: {
    maxDuration?: number  // Maximum duration of the route in seconds
    preferredRegion?: string | string[]  // Preferred deployment region (deprecated)
    env?: Record<string, string>  // Environment variables (edge runtime only)
  }
}
```

使用实验性的 [`route.go`](../file-conventions/route-go.md) 约定时，App Router 的 Go 处理器使用 `runtime: 'go'`。原有的 `filePath` 指向编译后的 HTTP 服务器可执行文件，`sourcePage` 保持与 Node.js 输出相同的源路由标识。不会引入新的输出字段。Go 输出的 `assets` 中不包含共享的 Node.js 运行时文件。

适配器构建会把每个 Go 路由处理器编译进同一个可执行文件。每个 Go 处理器仍然有自己的输出，各自带有 `id`、`pathname`、`sourcePage` 和 `config`，但所有 Go 的 `APP_ROUTE` 输出共享同一个 `filePath`，且它们的 `assets` 和 `assetsHashes` 完全相同。适配器可以把该可执行文件作为一个函数部署以服务所有 Go 输出，也可以在各输出专属的进程中复用它，或为每个输出分别打包。每个输出的 `config.maxDuration` 和 `config.preferredRegion` 仍然只对该输出生效：为每个输出部署一个函数的适配器（即使这些函数共享同一个可执行文件或镜像）会根据各自的输出配置每个函数。由单个函数服务多个输出的适配器必须选择能满足所有这些输出的设置，例如取最大的 `maxDuration` 和各输出都允许的区域，或者把设置不同的输出分到运行同一可执行文件的不同函数中。

支持 Go 的适配器必须针对兼容的操作系统和架构打包可执行文件及声明的资源，然后在设置了 `PORT` 的情况下启动服务器。服务器通过 `x-matched-path` 头部选择每个请求的输出，即使某个进程只服务一个输出也是如此。平台必须根据自身的路由决策设置该头部，并移除客户端发送的任何取值；否则客户端就可以选择该可执行文件中的任意 Go 输出。Go 页面和预渲染父级不属于本实验范围。参见[调用入口点](./invoking-entrypoints.md#go-runtime-runtime-go)。

## Prerenders（`outputs.prerenders`）

启用 ISR 的路由和静态预渲染：

```typescript
{
  type: 'PRERENDER'
  id: string           // Route identifier
  pathname: string     // URL pathname
  parentOutputId: string  // ID of the source page/route
  groupId: number        // Revalidation group identifier (prerenders with same groupId revalidate together)
  route: string           // Source route matcher aligned with the filesystem route, keeping dynamic segments (e.g. /blog/[slug] for the prerendered path /blog/first)
  routeType?: 'route' | 'fallback' | 'shell' | 'page'  // Kind of canonical response
  response?: 'empty' | 'initial' | 'complete'  // Completeness before request-time work
  compute?: 'blocking' | 'dynamic' | 'resuming' | 'static'  // Request-time compute mode for serving the output
  htmlSize?: number       // Byte size of the prerendered App Router HTML shell
  pprChain?: {
    headers: Record<string, string>  // PPR chain headers (e.g., 'next-resume': '1')
  }
  parentFallbackMode?: false | null | string  // false: no additional paths (fallback: false), null: blocking render, string: path to HTML fallback
  fallback?: {
    filePath: string | undefined  // Path to the fallback file (HTML, JSON, or RSC)
    initialStatus?: number  // Initial status code
    initialHeaders?: Record<string, string | string[]>  // Initial headers
    initialExpiration?: number  // Initial expiration time in seconds
    initialRevalidate?: number | false  // Initial revalidate time in seconds, or false for fully static
    postponedState: string | undefined  // Serialized PPR state used for resuming rendering
  }
  config: {
    allowQuery?: string[]     // Allowed query parameters considered for the cache key
    allowHeader?: string[]    // Allowed headers for ISR
    bypassFor?: Array<RouteHas | { type: 'method'; value: string }>  // Cache bypass conditions
    renderingMode?: 'STATIC' | 'PARTIALLY_STATIC'  // STATIC: fully static, PARTIALLY_STATIC: PPR-enabled
    partialFallback?: boolean  // Serves a partial fallback shell that should be upgraded to a full route in the background
    bypassToken?: string      // Generated token that signals the prerender cache should be bypassed
  }
}
```

`config.bypassFor` 列表默认包含 `RouteHas` 条件。只有当适配器在 [`getCapabilities`](./api-reference.md#getcapabilitiescontext) 中声明了 `supportsPrerenderMethodBypass` 时，才会生成 `method` 条件。

### 预渲染分类

`routeType`、`response` 和 `compute` 会一起出现在预渲染组中的主响应上，以及完整的全路由 App Router RSC 输出上。HTML 与 RSC 输出各自拥有独立的分类。Pages Router 的数据输出和静态段预取输出会省略这些字段。对于 `fallback: false` 的动态路由模式，其预渲染输出也会省略分类，因为它们不会服务构建时未预渲染的路径。

`routeType` 标识规范响应的类型：

- `route`：非 UI 路由，例如路由处理器
- `page`：URL 中没有缺失的可预渲染参数的页面
- `shell`：针对该类 URL 最具体的可复用页面外壳
- `fallback`：可通过填充更多可预渲染参数来特化的可复用页面响应

`response` 描述响应在请求时工作之前的完整程度：

- `empty`：无法提供任何初始页面响应
- `initial`：可以提供初始响应，但它不是完整的页面 UI。实践中，这仅适用于可部分预渲染的 UI 路由
- `complete`：响应是完整的；这可能包含零字节的响应体，例如 `204` 的路由处理器响应

`empty` 响应并不意味缓存未命中。预渲染可能没有初始 HTML，但仍能提供缓存的后置（postponed）状态用于请求时渲染。

`compute` 描述为提供该输出所采用的请求时计算模式：

- `blocking`：当没有可用的缓存预渲染时，响应必须等待预渲染或重新验证。生成的输出仍可能需要请求时的服务器端工作
- `dynamic`：请求时渲染会产出首批响应字节，无需先进行预渲染。响应可以在渲染继续的同时流式发送
- `resuming`：先提供初始响应，同时后置工作在服务器上恢复执行
- `static`：生成的输出无需按请求进行服务器端渲染。缺失或过期的预渲染仍可能需要生成或重新验证

当服务器无需先等待单独的预渲染即可渲染该请求时，空的 PPR 外壳使用 `response: 'empty'` 和 `compute: 'dynamic'`。这既适用于具体的构建路径，也适用于动态路由模式。平台可以利用这一分类，在后台预渲染的同时动态渲染缓存未命中的响应。例如，`instant = false` 允许空外壳，但不要求阻塞式预渲染。

显式的阻塞式参数匹配策略，其处理构建时未生成路径的匹配器使用 `response: 'empty'` 和 `compute: 'blocking'`。按需预渲染过期或被逐出时也适用该策略，即使缓存结果是部分的。仍然可用的过期预渲染遵循既有的 stale-while-revalidate 行为。构建时生成的具体路径使用其自身预渲染输出的分类。

带有分类的完整全路由 RSC 输出在包含完整可复用 RSC 载荷时使用 `response: 'complete'` 和 `compute: 'static'`。需要请求时 RSC 渲染的输出通常使用 `response: 'empty'` 和 `compute: 'dynamic'`。渲染可以在完成之前流式发送。缓存的后置状态可以为该渲染提供数据，但它不是初始 RSC 响应，也不会使该输出变成 `resuming`。

使用 `ensureStatic = 'navigation'` 的路由，其覆盖构建时未生成路径（例如 `/products/[slug]` 和 `/products/[slug].rsc`）的 HTML 输出和完整全路由 RSC 输出都使用 `response: 'empty'` 和 `compute: 'static'`。这些输出没有回退响应。平台必须等待 Next.js 预渲染出新路径后才能提供其响应。生成的输出无需按请求进行服务器端渲染。如果该路径需要动态服务器端工作，预渲染反而会校验失败。具体的构建路径也使用 `compute: 'static'`，并带有 `complete` 的完整全路由 RSC 响应。它们的 HTML 响应可以是 `complete`，或者在 UI 于浏览器中完成时为 `initial`。

显式阻塞式参数匹配器的完整全路由 RSC 输出使用 `response: 'empty'` 和 `compute: 'blocking'`。平台必须先产出可用的预渲染才能提供响应，包括按需结果过期或被逐出时。生成的结果仍可能需要请求时 RSC 渲染。具体的构建路径使用自身分类，而不继承未知参数策略。

HTML 响应可以是 `initial`，而对应的 RSC 输出是 `complete`，例如客户端组件在浏览器中解析了某个 Suspense 边界时。一个完整的通用 HTML 外壳，在其 Flight 路由树仍需要具体路由参数时，也可能拥有 `empty` 的 RSC 输出。

`htmlSize` 只包含在主 App Router HTML 输出上。值为 `0` 表示 HTML 外壳为空。Pages Router 预渲染、路由处理器以及相关的 RSC、数据和段输出都会省略它。

## Static Files（`outputs.staticFiles`）

静态资源和自动静态优化的页面：

```typescript
{
  type: 'STATIC_FILE'
  id: string // Unique identifier for this static file output
  filePath: string // Absolute filesystem path to the built file
  pathname: string // The routable URL pathname for this static file
  immutableHash: string | undefined // Content hash when the filename contains a hash, indicating the file is immutable
}
```

有关 `immutableHash` 的更多信息，参见[支持不可变静态资源](./immutable-static-assets.md)。

## Middleware（`outputs.middleware`）

`middleware.ts`（`.js`/`.ts`）或 `proxy.ts`（`.js`/`.ts`）函数（如果存在）：

```typescript
{
  type: 'MIDDLEWARE'
  id: string           // Route identifier
  filePath: string     // Path to the built file
  pathname: string      // Always '/_middleware'
  sourcePage: string    // 'middleware', or the proxy source for a Go proxy
  runtime: 'nodejs' | 'edge' | 'go' // Runtime the route is built for
  assets: Record<string, string>  // Traced dependencies (key: relative path from repo root, value: absolute path)
  assetsHashes: Record<string, string>  // Content hashes of each `assets` entry (key: same as `assets`, value: content hash)
  wasmAssets?: Record<string, string>  // Bundled wasm files (key: name, value: absolute path)
  edgeRuntime?: {
    modulePath: string    // Absolute path to the module registered in the edge runtime
    entryKey: string      // Canonical key used by the edge entry registry
    handlerExport: string // Export name to invoke, currently 'handler'
  }
  config: {
    maxDuration?: number  // Maximum duration of the route in seconds
    preferredRegion?: string | string[]  // Preferred deployment region (deprecated)
    env?: Record<string, string>  // Environment variables (edge runtime only)
    matchers?: Array<{
      source: string  // Source pattern
      sourceRegex: string  // Compiled regex for matching requests
      has: RouteHas[] | undefined  // Positive matching conditions
      missing: RouteHas[] | undefined  // Negative matching conditions
    }>
  }
}
```

使用实验性的 [`proxy.go`](../file-conventions/proxy-go.md) 约定时，中间件输出使用 `runtime: 'go'`。`filePath` 指向编译后的可执行文件，`sourcePage` 为 `/proxy` 或 `/src/proxy`。
