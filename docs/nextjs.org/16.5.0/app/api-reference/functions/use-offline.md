---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-offline
source_hash: sha256:78c7f035c33922d787d2cee47ca215172cc1cc090dc0822b2aa1e860fccca5f9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useOffline

> 此功能目前为实验性，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`useOffline` 钩子返回一个布尔值，指示应用当前是否离线。可用它渲染感知连接状态的 UI，例如用户失去网络连接时显示横幅，或提供感知离线的 Suspense 回退。

此钩子是一个更大功能的一部分。启用 [`experimental.useOffline`](../config/next-config-js/useOffline.md) 配置项会开启离线连接检测，自动重试被阻塞的导航、预取和服务器操作请求，并暴露此钩子，使客户端组件可以读取该状态。

未启用该标志时，此钩子始终返回 `false`。

```js title="next.config.js"
module.exports = {
  experimental: {
    useOffline: true,
  },
}
```

**TypeScript**

```tsx title="app/offline-status.tsx" 
'use client'

import { useOffline } from 'next/offline'

export function OfflineStatus() {
  const isOffline = useOffline()
  return <div>{isOffline ? 'Offline' : 'Online'}</div>
}
```

**JavaScript**

```jsx title="app/offline-status.js" 
'use client'

import { useOffline } from 'next/offline'

export function OfflineStatus() {
  const isOffline = useOffline()
  return <div>{isOffline ? 'Offline' : 'Online'}</div>
}
```

关于连接如何被检测以及请求如何重试的详细信息，参见[重试如何工作](../config/next-config-js/useOffline.md#how-retry-works)。

## 参数

```tsx
const isOffline = useOffline()
```

`useOffline` 不接受任何参数。

## 返回值

`useOffline` 返回一个 `boolean`：

| 取值 | 含义 |
| ------- | --------------------------------------------------------------------------------------------------------- |
| `true`  | 应用处于离线状态。网络请求失败，或浏览器触发了 `offline` 事件。            |
| `false` | 应用处于在线状态，或正在服务器上渲染。这也是水合完成之前的初始值。 |

## 示例

### 显示离线横幅

在用户失去连接时渲染一个持续显示的横幅。

**TypeScript**

```tsx title="app/components/offline-banner.tsx" 
'use client'

import { useOffline } from 'next/offline'

export function OfflineBanner() {
  const isOffline = useOffline()

  if (!isOffline) {
    return null
  }

  return (
    <div role="status" className="offline-banner">
      You are offline. Some content may be unavailable.
    </div>
  )
}
```

**JavaScript**

```jsx title="app/components/offline-banner.js" 
'use client'

import { useOffline } from 'next/offline'

export function OfflineBanner() {
  const isOffline = useOffline()

  if (!isOffline) {
    return null
  }

  return (
    <div role="status" className="offline-banner">
      You are offline. Some content may be unavailable.
    </div>
  )
}
```

在根布局中渲染它，使横幅在每个路由上都显示：

**TypeScript**

```tsx title="app/layout.tsx" 
import { OfflineBanner } from './components/offline-banner'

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

```jsx title="app/layout.js" 
import { OfflineBanner } from './components/offline-banner'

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

### 感知离线的 Suspense 回退

当用户离线时导航到某个路由，已预取的静态外壳会立即渲染，但 `<Suspense>` 边界后面的动态内容会因网络而阻塞。例如，在 [`loading.tsx`](../file-conventions/loading.md) 文件中使用 `useOffline`，说明内容为何比预期耗时更长。

**TypeScript**

```tsx title="app/destination/loading.tsx" 
'use client'

import { useOffline } from 'next/offline'

export default function Loading() {
  const isOffline = useOffline()

  return (
    <div>
      {isOffline ? 'Waiting for connection to load this page...' : 'Loading...'}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/destination/loading.js" 
'use client'

import { useOffline } from 'next/offline'

export default function Loading() {
  const isOffline = useOffline()

  return (
    <div>
      {isOffline ? 'Waiting for connection to load this page...' : 'Loading...'}
    </div>
  )
}
```

连接恢复后，Next.js 会重试被阻塞的请求，动态内容会自动流式渲染出来。

## 版本历史

| 版本 | 变更 |
| --------- | ----------------------------- |
| `v16.x.0` | 新增 `useOffline` Hook。 |

- [useOffline](../config/next-config-js/useOffline.md)：了解如何启用实验性的 `useOffline` 配置项，以检测连接状态并自动重试失败的请求。
- [PWAs](../../guides/progressive-web-apps.md)：了解如何用 Next.js 构建渐进式 Web 应用（PWA）。
