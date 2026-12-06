---
source_url: https://nextjs.org/docs/app/getting-started/route-handlers
source_hash: sha256:a4630398ac3173c1a8e3c85c89d266c2505b5876b418a0e503cf855adc4a8627
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 路由处理器

## 路由处理器

路由处理器让你使用 Web 的 [Request](https://developer.mozilla.org/docs/Web/API/Request) 和 [Response](https://developer.mozilla.org/docs/Web/API/Response) API 为给定路由创建自定义请求处理器。

![Route.js 特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/route-special-file.png)

> **Good to know:**
>
> 路由处理器仅在 `app` 目录内可用。它们等同于 `pages` 目录内的 [API 路由](https://nextjs.org/docs/pages/building-your-application/routing/api-routes)，这意味着你**不需要**同时使用 API 路由和路由处理器。

### 约定

路由处理器定义在 `app` 目录内的 [`route.js|ts` 文件](../api-reference/file-conventions/route.md)中：

**TypeScript**

```ts title="app/api/route.ts" 
export async function GET(request: Request) {}
```

**JavaScript**

```js title="app/api/route.js" 
export async function GET(request) {}
```

路由处理器可以嵌套在 `app` 目录内的任何位置，类似于 `page.js` 和 `layout.js`。但在与 `page.js` 相同的路由段层级上**不能**存在 `route.js` 文件。

### 支持的 HTTP 方法

支持以下 [HTTP 方法](https://developer.mozilla.org/docs/Web/HTTP/Methods)：`GET`、`POST`、`PUT`、`PATCH`、`DELETE`、`HEAD` 和 `OPTIONS`。如果调用了不支持的方法，Next.js 会返回 `405 Method Not Allowed` 响应。

### 扩展的 `NextRequest` 和 `NextResponse` API

除了支持原生的 [Request](https://developer.mozilla.org/docs/Web/API/Request) 和 [Response](https://developer.mozilla.org/docs/Web/API/Response) API 之外，Next.js 还通过 [`NextRequest`](../api-reference/functions/next-request.md) 和 [`NextResponse`](../api-reference/functions/next-response.md) 对它们进行扩展，为高级用例提供便捷的辅助方法。

### 缓存

路由处理器默认不缓存。不过，你可以为 `GET` 方法选择启用缓存。其他受支持的 HTTP 方法**不会**被缓存。要缓存 `GET` 方法，请在你的路由处理器文件中使用[路由配置选项](../guides/caching-without-cache-components.md#dynamic)，例如 `export const dynamic = 'force-static'`。

> **Good to know:**
>
> 启用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 时不支持 `dynamic` 导出。受支持的做法请参阅[配合 Cache Components 缓存 GET 处理器](#with-cache-components)。

**TypeScript**

```ts title="app/items/route.ts" 
export const dynamic = 'force-static'

export async function GET() {
  const res = await fetch('https://data.mongodb-api.com/...', {
    headers: {
      'Content-Type': 'application/json',
      'API-Key': process.env.DATA_API_KEY,
    },
  })
  const data = await res.json()

  return Response.json({ data })
}
```

**JavaScript**

```js title="app/items/route.js" 
export const dynamic = 'force-static'

export async function GET() {
  const res = await fetch('https://data.mongodb-api.com/...', {
    headers: {
      'Content-Type': 'application/json',
      'API-Key': process.env.DATA_API_KEY,
    },
  })
  const data = await res.json()

  return Response.json({ data })
}
```

> **Good to know:**
>
> 其他受支持的 HTTP 方法**不会**被缓存，即使它们与已缓存的 `GET` 方法放在同一个文件中也是如此。

#### 配合 Cache Components

启用 [Cache Components](./caching.md) 后，`GET` 路由处理器遵循与应用中普通 UI 路由相同的模型。它们默认在请求时运行，在不访问未缓存或运行时数据时可以被预渲染，并且你可以使用 `use cache` 把未缓存的数据包含进静态响应。

**静态示例** - 不访问未缓存或运行时数据，因此会在构建时预渲染：

```tsx title="app/api/project-info/route.ts"
export async function GET() {
  return Response.json({
    projectName: 'Next.js',
  })
}
```

**动态示例** - 读取随机值。在构建期间，调用 `Math.random()` 时预渲染会停止，转为请求时渲染：

```tsx title="app/api/random-number/route.ts"
export async function GET() {
  return Response.json({
    randomNumber: Math.random(),
  })
}
```

**运行时数据示例** - 访问请求专属数据。调用 `headers()` 等运行时 API 时预渲染会终止：

```tsx title="app/api/user-agent/route.ts"
import { headers } from 'next/headers'

export async function GET() {
  const headersList = await headers()
  const userAgent = headersList.get('user-agent')

  return Response.json({ userAgent })
}
```

> **Good to know:**
>
> 如果 `GET` 处理器访问网络请求、数据库查询、异步文件系统操作、请求对象属性（例如 `req.url`、`request.headers`、`request.cookies`、`request.body`）、[`cookies()`](../api-reference/functions/cookies.md)、[`headers()`](../api-reference/functions/headers.md)、[`connection()`](../api-reference/functions/connection.md) 等运行时 API，或[随机值与时间戳](./caching.md#random-values-and-timestamps)，预渲染就会停止。

**缓存示例** - 访问未缓存的数据（数据库查询），但用 `use cache` 将其缓存，从而可以包含在预渲染的响应中：

```tsx title="app/api/products/route.ts"
import { cacheLife } from 'next/cache'

export async function GET() {
  const products = await getProducts()
  return Response.json(products)
}

async function getProducts() {
  'use cache'
  cacheLife('hours')

  return await db.query('SELECT * FROM products')
}
```

> **Good to know:**
>
> `use cache` 不能直接在路由处理器主体内使用；请把它提取到辅助函数中。当新请求到达时，缓存的响应会根据 `cacheLife` 重新验证。

### 特殊路由处理器

特殊路由处理器，例如 [`sitemap.ts`](../api-reference/file-conventions/metadata/sitemap.md)、[`opengraph-image.tsx`](../api-reference/file-conventions/metadata/opengraph-image.md)、[`icon.tsx`](../api-reference/file-conventions/metadata/app-icons.md) 以及其他[元数据文件](../api-reference/file-conventions/metadata.md)，默认保持静态，除非它们使用请求时 API 或动态配置选项。

### 路由解析

你可以把 `route` 视为最底层的路由原语。

- 它们**不会**像 `page` 那样参与布局或客户端导航。请用普通的 `<a>` 元素链接到它们，而不是 [`<Link>`](../api-reference/components/link.md#linking-to-route-handlers-and-downloads)。
- 在与 `page.js` 相同的路由上**不能**存在 `route.js` 文件。

| 页面                 | 路由              | 结果     |
| -------------------- | ------------------ | ---------- |
| `app/page.js`        | `app/route.js`     | ✗ 冲突 |
| `app/page.js`        | `app/api/route.js` | ✓ 有效    |
| `app/[user]/page.js` | `app/api/route.js` | ✓ 有效    |

每个 `route.js` 或 `page.js` 文件都会接管该路由的所有 HTTP 动词。

**TypeScript**

```tsx title="app/page.tsx" 
export default function Page() {
  return <h1>Hello, Next.js!</h1>
}

// Conflict
// `app/route.ts`
export async function POST(request: Request) {}
```

**JavaScript**

```jsx title="app/page.js" 
export default function Page() {
  return <h1>Hello, Next.js!</h1>
}

// Conflict
// `app/route.js`
export async function POST(request) {}
```

进一步了解路由处理器如何[补足你的前端应用](../guides/backend-for-frontend.md)，或浏览路由处理器的 [API 参考](../api-reference/file-conventions/route.md)。

### 路由上下文辅助类型

在 TypeScript 中，你可以使用全局可用的 [`RouteContext`](../api-reference/file-conventions/route.md#route-context-helper) 辅助类型为路由处理器的 `context` 参数标注类型：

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

## API 参考

进一步了解路由处理器

- [route.js](../api-reference/file-conventions/route.md)：route.js 特殊文件的 API 参考。
- [Backend for Frontend](../guides/backend-for-frontend.md)：了解如何把 Next.js 用作后端框架
