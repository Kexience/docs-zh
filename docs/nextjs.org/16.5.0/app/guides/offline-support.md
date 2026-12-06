---
source_url: https://nextjs.org/docs/app/guides/offline-support
source_hash: sha256:8bbb8ebd95e8f988b04be58222cfb527f2449ae75cb0c13ea00b6bcdfe898122
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 处理连接中断

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

在软导航、数据获取或修改操作期间发生网络故障时，客户端会抛出错误。若不显式处理，UI 要么会崩溃，要么你就得构建一个兜底 UI，让用户重试。

启用 [`experimental.useOffline`](../api-reference/config/next-config-js/useOffline.md) 后，失败的导航、RSC 数据获取、预取或服务器操作在网络断开时不再抛出错误。Next.js 会让它保持挂起状态，并在连接恢复后重试。

在请求挂起期间，UI 会停留在其加载状态（Suspense 兜底内容，或服务器操作的待处理过渡），看起来与服务器响应缓慢时相同。使用 [`useOffline`](../api-reference/functions/use-offline.md) hook 在应用离线时向用户反馈。

你在客户端组件中直接通过 `fetch()` 发起的请求，或通过 React Query、SWR 这类客户端数据库发起的请求，仍遵循该库自身的重试策略。关于框架的检测和轮询行为，请参阅[重试如何工作](../api-reference/config/next-config-js/useOffline.md#how-retry-works)。

## 示例

我们将构建一个实时指标页面，它在每次请求时获取最新数据，另外还有一个调用服务器操作的 ping 表单。

- 源码：[github.com/nextjs/use-offline](https://github.com/nextjs/use-offline)
- 在线演示：[use-offline.labs.vercel.dev](https://use-offline.labs.vercel.dev)

配套的演示项目有两个版本的仪表盘：`/without-feedback` 使用通用的加载兜底内容，`/with-feedback` 使用能感知连接状态的兜底内容。本指南接下来的几节将逐步构建这两个版本。

## 启用离线检测并观察默认行为

打开 `experimental.useOffline`。本指南还会启用 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 和 [部分预取](../api-reference/config/next-config-js/partialPrefetching.md)。Cache Components 让你可以把 Suspense 边界尽可能靠近未缓存的数据，并在其周围渲染 [App Shell](../glossary.md#app-shell)。部分预取让 `<Link>` 以该 App Shell 为单位进行预取，因此在离线时发生导航也能立即渲染。

如果不使用 Cache Components，路由级的 [`loading.tsx`](../api-reference/file-conventions/loading.md) 能在段级别提供相同的离线行为。参见下文[不使用 Cache Components](#without-cache-components)。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
  experimental: {
    useOffline: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  cacheComponents: true,
  partialPrefetching: true,
  experimental: {
    useOffline: true,
  },
}
```

你还需要一个带有指向仪表盘的 `<Link>` 的源页面。Next.js 会预取任何进入视口的 `<Link>` 的 App Shell，正是这次预取让 shell 在离线时可用。

**TypeScript**

```tsx title="app/page.tsx" 
import Link from 'next/link'

export default function Home() {
  return (
    <nav>
      <Link href="/dashboard">Dashboard</Link>
    </nav>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Link from 'next/link'

export default function Home() {
  return (
    <nav>
      <Link href="/dashboard">Dashboard</Link>
    </nav>
  )
}
```

然后构建仪表盘本身：一个静态 shell，以及 `<Suspense>` 边界内的未缓存数据区段。`getLiveMetrics` 是一个未缓存的函数，它会向某个端点发出 fetch 请求；每次调用都会访问网络。

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import { Suspense } from 'react'
import { getLiveMetrics } from '../lib/data'

export default function Dashboard() {
  return (
    <section>
      <h1>Live metrics</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <MetricsTable />
      </Suspense>
    </section>
  )
}

async function MetricsTable() {
  const { services } = await getLiveMetrics()
  // render services
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import { Suspense } from 'react'
import { getLiveMetrics } from '../lib/data'

export default function Dashboard() {
  return (
    <section>
      <h1>Live metrics</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <MetricsTable />
      </Suspense>
    </section>
  )
}

async function MetricsTable() {
  const { services } = await getLiveMetrics()
  // render services
}
```

加载首页。当 `<Link>` 位于视口中时，仪表盘的静态 shell 已被预取。进入离线状态（参见下文[测试](#testing)），然后点击进入 `/dashboard`。

标题和容器由静态 shell 渲染。`Loading...` 兜底内容会无限期停留在屏幕上，因为未缓存的 `getLiveMetrics()` 调用无法完成。用户看到的转圈指示器与他们面对响应缓慢的服务器时看到的相同。

切换回**在线**。指标表格会自动以流式方式送达。Next.js 自行重试了该请求，不涉及任何客户端代码。

> **Note:**
>
> 此功能仅适用于进入已预取路由的软导航，以及从当前页面发起的服务器操作调用。离线时整页刷新仍会失败，因为浏览器需要网络来传输 HTML；完整的离线加载需要 service worker（参见[渐进式 Web 应用](./progressive-web-apps.md)指南）。

接下来，把通用的兜底 UI 替换为能读取连接状态的版本。

## 在 Suspense 兜底内容中报告连接状态

当浏览器触发 `offline` 事件**或**导航、预取、服务器操作的 fetch 失败时，`useOffline` 返回 `true`。当后台连接检查成功时，它会变回 `false`。这比 `navigator.onLine` 更可靠，后者只反映操作系统的网络接口，对于连着 WiFi 但没有上游互联网的设备仍会报告 `true`。

创建一个客户端组件，根据该 hook 选择要显示的提示文字。

**TypeScript**

```tsx title="app/dashboard/connectivity-fallback.tsx" 
'use client'

import { useOffline } from 'next/offline'

export function ConnectivityFallback() {
  const isOffline = useOffline()

  return (
    <p>
      {isOffline
        ? 'Waiting for connection to load this section...'
        : 'Loading...'}
    </p>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/connectivity-fallback.js" 
'use client'

import { useOffline } from 'next/offline'

export function ConnectivityFallback() {
  const isOffline = useOffline()

  return (
    <p>
      {isOffline
        ? 'Waiting for connection to load this section...'
        : 'Loading...'}
    </p>
  )
}
```

> **Note:**
>
> 在服务器端渲染和初始水合期间，`useOffline` 返回 `false`。第一个准确的值是应用挂载后浏览器所报告的状态。

将它作为 Suspense 兜底内容传入。

**TypeScript**

```tsx highlight={3,9} title="app/dashboard/page.tsx" 
import { Suspense } from 'react'
import { getLiveMetrics } from '../lib/data'
import { ConnectivityFallback } from './connectivity-fallback'

export default function Dashboard() {
  return (
    <section>
      <h1>Live metrics</h1>
      <Suspense fallback={<ConnectivityFallback />}>
        <MetricsTable />
      </Suspense>
    </section>
  )
}
```

**JavaScript**

```jsx highlight={3,9} title="app/dashboard/page.js" 
import { Suspense } from 'react'
import { getLiveMetrics } from '../lib/data'
import { ConnectivityFallback } from './connectivity-fallback'

export default function Dashboard() {
  return (
    <section>
      <h1>Live metrics</h1>
      <Suspense fallback={<ConnectivityFallback />}>
        <MetricsTable />
      </Suspense>
    </section>
  )
}
```

离线状态下导航到仪表盘时，兜底内容现在显示“Waiting for connection to load this section...”。恢复连接后，指标会以流式方式送达，兜底内容随之消失。

兜底内容只在此页面显示，并且只在其 Suspense 边界处于等待状态时显示。在这个应用中，我们在根布局中添加了一个横幅，让连接状态在各处都可见。

**TypeScript**

```tsx title="app/offline-banner.tsx" 
'use client'

import { useOffline } from 'next/offline'

export function OfflineBanner() {
  const isOffline = useOffline()

  if (!isOffline) {
    return null
  }

  return (
    <div role="status">
      Offline. Pending requests will retry once you are back online.
    </div>
  )
}
```

**JavaScript**

```jsx title="app/offline-banner.js" 
'use client'

import { useOffline } from 'next/offline'

export function OfflineBanner() {
  const isOffline = useOffline()

  if (!isOffline) {
    return null
  }

  return (
    <div role="status">
      Offline. Pending requests will retry once you are back online.
    </div>
  )
}
```

将它添加到根布局中。

**TypeScript**

```tsx highlight={1,7} title="app/layout.tsx" 
import { OfflineBanner } from './offline-banner'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html>
      <body>
        <OfflineBanner />
        {children}
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx highlight={1,7} title="app/layout.js" 
import { OfflineBanner } from './offline-banner'

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <OfflineBanner />
        {children}
      </body>
    </html>
  )
}
```

离线时该横幅会在每个路由上显示，连接恢复后隐藏。

对大多数应用来说，待处理的加载状态已经足够。在根布局中添加横幅可以在整个应用中传达连接状态。若要在内容正在加载的位置就地呈现该状态，可以用 `useOffline` 让路由的 Suspense 兜底内容本身具备离线感知能力。

同样的模式也适用于带参数的路由。当你离线导航到 `/chats/42` 时，像 `/chats/[id]` 这样的路由会渲染其共享的 [App Shell](../glossary.md#app-shell)，而位于 `<Suspense>` 边界之后的动态消息会在连接恢复后加载。

如果该路由还会在点击之前预取其按链接划分的 URL 数据，那么 `/chats/42` 会立即从该预取中渲染其消息，即使在离线状态下也是如此，而无需等待连接恢复。更多内容请参阅[优化预取](./optimizing-prefetching.md)。

## 网络恢复后重试服务器操作

如果不启用该标志，在没有网络时调用服务器操作会抛出 fetch 错误，被 await 的 promise 会被拒绝。你的表单必须捕获该拒绝并决定后续动作：显示错误、重试，或把它排队到某处。

启用 `experimental.useOffline` 后，该失败永远不会到达你的代码。调用会保持挂起，直到连接恢复，请求重新执行，被 await 的 promise 以服务器的响应兑现。无需 try/catch，无需重试循环，组件中也无需重连处理器。

不过按钮仍然会停留在那里，看起来像是卡住了。把 `useTransition` 与 `useOffline` 结合使用，给它一个能感知离线状态的标签。

**TypeScript**

```ts title="app/ping/actions.ts" 
'use server'

export async function ping(): Promise<string> {
  return new Date().toISOString()
}
```

```tsx title="app/ping/ping-form.tsx" 
'use client'

import { useState, useTransition } from 'react'
import { useOffline } from 'next/offline'
import { ping } from './actions'

export function PingForm() {
  const [pongs, setPongs] = useState<string[]>([])
  const [pending, startTransition] = useTransition()
  const isOffline = useOffline()

  function handleSubmit() {
    startTransition(async () => {
      const pong = await ping()
      setPongs((prev) => [pong, ...prev])
    })
  }

  const label = pending
    ? isOffline
      ? 'Pinging (offline, will retry)...'
      : 'Pinging...'
    : 'Ping'

  return (
    <form action={handleSubmit}>
      <button type="submit" disabled={pending}>
        {label}
      </button>
      <ul>
        {pongs.map((t) => (
          <li key={t}>{t}</li>
        ))}
      </ul>
    </form>
  )
}
```

**JavaScript**

```js title="app/ping/actions.js" 
'use server'

export async function ping() {
  return new Date().toISOString()
}
```

```jsx title="app/ping/ping-form.js" 
'use client'

import { useState, useTransition } from 'react'
import { useOffline } from 'next/offline'
import { ping } from './actions'

export function PingForm() {
  const [pongs, setPongs] = useState([])
  const [pending, startTransition] = useTransition()
  const isOffline = useOffline()

  function handleSubmit() {
    startTransition(async () => {
      const pong = await ping()
      setPongs((prev) => [pong, ...prev])
    })
  }

  const label = pending
    ? isOffline
      ? 'Pinging (offline, will retry)...'
      : 'Pinging...'
    : 'Ping'

  return (
    <form action={handleSubmit}>
      <button type="submit" disabled={pending}>
        {label}
      </button>
      <ul>
        {pongs.map((t) => (
          <li key={t}>{t}</li>
        ))}
      </ul>
    </form>
  )
}
```

离线时点击 **Ping** 会禁用按钮，并把标签改为“Pinging (offline, will retry)...”。恢复连接后，被 await 的 `ping()` 调用会被兑现，时间戳追加到列表中，标签恢复为“Ping”。无需再次点击，也没有客户端重试代码。

> **Note:**
>
> 在服务器操作挂起期间，离线点击链接可能看起来毫无反应。链接的导航同样需要网络，并且会排在同一个连接信号之后，与服务器操作一起等待。两者都会在连接恢复时完成。

## 测试

使用 `next build && next start` 测试此功能。开发模式不能作为离线行为的可靠参照。

在 Chrome 中，使用 [DevTools > Network > **Offline**](https://developer.chrome.com/docs/devtools/network/reference#offline)；在 Firefox 中，使用[网络监视器的限速菜单](https://firefox-source-docs.mozilla.org/devtools-user/network_monitor/throttling/index.html)。若要进行真实环境测试，可以在你的笔记本电脑或手机上打开飞行模式、断开 WiFi，或拔掉网线。

## 不使用 Cache Components

路由级的 [`loading.tsx`](../api-reference/file-conventions/loading.md) 也能完成同样的工作。它给 Next.js 提供了一个可当作路由 shell 预取的边界，因此 shell 能在离线时渲染，页面也能在网络恢复后继续。关于 `loading.tsx` 预取的工作方式，请参阅[预取](./prefetching.md)。`useOffline` hook、横幅以及服务器操作重试的行为完全相同。

## 后续步骤

- [`useOffline` hook 参考](../api-reference/functions/use-offline.md)
- [`experimental.useOffline` 配置参考](../api-reference/config/next-config-js/useOffline.md)
- [`loading.tsx` 文件约定](../api-reference/file-conventions/loading.md)
- [渐进式 Web 应用指南](./progressive-web-apps.md)，了解基于 service worker 的离线缓存

## 了解更多

本指南用到的 hook 和配置标志。

- [useOffline](../api-reference/functions/use-offline.md)：useOffline hook 的 API 参考。
- [useOffline](../api-reference/config/next-config-js/useOffline.md)：了解如何启用实验性的 `useOffline` 配置项，以检测连接状态并自动重试失败的请求。
- [PWAs](./progressive-web-apps.md)：了解如何用 Next.js 构建渐进式 Web 应用（PWA）。
