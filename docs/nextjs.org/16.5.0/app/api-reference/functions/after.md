---
source_url: https://nextjs.org/docs/app/api-reference/functions/after
source_hash: sha256:8b630a740643d75486749a2c7d7e71e8d76ed1459aa1fb9b29e297a6186fe3cf
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# after

`after` 允许你安排在一个响应（或预渲染）完成后执行的工作。这对于不应阻塞响应的任务和其他副作用很有用，例如日志记录和分析。

它可以在[服务器组件](../../getting-started/server-and-client-components.md)（包括 [`generateMetadata`](./generate-metadata.md)）、[服务器函数](../../getting-started/mutating-data.md)、[路由处理器](../file-conventions/route.md)和[代理](../file-conventions/proxy.md)中使用。

该函数接受一个回调，它会在响应（或预渲染）完成后执行：

**TypeScript**

```tsx title="app/layout.tsx" 
import { after } from 'next/server'
// Custom logging function
import { log } from '@/app/utils'

export default function Layout({ children }: { children: React.ReactNode }) {
  after(() => {
    // Execute after the layout is rendered and sent to the user
    log()
  })
  return <>{children}</>
}
```

**JavaScript**

```jsx title="app/layout.jsx" 
import { after } from 'next/server'
// Custom logging function
import { log } from '@/app/utils'

export default function Layout({ children }) {
  after(() => {
    // Execute after the layout is rendered and sent to the user
    log()
  })
  return <>{children}</>
}
```

> **Good to know:**
>
> `after` 不是[请求时 API](../../glossary.md#request-time-apis)，调用它不会使路由变为动态。如果在静态页面内使用它，回调会在构建时执行，或在页面被重新验证时执行。

## 参考

### 参数

- 一个回调函数，会在响应（或预渲染）完成后执行。

### 时长

`after` 会按平台为该路由设置的默认或配置的最长时长运行。如果你的平台支持，可以使用 [`maxDuration`](../file-conventions/route-segment-config/maxDuration.md) 路由段配置来设置超时限制。

### 持久性

`after` 是尽力而为的：回调与请求运行在同一个进程中，不会被重试，并且在请求达到 `maxDuration` 或服务器停止时中止。对于必须完成的工作（例如发送邮件或处理支付），请使用[后台任务](../../guides/background-jobs.md)。

## Good to know

- 即使响应没有成功完成，`after` 也会执行。包括抛出错误，或调用 `notFound` 或 `redirect` 的情况。
- 在服务器组件中，你可以使用 React 的 [`cache`](https://react.dev/reference/react/cache) 对 `after` 内部调用的函数去重。回调会复用渲染期间已经计算过的值。参见[使用 `React.cache` 复用数据](../../getting-started/fetching-data.md#reusing-data-with-reactcache)。
- `after` 可以嵌套在其他 `after` 调用内部，例如你可以创建包装 `after` 调用的工具函数来添加额外功能。

## 示例

### 配合请求 API

你能否在 `after` 内部使用诸如 [`cookies`](./cookies.md) 和 [`headers`](./headers.md) 之类的请求 API，取决于 `after` 是从哪里调用的。

#### 在路由处理器和服务器函数中

在[路由处理器](../file-conventions/route.md)和[服务器函数](../../getting-started/mutating-data.md)中使用时，你可以直接在 `after` 回调内部调用 `cookies` 和 `headers`。这对于在变更操作或 API 请求之后记录活动很有用。例如：

**TypeScript**

```ts highlight={2,10-16} title="app/api/route.ts" 
import { after } from 'next/server'
import { cookies, headers } from 'next/headers'
import { logUserAction } from '@/app/utils'

export async function POST(request: Request) {
  // Perform mutation
  // ...

  // Log user activity for analytics
  after(async () => {
    const userAgent = (await headers()).get('user-agent') || 'unknown'
    const sessionCookie =
      (await cookies()).get('session-id')?.value || 'anonymous'

    logUserAction({ sessionCookie, userAgent })
  })

  return new Response(JSON.stringify({ status: 'success' }), {
    status: 200,
    headers: { 'Content-Type': 'application/json' },
  })
}
```

**JavaScript**

```js highlight={2,10-16} title="app/api/route.js" 
import { after } from 'next/server'
import { cookies, headers } from 'next/headers'
import { logUserAction } from '@/app/utils'

export async function POST(request) {
  // Perform mutation
  // ...

  // Log user activity for analytics
  after(async () => {
    const userAgent = (await headers()).get('user-agent') || 'unknown'
    const sessionCookie =
      (await cookies()).get('session-id')?.value || 'anonymous'

    logUserAction({ sessionCookie, userAgent })
  })

  return new Response(JSON.stringify({ status: 'success' }), {
    status: 200,
    headers: { 'Content-Type': 'application/json' },
  })
}
```

#### 在服务器组件中（页面和布局）

[服务器组件](../../getting-started/server-and-client-components.md)（包括页面、布局和 `generateMetadata`）**不能**在 `after` 内部使用 `cookies`、`headers` 或其他请求时 API。这是因为 Next.js 需要知道组件树的哪一部分访问了请求数据，以支持[部分预渲染](../../glossary.md#partial-prerendering-ppr)和 [Cache Components](../../getting-started/caching.md)，而 `after` 运行在 React 的渲染生命周期之后。

如果你在服务器组件的 `after` 回调中需要请求数据，请事先读取它并把值传进去：

**TypeScript**

```tsx highlight={8-10,12} title="app/page.tsx" 
import { after } from 'next/server'
import { cookies, headers } from 'next/headers'
import { logUserAction } from '@/app/utils'

export default async function Page() {
  // Read request data before `after` — this is allowed
  // These calls will be read during the component's rendering lifecycle
  const userAgent = (await headers()).get('user-agent') || 'unknown'
  const sessionCookie =
    (await cookies()).get('session-id')?.value || 'anonymous'

  after(() => {
    // Use the values read above
    logUserAction({ sessionCookie, userAgent })
  })

  return <h1>My Page</h1>
}
```

**JavaScript**

```jsx highlight={8-10,12} title="app/page.jsx" 
import { after } from 'next/server'
import { cookies, headers } from 'next/headers'
import { logUserAction } from '@/app/utils'

export default async function Page() {
  // Read request data before `after` — this is allowed
  // These calls will be read during the component's rendering lifecycle
  const userAgent = (await headers()).get('user-agent') || 'unknown'
  const sessionCookie =
    (await cookies()).get('session-id')?.value || 'anonymous'

  after(() => {
    // Use the values read above
    logUserAction({ sessionCookie, userAgent })
  })

  return <h1>My Page</h1>
}
```

在服务器组件的 `after` 回调内部调用 `cookies()` 或 `headers()` 会抛出运行时错误。

#### 配合 Cache Components

使用 [Cache Components](../../getting-started/caching.md) 时，访问诸如 `cookies` 或 `headers` 之类请求数据的组件必须包裹在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 中，这样页面其余部分才能被预渲染为静态 shell。

你可以在动态组件中读取请求数据并将它传给 `after`，从而把这种模式与 `after` 结合使用：

**TypeScript**

```tsx highlight={18-19,22-24} title="app/page.tsx" 
import { Suspense } from 'react'
import { after } from 'next/server'
import { cookies } from 'next/headers'
import { logUserAction } from '@/app/utils'

export default function Page() {
  return (
    <>
      <h1>Part of the static shell</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <DynamicContent />
      </Suspense>
    </>
  )
}

async function DynamicContent() {
  const sessionCookie =
    (await cookies()).get('session-id')?.value || 'anonymous'

  // Schedule work after the response is sent
  after(() => {
    logUserAction({ sessionCookie })
  })

  return <p>Your session: {sessionCookie}</p>
}
```

**JavaScript**

```jsx highlight={18-19,22-24} title="app/page.jsx" 
import { Suspense } from 'react'
import { after } from 'next/server'
import { cookies } from 'next/headers'
import { logUserAction } from '@/app/utils'

export default function Page() {
  return (
    <>
      <h1>Part of the static shell</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <DynamicContent />
      </Suspense>
    </>
  )
}

async function DynamicContent() {
  const sessionCookie =
    (await cookies()).get('session-id')?.value || 'anonymous'

  // Schedule work after the response is sent
  after(() => {
    logUserAction({ sessionCookie })
  })

  return <p>Your session: {sessionCookie}</p>
}
```

在此示例中，`<h1>` 和 `<Suspense>` 回退内容被包含在静态 shell 中。`DynamicContent` 在渲染期间读取 Cookie，并通过闭包把它传给 `after`。由于 `cookies()` 是在 `after` 回调*之外*调用的（在组件渲染期间），因此这样可以正常工作。

## 平台支持

| 部署选项                                                            | 是否支持          |
| ------------------------------------------------------------------- | ----------------- |
| [Node.js 服务器](../../getting-started/deploying.md#nodejs-server) | 是                |
| [Docker 容器](../../getting-started/deploying.md#docker)           | 是                |
| [静态导出](../../getting-started/deploying.md#static-export)       | 否                |
| [适配器](../../getting-started/deploying.md#adapters)              | 因平台而异        |

了解在自托管 Next.js 时如何[配置 `after`](../../guides/self-hosting.md#after)。

**参考：为无服务器平台支持 `after`**

在无服务器环境中使用 `after` 需要等待异步任务在响应发送之后完成。在 Next.js 和 Vercel 中，这是通过一个名为 `waitUntil(promise)` 的原语实现的，它会把无服务器调用的生命周期延长到传给 [`waitUntil`](https://vercel.com/docs/functions/functions-api-reference#waituntil) 的所有 Promise 都已敲定为止。

如果你希望你的用户能够运行 `after`，你需要提供自己的 `waitUntil` 实现，并以类似的方式工作。

调用 `after` 时，Next.js 会这样访问 `waitUntil`：

```jsx
const RequestContext = globalThis[Symbol.for('@next/request-context')]
const contextValue = RequestContext?.get()
const waitUntil = contextValue?.waitUntil
```

这意味着 `globalThis[Symbol.for('@next/request-context')]` 应包含一个类似这样的对象：

```tsx
type NextRequestContext = {
  get(): NextRequestContextValue | undefined
}

type NextRequestContextValue = {
  waitUntil?: (promise: Promise<any>) => void
}
```

下面是一个实现示例。

```tsx
import { AsyncLocalStorage } from 'node:async_hooks'

const RequestContextStorage = new AsyncLocalStorage<NextRequestContextValue>()

// Define and inject the accessor that next.js will use
const RequestContext: NextRequestContext = {
  get() {
    return RequestContextStorage.getStore()
  },
}
globalThis[Symbol.for('@next/request-context')] = RequestContext

const handler = (req, res) => {
  const contextValue = { waitUntil: YOUR_WAITUNTIL }
  // Provide the value
  return RequestContextStorage.run(contextValue, () => nextJsHandler(req, res))
}
```

## 版本历史

| 版本         | 变更                        |
| ------------ | --------------------------- |
| `v15.1.0`    | `after` 已稳定。            |
| `v15.0.0-rc` | 引入 `unstable_after`。     |
