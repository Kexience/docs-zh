---
source_url: https://nextjs.org/docs/app/api-reference/components/script
source_hash: sha256:cd9038dfbf365538fda9e49deacc65f4711c56eb50884dcfead503664e22d29d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Script 组件

本 API 参考将帮助你了解如何使用 Script 组件可用的 [props](#props)。关于功能与用法，请参阅[优化脚本](../../guides/scripts.md)页面。

**TypeScript**

```tsx title="app/dashboard/page.tsx" 
import Script from 'next/script'

export default function Dashboard() {
  return (
    <>
      <Script src="https://example.com/script.js" />
    </>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/page.js" 
import Script from 'next/script'

export default function Dashboard() {
  return (
    <>
      <Script src="https://example.com/script.js" />
    </>
  )
}
```

## Props

以下是 Script 组件可用 props 的概要：

| Prop                    | 示例                              | 类型     | 是否必填                              |
| ----------------------- | --------------------------------- | -------- | ------------------------------------- |
| [`src`](#src)           | `src="http://example.com/script"` | String   | 使用内联脚本时可不填                  |
| [`strategy`](#strategy) | `strategy="lazyOnload"`           | String   | -                                     |
| [`onLoad`](#onload)     | `onLoad={onLoadFunc}`             | Function | -                                     |
| [`onReady`](#onready)   | `onReady={onReadyFunc}`           | Function | -                                     |
| [`onError`](#onerror)   | `onError={onErrorFunc}`           | Function | -                                     |

## 必填 Props

`<Script />` 组件需要以下属性。

### `src`

一个路径字符串，指定外部脚本的 URL。它可以是绝对的外部 URL 或内部路径。除非使用内联脚本，否则 `src` 属性是必填的。

## 可选 Props

除了必填属性之外，`<Script />` 组件还接受许多其他属性。

### `strategy`

脚本的加载策略。共有四种不同的策略可用：

- `beforeInteractive`：在任何 Next.js 代码之前、任何页面水合发生之前加载。
- `afterInteractive`：（**默认**）尽早加载，但在页面发生部分水合之后。
- `lazyOnload`：在浏览器空闲时间加载。
- `worker`：（实验性）在 Web Worker 中加载。

### `beforeInteractive`

使用 `beforeInteractive` 策略加载的脚本会由服务器注入到初始 HTML 中，在任何 Next.js 模块之前下载，并按放置顺序执行。

使用该策略标记的脚本会预加载，并在任何第一方代码之前获取，但它们的执行**不会阻止页面水合发生**。

使用 `beforeInteractive` 策略的脚本必须放在[根布局](../file-conventions/layout.md#root-layout)中，例如 `app/layout.tsx` 或 `app/[locale]/layout.tsx`，并且设计用于加载整个站点都需要的脚本（即当应用中任何页面在服务端被加载时，该脚本都会被加载）。

**该策略应仅用于需要尽快获取的关键脚本。**

**TypeScript**

```tsx title="app/layout.tsx" 
import Script from 'next/script'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        {children}
        <Script
          src="https://example.com/script.js"
          strategy="beforeInteractive"
        />
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import Script from 'next/script'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        {children}
        <Script
          src="https://example.com/script.js"
          strategy="beforeInteractive"
        />
      </body>
    </html>
  )
}
```

> **Good to know:**
>
> 无论 `beforeInteractive` 脚本被放置在组件中的什么位置，它始终会被注入到 HTML 文档的 `head` 中。

> **Good to know:**
>
> 这些脚本在每次文档加载时运行一次。客户端导航不会再次运行它们，包括仅更改根参数（例如从 `/en` 到 `/fi`）的导航，因为根布局保持不变。

应当使用 `beforeInteractive` 尽快获取的脚本示例包括：

- 机器人检测器
- Cookie 同意管理器

### `afterInteractive`

使用 `afterInteractive` 策略的脚本会在客户端注入到 HTML 中，并在页面发生部分（或全部）水合之后加载。**这是 Script 组件的默认策略**，适用于任何需要尽快加载、但不能早于任何第一方 Next.js 代码的脚本。

`afterInteractive` 脚本可以放在任何页面或布局中，并只会在该页面（或该组页面）在浏览器中打开时加载并执行。

```jsx title="app/page.js"
import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script src="https://example.com/script.js" strategy="afterInteractive" />
    </>
  )
}
```

适合使用 `afterInteractive` 的脚本示例包括：

- 标签管理器
- 分析工具

### `lazyOnload`

使用 `lazyOnload` 策略的脚本会在浏览器空闲时间于客户端注入到 HTML 中，并在页面上的所有资源都已获取之后加载。该策略适用于任何不需要提前加载的后台或低优先级脚本。

`lazyOnload` 脚本可以放在任何页面或布局中，并只会在该页面（或该组页面）在浏览器中打开时加载并执行。

```jsx title="app/page.js"
import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script src="https://example.com/script.js" strategy="lazyOnload" />
    </>
  )
}
```

不需要立即加载、可以通过 `lazyOnload` 获取的脚本示例包括：

- 聊天支持插件
- 社交媒体小部件

### `worker`

> **Warning:**
>
> `worker` 策略尚不稳定，且尚不能与 App Router 配合使用。请谨慎使用。

使用 `worker` 策略的脚本会被卸载到 Web Worker，以释放主线程，确保只有关键的第一方资源在主线程上处理。虽然该策略可用于任何脚本，但它属于高级用例，并不保证支持所有第三方脚本。

要将 `worker` 用作策略，必须在 `next.config.js` 中启用 `nextScriptWorkers` 标志：

```js title="next.config.js"
module.exports = {
  experimental: {
    nextScriptWorkers: true,
  },
}
```

`worker` 脚本**目前只能在 `pages/` 目录中使用**：

**TypeScript**

```tsx title="pages/home.tsx" 
import Script from 'next/script'

export default function Home() {
  return (
    <>
      <Script src="https://example.com/script.js" strategy="worker" />
    </>
  )
}
```

**JavaScript**

```jsx title="pages/home.js" 
import Script from 'next/script'

export default function Home() {
  return (
    <>
      <Script src="https://example.com/script.js" strategy="worker" />
    </>
  )
}
```

### `onLoad`

> **Warning:**
>
> `onLoad` 尚不能与服务器组件配合使用，只能在客户端组件中使用。此外，`onLoad` 不能与 `beforeInteractive` 一起使用——请考虑改用 `onReady`。

某些第三方脚本要求用户在脚本加载完成后运行一次 JavaScript 代码，以实例化内容或调用函数。如果你使用 `afterInteractive` 或 `lazyOnload` 作为加载策略来加载脚本，可以使用 `onLoad` 属性在脚本加载后执行代码。

以下示例仅在 lodash 库加载完成后执行一个 lodash 方法。

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.20/lodash.min.js"
        onLoad={() => {
          console.log(_.sample([1, 2, 3, 4]))
        }}
      />
    </>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
'use client'

import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.20/lodash.min.js"
        onLoad={() => {
          console.log(_.sample([1, 2, 3, 4]))
        }}
      />
    </>
  )
}
```

### `onReady`

> **Warning:**
>
> `onReady` 尚不能与服务器组件配合使用，只能在客户端组件中使用。

某些第三方脚本要求用户在脚本加载完成后运行 JavaScript 代码，并且在每次组件挂载时都运行（例如在路由导航之后）。你可以使用 `onReady` 属性在脚本首次加载时的 load 事件之后执行代码，并在之后每次组件重新挂载后执行代码。

以下示例演示如何在每次组件挂载时重新实例化 Google Maps JS 嵌入：

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import { useRef } from 'react'
import Script from 'next/script'

export default function Page() {
  const mapRef = useRef()

  return (
    <>
      <div ref={mapRef}></div>
      <Script
        id="google-maps"
        src="https://maps.googleapis.com/maps/api/js"
        onReady={() => {
          new google.maps.Map(mapRef.current, {
            center: { lat: -34.397, lng: 150.644 },
            zoom: 8,
          })
        }}
      />
    </>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
'use client'

import { useRef } from 'react'
import Script from 'next/script'

export default function Page() {
  const mapRef = useRef()

  return (
    <>
      <div ref={mapRef}></div>
      <Script
        id="google-maps"
        src="https://maps.googleapis.com/maps/api/js"
        onReady={() => {
          new google.maps.Map(mapRef.current, {
            center: { lat: -34.397, lng: 150.644 },
            zoom: 8,
          })
        }}
      />
    </>
  )
}
```

### `onError`

> **Warning:**
>
> `onError` 尚不能与服务器组件配合使用，只能在客户端组件中使用。`onError` 不能与 `beforeInteractive` 加载策略一起使用。

有时捕获脚本加载失败会很有帮助。这些错误可以通过 `onError` 属性处理：

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://example.com/script.js"
        onError={(e: Error) => {
          console.error('Script failed to load', e)
        }}
      />
    </>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
'use client'

import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://example.com/script.js"
        onError={(e) => {
          console.error('Script failed to load', e)
        }}
      />
    </>
  )
}
```

## 版本历史

| 版本      | 变更                                                                       |
| --------- | -------------------------------------------------------------------------- |
| `v13.0.0` | `beforeInteractive` 和 `afterInteractive` 经过修改以支持 `app`。           |
| `v12.2.4` | 新增 `onReady` prop。                                                      |
| `v12.2.2` | 允许将带有 `beforeInteractive` 的 `next/script` 放在 `_document` 中。      |
| `v11.0.0` | 引入 `next/script`。                                                       |
