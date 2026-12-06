---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/proxy
source_hash: sha256:8c2176c015bbf30483f08445b5575ebe820e59ab0780d7fd4bae84f54897de2e
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# proxy.js

> **Note:**
>
> `middleware` 文件约定已废弃，并已重命名为 `proxy`。详情请参见[迁移到 Proxy](#migration-to-proxy)。

`proxy.js|ts` 文件用于编写[代理](../../getting-started/proxy.md)，在请求完成前在服务端运行代码。随后，你可以根据传入的请求，通过重写、重定向、修改请求或响应头，或直接返回响应来修改响应。

代理在路由渲染之前执行。它特别适用于实现自定义的服务端逻辑，例如身份验证、日志记录或处理重定向。

> **Good to know:**
>
> 代理旨在与你的渲染代码分开调用，并在优化的情况下部署到 CDN 以快速处理重定向/重写，因此你不应试图依赖共享模块或全局变量。
>
> 不支持的指令和缓存行为请参见[代理限制](../../getting-started/proxy.md#limitations)。
>
> 要把信息从代理传递到应用，请使用[请求头](#setting-headers)、[cookie](#using-cookies)、[重写](../functions/next-response.md#rewrite)、[重定向](../functions/next-response.md#redirect)或 URL。

在项目根目录创建 `proxy.ts`（或 `.js`）文件，或者在适用时放在 `src` 内，使其与 `pages` 或 `app` 处于同一层级。

如果你自定义了 [`pageExtensions`](../config/next-config-js/pageExtensions.md)，例如改为 `.page.ts` 或 `.page.js`，请相应地把文件命名为 `proxy.page.ts` 或 `proxy.page.js`。

**TypeScript**

```tsx title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

// This function can be marked `async` if using `await` inside
export function proxy(request: NextRequest) {
  return NextResponse.redirect(new URL('/home', request.url))
}

export const config = {
  matcher: '/about/:path*',
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

// This function can be marked `async` if using `await` inside
export function proxy(request) {
  return NextResponse.redirect(new URL('/home', request.url))
}

export const config = {
  matcher: '/about/:path*',
}
```

## 导出

### Proxy 函数

该文件必须导出一个函数，可以是默认导出，也可以命名为 `proxy`。注意同一个文件不支持多个 proxy。

```js title="proxy.js"
// Example of default export
export default function proxy(request) {
  // Proxy logic
}
```

### Config 对象（可选）

你还可以选择在 Proxy 函数旁边导出一个 config 对象。该对象包含用于指定 Proxy 生效路径的[匹配器](#matcher)。

### 匹配器

`matcher` 选项让你可以为 Proxy 指定要运行的目标路径。

没有 `matcher` 时，代理会在**每个请求**上运行，包括静态文件（`_next/static`）、图片优化（`_next/image`）以及 `public/` 文件夹中的资源。可以考虑使用[否定匹配模式](#negative-matching)排除这些路径，否则身份验证逻辑或重定向可能会意外阻止 CSS、JS 或图片加载。

你可以通过几种方式指定路径：

- 单个路径：直接用字符串定义路径，例如 `'/about'`。
- 多个路径：用数组列出多个路径，例如 `matcher: ['/about', '/contact']`，这样 Proxy 会同时作用于 `/about` 和 `/contact`。

```js title="proxy.js"
export const config = {
  matcher: ['/about/:path*', '/dashboard/:path*'],
}
```

此外，`matcher` 选项支持使用正则表达式进行复杂的路径匹配。例如，你可以用正则表达式匹配器排除某些路径：

```js title="proxy.js"
export const config = {
  matcher: [
    // Exclude API routes, static files, image optimizations, and .png files
    '/((?!api|_next/static|_next/image|.*\\.png$).*)',
  ],
}
```

这样就能精确控制要包含或排除哪些路径。

`matcher` 选项接受一个对象数组，对象包含以下键：

- `source`：用于匹配请求路径的路径或模式。可以是字符串形式的直接路径匹配，也可以是用于更复杂匹配的模式。
- `locale`（可选）：一个布尔值，设为 `false` 时在路径匹配中忽略基于 locale 的路由。
- `has`（可选）：根据特定请求元素（例如请求头、查询参数或 cookie）是否存在来指定条件。
- `missing`（可选）：关注某些请求元素不存在的条件，例如缺少请求头或 cookie。

```js title="proxy.js"
export const config = {
  matcher: [
    {
      source: '/api/:path*',
      locale: false,
      has: [
        { type: 'header', key: 'Authorization', value: 'Bearer Token' },
        { type: 'query', key: 'userId', value: '123' },
      ],
      missing: [{ type: 'cookie', key: 'session', value: 'active' }],
    },
  ],
}
```

`source` 路径模式：

1. 必须以 `/` 开头
2. 可以包含命名参数：`/about/:path` 匹配 `/about/a` 和 `/about/b`，但不匹配 `/about/a/c`
3. 命名参数（以 `:` 开头）可以带修饰符：`/about/:path*` 匹配 `/about/a/b/c`，因为 `*` 表示*零个或多个*。`?` 表示*零个或一个*，`+` 表示*一个或多个*
4. 可以使用括号包裹的正则表达式：`/about/(.*)` 等同于 `/about/:path*`
5. 锚定在路径开头：`/about` 匹配 `/about` 和 `/about/team`，但不匹配 `/blog/about`

更多细节请阅读 [path-to-regexp](https://github.com/pillarjs/path-to-regexp#path-to-regexp-1) 文档。

> **Good to know:**
>
> - `matcher` 的值必须是常量，以便在构建时静态分析。变量等动态值会被忽略。
> - 为了向后兼容，Next.js 始终把 `/public` 视为 `/public/index`。因此 `/public/:path` 匹配器会匹配。

## 参数

Next.js 会按顺序用两个参数调用 Proxy 函数：[`request`](#request) 和 [`event`](#event)。只声明你要用的那些。

### `request`

第一个参数是 `NextRequest` 实例，它表示传入的 HTTP 请求。

**TypeScript**

```tsx title="proxy.ts" 
import type { NextRequest } from 'next/server'

export function proxy(request: NextRequest) {
  // Proxy logic goes here
}
```

**JavaScript**

```js title="proxy.js" 
export function proxy(request) {
  // Proxy logic goes here
}
```

### `event`

第二个参数是 `NextFetchEvent` 实例。它只暴露一个方法 `waitUntil(promise)`，用于让 Proxy 调用保持存活直到 promise 结束，这样日志记录或分析等后台工作就能在响应发送之后完成。完整示例请参见[`waitUntil` 与 `NextFetchEvent`](#waituntil-and-nextfetchevent)。

**TypeScript**

```tsx title="proxy.ts" 
import type { NextFetchEvent, NextRequest } from 'next/server'

export function proxy(request: NextRequest, event: NextFetchEvent) {
  event.waitUntil(
    fetch('https://example.com/log', {
      method: 'POST',
      body: JSON.stringify({ pathname: request.nextUrl.pathname }),
    })
  )
}
```

**JavaScript**

```js title="proxy.js" 
export function proxy(request, event) {
  event.waitUntil(
    fetch('https://example.com/log', {
      method: 'POST',
      body: JSON.stringify({ pathname: request.nextUrl.pathname }),
    })
  )
}
```

### `NextProxy` 类型

如果希望更简洁，你可以使用 `NextProxy` 类型。它会自动推断 `request`（`NextRequest`）和 `event`（`NextFetchEvent`）两个参数的类型：

```tsx title="proxy.ts"
import type { NextProxy } from 'next/server'

export const proxy: NextProxy = (request, event) => {
  event.waitUntil(Promise.resolve())
  return Response.json({ pathname: request.nextUrl.pathname })
}
```

> **Good to know:**
>
> - `NextRequest` 是表示 Next.js Proxy 中传入 HTTP 请求的类型，而 [`NextResponse`](#nextresponse) 是用于操作并返回 HTTP 响应的类。

## NextResponse

`NextResponse` API 让你可以：

- 把传入请求 `redirect` 到另一个 URL
- 通过显示给定 URL 来 `rewrite` 响应
- 为 API 路由、`getServerSideProps` 和 `rewrite` 目标设置请求头
- 设置响应 cookie
- 设置响应头

要从 Proxy 产生响应，你可以：

1. `rewrite` 到能产生响应的路由（[页面](./page.md)或[路由处理器](./route.md)）
2. 直接返回 `NextResponse`。参见[产生响应](#producing-a-response)

> **Good to know:**
>
> 对于重定向，你也可以使用 `Response.redirect` 而非 `NextResponse.redirect`。

## 执行顺序

代理会为**项目中的每条路由**调用。因此，必须使用[匹配器](#matcher)精确地定位或排除特定路由。执行顺序如下：

1. `next.config.js` 中的 `headers`
2. `next.config.js` 中的 `redirects`
3. 代理（`rewrites`、`redirects` 等）
4. `next.config.js` 中的 `beforeFiles`（`rewrites`）
5. 文件系统路由（`public/`、`_next/static/`、`pages/`、`app/` 等）
6. `next.config.js` 中的 `afterFiles`（`rewrites`）
7. 动态路由（`/blog/[slug]`）
8. `next.config.js` 中的 `fallback`（`rewrites`）

> **Good to know:**
>
> [服务器函数](../directives/use-server.md)在这条链路中不是独立的路由。它们被当作对其所在路由的 POST 请求处理，因此排除了某条路径的 Proxy 匹配器也会跳过该路径上的服务器函数调用。
>
> 匹配器的变更，或者把服务器函数移到其他路由的重构，都可能悄无声息地移除 Proxy 的覆盖。请始终在每个服务器函数内部验证身份验证和授权，而不是只依赖 Proxy。推荐模式请参见[数据安全指南](../../guides/data-security.md#authentication-and-authorization)。

## 运行时

代理默认使用 Node.js 运行时。Proxy 文件中不能使用 [`runtime`](route-segment-config/runtime.md) 配置项。在 Proxy 中设置 `runtime` 配置项会抛出错误。

## 高级代理标志

Next.js 的 `v13.1` 为代理引入了两个额外的标志：[`skipProxyUrlNormalize`](../config/next-config-js/skipProxyUrlNormalize.md)（原 `skipMiddlewareUrlNormalize`）和 [`skipTrailingSlashRedirect`](../config/next-config-js/skipTrailingSlashRedirect.md)，用于处理高级用例。

`skipTrailingSlashRedirect` 禁用 Next.js 添加或移除尾斜杠的重定向。这允许在代理内自定义处理，对某些路径保留尾斜杠而其他路径不保留，从而让增量迁移更容易。

```js title="next.config.js"
module.exports = {
  skipTrailingSlashRedirect: true,
}
```

```js title="proxy.js"
const legacyPrefixes = ['/docs', '/blog']

export default async function proxy(req) {
  const { pathname } = req.nextUrl

  if (legacyPrefixes.some((prefix) => pathname.startsWith(prefix))) {
    return NextResponse.next()
  }

  // apply trailing slash handling
  if (
    !pathname.endsWith('/') &&
    !pathname.match(/((?!\.well-known(?:\/.*)?)(?:[^/]+\/)*[^/]+\.\w+)/)
  ) {
    return NextResponse.redirect(
      new URL(`${req.nextUrl.pathname}/`, req.nextUrl)
    )
  }
}
```

`skipProxyUrlNormalize` 允许禁用 Next.js 中的 URL 规范化，使直接访问和客户端过渡的处理方式一致。在某些高级场景中，该选项让你通过使用原始 URL 获得完全控制。

```js title="next.config.js"
module.exports = {
  skipProxyUrlNormalize: true,
}
```

```js title="proxy.js"
export default async function proxy(req) {
  const { pathname } = req.nextUrl

  // GET /_next/data/build-id/hello.json

  console.log(pathname)
  // with the flag this now /_next/data/build-id/hello.json
  // without the flag this would be normalized to /hello
}
```

## 示例

### 条件语句

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function proxy(request: NextRequest) {
  if (request.nextUrl.pathname.startsWith('/about')) {
    return NextResponse.rewrite(new URL('/about-2', request.url))
  }

  if (request.nextUrl.pathname.startsWith('/dashboard')) {
    return NextResponse.rewrite(new URL('/dashboard/user', request.url))
  }
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

export function proxy(request) {
  if (request.nextUrl.pathname.startsWith('/about')) {
    return NextResponse.rewrite(new URL('/about-2', request.url))
  }

  if (request.nextUrl.pathname.startsWith('/dashboard')) {
    return NextResponse.rewrite(new URL('/dashboard/user', request.url))
  }
}
```

### 使用 Cookie

Cookie 就是普通的请求头。在 `Request` 上它们存储在 `Cookie` 请求头中，在 `Response` 上则位于 `Set-Cookie` 请求头中。Next.js 通过 `NextRequest` 和 `NextResponse` 上的 `cookies` 扩展，提供了访问和操作这些 cookie 的便捷方式。

1. 对于传入请求，`cookies` 提供以下方法：`get`、`getAll`、`set` 和 `delete`。你可以用 `has` 检查某个 cookie 是否存在，或用 `clear` 移除所有 cookie。
2. 对于传出响应，`cookies` 提供以下方法：`get`、`getAll`、`set` 和 `delete`。

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function proxy(request: NextRequest) {
  // Assume a "Cookie:nextjs=fast" header to be present on the incoming request
  // Getting cookies from the request using the `RequestCookies` API
  let cookie = request.cookies.get('nextjs')
  console.log(cookie) // => { name: 'nextjs', value: 'fast', Path: '/' }
  const allCookies = request.cookies.getAll()
  console.log(allCookies) // => [{ name: 'nextjs', value: 'fast' }]

  request.cookies.has('nextjs') // => true
  request.cookies.delete('nextjs')
  request.cookies.has('nextjs') // => false

  // Setting cookies on the response using the `ResponseCookies` API
  const response = NextResponse.next()
  response.cookies.set('vercel', 'fast')
  response.cookies.set({
    name: 'vercel',
    value: 'fast',
    path: '/',
  })
  cookie = response.cookies.get('vercel')
  console.log(cookie) // => { name: 'vercel', value: 'fast', Path: '/' }
  // The outgoing response will have a `Set-Cookie:vercel=fast;path=/` header.

  return response
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

export function proxy(request) {
  // Assume a "Cookie:nextjs=fast" header to be present on the incoming request
  // Getting cookies from the request using the `RequestCookies` API
  let cookie = request.cookies.get('nextjs')
  console.log(cookie) // => { name: 'nextjs', value: 'fast', Path: '/' }
  const allCookies = request.cookies.getAll()
  console.log(allCookies) // => [{ name: 'nextjs', value: 'fast' }]

  request.cookies.has('nextjs') // => true
  request.cookies.delete('nextjs')
  request.cookies.has('nextjs') // => false

  // Setting cookies on the response using the `ResponseCookies` API
  const response = NextResponse.next()
  response.cookies.set('vercel', 'fast')
  response.cookies.set({
    name: 'vercel',
    value: 'fast',
    path: '/',
  })
  cookie = response.cookies.get('vercel')
  console.log(cookie) // => { name: 'vercel', value: 'fast', Path: '/' }
  // The outgoing response will have a `Set-Cookie:vercel=fast;path=/` header.

  return response
}
```

### 设置请求头

你可以使用 `NextResponse` API 设置请求头和响应头（设置*请求*头自 Next.js v13.0.0 起可用）。

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function proxy(request: NextRequest) {
  // Clone the request headers and set a new header `x-hello-from-proxy1`
  const requestHeaders = new Headers(request.headers)
  requestHeaders.set('x-hello-from-proxy1', 'hello')

  // You can also set request headers in NextResponse.next
  const response = NextResponse.next({
    request: {
      // New request headers
      headers: requestHeaders,
    },
  })

  // Set a new response header `x-hello-from-proxy2`
  response.headers.set('x-hello-from-proxy2', 'hello')
  return response
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

export function proxy(request) {
  // Clone the request headers and set a new header `x-hello-from-proxy1`
  const requestHeaders = new Headers(request.headers)
  requestHeaders.set('x-hello-from-proxy1', 'hello')

  // You can also set request headers in NextResponse.next
  const response = NextResponse.next({
    request: {
      // New request headers
      headers: requestHeaders,
    },
  })

  // Set a new response header `x-hello-from-proxy2`
  response.headers.set('x-hello-from-proxy2', 'hello')
  return response
}
```

注意这段代码使用：

- `NextResponse.next({ request: { headers: requestHeaders } })` 使 `requestHeaders` 在上游可用
- **而不是** `NextResponse.next({ headers: requestHeaders })`，后者使 `requestHeaders` 对客户端可用

更多内容请参见[代理中的 NextResponse 请求头](../functions/next-response.md#next)。

> **Good to know:**
>
> 避免设置过大的请求头，因为根据后端 Web 服务器的配置，这可能引发 [431 Request Header Fields Too Large](https://developer.mozilla.org/docs/Web/HTTP/Status/431) 错误。

#### RSC 请求与重写

在 RSC 请求期间，Next.js 会在代理中从 `request` 实例上剥离内部的 Flight 请求头。例如 `rsc`、`next-router-state-tree` 和 `next-router-prefetch` 这类请求头不会通过 `request.headers` 暴露。这是为了避免意外地把 RSC 请求与 HTML 请求区别对待，因为二者需要保持一致。

当你使用 `NextResponse.rewrite()` 时，Next.js 会自动把所需的 RSC 重写请求头向上游传播。

如果你用 `fetch()` 而不是 `NextResponse.rewrite()` 实现自定义重写逻辑，除非手动转发，否则可能会缺少 RSC 请求头。

对于自定义 `fetch` 重写方案，你还可以在 `next.config.js` 中启用 [`skipProxyUrlNormalize`](../config/next-config-js/skipProxyUrlNormalize.md)，这样你的重写逻辑就能从提供的 request 对象拿到必要的 URL 形式和 RSC 请求头：

```js title="next.config.js"
module.exports = {
  skipProxyUrlNormalize: true,
}
```

### CORS

你可以在代理中设置 CORS 请求头以允许跨源请求，包括[简单请求](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS#simple_requests)和[预检请求](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS#preflighted_requests)。

**TypeScript**

```tsx title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

const allowedOrigins = ['https://acme.com', 'https://my-app.org']

const corsOptions = {
  'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Authorization',
}

export function proxy(request: NextRequest) {
  // Check the origin from the request
  const origin = request.headers.get('origin') ?? ''
  const isAllowedOrigin = allowedOrigins.includes(origin)

  // Handle preflighted requests
  const isPreflight = request.method === 'OPTIONS'

  if (isPreflight) {
    const preflightHeaders = {
      ...(isAllowedOrigin && { 'Access-Control-Allow-Origin': origin }),
      ...corsOptions,
    }
    return NextResponse.json({}, { headers: preflightHeaders })
  }

  // Handle simple requests
  const response = NextResponse.next()

  if (isAllowedOrigin) {
    response.headers.set('Access-Control-Allow-Origin', origin)
  }

  Object.entries(corsOptions).forEach(([key, value]) => {
    response.headers.set(key, value)
  })

  return response
}

export const config = {
  matcher: '/api/:path*',
}
```

**JavaScript**

```jsx title="proxy.js" 
import { NextResponse } from 'next/server'

const allowedOrigins = ['https://acme.com', 'https://my-app.org']

const corsOptions = {
  'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Authorization',
}

export function proxy(request) {
  // Check the origin from the request
  const origin = request.headers.get('origin') ?? ''
  const isAllowedOrigin = allowedOrigins.includes(origin)

  // Handle preflighted requests
  const isPreflight = request.method === 'OPTIONS'

  if (isPreflight) {
    const preflightHeaders = {
      ...(isAllowedOrigin && { 'Access-Control-Allow-Origin': origin }),
      ...corsOptions,
    }
    return NextResponse.json({}, { headers: preflightHeaders })
  }

  // Handle simple requests
  const response = NextResponse.next()

  if (isAllowedOrigin) {
    response.headers.set('Access-Control-Allow-Origin', origin)
  }

  Object.entries(corsOptions).forEach(([key, value]) => {
    response.headers.set(key, value)
  })

  return response
}

export const config = {
  matcher: '/api/:path*',
}
```

> **Good to know:**
>
> 你可以在[路由处理器](./route.md#cors)中为单条路由配置 CORS 请求头。

### 产生响应

你可以通过返回 `Response` 或 `NextResponse` 实例直接从代理响应。（该功能自 [Next.js v13.1.0](https://nextjs.org/blog/next-13-1#nextjs-advanced-middleware) 起可用）

**TypeScript**

```ts title="proxy.ts" 
import type { NextRequest } from 'next/server'
import { isAuthenticated } from '@lib/auth'

// Limit the proxy to paths starting with `/api/`
export const config = {
  matcher: '/api/:function*',
}

export function proxy(request: NextRequest) {
  // Call our authentication function to check the request
  if (!isAuthenticated(request)) {
    // Respond with JSON indicating an error message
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

// Limit the proxy to paths starting with `/api/`
export const config = {
  matcher: '/api/:function*',
}

export function proxy(request) {
  // Call our authentication function to check the request
  if (!isAuthenticated(request)) {
    // Respond with JSON indicating an error message
    return Response.json(
      { success: false, message: 'authentication failed' },
      { status: 401 }
    )
  }
}
```

### 否定匹配

`matcher` 配置支持完整的正则，因此支持否定前瞻、字符匹配等。下面是一个用否定前瞻匹配除特定路径之外所有路径的示例：

```js title="proxy.js"
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico, sitemap.xml, robots.txt (metadata files)
     */
    '/((?!api|_next/static|_next/image|favicon.ico|sitemap.xml|robots.txt).*)',
  ],
}
```

你也可以通过使用 `missing` 或 `has` 数组，或两者的组合，为某些请求绕过代理：

```js title="proxy.js"
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico, sitemap.xml, robots.txt (metadata files)
     */
    {
      source:
        '/((?!api|_next/static|_next/image|favicon.ico|sitemap.xml|robots.txt).*)',
      missing: [
        { type: 'header', key: 'next-router-prefetch' },
        { type: 'header', key: 'purpose', value: 'prefetch' },
      ],
    },

    {
      source:
        '/((?!api|_next/static|_next/image|favicon.ico|sitemap.xml|robots.txt).*)',
      has: [
        { type: 'header', key: 'next-router-prefetch' },
        { type: 'header', key: 'purpose', value: 'prefetch' },
      ],
    },

    {
      source:
        '/((?!api|_next/static|_next/image|favicon.ico|sitemap.xml|robots.txt).*)',
      has: [{ type: 'header', key: 'x-present' }],
      missing: [{ type: 'header', key: 'x-missing', value: 'prefetch' }],
    },
  ],
}
```

> **Good to know:**
>
> 即使在否定匹配模式中排除了 `_next/data`，代理仍会对 `_next/data` 路由调用。这是有意为之，以避免你可能保护了页面却忘记保护对应数据路由而引发的意外安全问题。

```js title="proxy.js"
export const config = {
  matcher:
    '/((?!api|_next/data|_next/static|_next/image|favicon.ico|sitemap.xml|robots.txt).*)',
}

// Proxy will still run for /_next/data/* routes despite being excluded
```

### `waitUntil` 与 `NextFetchEvent`

`NextFetchEvent` 对象扩展了原生 [`FetchEvent`](https://developer.mozilla.org/docs/Web/API/FetchEvent) 对象，并包含 [`waitUntil()`](https://developer.mozilla.org/docs/Web/API/ExtendableEvent/waitUntil) 方法。

`waitUntil()` 方法接受一个 promise 作为参数，并把代理的生命周期延长到该 promise 结束。这适用于执行后台工作。

```ts title="proxy.ts"
import { NextResponse } from 'next/server'
import type { NextFetchEvent, NextRequest } from 'next/server'

export function proxy(req: NextRequest, event: NextFetchEvent) {
  event.waitUntil(
    fetch('https://my-analytics-platform.com', {
      method: 'POST',
      body: JSON.stringify({ pathname: req.nextUrl.pathname }),
    })
  )

  return NextResponse.next()
}
```

> **Good to know:**
>
> `waitUntil` 是尽力而为的。工作不会重试，并且在代理达到时间限制或服务器停止时中断。对于必须完成的工作，请参见[后台任务](../../guides/background-jobs.md)。

### 单元测试（实验性）

从 Next.js 15.1 开始，`next/experimental/testing/server` 包提供了帮助对 proxy 文件进行单元测试的工具。对 proxy 进行单元测试有助于确保它只在预期的路径上运行，并且自定义路由逻辑在代码进入生产环境之前按预期工作。

`unstable_doesMiddlewareMatch` 函数可用于断言代理是否会为给定的 URL、请求头和 cookie 运行。

```js
import { unstable_doesMiddlewareMatch } from 'next/experimental/testing/server'

expect(
  unstable_doesMiddlewareMatch({
    config,
    nextConfig,
    url: '/test',
  })
).toEqual(false)
```

也可以对完整的 proxy 函数进行测试。

```js
import { isRewrite, getRewrittenUrl } from 'next/experimental/testing/server'

const request = new NextRequest('https://nextjs.org/docs')
const response = await proxy(request)
expect(isRewrite(response)).toEqual(true)
expect(getRewrittenUrl(response)).toEqual('https://other-domain.com/docs')
// getRedirectUrl could also be used if the response were a redirect
```

## 平台支持

| 部署选项                                                          | 是否支持          |
| ----------------------------------------------------------------- | ----------------- |
| [Node.js 服务器](../../getting-started/deploying.md#nodejs-server) | 是                |
| [Docker 容器](../../getting-started/deploying.md#docker)          | 是                |
| [静态导出](../../getting-started/deploying.md#static-export)      | 否                |
| [适配器](../../getting-started/deploying.md#adapters)             | 视平台而定        |

了解在自托管 Next.js 时如何[配置代理](../../guides/self-hosting.md#proxy)。

## 迁移到 Proxy

### 为何更改

重命名 `middleware` 的原因是“middleware”一词常会与 Express.js 中间件混淆，导致对其用途的误解。此外，中间件能力很强，因此可能会鼓励使用；然而，推荐把它当作最后的手段。

Next.js 正致力于提供更好用、人体工程学更佳的 API，让开发者无需中间件就能达成目标。这就是重命名 `middleware` 的原因。

### 为何叫“Proxy”

Proxy 这个名字阐明了中间件所能做到的事。“proxy”一词意味着应用前方的一层网络边界，这正是该功能的行为方式。它可以运行在应用主运行时之外，并在请求到达应用之前处理请求。这些特性更契合“proxy”一词，也更好地说明了该功能的用途。

### 如何迁移

我们建议用户在没有其他选择之前避免依赖中间件。我们的目标是提供人体工程学更佳的 API，让他们无需中间件即可达成目标。

“middleware”一词常让用户把它与 Express.js 中间件混淆，从而助长误用。为阐明我们的方向，我们将文件约定重命名为“proxy”。这表明我们正在远离中间件，拆解它过载的特性，并让 Proxy 的用途清晰明确。

Next.js 提供了从 `middleware.ts` 迁移到 `proxy.ts` 的改造工具（codemod）。你可以运行以下命令进行迁移：

```bash
npx @next/codemod@canary middleware-to-proxy .
```

该工具会把文件名和函数名从 `middleware` 重命名为 `proxy`。

```diff
// middleware.ts -> proxy.ts

- export function middleware() {
+ export function proxy() {
```

## 版本历史

| 版本      | 变更                                                                                   |
| --------- | -------------------------------------------------------------------------------------- |
| `v16.0.0` | 中间件被废弃并重命名为 Proxy。Proxy 默认使用 Node.js 运行时                           |
| `v15.5.0` | 中间件现在可以使用 Node.js 运行时（稳定）                                              |
| `v15.2.0` | 中间件现在可以使用 Node.js 运行时（实验性）                                            |
| `v13.1.0` | 添加高级中间件标志                                                                     |
| `v13.0.0` | 中间件可以修改请求头、响应头并发送响应                                                 |
| `v12.2.0` | 中间件稳定，请参见[升级指南](https://nextjs.org/docs/messages/middleware-upgrade-guide)                  |
| `v12.0.9` | 在 Edge Runtime 中强制使用绝对 URL（[PR](https://github.com/vercel/next.js/pull/33410)） |
| `v12.0.0` | 添加中间件（Beta）                                                                     |

## 进一步了解 Proxy

- [NextRequest](../functions/next-request.md)：NextRequest 的 API 参考。
- [NextResponse](../functions/next-response.md)：NextResponse 的 API 参考。
