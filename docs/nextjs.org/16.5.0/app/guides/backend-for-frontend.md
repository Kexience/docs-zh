---
source_url: https://nextjs.org/docs/app/guides/backend-for-frontend
source_hash: sha256:c6046e838fa0db811986631a3005baaa5362f1aa41c17232e579023f4bf661f9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何把 Next.js 用作前端的后端

Next.js 支持 “Backend for Frontend” 模式。这让你可以创建公开端点来处理 HTTP 请求，并返回任意内容类型——不只是 HTML。你还可以访问数据源并执行副作用，例如更新远程数据。

如果你正在开始一个新项目，使用 `create-next-app` 并带上 `--api` 标志，会自动在新项目的 `app/` 文件夹中包含一个示例 `route.ts`，演示如何创建 API 端点。

**pnpm**

```bash
pnpm create next-app --api
```

**npm**

```bash
npx create-next-app@latest --api
```

**yarn**

```bash
yarn create next-app --api
```

**bun**

```bash
bun create next-app --api
```

> **Good to know:**
>
> Next.js 的后端能力并不是完整的后端替代品。它们充当一个 API 层，该层：
>
> - 可公开访问
> - 可处理任意 HTTP 请求
> - 可返回任意内容类型

要实现这种模式，请使用：

- [路由处理器](../api-reference/file-conventions/route.md)
- [`proxy`](../api-reference/file-conventions/proxy.md)
- 在 Pages Router 中，使用 [API 路由](https://nextjs.org/docs/pages/building-your-application/routing/api-routes)

## 公开端点

路由处理器是公开的 HTTP 端点。任何客户端都可以访问它们。

使用 `route.ts` 或 `route.js` 文件约定创建路由处理器：

**TypeScript**

```ts title="/app/api/route.ts" 
export function GET(request: Request) {}
```

**JavaScript**

```js title="/app/api/route.js" 
export function GET(request) {}
```

这会处理发送到 `/api` 的 `GET` 请求。

对于可能抛出异常的操作，请使用 `try/catch` 块：

**TypeScript**

```ts title="/app/api/route.ts" 
import { submit } from '@/lib/submit'

export async function POST(request: Request) {
  try {
    await submit(request)
    return new Response(null, { status: 204 })
  } catch (reason) {
    const message =
      reason instanceof Error ? reason.message : 'Unexpected error'

    return new Response(message, { status: 500 })
  }
}
```

**JavaScript**

```js title="/app/api/route.js" 
import { submit } from '@/lib/submit'

export async function POST(request) {
  try {
    await submit(request)
    return new Response(null, { status: 204 })
  } catch (reason) {
    const message =
      reason instanceof Error ? reason.message : 'Unexpected error'

    return new Response(message, { status: 500 })
  }
}
```

避免在发送给客户端的错误消息中暴露敏感信息。

要限制访问，请实现身份验证和授权。请参阅[身份验证](./authentication.md)。

## 内容类型

路由处理器让你可以返回非 UI 的响应，包括 JSON、XML、图片、文件和纯文本。

Next.js 对常见的端点使用文件约定：

- [`sitemap.xml`](../api-reference/file-conventions/metadata/sitemap.md)
- [`opengraph-image.jpg`、`twitter-image`](../api-reference/file-conventions/metadata/opengraph-image.md)
- [favicon、app icon 和 apple-icon](../api-reference/file-conventions/metadata/app-icons.md)
- [`manifest.json`](../api-reference/file-conventions/metadata/manifest.md)
- [`robots.txt`](../api-reference/file-conventions/metadata/robots.md)

你也可以定义自定义端点，例如：

- `llms.txt`
- `rss.xml`
- `.well-known`

例如，`app/rss.xml/route.ts` 会为 `rss.xml` 创建一个路由处理器。

**TypeScript**

```ts title="/app/rss.xml/route.ts" 
export async function GET(request: Request) {
  const rssResponse = await fetch(/* rss endpoint */)
  const rssData = await rssResponse.json()

  const rssFeed = `<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
 <title>${rssData.title}</title>
 <description>${rssData.description}</description>
 <link>${rssData.link}</link>
 <copyright>${rssData.copyright}</copyright>
 ${rssData.items.map((item) => {
   return `<item>
    <title>${item.title}</title>
    <description>${item.description}</description>
    <link>${item.link}</link>
    <pubDate>${item.publishDate}</pubDate>
    <guid isPermaLink="false">${item.guid}</guid>
 </item>`
 })}
</channel>
</rss>`

  const headers = new Headers({ 'content-type': 'application/xml' })

  return new Response(rssFeed, { headers })
}
```

**JavaScript**

```js title="/app/rss.xml/route.js" 
export async function GET(request) {
  const rssResponse = await fetch(/* rss endpoint */)
  const rssData = await rssResponse.json()

  const rssFeed = `<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
 <title>${rssData.title}</title>
 <description>${rssData.description}</description>
 <link>${rssData.link}</link>
 <copyright>${rssData.copyright}</copyright>
 ${rssData.items.map((item) => {
   return `<item>
    <title>${item.title}</title>
    <description>${item.description}</description>
    <link>${item.link}</link>
    <pubDate>${item.publishDate}</pubDate>
    <guid isPermaLink="false">${item.guid}</guid>
 </item>`
 })}
</channel>
</rss>`

  const headers = new Headers({ 'content-type': 'application/xml' })

  return new Response(rssFeed, { headers })
}
```

请对用于生成标记的任何输入进行净化。

### 内容协商

你可以结合头部匹配使用[重写](../api-reference/config/next-config-js/rewrites.md)，根据请求的 `Accept` 头部从同一个 URL 提供不同的内容类型。这被称为[内容协商](https://developer.mozilla.org/en-US/docs/Web/HTTP/Content_negotiation)。

例如，一个文档站点可能从相同的 `/docs/…` URL 向浏览器提供 HTML 页面，向 AI 代理提供原始 Markdown。

**1. 配置一条匹配 `Accept` 头部的重写规则：**

```js title="next.config.js"
module.exports = {
  async rewrites() {
    return [
      {
        source: '/docs/:slug*',
        destination: '/docs/md/:slug*',
        has: [
          {
            type: 'header',
            key: 'accept',
            value: '(.*)text/markdown(.*)',
          },
        ],
      },
    ]
  },
}
```

当对 `/docs/getting-started` 的请求包含 `Accept: text/markdown` 时，重写会把它路由到 `/docs/md/getting-started`。该路径上的路由处理器会返回 Markdown 响应。未在 `Accept` 头部中发送 `text/markdown` 的客户端会继续收到普通的 HTML 页面。

**2. 创建一个用于返回 Markdown 响应的路由处理器：**

**TypeScript**

```ts title="app/docs/md/[...slug]/route.ts" 
import { getDocsMd, generateDocsStaticParams } from '@/lib/docs'

export async function generateStaticParams() {
  return generateDocsStaticParams()
}

export async function GET(_: Request, ctx: RouteContext<'/docs/md/[...slug]'>) {
  const { slug } = await ctx.params
  const mdDoc = await getDocsMd({ slug })

  if (mdDoc == null) {
    return new Response(null, { status: 404 })
  }

  return new Response(mdDoc, {
    headers: {
      'Content-Type': 'text/markdown; charset=utf-8',
      Vary: 'Accept',
    },
  })
}
```

**JavaScript**

```js title="app/docs/md/[...slug]/route.js" 
import { getDocsMd, generateDocsStaticParams } from '@/lib/docs'

export async function generateStaticParams() {
  return generateDocsStaticParams()
}

export async function GET(_, { params }) {
  const { slug } = await params
  const mdDoc = await getDocsMd({ slug })

  if (mdDoc == null) {
    return new Response(null, { status: 404 })
  }

  return new Response(mdDoc, {
    headers: {
      'Content-Type': 'text/markdown; charset=utf-8',
      Vary: 'Accept',
    },
  })
}
```

[`Vary: Accept`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Vary) 响应头部告诉缓存：响应体依赖于 `Accept` 请求头部。如果没有它，共享缓存可能会把缓存的 Markdown 响应提供给浏览器（或反之）。大多数托管服务商已经在缓存键中包含 `Accept` 头部，但显式设置 `Vary` 可确保在所有 CDN 和代理缓存中行为正确。

`generateStaticParams` 让你可以在构建时预渲染 Markdown 变体，从而从边缘节点提供它们，而无需在每个请求时都击中源服务器。

**3. 用 `curl` 测试：**

```bash
# Returns Markdown
curl -H "Accept: text/markdown" https://example.com/docs/getting-started

# Returns the normal HTML page
curl https://example.com/docs/getting-started
```

> **Good to know:**
>
> - 即使没有重写，`/docs/md/...` 路由仍然可以被直接访问。如果你希望限制它只能通过重写来提供，请使用 [`proxy`](../api-reference/file-conventions/proxy.md) 阻止不包含预期 `Accept` 头部的直接请求。
> - 对于更高级的协商逻辑，你可以使用 [`proxy`](../api-reference/file-conventions/proxy.md) 代替重写，以获得更大的灵活性。

### 消费请求载荷

使用 Request 的[实例方法](https://developer.mozilla.org/en-US/docs/Web/API/Request#instance_methods)（例如 `.json()`、`.formData()` 或 `.text()`）来访问请求体。

`GET` 和 `HEAD` 请求不携带请求体。

**TypeScript**

```ts title="/app/api/echo-body/route.ts" 
export async function POST(request: Request) {
  const res = await request.json()
  return Response.json({ res })
}
```

**JavaScript**

```js title="/app/api/echo-body/route.js" 
export async function POST(request) {
  const res = await request.json()
  return Response.json({ res })
}
```

> **Good to know:**
>
> 在把数据传给其他系统之前先进行校验

**TypeScript**

```ts title="/app/api/send-email/route.ts" 
import { sendMail, validateInputs } from '@/lib/email-transporter'

export async function POST(request: Request) {
  const formData = await request.formData()
  const email = formData.get('email')
  const contents = formData.get('contents')

  try {
    await validateInputs({ email, contents })
    const info = await sendMail({ email, contents })

    return Response.json({ messageId: info.messageId })
  } catch (reason) {
    const message =
      reason instanceof Error ? reason.message : 'Unexpected exception'

    return new Response(message, { status: 500 })
  }
}
```

**JavaScript**

```js title="/app/api/send-email/route.js" 
import { sendMail, validateInputs } from '@/lib/email-transporter'

export async function POST(request) {
  const formData = await request.formData()
  const email = formData.get('email')
  const contents = formData.get('contents')

  try {
    await validateInputs({ email, contents })
    const info = await sendMail({ email, contents })

    return Response.json({ messageId: info.messageId })
  } catch (reason) {
    const message =
      reason instanceof Error ? reason.message : 'Unexpected exception'

    return new Response(message, { status: 500 })
  }
}
```

请求体只能读取一次。如果你需要再次读取，请克隆请求：

**TypeScript**

```ts title="/app/api/clone/route.ts" 
export async function POST(request: Request) {
  try {
    const clonedRequest = request.clone()

    await request.text()
    await clonedRequest.text()
    await request.text() // Throws error

    return new Response(null, { status: 204 })
  } catch {
    return new Response(null, { status: 500 })
  }
}
```

**JavaScript**

```js title="/app/api/clone/route.js" 
export async function POST(request) {
  try {
    const clonedRequest = request.clone()

    await request.text()
    await clonedRequest.text()
    await request.text() // Throws error

    return new Response(null, { status: 204 })
  } catch {
    return new Response(null, { status: 500 })
  }
}
```

## 处理文件

Next.js 不会替你存储上传的文件。在无服务器和多实例主机上，每个实例都有自己的临时文件系统，详见[部署环境](#deployment-environment)，而 `next start` 只会提供它在启动时 `public` 中已有的文件。

要处理文件上传并提供动态生成的文件，请使用专门的存储服务。

上传和提供文件通常需要检查用户是否有权访问该资源，请参阅[身份验证](./authentication.md)和[访问受保护的资源](#access-to-protected-resources)。下面的示例使用一个返回当前会话的 `auth()` 辅助函数，以及一个代替存储服务商 SDK 的 `storage` 辅助函数。

### 直接上传到存储

从浏览器直接上传到你的存储服务商是推荐的做法，因为文件无需经过 Next.js：

1. 客户端向你的应用请求一个上传 URL，例如通过服务器操作。
2. 在服务端，验证用户，并用你的存储服务商 SDK 创建一个短时有效的预授权上传 URL。许多对象存储服务称之为预签名（presigned）或签名（signed）URL。
3. 客户端用 `fetch` 把文件直接发送到该 URL。
4. 可选地，客户端通知你的应用上传已完成，以便你记录。

由于浏览器把文件发送到另一个源，存储服务必须通过 [CORS](https://developer.mozilla.org/docs/Web/HTTP/CORS) 允许来自你应用源的上传，否则浏览器会阻止它们。请查阅存储服务商的文档，了解如何创建上传 URL 和配置 CORS。

### 在路由处理器中接收上传

当文件必须经过你的服务器时，请随着 [`request.body`](https://developer.mozilla.org/docs/Web/API/Request/body) 的到达把它流式传输到目标位置，而不是用 `request.formData()` 把整个请求体读入内存。在客户端，请把 `File` 作为请求体发送，而不是 `FormData`。

```ts title="app/api/upload/route.ts"
import { auth } from '@/lib/auth'
import { storage } from '@/lib/storage'

export async function POST(request: Request) {
  const session = await auth()
  if (!session?.user) {
    return new Response('Unauthorized', { status: 401 })
  }

  const id = crypto.randomUUID()
  await storage.upload(id, request.body)

  return Response.json({ id })
}
```

文件名在服务端生成，而不是信任客户端。请记录文件的所有者，以便在提供文件之前进行检查，并拒绝超过大小限制的请求体，详见[校验载荷](#verify-payloads)。

[代理](#proxy)会缓冲请求体，并在超过其限制时截断它们。如果它会为此路由运行，请参阅该节中的说明。

### 用于小文件的服务器操作

文件会在 [`FormData`](https://developer.mozilla.org/docs/Web/API/FormData) 中提交给服务器操作，并以 [`File`](https://developer.mozilla.org/docs/Web/API/File) 的形式到达。关于如何把表单提交给服务器操作，请参阅[表单](./forms.md)。整个文件都会保存在内存中，请求体默认限制为 1MB，详见 [`serverActions.bodySizeLimit`](../api-reference/config/next-config-js/serverActions.md#bodysizelimit)。对于更大的文件，请直接上传到存储，或使用路由处理器。

```ts title="app/actions.ts"
'use server'

import { auth } from '@/lib/auth'
import { storage } from '@/lib/storage'

export async function uploadAvatar(formData: FormData) {
  const session = await auth()
  if (!session?.user) {
    throw new Error('Unauthorized')
  }

  const file = formData.get('avatar')
  if (!(file instanceof File)) return

  await storage.upload(crypto.randomUUID(), file)
}
```

### 提供文件

`public` 文件夹中的文件会被自动提供。对于需要访问检查或在构建之后才创建的文件（例如用户上传），请使用路由处理器。保护文件的是所有者检查，而不是难以猜到的文件名：`getAuthorizedUpload` 只在当前用户拥有该上传时才返回它，因此 `404` 不会泄露文件是否存在。文件会从存储流式传输到响应中：

```ts title="app/api/files/[id]/route.ts"
import { getAuthorizedUpload } from '@/lib/uploads'
import { storage } from '@/lib/storage'

export async function GET(_: Request, ctx: RouteContext<'/api/files/[id]'>) {
  const { id } = await ctx.params
  const upload = await getAuthorizedUpload(id)
  if (!upload) {
    return new Response('Not found', { status: 404 })
  }

  const file = await storage.download(upload.id)
  return new Response(file, {
    headers: {
      'Content-Type': 'application/octet-stream',
      'Content-Disposition': 'attachment',
    },
  })
}
```

把 [`Content-Disposition`](https://developer.mozilla.org/docs/Web/HTTP/Headers/Content-Disposition) 头部设置为 `attachment`，会告诉浏览器下载该文件而不是显示它，因此上传的 HTML 或 SVG 文件无法在你的应用中运行脚本。

## 操作数据

路由处理器可以转换、过滤并聚合来自一个或多个数据源的数据。这使逻辑不进入前端，也避免暴露内部系统。

你还可以把繁重的计算卸载到服务器，减少客户端的电量消耗和数据用量。

**TypeScript**

```ts file="/app/api/weather/route.ts" 
import { parseWeatherData } from '@/lib/weather'

export async function POST(request: Request) {
  const body = await request.json()
  const searchParams = new URLSearchParams({ lat: body.lat, lng: body.lng })

  try {
    const weatherResponse = await fetch(`${weatherEndpoint}?${searchParams}`)

    if (!weatherResponse.ok) {
      /* handle error */
    }

    const weatherData = await weatherResponse.text()
    const payload = parseWeatherData.asJSON(weatherData)

    return new Response(payload, { status: 200 })
  } catch (reason) {
    const message =
      reason instanceof Error ? reason.message : 'Unexpected exception'

    return new Response(message, { status: 500 })
  }
}
```

**JavaScript**

```js file="/app/api/weather/route.js" 
import { parseWeatherData } from '@/lib/weather'

export async function POST(request) {
  const body = await request.json()
  const searchParams = new URLSearchParams({ lat: body.lat, lng: body.lng })

  try {
    const weatherResponse = await fetch(`${weatherEndpoint}?${searchParams}`)

    if (!weatherResponse.ok) {
      /* handle error */
    }

    const weatherData = await weatherResponse.text()
    const payload = parseWeatherData.asJSON(weatherData)

    return new Response(payload, { status: 200 })
  } catch (reason) {
    const message =
      reason instanceof Error ? reason.message : 'Unexpected exception'

    return new Response(message, { status: 500 })
  }
}
```

> **Good to know:**
>
> 本示例使用 `POST`，以避免把地理位置数据放进 URL。`GET` 请求可能被缓存或记录日志，从而可能暴露敏感信息。

## 代理到后端

要把请求转发到另一个后端，请在 `next.config.js` 中使用 [`rewrites`](../api-reference/config/next-config-js/rewrites.md)，或使用 [`proxy` 重写](#proxy)。当你需要校验请求、向后端进行身份验证，或转换其响应时，请使用路由处理器。

只把后端需要的头部和凭据发送给它。复制每个传入头部也会转发用户的 `Cookie` 和 `Authorization` 值。如果你附上了凭据，请确保该请求无法到达另一台服务器。

这个路由处理器暴露了一组固定的后端端点，校验传入的 JSON 请求，使用服务端令牌调用后端，并在返回之前转换响应。由于上游路径来自 `ENDPOINTS` 映射而非请求 URL，调用方无法把请求或它的令牌指向另一个目的地。

**TypeScript**

```ts title="/app/api/[...slug]/route.ts" 
import { isValidRequest } from '@/lib/utils'

const BACKEND_ORIGIN = 'https://api.example.com'

const ENDPOINTS = new Map([
  ['checkout', '/v1/checkout'],
  ['orders/preview', '/v1/orders/preview'],
])

export async function POST(request: Request, { params }) {
  const { slug } = await params
  const path = ENDPOINTS.get(slug.join('/'))

  if (!path) {
    return new Response(null, { status: 404, statusText: 'Not Found' })
  }

  const isValid = await isValidRequest(request.clone())

  if (!isValid) {
    return new Response(null, { status: 400, statusText: 'Bad Request' })
  }

  try {
    const upstream = await fetch(new URL(path, BACKEND_ORIGIN), {
      method: 'POST',
      redirect: 'error',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${process.env.API_TOKEN}`,
      },
      body: await request.text(),
    })

    if (!upstream.ok) {
      return Response.json(
        { error: 'Upstream request failed' },
        { status: 502 }
      )
    }

    const data = await upstream.json()

    return Response.json({ ...data, source: 'proxied-through-nextjs' })
  } catch {
    return Response.json({ error: 'Bad Gateway' }, { status: 502 })
  }
}
```

**JavaScript**

```js title="/app/api/[...slug]/route.js" 
import { isValidRequest } from '@/lib/utils'

const BACKEND_ORIGIN = 'https://api.example.com'

const ENDPOINTS = new Map([
  ['checkout', '/v1/checkout'],
  ['orders/preview', '/v1/orders/preview'],
])

export async function POST(request, { params }) {
  const { slug } = await params
  const path = ENDPOINTS.get(slug.join('/'))

  if (!path) {
    return new Response(null, { status: 404, statusText: 'Not Found' })
  }

  const isValid = await isValidRequest(request.clone())

  if (!isValid) {
    return new Response(null, { status: 400, statusText: 'Bad Request' })
  }

  try {
    const upstream = await fetch(new URL(path, BACKEND_ORIGIN), {
      method: 'POST',
      redirect: 'error',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${process.env.API_TOKEN}`,
      },
      body: await request.text(),
    })

    if (!upstream.ok) {
      return Response.json(
        { error: 'Upstream request failed' },
        { status: 502 }
      )
    }

    const data = await upstream.json()

    return Response.json({ ...data, source: 'proxied-through-nextjs' })
  } catch {
    return Response.json({ error: 'Bad Gateway' }, { status: 502 })
  }
}
```

> **Good to know:**
>
> 本示例把整个请求和上游响应都读入内存。对于大载荷或流式响应，请改用重写。

## NextRequest 与 NextResponse

Next.js 用一些简化常见操作的方法扩展了 [`Request`](https://developer.mozilla.org/en-US/docs/Web/API/Request) 和 [`Response`](https://developer.mozilla.org/en-US/docs/Web/API/Response) 这两个 Web API。这些扩展在路由处理器和代理中都可用。

两者都提供读取和操作 cookie 的方法。

`NextRequest` 包含 [`nextUrl`](../api-reference/functions/next-request.md#nexturl) 属性，它暴露从传入请求中解析出的值，例如它让访问请求的 pathname 和 search params 变得更容易。

`NextResponse` 提供 `next()`、`json()`、`redirect()` 和 `rewrite()` 等辅助方法。

你可以把 `NextRequest` 传给任何期望 `Request` 的函数。同样，你可以在期望 `Response` 的地方返回 `NextResponse`。

**TypeScript**

```ts title="/app/echo-pathname/route.ts" 
import { type NextRequest, NextResponse } from 'next/server'

export async function GET(request: NextRequest) {
  const nextUrl = request.nextUrl

  if (nextUrl.searchParams.get('redirect')) {
    return NextResponse.redirect(new URL('/', request.url))
  }

  if (nextUrl.searchParams.get('rewrite')) {
    return NextResponse.rewrite(new URL('/', request.url))
  }

  return NextResponse.json({ pathname: nextUrl.pathname })
}
```

**JavaScript**

```js title="/app/echo-pathname/route.js" 
import { NextResponse } from 'next/server'

export async function GET(request) {
  const nextUrl = request.nextUrl

  if (nextUrl.searchParams.get('redirect')) {
    return NextResponse.redirect(new URL('/', request.url))
  }

  if (nextUrl.searchParams.get('rewrite')) {
    return NextResponse.rewrite(new URL('/', request.url))
  }

  return NextResponse.json({ pathname: nextUrl.pathname })
}
```

进一步了解 [`NextRequest`](../api-reference/functions/next-request.md) 和 [`NextResponse`](../api-reference/functions/next-response.md)。

## Webhook 与回调 URL

使用路由处理器接收来自第三方应用的事件通知。

例如，在 CMS 中的内容发生变化时重新验证某个路由。配置 CMS 在有变化时调用特定端点。

**TypeScript**

```ts title="/app/webhook/route.ts" 
import { type NextRequest, NextResponse } from 'next/server'

export async function GET(request: NextRequest) {
  const token = request.nextUrl.searchParams.get('token')

  if (token !== process.env.REVALIDATE_SECRET_TOKEN) {
    return NextResponse.json({ success: false }, { status: 401 })
  }

  const tag = request.nextUrl.searchParams.get('tag')

  if (!tag) {
    return NextResponse.json({ success: false }, { status: 400 })
  }

  revalidateTag(tag, 'max')

  return NextResponse.json({ success: true })
}
```

**JavaScript**

```js title="/app/webhook/route.js" 
import { NextResponse } from 'next/server'

export async function GET(request) {
  const token = request.nextUrl.searchParams.get('token')

  if (token !== process.env.REVALIDATE_SECRET_TOKEN) {
    return NextResponse.json({ success: false }, { status: 401 })
  }

  const tag = request.nextUrl.searchParams.get('tag')

  if (!tag) {
    return NextResponse.json({ success: false }, { status: 400 })
  }

  revalidateTag(tag, 'max')

  return NextResponse.json({ success: true })
}
```

> **Good to know:**
>
> Webhook 提供方通常期望快速响应，并在超时时重试投递。若要为某个事件运行缓慢或多步骤的工作，请启动[后台作业](./background-jobs.md)并立即返回响应。该作业会重试失败的步骤，因此中途失败不会丢失事件。

回调 URL 是另一个用例。当用户完成某个第三方流程时，第三方会把用户发送到一个回调 URL。使用路由处理器验证该响应，并决定把用户重定向到哪里。

**TypeScript**

```ts title="/app/auth/callback/route.ts" 
import { type NextRequest, NextResponse } from 'next/server'

export async function GET(request: NextRequest) {
  const token = request.nextUrl.searchParams.get('session_token')
  const redirectUrl = request.nextUrl.searchParams.get('redirect_url')

  const destination = new URL(redirectUrl ?? '/', request.url)
  // Prevent open redirects: only allow same-origin destinations
  if (destination.origin !== request.nextUrl.origin) {
    return new Response('Invalid redirect', { status: 400 })
  }

  const response = NextResponse.redirect(destination)

  response.cookies.set({
    value: token,
    name: '_token',
    path: '/',
    secure: true,
    httpOnly: true,
    expires: undefined, // session cookie
  })

  return response
}
```

**JavaScript**

```js title="/app/auth/callback/route.js" 
import { NextResponse } from 'next/server'

export async function GET(request) {
  const token = request.nextUrl.searchParams.get('session_token')
  const redirectUrl = request.nextUrl.searchParams.get('redirect_url')

  const destination = new URL(redirectUrl ?? '/', request.url)
  // Prevent open redirects: only allow same-origin destinations
  if (destination.origin !== request.nextUrl.origin) {
    return new Response('Invalid redirect', { status: 400 })
  }

  const response = NextResponse.redirect(destination)

  response.cookies.set({
    value: token,
    name: '_token',
    path: '/',
    secure: true,
    httpOnly: true,
    expires: undefined, // session cookie
  })

  return response
}
```

## 重定向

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

进一步了解 [`redirect`](../api-reference/functions/redirect.md) 和 [`permanentRedirect`](../api-reference/functions/permanentRedirect.md) 中的重定向。

## 代理

每个项目只允许有一个 `proxy` 文件。使用 `config.matcher` 来定位特定路径。进一步了解 [`proxy`](../api-reference/file-conventions/proxy.md)。

使用 `proxy` 在请求到达某个路由路径之前生成响应。

**TypeScript**

```ts title="proxy.ts" 
import { isAuthenticated } from '@lib/auth'

export const config = {
  matcher: '/api/:function*',
}

export function proxy(request: Request) {
  if (!isAuthenticated(request)) {
    return Response.json(
      { success: false, message: 'authentication failed' },
      { status: 401 }
    )
  }
}
```

**JavaScript**

```js title="proxy.js" 
import { isAuthenticated } from '@lib/auth'

export const config = {
  matcher: '/api/:function*',
}

export function proxy(request) {
  if (!isAuthenticated(request)) {
    return Response.json(
      { success: false, message: 'authentication failed' },
      { status: 401 }
    )
  }
}
```

你还可以使用 `proxy` 代理请求。本示例读取 `request.nextUrl`，因此 `request` 的类型是 [`NextRequest`](#nextrequest-and-nextresponse)：

**TypeScript**

```ts title="proxy.ts" 
import { type NextRequest, NextResponse } from 'next/server'

export function proxy(request: NextRequest) {
  if (request.nextUrl.pathname === '/proxy-this-path') {
    const rewriteUrl = new URL('https://nextjs.org')
    return NextResponse.rewrite(rewriteUrl)
  }
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

export function proxy(request) {
  if (request.nextUrl.pathname === '/proxy-this-path') {
    const rewriteUrl = new URL('https://nextjs.org')
    return NextResponse.rewrite(rewriteUrl)
  }
}
```

`proxy` 可以生成的另一种响应是重定向：

**TypeScript**

```ts title="proxy.ts" 
import { type NextRequest, NextResponse } from 'next/server'

export function proxy(request: NextRequest) {
  if (request.nextUrl.pathname === '/v1/docs') {
    request.nextUrl.pathname = '/v2/docs'
    return NextResponse.redirect(request.nextUrl)
  }
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

export function proxy(request) {
  if (request.nextUrl.pathname === '/v1/docs') {
    request.nextUrl.pathname = '/v2/docs'
    return NextResponse.redirect(request.nextUrl)
  }
}
```

> **Good to know:**
>
> 当代理为某个请求运行时，Next.js 会把请求体缓冲在内存中，以便代理和路由都能读取它。大于 [`proxyClientMaxBodySize`](../api-reference/config/next-config-js/proxyClientMaxBodySize.md)（默认 10MB）的请求体会被截断，Next.js 会记录一条警告，因此请用 [`matcher`](../api-reference/file-conventions/proxy.md#matcher) 排除接收上传的路由，并在路由本身中执行代理为它们所做的任何检查，例如身份验证。

## 安全

### 处理头部

要有意识地决定头部去向，避免把传入的请求头部直接传给发出的响应。

- **上游请求头部**：在代理中，`NextResponse.next({ request: { headers } })` 会修改你的服务器收到的头部，并且不会把它们暴露给客户端。
- **响应头部**：`new Response(..., { headers })`、`NextResponse.json(..., { headers })`、`NextResponse.next({ headers })` 或 `response.headers.set(...)` 会把头部发回客户端。如果敏感值被附加到这些头部上，它们将可见于客户端。

进一步了解[代理中的 NextResponse 头部](../api-reference/functions/next-response.md#next)。

### 速率限制

你可以在 Next.js 后端中实现速率限制。除了基于代码的检查，还可以启用托管服务商提供的任何速率限制功能。

**TypeScript**

```ts title="/app/resource/route.ts" 
import { NextResponse } from 'next/server'
import { checkRateLimit } from '@/lib/rate-limit'

export async function POST(request: Request) {
  const { rateLimited } = await checkRateLimit(request)

  if (rateLimited) {
    return NextResponse.json({ error: 'Rate limit exceeded' }, { status: 429 })
  }

  return new Response(null, { status: 204 })
}
```

**JavaScript**

```js title="/app/resource/route.js" 
import { NextResponse } from 'next/server'
import { checkRateLimit } from '@/lib/rate-limit'

export async function POST(request) {
  const { rateLimited } = await checkRateLimit(request)

  if (rateLimited) {
    return NextResponse.json({ error: 'Rate limit exceeded' }, { status: 429 })
  }

  return new Response(null, { status: 204 })
}
```

把计数保存在内存中的速率限制器会分别跟踪每个服务器实例，并且实例重启时计数会被重置。当你的应用运行在多个实例上时，请把计数保存在共享数据存储中，或使用托管服务商的速率限制。

### 校验载荷

绝不要信任传入的请求数据。请校验内容类型和大小，并在使用前针对 XSS 进行净化。

使用超时来防止滥用并保护服务器资源。

把用户生成的静态资源存放在专门的服务中。尽可能从浏览器上传，并把返回的 URI 存入数据库，以减小请求体积。请参阅[处理文件](#handling-files)。

### 访问受保护的资源

在授予访问权限之前，始终验证凭据。不要仅依赖代理来进行身份验证和授权。

路由处理器中的检查只在处理器运行时执行。当响应设置 `Cache-Control: public` 且带有 `max-age` 或 `s-maxage` 时，CDN 可以存储它，并在之后对同一 URL 的请求中直接提供，而不再调用处理器。CDN 读取哪些头部以及把什么纳入缓存键，取决于你的托管服务商。凭据检查和速率限制不会应用于由缓存提供的请求，因此只应缓存那些可以安全提供给任何持有该 URL 的人的响应。

从响应和后端日志中移除敏感或不必要的数据。

定期轮换凭据和 API 密钥。

## 预检请求

预检请求使用 `OPTIONS` 方法，询问服务器某个请求基于来源、方法和头部是否被允许。

如果未定义 `OPTIONS`，Next.js 会自动添加它，并根据其他已定义的方法设置 `Allow` 头部。

- [CORS](../api-reference/file-conventions/route.md#cors)

## 库模式

社区库通常对路由处理器使用工厂模式。

```ts title="/app/api/[...path]/route.ts"
import { createHandler } from 'third-party-library'

const handler = createHandler({
  /* library-specific options */
})

export const GET = handler
// or
export { handler as POST }
```

这会创建一个用于 `GET` 和 `POST` 请求的共享处理器。库会基于请求中的 `method` 和 `pathname` 自定义行为。

库也可以提供 `proxy` 工厂。

```ts title="proxy.ts"
import { createMiddleware } from 'third-party-library'

export default createMiddleware()
```

> **Good to know:**
>
> 第三方库可能仍把 `proxy` 称为 `middleware`。

## 更多示例

在[路由处理器](../api-reference/file-conventions/route.md#examples)和 [`proxy`](../api-reference/file-conventions/proxy.md#examples) 的 API 参考中查看更多示例。

这些示例包括处理 [Cookies](../api-reference/file-conventions/route.md#cookies)、[Headers](../api-reference/file-conventions/route.md#headers)、[Streaming](../api-reference/file-conventions/route.md#streaming)、代理[反向匹配](../api-reference/file-conventions/proxy.md#negative-matching)以及其他有用的代码片段。

## 注意事项

### 服务器组件

在服务器组件中直接从数据源获取数据，而不是通过路由处理器。

对于在构建时预渲染的服务器组件，使用路由处理器会导致构建步骤失败。这是因为在构建期间没有服务器在监听这些请求。

对于按需渲染的服务器组件，从路由处理器获取数据会因处理器与渲染进程之间额外的 HTTP 往返而变慢。

> 服务端的 `fetch` 请求使用绝对 URL。这意味着到外部服务器的一次 HTTP 往返。在开发期间，你自己的开发服务器就充当那个外部服务器。在构建时没有服务器，而在运行时，服务器可通过你面向公众的域名访问。

服务器组件覆盖了大多数数据获取需求。然而，在某些情况下仍可能需要在客户端获取数据：

- 依赖仅客户端 Web API 的数据：
- 地理位置 API
- 存储 API
- 音频 API
- 文件 API
- 频繁轮询的数据

对于这些情况，请使用 [`swr`](https://swr.vercel.app/) 或 [`react-query`](https://tanstack.com/query/latest/docs/framework/react/overview) 之类的社区库。

### 服务器操作

[服务器操作](./server-actions.md)让你可以从客户端运行服务端代码。它们的主要用途是从前端客户端变更数据。

服务器操作是排队执行的。用它们来获取数据会引入顺序执行。

### `export` 模式

`export` 模式输出一个没有运行时服务器的静态站点。需要 Next.js 运行时的功能[不受支持](./static-exports.md#unsupported-features)，因为该模式生成的是静态站点，没有运行时服务器。

在 `export mode` 下，只支持 `GET` 路由处理器，并需配合设置为 `'force-static'` 的 [`dynamic`](./caching-without-cache-components.md#dynamic) 路由段配置使用。

这可用于生成静态 HTML、JSON、TXT 或其他文件。

```ts title="app/hello-world/route.ts"
export const dynamic = 'force-static'

export function GET() {
  return new Response('Hello World', { status: 200 })
}
```

### 部署环境

有些托管服务商把路由处理器部署为 lambda 函数。这意味着：

- 路由处理器无法在请求之间共享数据。
- 环境可能不支持写入文件系统。
- 长时间运行的处理器可能因超时被终止。若要在请求之外运行长时间任务，请参阅[后台作业](./background-jobs.md)。
- WebSocket 无法工作，因为连接会在超时后或响应生成后关闭。

## API 参考

进一步了解路由处理器、代理和重写

- [route.js](../api-reference/file-conventions/route.md)：route.js 特殊文件的 API 参考。
- [proxy.js](../api-reference/file-conventions/proxy.md)：proxy.js 文件的 API 参考。
- [rewrites](../api-reference/config/next-config-js/rewrites.md)：为 Next.js 应用添加重写。
