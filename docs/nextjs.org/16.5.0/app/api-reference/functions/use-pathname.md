---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-pathname
source_hash: sha256:cfc6417bb1bb0d818167a30fb100582d68a49a64f72be0ba35a78d7eb3f43b44
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# usePathname

`usePathname` 是一个**客户端组件**钩子，让你读取当前 URL 的**路径名（pathname）**。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { usePathname } from 'next/navigation'

export default function ExampleClientComponent() {
  const pathname = usePathname()
  return <p>Current pathname: {pathname}</p>
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { usePathname } from 'next/navigation'

export default function ExampleClientComponent() {
  const pathname = usePathname()
  return <p>Current pathname: {pathname}</p>
}
```

`usePathname` 有意要求使用[客户端组件](../../getting-started/server-and-client-components.md)。需要说明的是，客户端组件并不是一种反优化，它们是[服务器组件](../../getting-started/server-and-client-components.md)架构不可或缺的一部分。

例如，包含 `usePathname` 的客户端组件在页面首次加载时会被渲染进 HTML。导航到新路由时，该组件无需重新获取。相反，该组件只下载一次（在客户端 JavaScript 包中），之后根据当前状态重新渲染。

> **Good to know:**
>
> - 不支持从[服务器组件](../../getting-started/server-and-client-components.md)读取当前 URL。这一设计是有意为之，以便在页面导航之间保留布局状态。
> - 如果你的页面正在被静态预渲染，而你的应用在 `next.config` 中配置了[重写](../config/next-config-js/rewrites.md)，或存在[代理](../file-conventions/proxy.md)文件，那么用 `usePathname()` 读取路径名可能导致水合不匹配错误，因为初始值来自服务端，在路由之后可能与浏览器的实际路径名不一致。参见我们的[示例](#avoid-hydration-mismatch-with-rewrites)了解缓解此问题的方法。

**与 Pages Router 的兼容性**

如果你有使用 `usePathname` 的组件，并且它们被导入到 Pages Router 中的路由里，请注意在路由尚未初始化时 `usePathname` 可能返回 `null`。这种情况可能出现在[回退路由](https://nextjs.org/docs/pages/api-reference/functions/get-static-paths#fallback-true)或 Pages Router 的[自动静态优化](https://nextjs.org/docs/pages/building-your-application/rendering/automatic-static-optimization)期间。

为增强路由系统之间的兼容性，如果你的项目同时包含 `app` 和 `pages` 目录，Next.js 会自动调整 `usePathname` 的返回类型。

## 参数

```tsx
const pathname = usePathname()
```

`usePathname` 不接受任何参数。

## 返回值

`usePathname` 返回当前 URL 路径名的字符串。例如：

| URL | 返回值 |
| ------------------- | --------------------- |
| `/`                 | `'/'`                 |
| `/dashboard`        | `'/dashboard'`        |
| `/dashboard?v=2`    | `'/dashboard'`        |
| `/blog/hello-world` | `'/blog/hello-world'` |

## 行为

### Cache Components

启用 [`cacheComponents`](../config/next-config-js/cacheComponents.md) 时，`usePathname` 可能需要一个 [`Suspense`](https://react.dev/reference/react/Suspense) 边界。这取决于路径名能否在预渲染期间解析。

- **静态路由以及使用 [`generateStaticParams`](./generate-static-params.md) 的路由**：每个路由段（包括动态参数）在构建时都是已知的。路径名可以在预渲染期间解析，因此 `usePathname` 在服务端解析，不需要 `Suspense` 边界。
- **带有 `generateStaticParams` 未覆盖的动态参数的路由**：该参数是[回退参数](./generate-static-params.md#all-paths-at-build-time)，要到请求时才已知。路径名无法在预渲染期间解析，因此 `usePathname` 会挂起。请用 `Suspense` 边界包裹该组件（或其父组件），以便在预渲染期间渲染其回退内容；否则构建会失败。

即使调用 `usePathname` 的组件本身是静态的，这也同样适用。例如，在布局中渲染的带活跃链接的侧边栏，在其下方任何具有未知动态参数的页面上都会挂起。为了让布局的其余部分保持预渲染，请用带回退内容的 `Suspense` 边界包裹调用 `usePathname` 的组件（或其父组件）。

关于完整的修复选项和取舍，参见 [Next.js 在 Suspense 之外的客户端组件中遇到了 URL 数据](https://nextjs.org/docs/messages/blocking-prerender-client-hook)。

## 示例

### 响应路由变化执行操作

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useEffect } from 'react'
import { usePathname, useSearchParams } from 'next/navigation'

function ExampleClientComponent() {
  const pathname = usePathname()
  const searchParams = useSearchParams()
  useEffect(() => {
    // Do something here...
  }, [pathname, searchParams])
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { useEffect } from 'react'
import { usePathname, useSearchParams } from 'next/navigation'

function ExampleClientComponent() {
  const pathname = usePathname()
  const searchParams = useSearchParams()
  useEffect(() => {
    // Do something here...
  }, [pathname, searchParams])
}
```

### 避免与重写相关的水合不匹配

页面被预渲染时，HTML 是按其路径生成的，例如 `app/blog/[slug]/page.tsx` 生成 `/blog/hello`。如果 `next.config` 或 `Proxy` 中的重写在不同 URL 上提供该页面，浏览器会保留其请求的 URL，而 `usePathname()` 在客户端读取的是浏览器 URL，而不是重写的目标地址。

为避免水合不匹配，请把 UI 设计成只有一小块孤立的部分依赖客户端路径名。在服务端渲染一个稳定的回退内容，并在挂载后更新该部分。这种延迟读取会短暂显示回退内容，之后才出现真实路径名；关于消除可见闪烁的技巧，参见[防止水合前的闪烁](../../guides/preventing-flash-before-hydration.md)。

**TypeScript**

```tsx title="app/example-client-component.tsx" 
'use client'

import { useEffect, useState } from 'react'
import { usePathname } from 'next/navigation'

export default function PathnameBadge() {
  const pathname = usePathname()
  const [clientPathname, setClientPathname] = useState('')

  useEffect(() => {
    setClientPathname(pathname)
  }, [pathname])

  return (
    <p>
      Current pathname: <span>{clientPathname}</span>
    </p>
  )
}
```

**JavaScript**

```jsx title="app/example-client-component.js" 
'use client'

import { useEffect, useState } from 'react'
import { usePathname } from 'next/navigation'

export default function PathnameBadge() {
  const pathname = usePathname()
  const [clientPathname, setClientPathname] = useState('')

  useEffect(() => {
    setClientPathname(pathname)
  }, [pathname])

  return (
    <p>
      Current pathname: <span>{clientPathname}</span>
    </p>
  )
}
```

| 版本 | 变更 |
| --------- | ------------------------- |
| `v13.0.0` | `usePathname` introduced. |
