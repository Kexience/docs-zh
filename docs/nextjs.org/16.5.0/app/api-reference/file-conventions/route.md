---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route
source_hash: sha256:323194dfa69acbc8d8070531c3a4ae4cebb3c7df683c7c4faeaf365e6dec6f5d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# route.js

路由处理器让你使用 Web [Request](https://developer.mozilla.org/docs/Web/API/Request) 和 [Response](https://developer.mozilla.org/docs/Web/API/Response) API 为给定路由创建自定义请求处理器。

**TypeScript**

```ts title="route.ts" 
export async function GET() {
  return Response.json({ message: 'Hello World' })
}
```

**JavaScript**

```js title="route.js" 
export async function GET() {
  return Response.json({ message: 'Hello World' })
}
```

## 参考

### HTTP 方法

**route** 文件让你为给定路由创建自定义请求处理器。支持以下 [HTTP 方法](https://developer.mozilla.org/docs/Web/HTTP/Methods)：`GET`、`POST`、`PUT`、`PATCH`、`DELETE`、`HEAD` 和 `OPTIONS`。

**TypeScript**

```ts title="route.ts" 
export async function GET(request: Request) {}

export async function HEAD(request: Request) {}

export async function POST(request: Request) {}

export async function PUT(request: Request) {}

export async function DELETE(request: Request) {}

export async function PATCH(request: Request) {}

// If `OPTIONS` is not defined, Next.js will automatically implement `OPTIONS` and set the appropriate Response `Allow` header depending on the other methods defined in the Route Handler.
export async function OPTIONS(request: Request) {}
```

**JavaScript**

```js title="route.js" 
export async function GET(request) {}

export async function HEAD(request) {}

export async function POST(request) {}

export async function PUT(request) {}

export async function DELETE(request) {}

export async function PATCH(request) {}

// If `OPTIONS` is not defined, Next.js will automatically implement `OPTIONS` and set the appropriate Response `Allow` header depending on the other methods defined in the Route Handler.
export async function OPTIONS(request) {}
```

### 参数

#### `request`（可选）

`request` 对象是一个 [NextRequest](../functions/next-request.md) 对象，它是 Web [Request](https://developer.mozilla.org/docs/Web/API/Request) API 的扩展。`NextRequest` 让你对传入请求有更多控制，包括便捷地访问 `cookies` 以及扩展、解析后的 URL 对象 `nextUrl`。

**TypeScript**

```ts title="route.ts" 
import type { NextRequest } from 'next/server'

export async function GET(request: NextRequest) {
  const url = request.nextUrl
}
```

**JavaScript**

```js title="route.js" 
export async function GET(request) {
  const url = request.nextUrl
}
```

#### `context`（可选）

- **`params`**：一个 promise，解析为一个包含当前路由的[动态路由参数](./dynamic-routes.md)的对象。

**TypeScript**

```ts title="app/dashboard/[team]/route.ts" 
export async function GET(
  request: Request,
  { params }: { params: Promise<{ team: string }> }
) {
  const { team } = await params
}
```

**JavaScript**

```js title="app/dashboard/[team]/route.js" 
export async function GET(request, { params }) {
  const { team } = await params
}
```

| 示例                             | URL            | `params`                           |
| -------------------------------- | -------------- | ---------------------------------- |
| `app/dashboard/[team]/route.js`  | `/dashboard/1` | `Promise<{ team: '1' }>`           |
| `app/shop/[tag]/[item]/route.js` | `/shop/1/2`    | `Promise<{ tag: '1', item: '2' }>` |
| `app/blog/[...slug]/route.js`    | `/blog/1/2`    | `Promise<{ slug: ['1', '2'] }>`    |

### 路由上下文辅助类型

你可以用 `RouteContext` 为路由处理器的上下文标注类型，从而根据路由字面量获得强类型的 `params`。`RouteContext` 是全局可用的辅助类型。

```ts title="app/users/[id]/route.ts"
import type { NextRequest } from 'next/server'

export async function GET(_req: NextRequest, ctx: RouteContext<'/users/[id]'>) {
  const { id } = await ctx.params
  return Response.json({ id })
}
```

> **Good to know:**
>
> - 类型在 `next dev`、`next build` 或 `next typegen` 期间生成。
> - 类型生成后，`RouteContext` 辅助类型即全局可用，无需导入。
> - 路由字面量不包含[路由组](./route-groups.md)文件夹。`app/(api)/users/[id]/route.ts` 的上下文应写作 `RouteContext<'/users/[id]'>`。

## 示例

### Cookie

你可以用 `next/headers` 中的 [`cookies`](../functions/cookies.md) 读取或设置 cookie。

**TypeScript**

```ts title="route.ts" 
import { cookies } from 'next/headers'

export async function GET(request: NextRequest) {
  const cookieStore = await cookies()

  const a = cookieStore.get('a')
  const b = cookieStore.set('b', '1')
  const c = cookieStore.delete('c')
}
```

**JavaScript**

```js title="route.js" 
import { cookies } from 'next/headers'

export async function GET(request) {
  const cookieStore = await cookies()

  const a = cookieStore.get('a')
  const b = cookieStore.set('b', '1')
  const c = cookieStore.delete('c')
}
```

或者，你可以使用 [`Set-Cookie`](https://developer.mozilla.org/docs/Web/HTTP/Headers/Set-Cookie) 请求头返回一个新的 `Response`。

**TypeScript**

```ts title="app/api/route.ts" 
import { cookies } from 'next/headers'

export async function GET(request: Request) {
  const cookieStore = await cookies()
  const token = cookieStore.get('token')

  return new Response('Hello, Next.js!', {
    status: 200,
    headers: { 'Set-Cookie': `token=${token.value}` },
  })
}
```

**JavaScript**

```js title="app/api/route.js" 
import { cookies } from 'next/headers'

export async function GET(request) {
  const cookieStore = await cookies()
  const token = cookieStore.get('token')

  return new Response('Hello, Next.js!', {
    status: 200,
    headers: { 'Set-Cookie': `token=${token.value}` },
  })
}
```

你也可以使用底层的 Web API 从请求（[`NextRequest`](../functions/next-request.md)）中读取 cookie：

**TypeScript**

```ts title="app/api/route.ts" 
import { type NextRequest } from 'next/server'

export async function GET(request: NextRequest) {
  const token = request.cookies.get('token')
}
```

**JavaScript**

```js title="app/api/route.js" 
export async function GET(request) {
  const token = request.cookies.get('token')
}
```

### 请求头

你可以用 `next/headers` 中的 [`headers`](../functions/headers.md) 读取请求头。

**TypeScript**

```ts title="route.ts" 
import { headers } from 'next/headers'
import type { NextRequest } from 'next/server'

export async function GET(request: NextRequest) {
  const headersList = await headers()
  const referer = headersList.get('referer')
}
```

**JavaScript**

```js title="route.js" 
import { headers } from 'next/headers'

export async function GET(request) {
  const headersList = await headers()
  const referer = headersList.get('referer')
}
```

这个 `headers` 实例是只读的。要设置请求头，你需要返回一个带新 `headers` 的新 `Response`。

**TypeScript**

```ts title="app/api/route.ts" 
import { headers } from 'next/headers'

export async function GET(request: Request) {
  const headersList = await headers()
  const referer = headersList.get('referer')

  return new Response('Hello, Next.js!', {
    status: 200,
    headers: { referer: referer },
  })
}
```

**JavaScript**

```js title="app/api/route.js" 
import { headers } from 'next/headers'

export async function GET(request) {
  const headersList = await headers()
  const referer = headersList.get('referer')

  return new Response('Hello, Next.js!', {
    status: 200,
    headers: { referer: referer },
  })
}
```

你也可以使用底层的 Web API 从请求（[`NextRequest`](../functions/next-request.md)）中读取请求头：

**TypeScript**

```ts title="app/api/route.ts" 
import { type NextRequest } from 'next/server'

export async function GET(request: NextRequest) {
  const requestHeaders = new Headers(request.headers)
}
```

**JavaScript**

```js title="app/api/route.js" 
export async function GET(request) {
  const requestHeaders = new Headers(request.headers)
}
```

### 重新验证缓存数据

你可以使用 [`revalidate` 路由段配置](#segment-config-options)[重新验证缓存数据](../../guides/incremental-static-regeneration.md)。

**TypeScript**

```ts title="app/posts/route.ts" 
export const revalidate = 60

export async function GET() {
  const data = await fetch('https://api.vercel.app/blog')
  const posts = await data.json()

  return Response.json(posts)
}
```

**JavaScript**

```js title="app/posts/route.js" 
export const revalidate = 60

export async function GET() {
  const data = await fetch('https://api.vercel.app/blog')
  const posts = await data.json()

  return Response.json(posts)
}
```

#### 使用缓存组件

启用[缓存组件](../config/next-config-js/cacheComponents.md)后，请用 [`use cache`](../directives/use-cache.md) 在单独的辅助函数中缓存数据，并用 [`cacheLife`](../functions/cacheLife.md) 设置其重新验证间隔。同时从路由处理器中移除不受支持的 `revalidate` 导出。

示例请参见[将 GET 路由处理器迁移到缓存组件](../../guides/migrating-to-cache-components.md#route-handlers-get)。

### 重定向

**TypeScript**

```ts title="app/api/route.ts" 
import { redirect } from 'next/navigation'

export async function GET(request: Request) {
  redirect('https://nextjs.org/')
}
```

**JavaScript**

```js title="app/api/route.js" 
import { redirect } from 'next/navigation'

export async function GET(request) {
  redirect('https://nextjs.org/')
}
```

### 动态路由段

路由处理器可以使用[动态段](./dynamic-routes.md)基于动态数据创建请求处理器。

**TypeScript**

```ts title="app/items/[slug]/route.ts" 
export async function GET(
  request: Request,
  { params }: { params: Promise<{ slug: string }> }
) {
  const { slug } = await params // 'a', 'b', or 'c'
}
```

**JavaScript**

```js title="app/items/[slug]/route.js" 
export async function GET(request, { params }) {
  const { slug } = await params // 'a', 'b', or 'c'
}
```

| 路由                        | 示例 URL    | `params`                 |
| --------------------------- | ----------- | ------------------------ |
| `app/items/[slug]/route.js` | `/items/a`  | `Promise<{ slug: 'a' }>` |
| `app/items/[slug]/route.js` | `/items/b`  | `Promise<{ slug: 'b' }>` |
| `app/items/[slug]/route.js` | `/items/c`  | `Promise<{ slug: 'c' }>` |

#### 使用 `generateStaticParams` 进行静态生成

你可以把 [`generateStaticParams`](../functions/generate-static-params.md) 与动态路由处理器结合使用，在构建时为指定参数静态生成响应，同时在请求时动态处理其他参数。

使用[缓存组件](../../getting-started/caching.md)时，你可以把 `generateStaticParams` 与 `use cache` 结合，为预渲染参数和运行时参数都启用数据缓存。

示例和详情请参见[配合路由处理器使用 generateStaticParams](../functions/generate-static-params.md#with-route-handlers) 文档。

### URL 查询参数

传给路由处理器的 request 对象是 `NextRequest` 实例，它包含[一些额外的便捷方法](../functions/next-request.md#nexturl)，例如更轻松地处理查询参数的方法。

**TypeScript**

```ts title="app/api/search/route.ts" 
import { type NextRequest } from 'next/server'

export function GET(request: NextRequest) {
  const searchParams = request.nextUrl.searchParams
  const query = searchParams.get('query')
  // query is "hello" for /api/search?query=hello
}
```

**JavaScript**

```js title="app/api/search/route.js" 
export function GET(request) {
  const searchParams = request.nextUrl.searchParams
  const query = searchParams.get('query')
  // query is "hello" for /api/search?query=hello
}
```

### 流式渲染

流式渲染常用于大语言模型（LLM）生成 AI 内容。下面的示例使用 AI SDK 接收 UI 消息并流式返回聊天响应。它需要 `ai` 和 `@ai-sdk/openai` 包，以及 `OPENAI_API_KEY` 环境变量。

**TypeScript**

```ts title="app/api/chat/route.ts" 
import { openai } from '@ai-sdk/openai'
import {
  convertToModelMessages,
  createUIMessageStreamResponse,
  streamText,
  toUIMessageStream,
  type UIMessage,
} from 'ai'

export async function POST(req: Request) {
  const { messages }: { messages: UIMessage[] } = await req.json()
  const result = streamText({
    model: openai('gpt-6-astra'),
    messages: await convertToModelMessages(messages),
  })

  return createUIMessageStreamResponse({
    stream: toUIMessageStream({ stream: result.stream }),
  })
}
```

**JavaScript**

```js title="app/api/chat/route.js" 
import { openai } from '@ai-sdk/openai'
import {
  convertToModelMessages,
  createUIMessageStreamResponse,
  streamText,
  toUIMessageStream,
} from 'ai'

export async function POST(req) {
  const { messages } = await req.json()
  const result = streamText({
    model: openai('gpt-6-astra'),
    messages: await convertToModelMessages(messages),
  })

  return createUIMessageStreamResponse({
    stream: toUIMessageStream({ stream: result.stream }),
  })
}
```

> **Good to know:**
>
> 流式响应会在请求达到其 [`maxDuration`](route-segment-config/maxDuration.md) 时结束，断开的客户端会丢失剩余的响应。对于运行时间更长、或输出必须在崩溃或页面重载后仍然保留的 AI agent，请把 agent 作为[后台任务](../../guides/background-jobs.md)运行。参见 Workflow SDK 文档中的 [AI agent](https://workflow-sdk.dev/docs/ai)。

环境搭建和完整的聊天 UI 请参见 [AI SDK Next.js App Router 指南](https://ai-sdk.dev/docs/getting-started/nextjs-app-router)。

你也可以使用 [Web Streams API](https://developer.mozilla.org/docs/Web/API/Streams_API) 直接流式返回响应。把 `ReadableStream` 传给 `Response` 构造函数：

**TypeScript**

```ts title="app/api/route.ts" 
// https://developer.mozilla.org/docs/Web/API/ReadableStream#convert_an_iterator_or_async_iterator_to_a_stream
function iteratorToStream(iterator: any) {
  return new ReadableStream({
    async pull(controller) {
      const { value, done } = await iterator.next()

      if (done) {
        controller.close()
      } else {
        controller.enqueue(value)
      }
    },
  })
}

function sleep(time: number) {
  return new Promise((resolve) => {
    setTimeout(resolve, time)
  })
}

const encoder = new TextEncoder()

async function* makeIterator() {
  yield encoder.encode('<p>One</p>')
  await sleep(200)
  yield encoder.encode('<p>Two</p>')
  await sleep(200)
  yield encoder.encode('<p>Three</p>')
}

export async function GET() {
  const iterator = makeIterator()
  const stream = iteratorToStream(iterator)

  return new Response(stream)
}
```

**JavaScript**

```js title="app/api/route.js" 
// https://developer.mozilla.org/docs/Web/API/ReadableStream#convert_async_iterator_to_stream
function iteratorToStream(iterator) {
  return new ReadableStream({
    async pull(controller) {
      const { value, done } = await iterator.next()

      if (done) {
        controller.close()
      } else {
        controller.enqueue(value)
      }
    },
  })
}

function sleep(time) {
  return new Promise((resolve) => {
    setTimeout(resolve, time)
  })
}

const encoder = new TextEncoder()

async function* makeIterator() {
  yield encoder.encode('<p>One</p>')
  await sleep(200)
  yield encoder.encode('<p>Two</p>')
  await sleep(200)
  yield encoder.encode('<p>Three</p>')
}

export async function GET() {
  const iterator = makeIterator()
  const stream = iteratorToStream(iterator)

  return new Response(stream)
}
```

### 请求体

你可以使用标准的 Web API 方法读取 `Request` 的请求体：

**TypeScript**

```ts title="app/items/route.ts" 
export async function POST(request: Request) {
  const res = await request.json()
  return Response.json({ res })
}
```

**JavaScript**

```js title="app/items/route.js" 
export async function POST(request) {
  const res = await request.json()
  return Response.json({ res })
}
```

### 请求体 FormData

你可以使用 `request.formData()` 函数读取 `FormData`：

**TypeScript**

```ts title="app/items/route.ts" 
export async function POST(request: Request) {
  const formData = await request.formData()
  const name = formData.get('name')
  const email = formData.get('email')
  return Response.json({ name, email })
}
```

**JavaScript**

```js title="app/items/route.js" 
export async function POST(request) {
  const formData = await request.formData()
  const name = formData.get('name')
  const email = formData.get('email')
  return Response.json({ name, email })
}
```

由于 `formData` 中的数据都是字符串，你可能想用 [`zod-form-data`](https://www.npmjs.com/zod-form-data) 来校验请求并以你偏好的格式（例如 `number`）取出数据。

### CORS

你可以使用标准 Web API 方法为特定路由处理器设置 CORS 请求头：

**TypeScript**

```ts title="app/api/route.ts" 
export async function GET(request: Request) {
  return new Response('Hello, Next.js!', {
    status: 200,
    headers: {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    },
  })
}
```

**JavaScript**

```js title="app/api/route.js" 
export async function GET(request) {
  return new Response('Hello, Next.js!', {
    status: 200,
    headers: {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    },
  })
}
```

> **Good to know:**
>
> - 要为多个路由处理器添加 CORS 请求头，你可以使用[代理](./proxy.md#cors)或 [`next.config.js` 文件](../config/next-config-js/headers.md#cors)。

### Webhook

你可以用路由处理器接收第三方服务发来的 webhook：

**TypeScript**

```ts title="app/api/route.ts" 
export async function POST(request: Request) {
  try {
    const text = await request.text()
    // Process the webhook payload
  } catch (error) {
    return new Response(`Webhook error: ${error.message}`, {
      status: 400,
    })
  }

  return new Response('Success!', {
    status: 200,
  })
}
```

**JavaScript**

```js title="app/api/route.js" 
export async function POST(request) {
  try {
    const text = await request.text()
    // Process the webhook payload
  } catch (error) {
    return new Response(`Webhook error: ${error.message}`, {
      status: 400,
    })
  }

  return new Response('Success!', {
    status: 200,
  })
}
```

值得注意的是，与 Pages Router 的 API 路由不同，你不需要使用 `bodyParser`，也不需要任何额外配置。

### 非 UI 响应

你可以用路由处理器返回非 UI 内容。注意 [`sitemap.xml`](metadata/sitemap.md#generating-a-sitemap-using-code-js-ts)、[`robots.txt`](metadata/robots.md#generate-a-robots-file)、[`应用图标`](metadata/app-icons.md#generate-icons-using-code-js-ts-tsx) 和 [open graph 图片](metadata/opengraph-image.md) 都内置了支持。

**TypeScript**

```ts title="app/rss.xml/route.ts" 
export async function GET() {
  return new Response(
    `<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">

<channel>
  <title>Next.js Documentation</title>
  <link>https://nextjs.org/docs</link>
  <description>The React Framework for the Web</description>
</channel>

</rss>`,
    {
      headers: {
        'Content-Type': 'text/xml',
      },
    }
  )
}
```

**JavaScript**

```js title="app/rss.xml/route.js" 
export async function GET() {
  return new Response(
    `<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">

<channel>
  <title>Next.js Documentation</title>
  <link>https://nextjs.org/docs</link>
  <description>The React Framework for the Web</description>
</channel>

</rss>`,
    {
      headers: {
        'Content-Type': 'text/xml',
      },
    }
  )
}
```

### 段配置选项

路由处理器使用与页面和布局相同的[路由段配置](./route-segment-config.md)。

**TypeScript**

```ts title="app/items/route.ts" 
export const dynamic = 'auto'
export const dynamicParams = true
export const revalidate = false
export const fetchCache = 'auto'
export const runtime = 'nodejs'
export const preferredRegion = 'auto' // deprecated
```

**JavaScript**

```js title="app/items/route.js" 
export const dynamic = 'auto'
export const dynamicParams = true
export const revalidate = false
export const fetchCache = 'auto'
export const runtime = 'nodejs'
export const preferredRegion = 'auto' // deprecated
```

更多细节请参见 [API 参考](./route-segment-config.md)。

缓存组件不支持上面展示的 `dynamic`、`dynamicParams`、`revalidate`、`fetchCache` 或 `runtime` 导出。缓存相关内容请参见[使用缓存组件重新验证](#with-cache-components)，运行时要求请参见[迁移 `runtime` 配置](../../guides/migrating-to-cache-components.md#runtime--edge)。

## 版本历史

| 版本         | 变更                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------- |
| `v15.0.0-RC` | `context.params` 现在是一个 promise。提供了[改造工具（codemod）](../../guides/upgrading/codemods.md#150) |
| `v15.0.0-RC` | `GET` 处理器的默认缓存从静态改为动态                                                        |
| `v13.2.0`    | 引入路由处理器。                                                                            |
