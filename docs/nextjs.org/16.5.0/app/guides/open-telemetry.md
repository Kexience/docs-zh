---
source_url: https://nextjs.org/docs/app/guides/open-telemetry
source_hash: sha256:72abf4c0a12907b4273292fe23d0555972a209d7f4ca2268165e5411a573fa6a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 OpenTelemetry 设置插桩

可观测性对于理解和优化 Next.js 应用的行为与性能至关重要。

随着应用变得越来越复杂，识别和诊断可能出现的问题也越来越困难。借助日志和指标之类的可观测性工具，开发者可以深入了解应用的行为，并找出可优化的地方。有了可观测性，开发者可以在问题演变成严重故障之前主动处理，并提供更好的用户体验。因此，强烈建议在你的 Next.js 应用中使用可观测性，以改善性能、优化资源并提升用户体验。

我们推荐使用 OpenTelemetry 为你的应用做插桩。
这是一种与平台无关的应用插桩方式，让你可以更换可观测性供应商而无需修改代码。
关于 OpenTelemetry 及其工作原理的更多信息，请阅读[OpenTelemetry 官方文档](https://opentelemetry.io/docs/)。

本文档中会用到 *Span*、*Trace* 或 *Exporter* 等术语，它们都可以在 [OpenTelemetry 可观测性入门](https://opentelemetry.io/docs/concepts/observability-primer/)中找到。

Next.js 开箱即支持 OpenTelemetry 插桩，这意味着我们已经为 Next.js 本身完成了插桩。

## 快速开始

OpenTelemetry 是可扩展的，但要正确设置它可能会相当繁琐。
因此我们准备了一个包 `@vercel/otel`，帮助你快速上手。

### 使用 `@vercel/otel`

首先，安装以下包：

**pnpm**

```bash
pnpm add @vercel/otel @opentelemetry/sdk-logs @opentelemetry/api-logs @opentelemetry/instrumentation
```

**npm**

```bash
npm install @vercel/otel @opentelemetry/sdk-logs @opentelemetry/api-logs @opentelemetry/instrumentation
```

**yarn**

```bash
yarn add @vercel/otel @opentelemetry/sdk-logs @opentelemetry/api-logs @opentelemetry/instrumentation
```

**bun**

```bash
bun add @vercel/otel @opentelemetry/sdk-logs @opentelemetry/api-logs @opentelemetry/instrumentation
```

接下来，在项目的**根目录**（如果使用了 `src` 文件夹，则放在 `src` 内）创建一个自定义的 [`instrumentation.ts`](./instrumentation.md)（或 `.js`）文件：

**TypeScript**

```ts title="your-project/instrumentation.ts" 
import { registerOTel } from '@vercel/otel'

export function register() {
  registerOTel({ serviceName: 'next-app' })
}
```

**JavaScript**

```js title="your-project/instrumentation.js" 
import { registerOTel } from '@vercel/otel'

export function register() {
  registerOTel({ serviceName: 'next-app' })
}
```

其他配置选项请参阅 [`@vercel/otel` 文档](https://www.npmjs.com/package/@vercel/otel)。

> **Good to know：**
>
> - `instrumentation` 文件应位于项目根目录，而不是 `app` 或 `pages` 目录内。如果你使用了 `src` 文件夹，则把该文件放在 `src` 内，与 `pages` 和 `app` 同级。
> - 如果你使用 [`pageExtensions` 配置项](../api-reference/config/next-config-js/pageExtensions.md)添加后缀，还需要相应更新 `instrumentation` 文件名。
> - 我们还创建了一个基础的 [with-opentelemetry](https://github.com/vercel/next.js/tree/canary/examples/with-opentelemetry) 示例供你使用。

### 手动配置 OpenTelemetry

`@vercel/otel` 包提供了许多配置选项，应能满足大多数常见用例。但如果它不适合你的需求，你也可以手动配置 OpenTelemetry。

首先你需要安装 OpenTelemetry 相关的包：

**pnpm**

```bash
pnpm add @opentelemetry/sdk-node @opentelemetry/resources @opentelemetry/semantic-conventions @opentelemetry/sdk-trace-node @opentelemetry/exporter-trace-otlp-http
```

**npm**

```bash
npm install @opentelemetry/sdk-node @opentelemetry/resources @opentelemetry/semantic-conventions @opentelemetry/sdk-trace-node @opentelemetry/exporter-trace-otlp-http
```

**yarn**

```bash
yarn add @opentelemetry/sdk-node @opentelemetry/resources @opentelemetry/semantic-conventions @opentelemetry/sdk-trace-node @opentelemetry/exporter-trace-otlp-http
```

**bun**

```bash
bun add @opentelemetry/sdk-node @opentelemetry/resources @opentelemetry/semantic-conventions @opentelemetry/sdk-trace-node @opentelemetry/exporter-trace-otlp-http
```

现在你可以在 `instrumentation.ts` 中初始化 `NodeSDK`。
与 `@vercel/otel` 不同，`NodeSDK` 不兼容 edge 运行时，因此你需要确保仅在 `process.env.NEXT_RUNTIME === 'nodejs'` 时导入它们。我们建议新建一个文件 `instrumentation.node.ts`，并在使用 node 时才有条件地导入它：

**TypeScript**

```ts title="instrumentation.ts" 
export async function register() {
  if (process.env.NEXT_RUNTIME === 'nodejs') {
    await import('./instrumentation.node.ts')
  }
}
```

```ts title="instrumentation.node.ts" 
import { OTLPTraceExporter } from '@opentelemetry/exporter-trace-otlp-http'
import { resourceFromAttributes } from '@opentelemetry/resources'
import { NodeSDK } from '@opentelemetry/sdk-node'
import { SimpleSpanProcessor } from '@opentelemetry/sdk-trace-node'
import { ATTR_SERVICE_NAME } from '@opentelemetry/semantic-conventions'

const sdk = new NodeSDK({
  resource: resourceFromAttributes({
    [ATTR_SERVICE_NAME]: 'next-app',
  }),
  spanProcessor: new SimpleSpanProcessor(new OTLPTraceExporter()),
})
sdk.start()
```

**JavaScript**

```js title="instrumentation.js" 
export async function register() {
  if (process.env.NEXT_RUNTIME === 'nodejs') {
    await import('./instrumentation.node.js')
  }
}
```

```js title="instrumentation.node.js" 
import { OTLPTraceExporter } from '@opentelemetry/exporter-trace-otlp-http'
import { resourceFromAttributes } from '@opentelemetry/resources'
import { NodeSDK } from '@opentelemetry/sdk-node'
import { SimpleSpanProcessor } from '@opentelemetry/sdk-trace-node'
import { ATTR_SERVICE_NAME } from '@opentelemetry/semantic-conventions'

const sdk = new NodeSDK({
  resource: resourceFromAttributes({
    [ATTR_SERVICE_NAME]: 'next-app',
  }),
  spanProcessor: new SimpleSpanProcessor(new OTLPTraceExporter()),
})
sdk.start()
```

这样做等价于使用 `@vercel/otel`，但你可以修改并扩展一些 `@vercel/otel` 未暴露的功能。如果必须支持 edge 运行时，你就得使用 `@vercel/otel`。

## 测试你的插桩

要在本地测试 OpenTelemetry 追踪，你需要一个带有兼容后端的 OpenTelemetry collector。
我们推荐使用我们的 [OpenTelemetry 开发环境](https://github.com/vercel/opentelemetry-collector-dev-setup)。

如果一切正常，你应该能看到标记为 `GET /requested/pathname` 的根服务器 span。
该特定追踪中的其他所有 span 都会嵌套在它下面。

Next.js 产生的 span 比默认导出的更多。
要看到更多 span，你必须设置 `NEXT_OTEL_VERBOSE=1`。

## 部署

### 使用 OpenTelemetry Collector

当你使用 OpenTelemetry Collector 进行部署时，可以使用 `@vercel/otel`。
它在 Vercel 上和自托管时都能工作。

#### 在 Vercel 上部署

我们确保 OpenTelemetry 在 Vercel 上开箱即用。

按照 [Vercel 文档](https://vercel.com/docs/tracing/instrumentation)将你的项目连接到可观测性供应商。

#### 自托管

部署到其他平台同样简单。你需要启动自己的 OpenTelemetry Collector，用于接收并处理来自 Next.js 应用的遥测数据。

为此，请按照 [OpenTelemetry Collector 快速开始指南](https://opentelemetry.io/docs/collector/getting-started/)操作，它会带你完成 collector 的设置，并配置它接收来自 Next.js 应用的数据。

collector 启动并运行后，你就可以按照所选平台各自的部署指南来部署 Next.js 应用。

### 自定义导出器

OpenTelemetry Collector 并非必需。你可以配合 [`@vercel/otel`](#using-vercelotel) 或[手动配置 OpenTelemetry](#manual-opentelemetry-configuration) 使用自定义的 OpenTelemetry 导出器。

## 自定义 Span

你可以使用 [OpenTelemetry API](https://opentelemetry.io/docs/instrumentation/js/instrumentation)添加自定义 span。

**pnpm**

```bash
pnpm add @opentelemetry/api
```

**npm**

```bash
npm install @opentelemetry/api
```

**yarn**

```bash
yarn add @opentelemetry/api
```

**bun**

```bash
bun add @opentelemetry/api
```

以下示例演示了一个函数，它获取 GitHub stars，并添加自定义的 `fetchGithubStars` span 来追踪该 fetch 请求的结果：

```ts
import { trace } from '@opentelemetry/api'

export async function fetchGithubStars() {
  return await trace
    .getTracer('nextjs-example')
    .startActiveSpan('fetchGithubStars', async (span) => {
      try {
        return await getValue()
      } finally {
        span.end()
      }
    })
}
```

`register` 函数会在你的代码于新环境中运行之前执行。
此后，你在处理请求时创建的 span 会被添加到该请求的追踪中。

> **Good to know：**
>
> 在 `instrumentation` 文件加载期间或 `register` 内部创建的 span 不会自动加入某个请求的追踪。在 tracer provider 安装之前启动的 span（例如在文件中 `registerOTel` 运行之前的顶层）不会被记录，而在 `register` 内部、`registerOTel`（或你的 OpenTelemetry SDK）启动之后启动的 span 通常会成为独立的根追踪。若要追踪作为请求一部分的工作，请在处理请求时运行的代码中创建 span，例如渲染页面时，或在路由处理器或 API 路由中。

## Next.js 中的默认 Span

Next.js 会自动为若干 span 做插桩，以便为你提供应用性能的有用信息。

span 上的属性遵循 [OpenTelemetry 语义约定](https://opentelemetry.io/docs/reference/specification/trace/semantic_conventions/)。我们还在 `next` 命名空间下添加了一些自定义属性：

- `next.span_name` - 重复的 span 名称
- `next.span_type` - 每种 span 类型都有唯一标识符
- `next.route` - 请求的路由模式（例如 `/[param]/user`）。
- `next.rsc`（true/false）- 该请求是否为 RSC 请求，例如预取。
- `next.page`
  - 这是 App Router 内部使用的值。
  - 你可以把它看作指向某个特殊文件（例如 `page.ts`、`layout.ts`、`loading.ts` 等）的路由。
  - 只有与 `next.route` 配对使用时，它才能作为唯一标识符，因为 `/layout` 可以同时标识 `/(groupA)/layout.ts` 和 `/(groupB)/layout.ts`

### `[http.method] [next.route]`

- `next.span_type`：`BaseServer.handleRequest`

此 span 代表进入 Next.js 应用的每个请求的根 span。它追踪请求的 HTTP 方法、路由、目标和状态码。

属性：

- [通用 HTTP 属性](https://opentelemetry.io/docs/reference/specification/trace/semantic_conventions/http/#common-attributes)
  - `http.method`
  - `http.status_code`
- [服务端 HTTP 属性](https://opentelemetry.io/docs/reference/specification/trace/semantic_conventions/http/#http-server-semantic-conventions)
  - `http.route`
  - `http.target`
- `next.span_name`
- `next.span_type`
- `next.route`

### `render route (app) [next.route]`

- `next.span_type`：`AppRender.getBodyResult`.

此 span 代表在 App Router 中渲染某个路由的过程。

属性：

- `next.span_name`
- `next.span_type`
- `next.route`

### `validate route (app) [next.route]`

- `next.span_type`：`AppRender.devValidation`

此 span 代表 `next dev` 在使用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 渲染路由之后于后台运行的验证。它在响应结束之后运行，因此它是自己所在追踪的根，并通过链接指向它所验证的那次渲染的 `render route (app) [next.route]` span。验证渲染产生的 span 是它的子 span。

属性：

- `next.span_name`
- `next.span_type`
- `next.route`

### `fetch [http.method] [http.url]`

- `next.span_type`：`AppRender.fetch`

此 span 代表在你的代码中执行的 fetch 请求。

属性：

- [通用 HTTP 属性](https://opentelemetry.io/docs/reference/specification/trace/semantic_conventions/http/#common-attributes)
  - `http.method`
- [客户端 HTTP 属性](https://opentelemetry.io/docs/reference/specification/trace/semantic_conventions/http/#http-client)
  - `http.url`
  - `net.peer.name`
  - `net.peer.port`（仅在指定时）
- `next.span_name`
- `next.span_type`

可以通过在环境中设置 `NEXT_OTEL_FETCH_DISABLED=1` 来关闭此 span。当你想使用自定义的 fetch 插桩库时，这很有用。

### `executing api route (app) [next.route]`

- `next.span_type`：`AppRouteRouteHandlers.runHandler`.

此 span 代表在 App Router 中执行 API 路由处理器的过程。

属性：

- `next.span_name`
- `next.span_type`
- `next.route`

### `getServerSideProps [next.route]`

- `next.span_type`：`Render.getServerSideProps`.

此 span 代表为特定路由执行 `getServerSideProps` 的过程。

属性：

- `next.span_name`
- `next.span_type`
- `next.route`

### `getStaticProps [next.route]`

- `next.span_type`：`Render.getStaticProps`.

此 span 代表为特定路由执行 `getStaticProps` 的过程。

属性：

- `next.span_name`
- `next.span_type`
- `next.route`

### `render route (pages) [next.route]`

- `next.span_type`：`Render.renderDocument`.

此 span 代表为特定路由渲染文档的过程。

属性：

- `next.span_name`
- `next.span_type`
- `next.route`

### `generateMetadata [next.page]`

- `next.span_type`：`ResolveMetadata.generateMetadata`.

此 span 代表为特定页面生成元数据的过程（单个路由可以有多个这样的 span）。

属性：

- `next.span_name`
- `next.span_type`
- `next.page`

### `resolve page components`

- `next.span_type`：`NextNodeServer.findPageComponents`.

此 span 代表为特定页面解析页面组件的过程。

属性：

- `next.span_name`
- `next.span_type`
- `next.route`

### `resolve segment modules`

- `next.span_type`：`NextNodeServer.getLayoutOrPageModule`.

此 span 代表为布局或页面加载代码模块的过程。

属性：

- `next.span_name`
- `next.span_type`
- `next.segment`

### `middleware [http.method]`

- `next.span_type`：`Middleware.execute`.

此 span 代表为某个请求执行[代理](../api-reference/file-conventions/proxy.md)的过程。

属性：

- `http.method`
- `http.target`
- `next.span_name`
- `next.span_type`

### `[http.method]`

- `next.span_type`：`Next.request`.

当代理与渲染分开运行，且请求没有传入的追踪上下文时，此 span 是该请求的根 span。Next.js 会把它的上下文转发给渲染，因此代理的 span 与渲染的 span 会出现在同一个追踪中。

属性：

- `http.method`
- `http.target`
- `next.span_name`
- `next.span_type`

### `start response`

- `next.span_type`：`NextNodeServer.startResponse`.

这个零长度的 span 代表响应中第一个字节已发送的时刻。
