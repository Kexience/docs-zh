---
source_url: https://nextjs.org/docs/app/api-reference/functions/next-response
source_hash: sha256:501e1093e2f9779f3ebe76bd2db1ba8f64f0906b6ae4b20aff0654eb83407397
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# NextResponse

NextResponse 扩展了 [Web Response API](https://developer.mozilla.org/docs/Web/API/Response)，并提供了额外的便捷方法。

## `cookies`

读取或修改响应的 [`Set-Cookie`](https://developer.mozilla.org/docs/Web/HTTP/Headers/Set-Cookie) 头。

### `set(name, value)`

给定名称，在响应上设置带有给定值的 cookie。

```ts
// Given incoming request /home
let response = NextResponse.next()
// Set a cookie to hide the banner
response.cookies.set('show-banner', 'false')
// Response will have a `Set-Cookie:show-banner=false;path=/home` header
return response
```

### `get(name)`

给定 cookie 名称，返回该 cookie 的值。找不到 cookie 时返回 `undefined`。找到多个 cookie 时返回第一个。

```ts
// Given incoming request /home
let response = NextResponse.next()
// { name: 'show-banner', value: 'false', Path: '/home' }
response.cookies.get('show-banner')
```

### `getAll()`

给定 cookie 名称，返回该 cookie 的各个值。未提供名称时，返回响应上的所有 cookie。

```ts
// Given incoming request /home
let response = NextResponse.next()
// [
//   { name: 'experiments', value: 'new-pricing-page', Path: '/home' },
//   { name: 'experiments', value: 'winter-launch', Path: '/home' },
// ]
response.cookies.getAll('experiments')
// Alternatively, get all cookies for the response
response.cookies.getAll()
```

### `has(name)`

给定 cookie 名称，如果响应上存在该 cookie 则返回 `true`。

```ts
// Given incoming request /home
let response = NextResponse.next()
// Returns true if cookie exists, false if it does not
response.cookies.has('experiments')
```

### `delete(name)`

给定 cookie 名称，从响应中删除该 cookie。

```ts
// Given incoming request /home
let response = NextResponse.next()
// Returns true for deleted, false if nothing is deleted
response.cookies.delete('experiments')
```

## `json()`

用给定的 JSON 正文生成一个响应。

**TypeScript**

```ts title="app/api/route.ts" 
import { NextResponse } from 'next/server'

export async function GET(request: Request) {
  return NextResponse.json({ error: 'Internal Server Error' }, { status: 500 })
}
```

**JavaScript**

```js title="app/api/route.js" 
import { NextResponse } from 'next/server'

export async function GET(request) {
  return NextResponse.json({ error: 'Internal Server Error' }, { status: 500 })
}
```

## `redirect()`

生成一个重定向到某个 [URL](https://developer.mozilla.org/docs/Web/API/URL) 的响应。

```ts
import { NextResponse } from 'next/server'

return NextResponse.redirect(new URL('/new', request.url))
```

[URL](https://developer.mozilla.org/docs/Web/API/URL) 可以在用于 `NextResponse.redirect()` 方法之前创建和修改。例如，你可以用 `request.nextUrl` 属性获取当前 URL，然后修改它以重定向到另一个 URL。

```ts
import { NextResponse } from 'next/server'

// Given an incoming request...
const loginUrl = new URL('/login', request.url)
// Add ?from=/incoming-url to the /login URL
loginUrl.searchParams.set('from', request.nextUrl.pathname)
// And redirect to the new URL
return NextResponse.redirect(loginUrl)
```

## `rewrite()`

生成一个对给定 [URL](https://developer.mozilla.org/docs/Web/API/URL) 进行重写（代理）的响应，同时保留原始 URL。

```ts
import { NextResponse } from 'next/server'

// Incoming request: /about, browser shows /about
// Rewritten request: /proxy, browser shows /about
return NextResponse.rewrite(new URL('/proxy', request.url))
```

## `next()`

`next()` 方法对代理很有用，因为它让你可以提前返回并继续路由。

```ts
import { NextResponse } from 'next/server'

return NextResponse.next()
```

生成响应时，你还可以用 `NextResponse.next({ request: { headers } })` 把 `headers` 转发到上游：

```ts
import { NextResponse } from 'next/server'

// Given an incoming request...
const newHeaders = new Headers(request.headers)
// Add a new header
newHeaders.set('x-version', '123')
// Forward the modified request headers upstream
return NextResponse.next({
  request: {
    // New request headers
    headers: newHeaders,
  },
})
```

这会把 `newHeaders` 向上游转发到目标页面、路由或服务器操作，且不会把它们暴露给客户端。虽然这种模式适合向上游传递数据，但应谨慎使用，因为携带这些数据的请求头可能会被转发到外部服务。

相比之下，`NextResponse.next({ headers })` 是把请求头从代理发送给客户端的简写。这**不是**好做法，应避免使用。原因之一是，设置 `Content-Type` 之类的响应头会覆盖框架的预期（例如服务器操作使用的 `Content-Type`），导致提交失败或流式响应中断。

```ts
import { type NextRequest, NextResponse } from 'next/server'

async function proxy(request: NextRequest) {
  const headers = await injectAuth(request.headers)
  // DO NOT forward headers like this
  return NextResponse.next({ headers })
}
```

一般来说，应避免复制所有传入的请求头，因为这样做可能把敏感数据泄漏给客户端或上游服务。

更可取的做法是采取防御性策略，用允许列表构造传入请求头的子集。例如，你可以丢弃自定义的 `x-*` 头，只转发已知安全的头：

```ts
import { type NextRequest, NextResponse } from 'next/server'

function proxy(request: NextRequest) {
  const incoming = new Headers(request.headers)
  const forwarded = new Headers()

  for (const [name, value] of incoming) {
    const headerName = name.toLowerCase()
    // Keep only known-safe headers, discard custom x-* and other sensitive ones
    if (
      !headerName.startsWith('x-') &&
      headerName !== 'authorization' &&
      headerName !== 'cookie'
    ) {
      // Preserve original header name casing
      forwarded.set(name, value)
    }
  }

  return NextResponse.next({
    request: {
      headers: forwarded,
    },
  })
}
```
